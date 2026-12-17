import io
from reportlab.pdfgen import canvas
from reportlab.lib.units import cm
from .svg_export import label

def to_pdf(pieces, w, h):
    """One full-size page for a plotter or print shop (print at 100%)."""
    out = io.BytesIO()
    c = canvas.Canvas(out, pagesize=(w*cm, h*cm))
    def poly(pts):
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            c.line(x1*cm, (h-y1)*cm, x2*cm, (h-y2)*cm)
    for p in pieces:
        poly(p["cut"])
        c.setDash(6, 4)
        poly(p["sew"])
        c.setDash()
        for l in p["lines"]:
            poly(l)
        x, y = p["sew"][-1]
        c.setFont("Helvetica", 1.2*cm)
        c.drawString((x+1)*cm, (h-y+1.5)*cm, label(p))
    c.rect(1*cm, .2*cm, 2*cm, 2*cm)  # print scale check: 2 x 2 cm
    c.save()
    return out.getvalue()
