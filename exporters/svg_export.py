def label(p):
    return f"{p['name']} - cut {p['qty']}" + (" on fold" if p["fold"] else "")

def to_svg(pieces, w, h):
    def line(pts, extra=""):
        s = " ".join(f"{x:.2f},{y:.2f}" for x, y in pts)
        return f'<polyline points="{s}" fill="none" stroke="black" stroke-width="0.1" {extra}/>'
    body = []
    for p in pieces:
        body += [line(p["cut"]), line(p["sew"], 'stroke-dasharray="0.6 0.4"')]
        body += [line(l) for l in p["lines"]]
        x, y = p["sew"][-1]
        body.append(f'<text x="{x+1:.2f}" y="{y-1.5:.2f}" font-size="1.2">{label(p)}</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.2f}cm" height="{h:.2f}cm" '
            f'viewBox="0 0 {w:.2f} {h:.2f}">{"".join(body)}</svg>').encode()
