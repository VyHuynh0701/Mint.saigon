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

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&family=Cormorant+Garamond:wght@600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Be Vietnam Pro', -apple-system, BlinkMacSystemFont, sans-serif;
    color: __CHOCO__;
}

.stApp {
    background-color: #FAFAFA;
}

.block-container {
    padding-top: 1.8rem;
    padding-bottom: 3rem;
    max-width: 1280px;
}

/* SIDEBAR */
section[data-testid="stSidebar"] {
    background-color: #E4F4F3;
    border-right: 1px solid #BCE3E0;
}
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] span {
    color: #2C1A15 !important;
    font-weight: 500;
}
section[data-testid="stSidebar"] div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    border: 1.5px solid #0ABAB5 !important;
    border-radius: 10px !important;
    color: #2C1A15 !important;
}
section[data-testid="stSidebar"] div[data-baseweb="select"] * {
    color: #2C1A15 !important;
}

/* INPUT */
div[data-baseweb="input"] > div {
    background-color: #FFFFFF !important;
    border: 1px solid #D7CCC8 !important;
    border-radius: 8px !important;
}
div[data-baseweb="input"] input {
    color: #2C1A15 !important;
    font-size: 13.5px !important;
}

/* NÚT BẤM VIỀN MẢNH GIỐNG BẢNG GIÁ MẪU */
div[data-testid="stButton"] > button {
    background-color: #FFFFFF !important;
    color: #111827 !important;
    font-family: 'Be Vietnam Pro', sans-serif !important;
    font-weight: 400 !important;
    font-size: 13px !important;
    border: 1px solid #D1D5DB !important;
    border-radius: 6px !important;
    padding: 0.5rem 0.9rem !important;
    box-shadow: none !important;
    transition: border-color 0.15s ease, background-color 0.15s ease;
}
div[data-testid="stButton"] > button:hover {
    background-color: #F9FAFB !important;
    border-color: #0ABAB5 !important;
    color: #111827 !important;
    box-shadow: none !important;
    transform: none;
}
div[data-testid="stButton"] > button p {
    color: #111827 !important;
    font-size: 13px !important;
    font-weight: 400 !important;
}
div[data-testid="stButton"] > button:disabled {
    background-color: #FFFFFF !important;
    border-color: #E5E7EB !important;
    color: #888888 !important;
}
div[data-testid="stButton"] > button:disabled p {
    color: #888888 !important;
}

/* BANNER */
.mint-hero, .mint-banner {
    background: linear-gradient(125deg, #2C1A15 0%, #4A2C23 55%, #088F8A 100%) !important;
    border-radius: 16px;
    padding: 26px 30px;
    box-shadow: 0 8px 24px rgba(44, 26, 21, 0.12);
    margin-bottom: 24px;
}
.mint-pill, .mint-badge {
    display: inline-block;
    background-color: #0ABAB5;
    color: #1A0F0C !important;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1px;
    padding: 4px 12px;
    border-radius: 999px;
    margin-bottom: 10px;
}
.mint-hero-title {
    font-family: 'Cormorant Garamond', serif;
    font-size: 32px;
    font-weight: 700;
    line-height: 1.18;
    color: #FFFFFF !important;
    margin: 0 0 6px 0;
}
.mint-hero-sub {
    font-size: 13.5px;
    color: #E0F7F6 !important;
    margin: 0;
    max-width: 680px;
    line-height: 1.5;
}

/* TIÊU ĐỀ SECTION */
.section-serif {
    font-family: 'Be Vietnam Pro', sans-serif;
    font-size: 20px;
    font-weight: 600;
    color: #111827;
    margin: 0;
    line-height: 1.3;
}
.section-caption {
    font-size: 13px;
    color: #6B7280;
    margin: 4px 0 16px 0;
}

/* THẺ SẢN PHẨM MENU */
.drink-card {
    background: #FFFFFF;
    border: 1px solid #EAEAEA;
    border-radius: 8px;
    overflow: hidden;
    box-shadow: none;
    margin-bottom: 8px;
    transition: border-color 0.2s ease;
}
.drink-card:hover {
    transform: none;
    border-color: #CBD5E1;
    box-shadow: none;
}
.drink-img-wrap {
    position: relative;
    width: 100%;
    height: 210px;
    overflow: hidden;
    background: #F3F4F6;
}
.drink-img-wrap img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
}
.drink-badge {
    position: absolute;
    top: 10px;
    right: 10px;
    background: rgba(44, 26, 21, 0.88);
    color: #FFFFFF;
    font-size: 10.5px;
    font-weight: 500;
    padding: 3px 9px;
    border-radius: 4px;
    letter-spacing: 0.3px;
}
.drink-body {
    padding: 14px 16px 12px 16px;
}
.drink-header {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    gap: 8px;
}
.drink-name {
    font-family: 'Be Vietnam Pro', sans-serif;
    font-size: 14px;
    font-weight: 600;
    color: #111827;
    line-height: 1.4;
}
.drink-desc {
    font-family: 'Be Vietnam Pro', sans-serif;
    font-size: 12px;
    font-weight: 400;
    color: #555555;
    text-transform: uppercase;
    letter-spacing: 0.02em;
    line-height: 1.5;
    margin: 6px 0 12px 0;
    padding-bottom: 12px;
    min-height: 50px;
    border-bottom: 1px solid #EAEAEA;
}
.drink-price-row {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
}
.drink-price {
    font-family: 'Be Vietnam Pro', sans-serif;
    font-size: 14.5px;
    font-weight: 400;
    color: #111827;
    white-space: nowrap;
    font-variant-numeric: tabular-nums;
}
.drink-size {
    font-family: 'Be Vietnam Pro', sans-serif;
    font-size: 12px;
    font-weight: 4
