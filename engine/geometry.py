from math import dist, hypot

def length(pts):
    return sum(dist(a, b) for a, b in zip(pts, pts[1:]))

def point_at(pts, d):
    """Point and unit normal at distance d along a polyline."""
    for a, b in zip(pts, pts[1:]):
        s = dist(a, b)
        if s and d <= s:
            break
        d -= s
    s = dist(a, b) or 1
    ux, uy = (b[0] - a[0]) / s, (b[1] - a[1]) / s
    return (a[0] + ux * d, a[1] + uy * d), (-uy, ux)

def move(pts, dx, dy):
    return [(x + dx, y + dy) for x, y in pts]

def bounds(pts):
    xs, ys = zip(*pts)
    return min(xs), min(ys), max(xs), max(ys)
