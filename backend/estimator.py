import math, json

from tables import pec_tables, nec_tables
from config import DEEPSEEK_API_KEY, DEEPSEEK_MODEL, DEEPSEEK_BASE_URL
from models import (
    LoadInput, LoadOutput, EstimateOutput,
    EngineerReview, LoadReview, ReviewCheck,
)
import httpx


def _select_wire(design_current: float) -> tuple[str, float]:
    ampacity = pec_tables.AMPACITY_75C_CU
    for size in pec_tables.WIRE_SIZES:
        if ampacity[size] >= design_current:
            return size, ampacity[size]
    return pec_tables.WIRE_SIZES[-1], ampacity[pec_tables.WIRE_SIZES[-1]]


def _select_breaker(design_current: float) -> int:
    for b in pec_tables.BREAKER_STANDARD_SIZES:
        if b >= design_current:
            return b
    return pec_tables.BREAKER_STANDARD_SIZES[-1]


def _voltage_drop(
    current: float, distance_m: float, wire_size: str, phase: int, voltage: float
) -> tuple[float, bool]:
    r_per_km = pec_tables.RESISTANCE_75C_CU.get(wire_size, 0.5)
    r = r_per_km * distance_m / 1000
    if phase == 1:
        vd = 2 * current * r
    else:
        vd = math.sqrt(3) * current * r
    vd_pct = (vd / voltage) * 100
    return round(vd_pct, 2), vd_pct <= 3.0


def _get_num_conductors(phase: int) -> int:
    return 3 if phase == 1 else 4


def _lookup_conduit(wire_size: str, num_cond: int) -> str:
    key = (wire_size, num_cond)
    if key in pec_tables.CONDUIT_BY_WIRE:
        return pec_tables.CONDUIT_BY_WIRE[key]
    candidates = [k for k in pec_tables.CONDUIT_BY_WIRE if k[0] == wire_size]
    if candidates:
        nearest = min(candidates, key=lambda k: abs(k[1] - num_cond))
        if nearest[1] >= num_cond:
            return pec_tables.CONDUIT_BY_WIRE[nearest]
    return "2\""


def calculate_estimate(input_data) -> list[LoadOutput]:
    standard = input_data.code_standard
    df_func = pec_tables.get_demand_factor if standard == "PEC" else nec_tables.get_demand_factor_nec

    outputs = []
    for load in input_data.loads:
        total_va = load.quantity * load.wattage
        demand_factor, df_label = df_func(load.load_type, total_va)
        demand_va = total_va * demand_factor

        if load.phase == 1:
            current = demand_va / load.voltage if load.voltage > 0 else 0
        else:
            current = demand_va / (load.voltage * math.sqrt(3)) if load.voltage > 0 else 0

        multiplier = 1.25 if load.continuous else 1.0
        design_current = current * multiplier

        wire_size, wire_amp = _select_wire(design_current)
        breaker = _select_breaker(design_current)
        num_cond = _get_num_conductors(load.phase)
        conduit = _lookup_conduit(wire_size, num_cond)
        vd_pct, vd_pass = _voltage_drop(current, load.distance_m, wire_size, load.phase, load.voltage)

        outputs.append(LoadOutput(
            name=load.name,
            load_type=load.load_type,
            quantity=load.quantity,
            wattage=load.wattage,
            voltage=load.voltage,
            phase=load.phase,
            total_va=total_va,
            demand_factor_label=df_label,
            demand_factor=demand_factor,
            demand_va=demand_va,
            current_a=round(current, 1),
            design_current_a=round(design_current, 1),
            wire_size=wire_size,
            breaker_a=breaker,
            num_conductors=num_cond,
            conduit_size=conduit,
            voltage_drop_pct=vd_pct,
            voltage_drop_pass=vd_pass,
        ))

    return outputs


def compute_costs(outputs: list[LoadOutput], loads: list[LoadInput], labor_rate: float) -> dict:
    wire_cost = 0.0
    breaker_cost = 0.0
    conduit_cost = 0.0
    total_labor_hours = 0.0

    for i, out in enumerate(outputs):
        dist = loads[i].distance_m if loads[i].distance_m > 0 else 10
        wire_cost += pec_tables.WIRE_PRICES_PER_M.get(out.wire_size, 5.0) * dist * out.num_conductors
        breaker_cost += pec_tables.BREAKER_PRICES.get(out.breaker_a, 50)
        conduit_cost += pec_tables.CONDUIT_PRICES_PER_M.get(out.conduit_size, 5.0) * dist
        total_labor_hours += 1.5 + (0.5 * out.quantity)

    material_cost = wire_cost + breaker_cost + conduit_cost
    labor_cost = total_labor_hours * labor_rate
    grand_total = material_cost + labor_cost

    return {
        "wire_cost": round(wire_cost, 2),
        "breaker_cost": round(breaker_cost, 2),
        "conduit_cost": round(conduit_cost, 2),
        "material_cost": round(material_cost, 2),
        "labor_hours": round(total_labor_hours, 1),
        "labor_cost": round(labor_cost, 2),
        "grand_total": round(grand_total, 2),
    }


