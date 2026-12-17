# name: (default, min, max) in cm
FIELDS = {
    "chest": (96, 60, 160), "shoulder": (44, 30, 62), "neck": (38, 28, 52),
    "body_length": (70, 40, 100), "sleeve_length": (22, 15, 70),
    "bicep": (32, 20, 55), "sleeve_opening": (30, 14, 50), "ease": (10, 0, 35),
}
DEFAULTS = {k: v[0] for k, v in FIELDS.items()}
