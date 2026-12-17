import streamlit as st
from agent import parse_request
from engine.measurements import FIELDS
from engine.validation import validate
from engine.grading import SIZES, grade
from engine.cutting import layout, fabric_length
from garments.tshirt.drafting import draft
from exporters.svg_export import to_svg
from exporters.dxf_export import to_dxf
from exporters.pdf_export import to_pdf
from exporters.png_export import to_png

st.set_page_config(page_title="T-shirt pattern maker", layout="wide")
st.title("T-shirt pattern maker")
for k, (default, _, _) in FIELDS.items():
    try:  # values can arrive in the link, e.g. ?chest=104 (used by n8n)
        value = float(st.query_params.get(k, default))
    except ValueError:
        value = float(default)
    st.session_state.setdefault(k, value)

with st.sidebar:
    request = st.text_area("Describe the T-shirt", placeholder="Oversized tee for a 104 cm chest")
    if st.button("Fill measurements") and request:
        try:
            st.session_state.update(parse_request(request))
        except Exception as e:
            st.error(f"The agent couldn't fill measurements. Check GEMINI_API_KEY. ({e})")
    st.subheader("Size M measurements (cm)")
    base = {k: st.number_input(k.replace("_", " ").capitalize(), key=k, step=0.5) for k in FIELDS}
    size = st.select_slider("Size", SIZES, value="M")
    sa = st.slider("Seam allowance (cm)", 0.5, 2.0, 1.0, 0.25)
    width = st.number_input("Fabric width (cm)", 90, 200, 150)

m = grade(base, size)
errors = validate(m)
if errors:
    st.error("\n\n".join(errors))
    st.stop()
try:
    pieces = draft(m, sa)
except ValueError as e:
    st.error(str(e))
    st.stop()

placed, w, h = layout(pieces)
png = to_png(placed, w, h)
st.image(png)
need = fabric_length(pieces, width)
if need:
    st.metric("Estimated fabric length", f"{need/100:.2f} m")
else:
    st.warning("A piece is wider than the fabric.")

files = {"svg": to_svg(placed, w, h), "dxf": to_dxf(placed, w, h),
         "pdf": to_pdf(placed, w, h), "png": png}
for col, (ext, data) in zip(st.columns(4), files.items()):
    col.download_button(f"Download {ext.upper()}", data, f"tshirt_{size}.{ext}")
