from .pec_tables import (
    AMPACITY_60C_CU,
    AMPACITY_75C_CU,
    AMPACITY_90C_CU,
    AMPACITY_75C_AL,
    RESISTANCE_75C_CU,
    WIRE_SIZES,
    BREAKER_STANDARD_SIZES,
    WIRE_PRICES_PER_M,
    BREAKER_PRICES,
    CONDUIT_PRICES_PER_M,
    CONDUIT_BY_WIRE,
    LIGHTING_DF_TABLE,
    RECEPTACLE_DF_TABLE,
    MOTOR_DF_TABLE,
    CONDUIT_TABLE,
    get_demand_factor,
)


NEC_LIGHTING_DF_TABLE = {
    "label": "NEC Table 220.42 — Lighting Demand Factors",
    "rows": LIGHTING_DF_TABLE["rows"],
    "rules": LIGHTING_DF_TABLE["rules"],
}

NEC_RECEPTACLE_DF_TABLE = {
    "label": "NEC Table 220.44 — Receptacle Demand Factors",
    "rows": RECEPTACLE_DF_TABLE["rows"],
    "rules": RECEPTACLE_DF_TABLE["rules"],
}

NEC_MOTOR_DF_TABLE = {
    "label": "NEC Article 430 — Motor Demand Factors",
    "rows": MOTOR_DF_TABLE["rows"],
}

NEC_CONDUIT_TABLE = {
    "label": "NEC Annex C — Maximum Number of Conductors in EMT",
    "rows": CONDUIT_TABLE["rows"],
}


def get_demand_factor_nec(load_type: str, total_va: float) -> tuple[float, str]:
    if load_type == "lighting":
        rules = NEC_LIGHTING_DF_TABLE["rules"]
        label_prefix = "per Table 220.42"
    elif load_type == "receptacle":
        rules = NEC_RECEPTACLE_DF_TABLE["rules"]
        label_prefix = "per Table 220.44"
    else:
        return (1.0, "100% (not eligible for demand factor)")

    for lo, hi, factor in rules:
        if lo <= total_va <= hi:
            label = f"{int(factor*100)}% {label_prefix}"
            return (factor, label)
    return (1.0, "100% (default)")


def get_tables_data():
    return {
        "standard": "NEC",
        "ampacity": {
            "60°C (TW, UF)": AMPACITY_60C_CU,
            "75°C (THHW, THWN)": AMPACITY_75C_CU,
            "90°C (THHN, XHHW)": AMPACITY_90C_CU,
        },
        "ampacity_aluminum": {
            "75°C (THHW, THWN)": AMPACITY_75C_AL,
        },
        "demand_factors": [
            {"title": NEC_LIGHTING_DF_TABLE["label"], "rows": NEC_LIGHTING_DF_TABLE["rows"]},
            {"title": NEC_RECEPTACLE_DF_TABLE["label"], "rows": NEC_RECEPTACLE_DF_TABLE["rows"]},
            {"title": NEC_MOTOR_DF_TABLE["label"], "rows": NEC_MOTOR_DF_TABLE["rows"]},
        ],
        "breaker_sizes": BREAKER_STANDARD_SIZES,
        "conduit": NEC_CONDUIT_TABLE,
        "wire_resistance": {k: f"{v:.3f}" for k, v in RESISTANCE_75C_CU.items()},
    }
