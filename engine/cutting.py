from .geometry import bounds, move

def layout(pieces, gap=3):
    """Place pieces side by side for display and export."""
    out, x, height = [], gap, 0
    for p in pieces:
        x0, y0, x1, y1 = bounds(p["cut"])
        dx, dy = x - x0, gap - y0
        out.append({**p, "cut": move(p["cut"], dx, dy), "sew": move(p["sew"], dx, dy),
                    "lines": [move(l, dx, dy) for l in p["lines"]]})
        x += x1 - x0 + gap
        height = max(height, y1 - y0)
    return out, x, height + 2*gap

def fabric_length(pieces, width, gap=1):
    """Rough shelf-packing estimate on single-layer fabric, in cm."""
    boxes = []
    for p in pieces:
        x0, y0, x1, y1 = bounds(p["cut"])
        w = (x1 - x0) * (2 if p["fold"] else 1)
        if w > width:
            return None
        boxes += [(w, y1 - y0)] * p["qty"]
    total = used = row = 0
    for w, h in sorted(boxes, key=lambda b: -b[1]):
        if used + w > width:
            total, used, row = total + row + gap, 0, 0
        used, row = used + w + gap, max(row, h)
    return total + row
