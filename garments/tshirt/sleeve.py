from engine.curves import bezier
from engine.geometry import length

def sleeve(m, armhole_len):
    """Solve cap height so the cap seam matches the armhole."""
    hw = (m["bicep"] + 4) / 2
    def half(h):
        return bezier((0, h), (hw*.35, h), (hw*.6, 0), (hw, 0))
    lo, hi = 0.0, armhole_len
    for _ in range(40):
        h = (lo + hi) / 2
        lo, hi = (h, hi) if length(half(h)) < armhole_len else (lo, h)
    if h >= m["sleeve_length"] - 2:
        raise ValueError("Sleeve length is too short for the cap. Lengthen the sleeve.")
    if h < 3:
        raise ValueError("Bicep is too wide for this armhole. Reduce bicep or raise chest.")
    left = half(h)
    right = [(2*hw - x, y) for x, y in reversed(left)]
    op, end = m["sleeve_opening"] / 2, m["sleeve_length"]
    return {"sew": left + right[1:] + [(hw+op, end), (hw-op, end)],
            "from_left": left, "from_right": right[::-1]}
