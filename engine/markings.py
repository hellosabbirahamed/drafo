from .geometry import point_at, bounds

def notch(curve, d, sa):
    (x, y), (nx, ny) = point_at(curve, d)
    return [(x - nx*sa, y - ny*sa), (x + nx*sa, y + ny*sa)]

def grainline(sew):
    x0, y0, x1, y1 = bounds(sew)
    x, h = (x0 + x1) / 2, y1 - y0
    top, bot = y0 + h*.3, y0 + h*.75
    return [[(x, top), (x, bot)], [(x-.7, top+1.5), (x, top), (x+.7, top+1.5)]]
