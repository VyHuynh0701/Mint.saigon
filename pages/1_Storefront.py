import random
from datetime import datetime
import streamlit as st
import streamlit.components.v1 as components
from store_data import (
    t,
    format_vnd,
    get_drink_image_uri,
    calculate_cart_totals,
    render_invoice_html,
    COLORS,
)

# 1. BANNER KHUYẾN MÃI "MUA 2 TẶNG 1"
if st.session_state.promo_active:
    st.markdown(
        f"""
        <div class="mint-banner">
            <span class="mint-badge">{t('banner_badge')}</span>
            <h1 style="margin:0;font-size:28px;color:#FFFFFF;">{t('banner_title')}</h1>
            <p style="margin:8px 0 0 0;font-size:15px;color:#E6F8F7;">{t('banner_sub')}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

col_menu, col_cart = st.columns([1.85, 1.15], gap="large")

# 2. DANH SÁCH MENU CACAO
with col_menu:
    st.markdown(f"### 🍫 {t('menu_heading')}")
    cols = st.columns(2)
    for idx, item in enumerate(st.session_state.menu):
        with cols[idx % 2]:
            img_uri = get_drink_image_uri(item["image"], item["name"])
            desc = item["desc_vi"] if st.session_state.lang == "vi" else item["desc_en"]
            st.markdown(
                f"""
                <div class="drink-card">
                    <img src="{img_uri}" style="width:100%;height:210px;object-fit:cover;border-radius:12px;margin-bottom:10px;"/>
                    <div>
                        <span class="drink-tag">{item['tag']}</span>
                        <strong style="font-size:17px;color:{COLORS['choco']};">{item['name']}</strong>
                    </div>
                    <p style="font-size:13px;color:{COLORS['choco_mid']};margin:6px 0;min-height:38px;">{desc}</p>
                    <div style="font-size:16px;font-weight:800;color:{COLORS['tiffany']};">
                        {format_vnd(item['price'])}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if item["available"]:
                if st.button(f"{t('add_to_cart')} • {item['name']}", key=f"add_{item['id']}", use_container_width=True):
                    st.session_state.cart[item["id"]] = st.session_state.cart.get(item["id"], 0) + 1
                    st.rerun()
            else:
                st.button(t("out_of_stock"), key=f"out_{item['id']}", disabled=True, use_container_width=True)

# 3. GIỎ HÀNG, GIAO HÀNG, CHUYỂN KHOẢN VIETQR & IN HÓA ĐƠN
with col_cart:
    st.markdown(f"### 🧾 {t('cart_heading')}")
    totals = calculate_cart_totals()

    if totals["total_cups"] == 0:
        st.info(t("cart_empty"))
    else:
        # Hiển thị các món đã chọn
        for line in totals["line_items"]:
            c1, c2, c3, c4 = st.columns([2.4, 0.7, 0.7, 1.2])
            c1.markdown(f"**{line['name']}**")
            if c2.button("➖", key=f"dec_{line['id']}"):
                st.session_state.cart[line["id"]] -= 1
                if st.session_state.cart[line["id"]] <= 0:
                    del st.session_state.cart[line["id"]]
                st.rerun()
            if c3.button("➕", key=f"inc_{line['id']}"):
                st.session_state.cart[line["id"]] += 1
                st.rerun()
            c4.markdown(f"<div style='text-align:right;font-weight:700;'>{format_vnd(line['line_total'])}</div>", unsafe_allow_html=True)

        if totals["free_cups"] > 0:
            st.success(f"{t('promo_applied')} ({t('free_cups')}: **{totals['free_cups']}**)")

        st.divider()

        # Hình thức giao hàng
        delivery_option = st.radio(
            t("delivery_method"),
            options=["ship", "pickup"],
            format_func=lambda x: t("delivery_ship") if x == "ship" else t("delivery_pickup"),
        )
        cust_name = st.text_input(t("cust_name"), placeholder="VD: Trần Thảo Vy")
        cust_phone = st.text_input(t("cust_phone"), placeholder="VD: 0909 888 777")
        cust_address = (
            st.text_input(t("cust_address"), placeholder="VD: 45 Lê Lợi, Quận 1, TP.HCM")
            if delivery_option == "ship"
            else "Nhận tại quầy Mint.saigon (Quận 1, TP.HCM)"
        )
        cust_note = st.text_input(t("cust_note"))

        # Tính phí ship
        after_discount = totals["subtotal"] - totals["discount"]
        shipping_fee = 0 if (delivery_option == "pickup" or after_discount >= 150000) else 20000
        grand_total = after_discount + shipping_fee

        # Phương thức thanh toán (Chuyển khoản / Tiền mặt)
        payment_option = st.radio(
            t("payment_method"),
            options=["transfer", "cod"],
            format_func=lambda x: t("pay_transfer") if x == "transfer" else t("pay_cod"),
        )

        # Tổng kết tiền
        st.markdown(
            f"""
            <div style="background:#FFFFFF;padding:14px;border-radius:12px;border:1.5px solid {COLORS['tiffany']};margin:10px 0;">
                <div style="display:flex;justify-content:space-between;">
                    <span>{t('subtotal')} ({totals['total_cups']} ly):</span><b>{format_vnd(totals['subtotal'])}</b>
                </div>
                <div style="display:flex;justify-content:space-between;color:{COLORS['tiffany']};">
                    <span>{t('discount')}:</span><b>-{format_vnd(totals['discount'])}</b>
                </div>
                <div style="display:flex;justify-content:space-between;">
                    <span>{t('shipping_fee')}:</span><b>{format_vnd(shipping_fee)}</b>
                </div>
                <hr style="margin:8px 0;"/>
                <div style="display:flex;justify-content:space-between;font-size:18px;color:{COLORS['choco']};">
                    <b>{t('total')}:</b><b>{format_vnd(grand_total)}</b>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Hiển thị mã QR chuyển khoản tự động theo đúng số tiền
        if payment_option == "transfer":
            bank = st.session_state.bank_info
            qr_url = (
                f"https://img.vietqr.io/image/{bank['bank_id']}-{bank['account_no']}-compact2.png"
                f"?amount={grand_total}&addInfo=MINT%20SAIGON&accountName={bank['account_name']}"
            )
            st.info(f"{t('qr_guide')} **{format_vnd(grand_total)}**")
            st.image(qr_url, width=230)

        # Nút đặt hàng & xuất hóa đơn
        if st.button(t("place_order"), use_container_width=True):
            if not cust_name.strip() or not cust_phone.strip():
                st.warning("Vui lòng nhập tên và số điện thoại trước khi đặt hàng!")
            else:
                order_id = f"MINT-{random.randint(1002, 9999)}"
                new_order = {
                    "order_id": order_id,
                    "created_at": datetime.now().strftime("%d/%m/%Y %H:%M"),
                    "customer": cust_name.strip(),
                    "phone": cust_phone.strip(),
                    "delivery_type": "Giao hàng tận nơi" if delivery_option == "ship" else "Nhận tại quán",
                    "address": f"{cust_address} ({cust_note})" if cust_note else cust_address,
                    "payment": "Chuyển khoản (VietQR)" if payment_option == "transfer" else "Tiền mặt",
                    "items": totals["line_items"],
                    "subtotal": totals["subtotal"],
                    "discount": totals["discount"],
                    "shipping": shipping_fee,
                    "total": grand_total,
                    "status": "Chờ xác nhận",
                }
                st.session_state.orders.insert(0, new_order)
                st.session_state.last_invoice = new_order
                st.session_state.cart = {}
                st.rerun()

    # HIỂN THỊ HÓA ĐƠN & NÚT IN HÓA ĐƠN SAU KHI ĐẶT
    if st.session_state.last_invoice:
        inv = st.session_state.last_invoice
        st.success(f"{t('order_success')} **{inv['order_id']}**")
        invoice_html = render_invoice_html(inv)
        st.markdown(invoice_html, unsafe_allow_html=True)

        c_print, c_dl = st.columns(2)
        with c_print:
            # Nút kích hoạt hộp thoại in của trình duyệt
            components.html(
                f"""
                <button onclick="window.parent.print()" style="width:100%;padding:10px;background:#3E2723;
                        color:#FFFFFF;border:none;border-radius:10px;font-weight:bold;cursor:pointer;">
                    {t('print_btn')}
                </button>
                """,
                height=50,
            )
        with c_dl:
            st.download_button(
                label=t("download_btn"),
                data=invoice_html,
                file_name=f"HoaDon_{inv['order_id']}.html",
                mime="text/html",
                use_container_width=True,
            )
