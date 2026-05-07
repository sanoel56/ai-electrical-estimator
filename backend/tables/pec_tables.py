AMPACITY_60C_CU = {
    "14 AWG": 15, "12 AWG": 20, "10 AWG": 30, "8 AWG": 40, "6 AWG": 50,
    "4 AWG": 65, "3 AWG": 75, "2 AWG": 90, "1 AWG": 100, "1/0 AWG": 120,
    "2/0 AWG": 135, "3/0 AWG": 155, "4/0 AWG": 180, "250 kcmil": 200,
    "300 kcmil": 225, "350 kcmil": 250, "400 kcmil": 270, "500 kcmil": 310,
}

AMPACITY_75C_CU = {
    "14 AWG": 20, "12 AWG": 25, "10 AWG": 35, "8 AWG": 50, "6 AWG": 65,
    "4 AWG": 85, "3 AWG": 100, "2 AWG": 115, "1 AWG": 130, "1/0 AWG": 150,
    "2/0 AWG": 175, "3/0 AWG": 200, "4/0 AWG": 230, "250 kcmil": 255,
    "300 kcmil": 285, "350 kcmil": 310, "400 kcmil": 335, "500 kcmil": 380,
}

AMPACITY_90C_CU = {
    "14 AWG": 25, "12 AWG": 30, "10 AWG": 40, "8 AWG": 55, "6 AWG": 75,
    "4 AWG": 95, "3 AWG": 115, "2 AWG": 130, "1 AWG": 150, "1/0 AWG": 170,
    "2/0 AWG": 195, "3/0 AWG": 225, "4/0 AWG": 260, "250 kcmil": 290,
    "300 kcmil": 320, "350 kcmil": 350, "400 kcmil": 380, "500 kcmil": 430,
}

AMPACITY_75C_AL = {
    "12 AWG": 20, "10 AWG": 30, "8 AWG": 40, "6 AWG": 50, "4 AWG": 65,
    "3 AWG": 75, "2 AWG": 90, "1 AWG": 100, "1/0 AWG": 120, "2/0 AWG": 135,
    "3/0 AWG": 155, "4/0 AWG": 180, "250 kcmil": 205, "300 kcmil": 230,
    "350 kcmil": 250, "400 kcmil": 270, "500 kcmil": 310,
}

RESISTANCE_75C_CU = {
    "14 AWG": 8.28, "12 AWG": 5.21, "10 AWG": 3.28, "8 AWG": 2.06,
    "6 AWG": 1.30, "4 AWG": 0.815, "3 AWG": 0.647, "2 AWG": 0.512,
    "1 AWG": 0.406, "1/0 AWG": 0.322, "2/0 AWG": 0.256, "3/0 AWG": 0.203,
    "4/0 AWG": 0.161, "250 kcmil": 0.136, "300 kcmil": 0.113,
    "350 kcmil": 0.097, "400 kcmil": 0.085, "500 kcmil": 0.068,
}

WIRE_SIZES = [
    "14 AWG", "12 AWG", "10 AWG", "8 AWG", "6 AWG", "4 AWG", "3 AWG",
    "2 AWG", "1 AWG", "1/0 AWG", "2/0 AWG", "3/0 AWG", "4/0 AWG",
    "250 kcmil", "300 kcmil", "350 kcmil", "400 kcmil", "500 kcmil",
]

BREAKER_STANDARD_SIZES = [
    15, 20, 25, 30, 35, 40, 45, 50, 60, 70, 80, 90, 100,
    110, 125, 150, 175, 200, 225, 250, 300, 350, 400, 450,
    500, 600, 700, 800, 1000, 1200,
]

LIGHTING_DF_TABLE = {
    "label": "PEC Table 2.20.4.2 / NEC Table 220.42 — Lighting Demand Factors",
    "rows": [
        {"range": "0 – 3,000 VA", "percent": "100%"},
        {"range": "3,001 – 120,000 VA", "percent": "35%"},
        {"range": "Over 120,000 VA", "percent": "25%"},
    ],
    "rules": [
        (0, 3000, 1.0),
        (3001, 120000, 0.35),
        (120001, float("inf"), 0.25),
    ],
}

RECEPTACLE_DF_TABLE = {
    "label": "PEC Table 2.20.4.3 / NEC Table 220.44 — Receptacle Demand Factors",
    "rows": [
        {"range": "0 – 10,000 VA", "percent": "100%"},
        {"range": "Over 10,000 VA", "percent": "50%"},
    ],
    "rules": [
        (0, 10000, 1.0),
        (10001, float("inf"), 0.50),
    ],
}

MOTOR_DF_TABLE = {
    "label": "PEC Art. 4.30 / NEC 430 — Motor Demand Factors",
    "rows": [
        {"range": "All motors (general rule)", "percent": "125% of largest + 100% of others"},
    ],
}

CONDUIT_TABLE = {
    "label": "Maximum Number of Conductors in EMT (PEC Table 3.10.6.4 / NEC Annex C)",
    "rows": [
        {"size": "1/2\" (16 mm)", "14 AWG": 4, "12 AWG": 3, "10 AWG": 3, "8 AWG": 1, "6 AWG": "-", "4 AWG": "-"},
        {"size": "3/4\" (21 mm)", "14 AWG": 7, "12 AWG": 5, "10 AWG": 5, "8 AWG": 3, "6 AWG": 2, "4 AWG": 1},
        {"size": "1\" (27 mm)", "14 AWG": 12, "12 AWG": 9, "10 AWG": 7, "8 AWG": 5, "6 AWG": 4, "4 AWG": 3},
        {"size": "1 1/4\" (35 mm)", "14 AWG": 20, "12 AWG": 15, "10 AWG": 13, "8 AWG": 9, "6 AWG": 7, "4 AWG": 5},
        {"size": "1 1/2\" (41 mm)", "14 AWG": 26, "12 AWG": 20, "10 AWG": 17, "8 AWG": 12, "6 AWG": 9, "4 AWG": 7},
        {"size": "2\" (53 mm)", "14 AWG": 43, "12 AWG": 33, "10 AWG": 27, "8 AWG": 20, "6 AWG": 15, "4 AWG": 11},
    ],
}

