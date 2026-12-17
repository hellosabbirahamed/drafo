def bezier(p0, p1, p2, p3, n=40):
    out = []
    for i in range(n + 1):
        t = i / n
        u = 1 - t
        w = (u**3, 3*u*u*t, 3*u*t*t, t**3)
        out.append(tuple(sum(k * p[j] for k, p in zip(w, (p0, p1, p2, p3))) for j in (0, 1)))
    return out
