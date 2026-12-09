"""Product grid for the Mint.saigon storefront."""
import random
from datetime import datetime
from html import escape
from urllib.parse import urlencode

import streamlit.components.v1 as components

import streamlit as st
import base64
from pathlib import Path
import store_data

t = store_data.t

# Compatibility with earlier store_data versions.
def _default_format_vnd(amount):
    return f"{amount:,.0f}₫".replace(",", ".")


def _default_get_drink_image_uri(image_path, drink_name, drink_id=""):
    if image_path and Path(image_path).is_file():
        path = Path(image_path)
        ext = path.suffix[1:].lower() or "png"
        return f"data:image/{ext};base64," + base64.b64encode(path.read_bytes()).decode()
    colors = {"cacao_mint":"#81D8D0","cacao_dua":"#F5F5F0","cacao_banana":"#E6C97A",
              "triple_cacao":"#4E342E","dou_cacao":"#4E342E"}
    top = colors.get(drink_id, "#6D4C41")
    garnish = {
        "cacao_mint": '<ellipse cx="220" cy="80" rx="17" ry="7" fill="#398157"/>',
        "cacao_biscoff": '<rect x="205" y="67" width="28" height="36" rx="4" fill="#C67C3B"/>',
        "cacao_oreo": '<circle cx="224" cy="82" r="16" fill="#282320"/>',
        "cacao_banana": '<circle cx="228" cy="84" r="14" fill="#F9E076"/>',
        "cacao_dua": '<path d="M180 87 Q201 77 221 87" stroke="#D7A86E" stroke-width="5" fill="none"/>',
    }.get(drink_id, "")
    foam = '<path d="M154 89 Q200 77 246 89 L243 109 Q200 103 157 109Z" fill="#fff4df"/>' if drink_id in {"tiramisu_cacao","cacao_cheese_foam","cacao_oreo","cacao_biscoff"} else ""
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="400" height="270" viewBox="0 0 400 270">
    <defs><linearGradient id="d" x2="0" y2="1"><stop stop-color="{top}"/><stop offset="1" stop-color="#3e2723"/></linearGradient></defs>
    <rect width="400" height="270" fill="#d9f1ed"/><circle cx="200" cy="145" r="92" fill="#eefaf8"/>
    <ellipse cx="200" cy="226" rx="46" ry="8" opacity=".13"/><path d="M175 49l19 84" stroke="#0abab5" stroke-width="7"/>
    <path d="M152 84h96l-13 135q-1 5-8 5h-55q-6 0-7-6Z" fill="url(#d)" stroke="white" stroke-width="3"/>
    <path d="M162 140q25-13 45 7t34-2l-5 45q-30-16-54 4l-17-9Z" fill="#f5ebe0" opacity=".32"/>
    {foam}{garnish}<path d="M164 98l8 110" stroke="white" opacity=".45" stroke-width="3"/></svg>"""
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()


def _default_calculate_cart_totals():
    menu = {item["id"]: item for item in st.session_state.menu}
    prices, lines = [], []
    for item_id, qty in st.session_state.cart.items():
        if qty > 0 and item_id in menu:
            item = menu[item_id]
            price = item["price"]
            prices.extend([price] * qty)
            lines.append(dict(id=item_id, name=item["name"], qty=qty, price=price, line_total=price * qty))
    free = len(prices) // 3 if st.session_state.promo_active else 0
    return dict(line_items=lines, total_cups=len(prices), free_cups=free,
                subtotal=sum(prices), discount=sum(sorted(prices)[:free]))


def _default_render_invoice_html(order):
    details = [("Mã đơn", order["order_id"]), ("Thời gian", order["created_at"]),
               ("Khách hàng", f"{order['customer']} • {order['phone']}"), ("Nhận hàng", order["delivery_type"]),
               ("Địa chỉ", order["address"]), ("Thanh toán", order["payment"])]
    info = "".join(f"<div><b>{label}:</b> {value}</div>" for label,value in details)
    rows = "".join(f"<tr><td>{i['name']}</td><td>{i['qty']}</td><td align='right'>{format_vnd(i['qty']*i['price'])}</td></tr>" for i in order["items"])
    totals = [("Tạm tính",order["subtotal"]),("Ưu đãi Mua 2 Tặng 1",-order["discount"]),
              ("Phí giao hàng",order["shipping"]),("TỔNG CỘNG",order["total"])]
    amounts = "".join(f"<div style='display:flex;justify-content:space-between'><span>{k}</span><b>{format_vnd(v)}</b></div>" for k,v in totals)
    return f"""<div style="max-width:420px;margin:12px auto;padding:24px;background:white;color:#2c1a15;border:1px solid #0abab5;border-radius:18px;font:14px/1.7 sans-serif">
    <h2 style="text-align:center">MINT.SAIGON</h2><p style="text-align:center">Artisan Cacao &amp; Chocolate Bar</p><hr>{info}
    <table style="width:100%"><thead><tr><th align="left">Món</th><th>SL</th><th align="right">Thành tiền</th></tr></thead>
    <tbody>{rows}</tbody></table><hr>{amounts}<p style="text-align:center">Cảm ơn bạn đã đồng hành cùng <strong>Mint.saigon</strong></p></div>"""

format_vnd = getattr(store_data, "format_vnd", _default_format_vnd)
get_drink_image_uri = getattr(store_data, "get_drink_image_uri", _default_get_drink_image_uri)
calculate_cart_totals = getattr(store_data, "calculate_cart_totals", _default_calculate_cart_totals)
render_invoice_html = getattr(store_data, "render_invoice_html", _default_render_invoice_html)

CARD_STYLE = """
<style>
.mint-product {background:#fff;color:#2c1a15;border:1px solid #dccfc8;
border-radius:8px;overflow:hidden;font-family:inherit}
.mint-product img {width:100%;aspect-ratio:16/10;object-fit:cover;display:block;background:#e8f6f5}
.mint-product .mint-details {padding:16px;display:flex;flex-direction:column}
.mint-product h3 {margin:0;padding:0;color:#2c1a15;font-size:1.23rem;line-height:1.3;min-height:2.6em}
.mint-product p {margin:12px 0 20px;color:#5a4942;font-size:.82rem;
line-height:1.55;min-height:6.2em;text-transform:uppercase}
.mint-product .mint-price {border-top:1px solid #d9e4e1;padding-top:12px;
font-weight:650;color:#2c1a15;display:flex;align-items:center;justify-content:space-between;gap:8px}
.mint-price small {color:#126c68;font-size:.72rem;text-align:right}
</style>
"""


def _add_drink(item_id):
