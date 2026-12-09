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
        font-family: 'Be Vietnam Pro', -apple-system, BlinkMacSystemFont, sans-serif;
        color: {COLORS['choco']};
    }}

    .stApp {{
        background-color: #FAFAFA;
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
        border-radius: 8px !important;
    }}
    div[data-baseweb="input"] input {{
        color: #2C1A15 !important;
        font-size: 13.5px !important;
    }}

    /* NÚT BẤM TỐI GIẢN GIỐNG BẢNG GIÁ MẪU (Viền mảnh, chữ gọn, bo góc nhẹ) */
    div[data-testid="stButton"] > button {{
        background-color: #FFFFFF !important;
        color: #111827 !important;
        font-family: 'Be Vietnam Pro', sans-serif !important;
        font-weight: 400 !important;
        font-size: 13px !important;
        border: 1px solid #D1D5DB !important;
        border-radius: 6px !important;
        padding: 0.5rem 0.9rem !important;
        box-shadow: none !important;
        transition: all 0.15s ease;
    }}
    div[data-testid="stButton"] > button:hover {{
        background-color: #F9FAFB !important;
        border-color: #0ABAB5 !important;
        color: #111827 !important;
        box-shadow: none !important;
        transform: none;
    }}
    div[data-testid="stButton"] > button p {{
        color: #111827 !important;
        font-size: 13px !important;
        font-weight: 400 !important;
    }}
    div[data-testid="stButton"] > button:disabled {{
        background-color: #FFFFFF !important;
        border-color
