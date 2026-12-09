from pathlib import Path
import streamlit as st
from PIL import Image
from store_data import init_state, t, COLORS


def load_square_icon(path: str):
    try:
        img = Image.open(path).convert("RGBA")
        pixels = [
            (255, 255, 255, 0) if (r > 240 and g > 240 and b > 240) else (r, g, b, a)
            for r, g, b, a in img.getdata()
        ]
        img.putdata(pixels)
        size = max(img.size)
        square = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        square.paste(img, ((size - img.width) // 2, (size - img.height) // 2))
        return square
    except Exception:
        return "🍫"


st.set_page_config(
    page_title="Mint.saigon | Artisan Cacao",
    page_icon=load_square_icon("icon.png"),
    layout="wide",
    initial_sidebar_state="expanded",
)

init_state()

css_file = Path(__file__).parent / "style.css"
if css_file.exists():
    st.markdown("<style>" + css_file.read_text(encoding="utf-8") + "</style>", unsafe_allow_html=True)

with st.sidebar:
    st.markdown(
        '<div style="padding:4px 0 12px 0;">'
        '<div style="font-family:\'Cormorant Garamond\',serif;font-size:28px;font-weight:700;color:#2C1A15;letter-spacing:0.5px;">Mint.saigon</div>'
        '<div style="font-size:11px;font-weight:700;color:#078A85;letter-spacing:1.2px;text-transform:uppercase;">Artisan Cacao Bar</div>'
        '</div>',
        unsafe_allow_html=True,
    )
    lang_choice = st.selectbox(
        t("lang_label"),
        options=["vi", "en"],
        format_func=lambda x: "🇻🇳 Tiếng Việt" if x == "vi" else "🇬🇧 English",
        index=0 if st.session_state.lang == "vi" else 1,
    )
    if lang_choice != st.session_state.lang:
        st.session_state.lang = lang_choice
        st.rerun()
    st.divider()

store_page = st.Page("pages/1_Storefront.py", title=t("nav_store"), icon="🛍️", default=True)
admin_page = st.Page("pages/2_Admin.py", title=t("nav_admin"), icon="🔐")

pg = st.navigation([store_page, admin_page])
pg.run()
