SIZES = ["XS", "S", "M", "L", "XL", "XXL"]
STEP = {"chest": 4, "shoulder": 1.2, "neck": 1, "body_length": 2,
        "sleeve_length": .75, "bicep": 1.4, "sleeve_opening": 1, "ease": 0}

def grade(base_m, size):
    """base_m is the size M measurement set."""
    n = SIZES.index(size) - SIZES.index("M")
    return {k: v + n*STEP[k] for k, v in base_m.items()}
