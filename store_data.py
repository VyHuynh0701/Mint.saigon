"""Product grid for the Mint.saigon storefront."""
from html import escape

import streamlit as st
from store_data import format_vnd, get_drink_image_uri, t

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
font-weight:650;color:#2c1a15}
</style>
"""


def _add_drink(item_id):
    item = next((x for x in st.session_state.menu if x["id"] == item_id), None)
    if item and item["available"]:
        cart = st.session_state.cart
        cart[item_id] = cart.get(item_id, 0) + 1


def render_product_grid(items):
    """Render the supplied menu items in their existing filtered order."""
    items = list(items)
    lang = st.session_state.lang
    st.markdown(CARD_STYLE, unsafe_allow_html=True)
    for start in range(0, len(items), 4):
        columns = st.columns(4)
        for column, item in zip(columns, items[start:start + 4]):
            name = escape(item["name"])
            desc = escape(item.get(f"desc_{lang}", ""))
            price = escape(format_vnd(item["price"]))
            image = get_drink_image_uri(item.get("image", ""), item["name"], item["id"])
            with column:
                st.markdown(
                    f'<article class="mint-product"><img src="{escape(image, quote=True)}" alt="">'
                    f'<div class="mint-details"><h3>{name}</h3><p>{desc}</p>'
                    f'<div class="mint-price">{price}</div></div></article>',
                    unsafe_allow_html=True,
                )
                available = item["available"]
                st.button(
                    t("add_to_cart" if available else "out_of_stock"),
                    key=f"mint_add_{item['id']}",
                    disabled=not available,
                    use_container_width=True,
                    on_click=_add_drink,
                    args=(item["id"],),
                )