WIRE_PRICES_PER_M = {
    "14 AWG": 0.50, "12 AWG": 0.70, "10 AWG": 1.00,
    "8 AWG": 1.50, "6 AWG": 2.50, "4 AWG": 3.50,
    "3 AWG": 4.50, "2 AWG": 5.50, "1 AWG": 7.00,
    "1/0 AWG": 8.50, "2/0 AWG": 10.00, "3/0 AWG": 12.00,
    "4/0 AWG": 14.00, "250 kcmil": 18.00, "300 kcmil": 22.00,
    "350 kcmil": 26.00, "400 kcmil": 30.00, "500 kcmil": 38.00,
}

BREAKER_PRICES = {
    15: 12, 20: 12, 25: 18, 30: 20, 35: 28, 40: 32,
    45: 38, 50: 42, 60: 55, 70: 65, 80: 75, 90: 85,
    100: 95, 110: 115, 125: 130, 150: 165, 175: 195,
    200: 225, 225: 275, 250: 325, 300: 400, 350: 475,
    400: 550, 500: 700, 600: 900, 800: 1300, 1000: 1800,
    1200: 2400,
}

CONDUIT_PRICES_PER_M = {
    "1/2\"": 1.50, "3/4\"": 2.00, "1\"": 2.50,
    "1 1/4\"": 3.50, "1 1/2\"": 4.00, "2\"": 5.00,
    "2 1/2\"": 7.00, "3\"": 9.00, "3 1/2\"": 11.00, "4\"": 13.00,
}

CONDUIT_BY_WIRE = {
    ("14 AWG", 3): "1/2\"", ("14 AWG", 4): "1/2\"",
    ("12 AWG", 3): "1/2\"", ("12 AWG", 4): "3/4\"",
    ("10 AWG", 3): "1/2\"", ("10 AWG", 4): "3/4\"",
    ("8 AWG", 3): "3/4\"", ("8 AWG", 4): "1\"",
    ("6 AWG", 3): "3/4\"", ("6 AWG", 4): "1\"",
    ("4 AWG", 3): "1\"", ("4 AWG", 4): "1 1/4\"",
    ("3 AWG", 3): "1\"", ("3 AWG", 4): "1 1/4\"",
    ("2 AWG", 3): "1 1/4\"", ("2 AWG", 4): "1 1/4\"",
    ("1 AWG", 3): "1 1/4\"", ("1 AWG", 4): "1 1/2\"",
    ("1/0 AWG", 3): "1 1/2\"", ("1/0 AWG", 4): "2\"",
    ("2/0 AWG", 3): "1 1/2\"", ("2/0 AWG", 4): "2\"",
    ("3/0 AWG", 3): "2\"", ("3/0 AWG", 4): "2\"",
    ("4/0 AWG", 3): "2\"", ("4/0 AWG", 4): "2 1/2\"",
    ("250 kcmil", 3): "2 1/2\"", ("250 kcmil", 4): "3\"",
    ("300 kcmil", 3): "2 1/2\"", ("300 kcmil", 4): "3\"",
    ("350 kcmil", 3): "3\"", ("350 kcmil", 4): "3 1/2\"",
    ("400 kcmil", 3): "3\"", ("400 kcmil", 4): "3 1/2\"",
    ("500 kcmil", 3): "3 1/2\"", ("500 kcmil", 4): "4\"",
}


def get_demand_factor(load_type: str, total_va: float) -> tuple[float, str]:
    if load_type == "lighting":
        rules = LIGHTING_DF_TABLE["rules"]
        label_prefix = "per Table 2.20.4.2"
    elif load_type == "receptacle":
        rules = RECEPTACLE_DF_TABLE["rules"]
        label_prefix = "per Table 2.20.4.3"
    else:
        return (1.0, "100% (not eligible for demand factor)")

    for lo, hi, factor in rules:
        if lo <= total_va <= hi:
            label = f"{int(factor*100)}% {label_prefix}"
            return (factor, label)
    return (1.0, "100% (default)")


def get_tables_data():
    return {
        "standard": "PEC",
        "ampacity": {
            "60°C (TW, UF)": AMPACITY_60C_CU,
            "75°C (THHW, THWN)": AMPACITY_75C_CU,
            "90°C (THHN, XHHW)": AMPACITY_90C_CU,
        },
        "ampacity_aluminum": {
            "75°C (THHW, THWN)": AMPACITY_75C_AL,
        },
        "demand_factors": [
            {"title": LIGHTING_DF_TABLE["label"], "rows": LIGHTING_DF_TABLE["rows"]},
            {"title": RECEPTACLE_DF_TABLE["label"], "rows": RECEPTACLE_DF_TABLE["rows"]},
            {"title": MOTOR_DF_TABLE["label"], "rows": MOTOR_DF_TABLE["rows"]},
        ],
        "breaker_sizes": BREAKER_STANDARD_SIZES,
        "conduit": CONDUIT_TABLE,
        "wire_resistance": {k: f"{v:.3f}" for k, v in RESISTANCE_75C_CU.items()},
    }
