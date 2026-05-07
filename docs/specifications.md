# AI Electrical Estimator — Specifications v1.0

## Purpose
Automated load estimation, wire sizing, voltage drop calculation, and bill-of-materials generation for electrical contractors and engineers. Supports PEC (Philippine Electrical Code) and NEC (US National Electrical Code).

## Target User
- Electrical contractors preparing bids
- Junior engineers doing preliminary load schedules
- Real estate developers needing quick Meralco/DLPC load applications

## Input Fields

| Field | Type | Description |
|---|---|---|
| Project Name | text | Name of the project |
| Code Standard | select | PEC or NEC |
| Labor Rate | number | Hourly labor rate in USD |
| Loads (per row) | | |
| Name | text | Load description (e.g. "Lighting F1") |
| Type | select | lighting, receptacle, motor, hvac, other |
| Quantity | integer (>=1) | Number of identical loads |
| Wattage | number | Power per unit in watts |
| Voltage | number | System voltage (e.g. 230V, 400V) |
| Phase | select | 1ø or 3ø |
| Distance | number | Distance from panel in meters |
| Continuous | checkbox | Load runs 3+ hours (affects wire sizing) |

## Output Sections

### Load Schedule Table
Per load: quantity, wattage, total VA, demand factor, demand VA, current (A), design current (A), wire size, breaker size, conduit size, voltage drop (%), voltage drop pass/fail.

### Cost Summary
- Total Connected VA
- Total Demand VA
- Material Cost (wire + breakers + conduit)
- Labor Hours
- Labor Cost
- Grand Total

### Engineer's Review
AI-generated commentary on code compliance, demand factor appropriateness, voltage drop issues, and general recommendations.

## Calculation Methodology

### Demand Factors
- **Lighting**: PEC Table 2.20.4.2 / NEC Table 220.42 — 0–3kVA @ 100%, 3k–120kVA @ 35%, >120kVA @ 25%
- **Receptacles**: PEC Table 2.20.4.3 / NEC Table 220.44 — 0–10kVA @ 100%, remainder @ 50%
- **Motors/Other**: 100% (default; no demand factor applied)

### Wire Sizing
- Design current = load current × 1.25 (continuous) or × 1.0 (non-continuous)
- Minimum wire ampacity (75°C column) >= design current
- First standard wire size meeting the requirement

### Breaker Sizing
- First standard breaker size >= design current
- Standard sizes per PEC Art. 2.40 / NEC 240.6

### Voltage Drop
- 1-phase: VD = 2 × I × R × L / 1000
- 3-phase: VD = √3 × I × R × L / 1000
- R = conductor resistance at 75°C in Ω/km
- L = one-way distance in meters
- Max allowed: 3%

### Conduit Fill
- Simplified lookup table mapping (wire size, number of conductors) → EMT trade size
- Based on PEC Table 3.10.6.4 / NEC Annex C

### Cost Estimation
- Wire cost = unit price ($/m) × distance × number of conductors
- Breaker cost = unit price per breaker size
- Conduit cost = unit price ($/m) × distance
- Labor = 1.5 hrs × number of loads + 0.5 hrs × total quantity (panel termination)
- All costs are estimates; actual prices vary by location and supplier

## Code Standard References

### PEC (Philippine Electrical Code 2017)
- Table 3.10.2.6: Ampacity of conductors
- Table 2.20.4.2: Lighting demand factors
- Table 2.20.4.3: Receptacle demand factors
- Article 2.40: Overcurrent protection
- Table 3.10.6.4: Conduit fill

### NEC (US National Electrical Code 2023)
- Table 310.16: Ampacity of conductors
- Table 220.42: Lighting demand factors
- Table 220.44: Receptacle demand factors
- Section 240.6: Standard breaker sizes
- Annex C: Conduit fill

## Prompt Engineering (DeepSeek)
The AI receives:
1. Role definition (senior EE reviewer)
2. Code standard context
3. Complete load schedule as a markdown table
4. Summary with totals
5. Request for structured review: code compliance, demand factors, voltage drop, general notes

Temperature: 0.3 (low for consistent technical output)
Max tokens: 2000

## Limitations
- Each load is treated as a separate circuit (no shared feeder optimization)
- Demand factors are per-load-type, not per-occupancy (no Table 220.84 multifamily dwelling adjustment)
- Motor sizing uses general rules; does not apply NEC 430-specific multipliers
- Conduit fill is a simplified lookup; exact fill requires calculating total conductor area
- Voltage drop uses DC resistance approximation (inductive reactance ignored for <2" conduit)
- Labor hours are estimates based on typical installation time
- Material prices are rough averages; adjust for your region and supplier
- This is a preliminary estimating tool — final design must be reviewed and stamped by a licensed Professional Engineer

## Future Roadmap v2+
- PDF/Excel plan upload with OCR
- PDF report export
- Feeder/panel schedule optimization (shared neutrals, diversity)
- More occupancy types (residential, hospital, industrial)
- Motor-specific calculation (FLA per HP tables, starter sizing)
- Short-circuit current calculation
- Arc-flash label generation
- User-customizable price database
- Multi-language support
- API access for third-party integrations
