import io
import ezdxf
from .svg_export import label

def to_dxf(pieces, w, h):
    doc = ezdxf.new("R2010")
    doc.units = 5  # centimetres
    for name, color in (("CUT", 7), ("SEW", 5), ("MARKS", 1), ("TEXT", 3)):
        doc.layers.add(name, color=color)
    msp = doc.modelspace()
    def poly(pts, layer):
        msp.add_lwpolyline([(x, h-y) for x, y in pts], dxfattribs={"layer": layer})
    for p in pieces:
        poly(p["cut"], "CUT")
        poly(p["sew"], "SEW")
        for l in p["lines"]:
            poly(l, "MARKS")
        x, y = p["sew"][-1]
        msp.add_text(label(p), height=1.2, dxfattribs={"layer": "TEXT"}).set_placement((x+1, h-y+1.5))
    out = io.StringIO()
    doc.write(out)
    return out.getvalue().encode()
