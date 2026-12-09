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
        # Căn giữa thành hình vuông 1:1 để icon sắc nét trên tab trình duyệt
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

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&family=Cormorant+Garamond:wght@600;700&display=swap');

    html, body, [class*="css"] {{
        font-family: 'Be Vietnam Pro', sans-serif;
        color: {COLORS['choco']};
    }}

    .stApp {{
        background-color: {COLORS['cream']};
    }}

    .block-container {{
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1280px;
    }}

    /* Sidebar màu Espresso Choco */
    section[data-testid="stSidebar"] {{
        background-color: {COLORS['choco']};
        border-right: 1px solid rgba(129, 216, 208, 0.18);
    }}
    section[data-testid="stSidebar"] * {{
        color: #FAF7F2 !important;
    }}
    section[data-testid="stSidebar"] div[data-baseweb="select"] > div {{
        background-color: rgba(255, 255, 255, 0.08) !important;
        border: 1px solid rgba(129, 216, 208, 0.35) !important;
        border-radius: 10px !important;
    }}

    /* Nút bấm dạng Pill */
    div[data-testid="stButton"] > button {{
        background-color: {COLORS['choco']};
        color: #FFFFFF !important;
        font-family: 'Be Vietnam Pro', sans-serif;
        font-weight: 600;
        font-size: 13.5px;
        border: none;
        border-radius: 999px;
        padding: 0.52rem 1.2rem;
        box-shadow: 0 4px 12px rgba(44, 26, 21, 0.12);
        transition: all 0.22s ease;
    }}
    div[data-testid="stButton"] > button:hover {{
        background-color: {COLORS['tiffany']};
        color: {COLORS['choco']} !important;
        box-shadow: 0 6px 16px rgba(10, 186, 181, 0.28);
        transform: translateY(-1px);
    }}

    /* Hero Banner Boutique */
    .mint-hero {{
        background: linear-gradient(120deg, {COLORS['choco']} 0%, #3E251E 52%, #0B7A76 100%);
        border-radius: 24px;
        padding: 32px 36px;
        position: relative;
        overflow: hidden;
        box-shadow: 0 14px 34px rgba(44, 26, 21, 0.14);
        margin-bottom: 28px;
    }}
    .mint-hero::after {{
        content: "";
        position: absolute;
        right: -40px;
        top: -40px;
        width: 240px;
        height: 240px;
        border-radius: 50%;
        background: radial-gradient(circle, rgba(129,216,208,0.28) 0%, transparent 70%);
    }}
    .mint-pill {{
        display: inline-block;
        background: rgba(129, 216, 208, 0.2);
        border: 1px solid {COLORS['tiffany_light']};
        color: {COLORS['tiffany_light']};
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 1.4px;
        padding: 5px 14px;
        border-radius: 999px;
        margin-bottom: 12px;
    }}
    .mint-hero-title {{
        font-family: 'Cormorant Garamond', serif;
        font-size: 38px;
        font-weight: 700;
        line-height: 1.15;
        color: #FFFFFF;
        margin: 0 0 10px 0;
    }}
    .mint-hero-sub {{
        font-size: 14.5px;
        color: #E6F6F5;
        margin: 0;
        max-width: 680px;
        line-height: 1.55;
    }}

    /* Tiêu đề section */
    .section-serif {{
        font-family: 'Cormorant Garamond', serif;
        font-size: 30px;
        font-weight: 700;
        color: {COLORS['choco']};
        margin: 0;
        line-height: 1.2;
    }}
    .section-caption {{
        font-size: 13.5px;
        color: {COLORS['choco_light']};
        margin: 4px 0 18px 0;
    }}

    /* Thẻ đồ uống */
    .drink-card {{
        background: {COLORS['card_bg']};
        border: 1px solid {COLORS['border']};
        border-radius: 20px;
        overflow: hidden;
        box-shadow: 0 8px 24px rgba(44, 26, 21, 0.045);
        margin-bottom: 10px;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }}
    .drink-card:hover {{
        transform: translateY(-2px);
        box-shadow: 0 12px 28px rgba(10, 186, 181, 0.12);
    }}
    .drink-img-wrap {{
        position: relative;
        width: 100%;
        height: 195px;
        overflow: hidden;
        background: {COLORS['tiffany_soft']};
    }}
    .drink-img-wrap img {{
        width: 100%;
        height: 100%;
        object-fit: cover;
        display: block;
    }}
    .drink-badge {{
        position: absolute;
        top: 12px;
        right: 12px;
        background: rgba(255, 255, 255, 0.92);
        backdrop-filter: blur(6px);
        color: {COLORS['choco']};
        font-size: 11px;
        font-weight: 700;
        padding: 4px 10px;
        border-radius: 999px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
    }}
    .drink-body {{
        padding: 16px 18px 14px 18px;
    }}
    .drink-header {{
        display: flex;
        justify-content: space-between;
        align-items: baseline;
        gap: 8px;
    }}
    .drink-name {{
        font-family: 'Cormorant Garamond', serif;
        font-size: 22px;
        font-weight: 700;
        color: {COLORS['choco']};
    }}
    .drink-price {{
        font-size: 15.5px;
        font-weight: 700;
        color: {COLORS['tiffany_dark']};
        white-space: nowrap;
    }}
    .drink-desc {{
        font-size: 13px;
        color: {COLORS['choco_light']};
        line-height: 1.5;
        margin: 6px 0 2px 0;
        min-height: 39px;
    }}

    /* Hộp giỏ hàng trống */
    .empty-bag-box {{
        background: {COLORS['card_bg']};
        border: 1.5px dashed {COLORS['tiffany_light']};
        border-radius: 20px;
        padding: 36px 24px;
        text-align: center;
        margin-top: 8px;
    }}
    .empty-bag-icon {{
        width: 54px;
        height: 54px;
        line-height: 54px;
        border-radius: 50%;
        background: {COLORS['tiffany_soft']};
        color: {COLORS['tiffany_dark']};
        font-size: 24px;
        margin: 0 auto 12px auto;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.markdown(
        """
        <div style="padding:6px 0 12px 0;">
            <div style="font-family:'Cormorant Garamond',serif;font-size:28px;font-weight:700;letter-spacing:1px;">
                Mint.saigon
            </div>
            <div style="font-size:11.5px;color:#81D8D0 !important;letter-spacing:1.2px;text-transform:uppercase;">
                Artisan Cacao Bar
            </div>
        </div>
        """,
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
