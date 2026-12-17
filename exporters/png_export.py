import io
from PIL import Image, ImageDraw, ImageFont
from .svg_export import label

def to_png(pieces, w, h, s=12):
    img = Image.new("RGB", (int(w*s), int(h*s)), "white")
    d = ImageDraw.Draw(img)
    def poly(pts, color, width=2):
        d.line([(x*s, y*s) for x, y in pts], fill=color, width=width)
    for p in pieces:
        poly(p["cut"], "#14213d", 3)
        poly(p["sew"], "#8d99ae")
        for l in p["lines"]:
            poly(l, "#c1121f")
        x, y = p["sew"][-1]
        d.text(((x+1)*s, (y-3)*s), label(p), fill="black", font=ImageFont.load_default(size=16))
    out = io.BytesIO()
    img.save(out, "PNG")
    return out.getvalue()
