from pathlib import Path

import streamlit as st
from PIL import Image

BASE_DIR = Path(__file__).resolve().parent


def load_icon():
    try:
        with Image.open(BASE_DIR / "icon.png") as source:
            source.thumbnail((128, 128), Image.Resampling.LANCZOS)
            logo = source.convert("RGBA")
    except OSError:
        return "🍫"

    icon = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
    icon.paste(logo, ((128 - logo.width) // 2, (128 - logo.height) // 2))
    return icon


st.set_page_config(
    page_title="Mint.saigon | Artisan Cacao",
    page_icon=load_icon(),
    layout="wide",
    initial_sidebar_state="expanded",
)

from store_data import init_state, t

init_state()

css_file = BASE_DIR / "style.css"
if css_file.is_file():
    css = css_file.read_text(encoding="utf-8")
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)

with st.sidebar:
    st.markdown(
        """
        <div style="padding:4px 0 12px">
            <div style="font-family:Georgia,serif;font-size:28px;
                        font-weight:700;color:#2C1A15">
                Mint.saigon
            </div>
            <div style="font-size:11px;font-weight:700;
                        color:#078A85;letter-spacing:1.2px">
                ARTISAN CACAO BAR
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    lang_choice = st.selectbox(
        t("lang_label"),
        options=["vi", "en"],
        format_func=lambda lang: "🇻🇳 Tiếng Việt" if lang == "vi" else "🇬🇧 English",
        index=0 if st.session_state.lang == "vi" else 1,
    )

    if lang_choice != st.session_state.lang:
        st.session_state.lang = lang_choice
        st.rerun()

    st.divider()

store_page = st.Page(
    "pages/1_Storefront.py",
    title=t("nav_store"),
    icon="🛍️",
    default=True,
)
admin_page = st.Page(
    "pages/2_Admin.py",
    title=t("nav_admin"),
    icon="🔐",
)

pg = st.navigation([store_page, admin_page])
pg.run()
