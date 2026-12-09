import streamlit as st
from PIL import Image
from store_data import init_state, t, COLORS

def load_square_icon(path: str):
    try:
        img = Image.open(path).convert("RGBA")
        # Tự động xóa nền trắng thành trong suốt
        pixels = [
            (255, 255, 255, 0) if (r > 240 and g > 240 and b > 240) else (r, g, b, a)
            for r, g, b, a in img.getdata()
        ]
        img.putdata(pixels)
        # Căn giữa thành hình vuông 1:1 để icon không bị nhỏ trên tab trình duyệt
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

# Custom CSS cho tone màu Tiffany (#0ABAB5 / #81D8D0) và Choco (#3E2723)
st.markdown(
    f"""
    <style>
    /* Nền tổng thể & chữ Choco */
    .stApp {{
        background-color: {COLORS['cream']};
        color: {COLORS['choco']};
    }}
    /* Sidebar tone Choco đậm sang trọng */
    section[data-testid="stSidebar"] {{
        background-color: {COLORS['choco']};
        color: {COLORS['white']};
    }}
    section[data-testid="stSidebar"] * {{
        color: {COLORS['white']} !important;
    }}
    /* Nút bấm chủ đạo màu Tiffany */
    div.stButton > button {{
        background-color: {COLORS['tiffany']};
        color: {COLORS['choco']} !important;
        font-weight: 700;
        border: none;
        border-radius: 10px;
        padding: 0.45rem 1rem;
        transition: all 0.2s ease;
    }}
    div.stButton > button:hover {{
        background-color: {COLORS['tiffany_light']};
        transform: translateY(-1px);
    }}
    /* Banner khuyến mãi Mua 2 Tặng 1 */
    .mint-banner {{
        background: linear-gradient(135deg, {COLORS['choco']} 0%, {COLORS['choco_mid']} 55%, {COLORS['tiffany']} 100%);
        color: #FFFFFF;
        padding: 24px 28px;
        border-radius: 18px;
        border-left: 8px solid {COLORS['tiffany_light']};
        box-shadow: 0 8px 20px rgba(62, 39, 35, 0.15);
        margin-bottom: 24px;
    }}
    .mint-badge {{
        display: inline-block;
        background-color: {COLORS['tiffany']};
        color: {COLORS['choco']};
        font-weight: 800;
        font-size: 12px;
        padding: 4px 12px;
        border-radius: 999px;
        letter-spacing: 0.8px;
        margin-bottom: 8px;
    }}
    /* Thẻ sản phẩm Menu */
    .drink-card {{
        background: #FFFFFF;
        border: 1.5px solid {COLORS['tiffany_light']};
        border-radius: 16px;
        padding: 14px;
        box-shadow: 0 4px 12px rgba(10, 186, 181, 0.08);
        margin-bottom: 12px;
    }}
    .drink-tag {{
        background: {COLORS['tiffany_bg']};
        color: {COLORS['choco']};
        border: 1px solid {COLORS['tiffany']};
        font-size: 11px;
        font-weight: 700;
        padding: 2px 8px;
        border-radius: 8px;
        float: right;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

# Bộ chọn ngôn ngữ ở Sidebar
with st.sidebar:
    st.markdown("## 🩵 Mint.saigon 🤎")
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

# Tách riêng Trang Bán Hàng và Trang Admin bằng st.navigation
store_page = st.Page("pages/1_Storefront.py", title=t("nav_store"), icon="🛍️", default=True)
admin_page = st.Page("pages/2_Admin.py", title=t("nav_admin"), icon="🔐")

pg = st.navigation([store_page, admin_page])
pg.run()
