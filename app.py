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

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&family=Cormorant+Garamond:wght@600;700&display=swap');

    html, body, [class*="css"] {{
        font-family: 'Be Vietnam Pro', sans-serif;
        color: {COLORS['choco']};
    }}

    .stApp {{
        background-color: #FAF7F2;
    }}

    .block-container {{
        padding-top: 1.8rem;
        padding-bottom: 3rem;
        max-width: 1280px;
    }}

    /* SIDEBAR SÁNG MÁT MẮT (Tiffany Mist + Chữ Nâu Đậm dễ đọc) */
    section[data-testid="stSidebar"] {{
        background-color: #E4F4F3;
        border-right: 1px solid #BCE3E0;
    }}
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] span {{
        color: #2C1A15 !important;
        font-weight: 500;
    }}
    /* Ô chọn ngôn ngữ nền trắng chữ nâu đậm sắc nét */
    section[data-testid="stSidebar"] div[data-baseweb="select"] > div {{
        background-color: #FFFFFF !important;
        border: 1.5px solid #0ABAB5 !important;
        border-radius: 10px !important;
        color: #2C1A15 !important;
    }}
    section[data-testid="stSidebar"] div[data-baseweb="select"] * {{
        color: #2C1A15 !important;
    }}

    /* Ô nhập liệu toàn trang luôn rõ nét */
    div[data-baseweb="input"] > div {{
        background-color: #FFFFFF !important;
        border: 1px solid #D7CCC8 !important;
        border-radius: 10px !important;
    }}
    div[data-baseweb="input"] input {{
        color: #2C1A15 !important;
    }}

    /* NÚT BẤM TƯƠNG PHẢN CAO (Nâu Choco đậm -> Hover xanh Tiffany) */
    div[data-testid="stButton"] > button {{
        background-color: #2C1A15 !important;
        color: #FFFFFF !important;
        font-family: 'Be Vietnam Pro', sans-serif;
        font-weight: 600;
        font-size: 13.5px;
        border: none;
        border-radius: 999px;
        padding: 0.55rem 1.2rem;
        box-shadow: 0 4px 12px rgba(44, 26, 21, 0.14);
        transition: all 0.2s ease;
    }}
    div[data-testid="stButton"] > button:hover {{
        background-color: #089E99 !important;
        color: #FFFFFF !important;
        box-shadow: 0 6px 16px rgba(8, 158, 153, 0.28);
        transform: translateY(-1px);
    }}
    div[data-testid="stButton"] > button p {{
        color: #FFFFFF !important;
    }}

    /* BANNER KHUYẾN MÃI (Hỗ trợ cả class cũ & mới) */
    .mint-hero, .mint-banner {{
        background: linear-gradient(125deg, #2C1A15 0%, #4A2C23 55%, #088F8A 100%) !important;
        border-radius: 22px;
        padding: 30px 34px;
        box-shadow: 0 12px 30px rgba(44, 26, 21, 0.16);
        margin-bottom: 26px;
    }}
    .mint-pill, .mint-badge {{
        display: inline-block;
        background-color: #0ABAB5;
        color: #1A0F0C !important;
        font-size: 11.5px;
        font-weight: 800;
        letter-spacing: 1.2px;
        padding: 5px 14px;
        border-radius: 999px;
        margin-bottom: 12px;
    }}
    .mint-hero-title {{
        font-family: 'Cormorant Garamond', serif;
        font-size: 36px;
        font-weight: 700;
        line-height: 1.18;
        color: #FFFFFF !important;
        margin: 0 0 8px 0;
    }}
    .mint-hero-sub {{
        font-size: 14.5px;
        color: #E0F7F6 !important;
        margin: 0;
        max-width: 680px;
        line-height: 1.55;
    }}

    /* TIÊU ĐỀ SECTION */
    .section-serif {{
        font-family: 'Cormorant Garamond', serif;
        font-size: 30px;
        font-weight: 700;
        color: #2C1A15;
        margin: 0;
        line-height: 1.2;
    }}
    .section-caption {{
        font-size: 13.5px;
        color: #6D4C41;
        margin: 4px 0 16px 0;
    }}

    /* THẺ SẢN PHẨM MENU */
    .drink-card {{
        background: #FFFFFF;
        border: 1px solid #E6DED9;
        border-radius: 18px;
        overflow: hidden;
        box-shadow: 0 6px 20px rgba(44, 26, 21, 0.05);
        margin-bottom: 10px;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }}
    .drink-card:hover {{
        transform: translateY(-2px);
        border-color: #0ABAB5;
        box-shadow: 0 10px 24px rgba(10, 186, 181, 0.14);
    }}
    .drink-img-wrap {{
        position: relative;
        width: 100%;
        height: 195px;
        overflow: hidden;
        background: #E8F6F5;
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
        background: #2C1A15;
        color: #81D8D0;
        font-size: 11px;
        font-weight: 700;
        padding: 4px 11px;
        border-radius: 999px;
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
        color: #2C1A15;
    }}
    .drink-price {{
        font-size: 15.5px;
        font-weight: 700;
        color: #078A85;
        white-space: nowrap;
    }}
    .drink-desc {{
        font-size: 13px;
        color: #5D4037;
        line-height: 1.5;
        margin: 6px 0 2px 0;
        min-height: 39px;
    }}

    /* HỘP GIỎ HÀNG TRỐNG */
    .empty-bag-box {{
        background: #FFFFFF;
        border: 1.5px dashed #0ABAB5;
        border-radius: 18px;
        padding: 36px 24px;
        text-align: center;
        margin-top: 8px;
    }}
    .empty-bag-icon {{
        width: 54px;
        height: 54px;
        line-height: 54px;
        border-radius: 50%;
        background: #E4F4F3;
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
        <div style="padding:4px 0 12px 0;">
            <div style="font-family:'Cormorant Garamond',serif;font-size:28px;font-weight:700;color:#2C1A15;letter-spacing:0.5px;">
                Mint.saigon
            </div>
            <div style="font-size:11px;font-weight:700;color:#078A85;letter-spacing:1.2px;text-transform:uppercase;">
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
