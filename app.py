import base64
from pathlib import Path
import streamlit as st

st.set_page_config(
    page_title="Menu Cacao - Mint.saigon",
    layout="wide",
)

MENU_ITEMS = [
    {
        "name": "CACAO MINT",
        "ingredients": "CACAO NGUYÊN CHẤT, SỐT BẠC HÀ, SỮA TƯƠI.",
        "price_m": "42.000 ₫",
        "price_l": "48.000 ₫",
        "image": "cacao_mint.png",
        "available": False,
    },
    {
        "name": "CACAO BISCOFF",
        "ingredients": "CACAO SỮA, SỐT CARAMEL BISCOFF, BÁNH QUY LOTUS.",
        "price_m": "49.000 ₫",
        "price_l": "55.000 ₫",
        "image": "cacao_biscoff.png",
        "available": False,
    },
    {
        "name": "TIRAMISU CACAO",
        "ingredients": "CACAO ESPRESSO, KEM PHÔ MAI MASCARPONE, BÁNH LADYFINGER.",
        "price_m": "49.000 ₫",
        "price_l": "55.000 ₫",
        "image": "tiramisu_cacao.png",
        "available": False,
    },
    {
        "name": "CACAO DỪA",
        "ingredients": "CACAO ĐẬM ĐẶC, CỐT DỪA BÉO MỊN, DỪA NƯỚNG GIÒN.",
        "price_m": "45.000 ₫",
        "price_l": "52.000 ₫",
        "image": "cacao_dua.png",
        "available": False,
    },
    {
        "name": "DOU CACAO",
        "ingredients": "DOUBLE SHOT CACAO NGUYÊN CHẤT, SỮA TƯƠI THANH TRÙNG.",
        "price_m": "45.000 ₫",
        "price_l": "52.000 ₫",
        "image": "dou_cacao.png",
        "available": False,
    },
    {
        "name": "TRIPLE CACAO",
        "ingredients": "3 TẦNG CACAO ĐẬM VỊ, MOUSSE SOCOLA ĐEN, SOCOLA BÀO.",
        "price_m": "52.000 ₫",
        "price_l": "59.000 ₫",
        "image": "triple_cacao.png",
        "available": False,
    },
]


def load_image_base64(filename: str) -> str:
    img_path = Path(__file__).parent / filename
    if img_path.exists():
        encoded = base64.b64encode(img_path.read_bytes()).decode("utf-8")
        return f"data:image/png;base64,{encoded}"
    return (
        "data:image/svg+xml;utf8,"
        "<svg xmlns='http://www.w3.org/2000/svg' width='400' height='400'>"
        "<rect width='100%' height='100%' fill='%23F3F4F6'/>"
        "<text x='50%' y='50%' dominant-baseline='middle' text-anchor='middle' "
        "fill='%239CA3AF' font-family='sans-serif' font-size='14'>Chưa có ảnh</text></svg>"
    )


CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600&display=swap');

.stApp {
    background-color: #FAFAFA;
}

.block-container {
    max-width: 1240px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.mint-menu-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 20px;
    font-family: 'Be Vietnam Pro', -apple-system, BlinkMacSystemFont, sans-serif;
}

@media (max-width: 1024px) {
    .mint-menu-grid {
        grid-template-columns: repeat(2, 1fr);
    }
}

@media (max-width: 600px) {
    .mint-menu-grid {
        grid-template-columns: 1fr;
    }
}

.mint-card {
    background: #FFFFFF;
    border: 1px solid #EAEAEA;
    border-radius: 8px;
    overflow: hidden;
    display: flex;
    flex-direction: column;
}

.mint-card-img {
    width: 100%;
    aspect-ratio: 1 / 1;
    object-fit: cover;
    display: block;
    background-color: #F3F4F6;
}

.mint-card-body {
    padding: 16px 18px 18px;
    display: flex;
    flex-direction: column;
    flex: 1;
}

.mint-title {
    font-size: 14px;
    font-weight: 600;
    color: #111827;
    margin: 0 0 6px 0;
    letter-spacing: 0.01em;
}

.mint-ingredients {
    font-size: 12px;
    font-weight: 400;
    line-height: 1.5;
    color: #555555;
    text-transform: uppercase;
    letter-spacing: 0.02em;
    min-height: 38px;
    margin: 0 0 14px 0;
}

.mint-divider {
    border: none;
    border-top: 1px solid #EAEAEA;
    margin: 0 0 14px 0;
}

.mint-price-row {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    margin-bottom: 14px;
}

.mint-price {
    font-size: 14.5px;
    font-weight: 400;
    color: #111827;
    font-variant-numeric: tabular-nums;
}

.mint-size {
    font-size: 12px;
    font-weight: 400;
    color: #6B7280;
    letter-spacing: 0.04em;
}

.mint-btn {
    width: 100%;
    padding: 10px 14px;
    background: #FFFFFF;
    border: 1px solid #D1D5DB;
    border-radius: 6px;
    font-family: inherit;
    font-size: 13px;
    font-weight: 400;
    color: #888888;
    text-align: left;
    cursor: not-allowed;
    margin-top: auto;
}

.mint-btn.active {
    color: #111827;
    border-color: #9CA3AF;
    cursor: pointer;
}

.mint-btn.active:hover {
    border-color: #0ABAB5;
    background-color: #F9FAFB;
}
</style>
"""

cards_html = []
for item in MENU_ITEMS:
    img_src = load_image_base64(item["image"])
    name = item["name"]
    ingredients = item["ingredients"]
    price = f"{item['price_m']} / {item['price_l']}"
    btn_html = (
        '<button class="mint-btn active">Đặt món</button>'
        if item["available"]
        else '<button class="mint-btn" disabled>Chưa mở đặt món</button>'
    )
    card_html = (
        f'<div class="mint-card">'
        f'<img src="{img_src}" alt="{name}" class="mint-card-img" />'
        f'<div class="mint-card-body">'
        f'<div class="mint-title">{name}</div>'
        f'<div class="mint-ingredients">{ingredients}</div>'
        f'<hr class="mint-divider" />'
        f'<div class="mint-price-row">'
        f'<span class="mint-price">{price}</span>'
        f'<span class="mint-size">M / L</span>'
        f'</div>'
        f'{btn_html}'
        f'</div>'
        f'</div>'
    )
    cards_html.append(card_html)

full_html = f'{CSS}<div class="mint-menu-grid">{"".join(cards_html)}</div>'
st.markdown(full_html, unsafe_allow_html=True)
