from shapely.geometry import Polygon, box

def add_allowance(sew, sa, fold):
    shape = Polygon(sew).buffer(sa, join_style="mitre", mitre_limit=2.5)
    if fold:  # no allowance past the fold line x = 0
        shape = shape.intersection(box(0, -1000, 1000, 1000))
    return list(shape.exterior.coords)