def _build_review_prompt(input_data, outputs, costs, effective_rate):
    standard = input_data.code_standard
    standard_name = "Philippine Electrical Code (PEC) 2017" if standard == "PEC" else "US National Electrical Code (NEC) 2023"
    rate_label = f"{input_data.labor_rate}/{input_data.pay_period}" if input_data.pay_period == "day" else f"{input_data.labor_rate}/hr"

    header = f"""You are a senior licensed electrical engineer performing a code compliance review.

CODE STANDARD: {standard_name}
PROJECT: {input_data.project_name}
RATE: ${rate_label}

LOAD SCHEDULE:
"""
    lines = "| Load | Type | Qty | Watts | V | Ph | Total VA | DF | Demand VA | I (A) | Design I | Wire | Brkr | VD% | Status |\n"
    lines += "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|\n"
    for l, o in zip(input_data.loads, outputs):
        status = "PASS" if o.voltage_drop_pass else "FAIL"
        lines += f"| {o.name} | {o.load_type} | {o.quantity} | {o.wattage} | {o.voltage} | {o.phase} | {o.total_va} | {o.demand_factor} | {o.demand_va} | {o.current_a} | {o.design_current_a} | {o.wire_size} | {o.breaker_a}A | {o.voltage_drop_pct}% | {status} |\n"

    summary = f"""
SUMMARY:
- Total Connected VA: {sum(o.total_va for o in outputs):,.0f}
- Total Demand VA: {sum(o.demand_va for o in outputs):,.0f}
- Est. Material Cost: ${costs['material_cost']:,.2f}
- Est. Labor: {costs['labor_hours']} hrs @ ${effective_rate:.2f}/hr
- Grand Total: ${costs['grand_total']:,.2f}
"""

    prompt = header + lines + summary + """

For each load in the schedule above, review the following parameters against the applicable code standard:
- Design Current vs breaker sizing (125% rule for continuous loads)
- Wire ampacity vs breaker size (conductor protection)
- Voltage drop (should not exceed 3%)
- Demand factor appropriateness
- General code compliance

Return ONLY a valid JSON object with this exact structure (no markdown, no code fences, no extra text):
{
  "load_reviews": [
    {
      "name": "[load name]",
      "status": "pass",
      "checks": [
        {"parameter": "Design Current", "value": "X.X A", "status": "pass"},
        {"parameter": "Breaker", "value": "XX A", "status": "pass"},
        {"parameter": "Wire Size", "value": "XX AWG", "status": "pass"},
        {"parameter": "Voltage Drop", "value": "X.XX%", "status": "pass"}
      ],
      "recommendation": "Brief engineering recommendation for this load circuit."
    }
  ],
  "compliance_score": 100,
  "warnings_count": 0,
  "fail_count": 0,
  "general_notes": "Overall engineering observations across all loads.",
  "verdict": "acceptable",
  "verdict_label": "All systems comply with applicable code requirements"
}

Status must be one of: "pass", "warning", "fail".
Verdict must be one of: "acceptable", "conditional", "rejected".
compliance_score is an integer 0-100.
"""
    return prompt


def _parse_review_json(raw: str) -> EngineerReview:
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return EngineerReview(
            verdict="unavailable",
            verdict_label="Review could not be parsed",
            general_notes=f"The review engine returned an unparseable response:\n\n{raw[:2000]}",
        )

    load_reviews = []
    for lr in data.get("load_reviews", []):
        checks = [ReviewCheck(**c) for c in lr.get("checks", [])]
        load_reviews.append(LoadReview(
            name=lr.get("name", "Unknown"),
            status=lr.get("status", "warning"),
            checks=checks,
            recommendation=lr.get("recommendation", ""),
        ))

    return EngineerReview(
        compliance_score=data.get("compliance_score", 0),
        warnings_count=data.get("warnings_count", 0),
        fail_count=data.get("fail_count", 0),
        load_reviews=load_reviews,
        general_notes=data.get("general_notes", ""),
        verdict=data.get("verdict", "unavailable"),
        verdict_label=data.get("verdict_label", "Review complete"),
    )


async def call_deepseek_review(input_data, outputs, costs, effective_rate) -> EngineerReview:
    if not DEEPSEEK_API_KEY:
        return EngineerReview(
            verdict="unavailable",
            verdict_label="Configure DeepSeek API key in .env file",
            general_notes="No API key configured. Add DEEPSEEK_API_KEY to your .env file to enable AI engineering review.",
        )

    prompt = _build_review_prompt(input_data, outputs, costs, effective_rate)
    try:
        async with httpx.AsyncClient(timeout=60.0) as client:
            resp = await client.post(
                f"{DEEPSEEK_BASE_URL}/v1/chat/completions",
                headers={"Authorization": f"Bearer {DEEPSEEK_API_KEY}", "Content-Type": "application/json"},
                json={
                    "model": DEEPSEEK_MODEL,
                    "messages": [
                        {"role": "system", "content": "You are an electrical engineering code compliance reviewer. Always respond with valid JSON only. No markdown. No explanations outside the JSON."},
                        {"role": "user", "content": prompt},
                    ],
                    "temperature": 0.1,
                    "max_tokens": 3000,
                },
            )
            resp.raise_for_status()
            data = resp.json()
            content = data["choices"][0]["message"]["content"]
            return _parse_review_json(content)
    except Exception as e:
        return EngineerReview(
            verdict="unavailable",
            verdict_label=f"Review unavailable ({type(e).__name__})",
            general_notes=f"The engineering review could not be completed due to an API error: {type(e).__name__}. The numerical estimates above are still valid and should be verified by a licensed Professional Engineer.",
        )


async def run_estimate(input_data) -> EstimateOutput:
    outputs = calculate_estimate(input_data)
    effective_rate = input_data.labor_rate / 8 if input_data.pay_period == "day" else input_data.labor_rate
    costs = compute_costs(outputs, input_data.loads, effective_rate)
    review = await call_deepseek_review(input_data, outputs, costs, effective_rate)

    return EstimateOutput(
        project_name=input_data.project_name,
        code_standard=input_data.code_standard,
        loads=outputs,
        total_connected_va=sum(o.total_va for o in outputs),
        total_demand_va=sum(o.demand_va for o in outputs),
        **costs,
        engineer_review=review,
    )
