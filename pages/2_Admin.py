import os
import streamlit as st
from store_data import t, format_vnd, get_drink_image_uri

st.title(f"🔐 {t('admin_title')}")

# Xác thực mã PIN Admin
if not st.session_state.admin_authenticated:
    pin_input = st.text_input(t("admin_login_prompt"), type="password")
    if st.button(t("admin_login_btn")):
        if pin_input == "mint2026":
            st.session_state.admin_authenticated = True
            st.rerun()
        else:
            st.error(t("admin_wrong_pin"))
    st.stop()

if st.sidebar.button("🚪 Đăng xuất Admin"):
    st.session_state.admin_authenticated = False
    st.rerun()

tab_orders, tab_menu, tab_settings = st.tabs(
    ["📦 Quản lý Đơn hàng", "🍫 Quản lý Menu & Hình ảnh", "⚙️ Khuyến mãi & Ngân hàng"]
)

# TAB 1: QUẢN LÝ ĐƠN HÀNG & DOANH THU
with tab_orders:
    orders = st.session_state.orders
    total_rev = sum(o["total"] for o in orders)
    total_disc = sum(o["discount"] for o in orders)

    m1, m2, m3 = st.columns(3)
    m1.metric("Tổng doanh thu", format_vnd(total_rev))
    m2.metric("Tổng số đơn hàng", f"{len(orders)} đơn")
    m3.metric("Tổng ưu đãi Mua 2 Tặng 1", format_vnd(total_disc))

    st.divider()
    for idx, order in enumerate(orders):
        with st.expander(
            f"🧾 {order['order_id']} | {order['customer']} — {format_vnd(order['total'])} [{order['status']}]",
            expanded=(idx == 0),
        ):
            st.write(f"**Thời gian:** {order['created_at']} | **SĐT:** {order['phone']}")
            st.write(f"**Giao nhận:** {order['delivery_type']} — {order['address']}")
            st.write(f"**Thanh toán:** {order['payment']}")
            for it in order["items"]:
                st.write(f"- {it['name']} × {it['qty']} ({format_vnd(it['price'] * it['qty'])})")
            st.write(f"**Giảm giá Mua 2 Tặng 1:** -{format_vnd(order['discount'])} | **Ship:** {format_vnd(order['shipping'])}")

            new_status = st.selectbox(
                "Cập nhật trạng thái đơn",
                options=["Chờ xác nhận", "Đang pha chế", "Đang giao", "Hoàn thành", "Đã hủy"],
                index=["Chờ xác nhận", "Đang pha chế", "Đang giao", "Hoàn thành", "Đã hủy"].index(order["status"]),
                key=f"status_{order['order_id']}",
            )
            if new_status != order["status"]:
                st.session_state.orders[idx]["status"] = new_status
                st.success("Đã cập nhật trạng thái!")
                st.rerun()

# TAB 2: QUẢN LÝ MENU & UPLOAD ẢNH
with tab_menu:
    st.subheader("➕ Thêm món cacao mới vào Menu")
    with st.form("add_drink_form", clear_on_submit=True):
        c1, c2, c3 = st.columns([2, 1, 1])
        new_name = c1.text_input("Tên món (VD: Cacao Matcha)")
        new_price = c2.number_input("Giá bán (VNĐ)", min_value=10000, step=1000, value=50000)
        new_tag = c3.text_input("Nhãn nổi bật", value="New")
        new_desc_vi = st.text_input("Mô tả tiếng Việt")
        new_desc_en = st.text_input("Mô tả tiếng Anh")
        uploaded_img = st.file_uploader("Tải ảnh món lên (PNG/JPG)", type=["png", "jpg", "jpeg"])

        if st.form_submit_button("Lưu món mới"):
            if new_name.strip():
                slug = new_name.strip().lower().replace(" ", "_")
                img_path = f"images/{slug}.png"
                if uploaded_img:
                    with open(img_path, "wb") as f:
                        f.write(uploaded_img.getbuffer())
                st.session_state.menu.append({
                    "id": slug,
                    "name": new_name.strip(),
                    "price": int(new_price),
                    "desc_vi": new_desc_vi or "Cacao thủ công đặc biệt tại Mint.saigon.",
                    "desc_en": new_desc_en or "Special handcrafted cacao at Mint.saigon.",
                    "image": img_path,
                    "tag": new_tag,
                    "available": True,
                })
                st.success(f"Đã thêm món **{new_name}** vào menu!")
                st.rerun()

    st.divider()
    st.subheader("📋 Danh sách món hiện tại")
    for idx, item in enumerate(st.session_state.menu):
        col_img, col_info, col_act = st.columns([1, 2.5, 1.5])
        with col_img:
            st.image(get_drink_image_uri(item["image"], item["name"]), width=110)
        with col_info:
            updated_price = st.number_input(
                f"Giá {item['name']}",
                min_value=10000,
                step=1000,
                value=item["price"],
                key=f"price_{item['id']}",
            )
            avail = st.checkbox("Đang mở bán", value=item["available"], key=f"avail_{item['id']}")
            replace_img = st.file_uploader(
                f"Đổi ảnh {item['name']}", type=["png", "jpg", "jpeg"], key=f"img_{item['id']}"
            )
        with col_act:
            if st.button("💾 Cập nhật", key=f"save_{item['id']}", use_container_width=True):
                st.session_state.menu[idx]["price"] = int(updated_price)
                st.session_state.menu[idx]["available"] = avail
                if replace_img:
                    save_path = item["image"] or f"images/{item['id']}.png"
                    with open(save_path, "wb") as f:
                        f.write(replace_img.getbuffer())
                    st.session_state.menu[idx]["image"] = save_path
                st.success("Đã lưu!")
                st.rerun()
            if st.button("🗑️ Xóa món", key=f"del_{item['id']}", use_container_width=True):
                st.session_state.menu.pop(idx)
                st.rerun()

# TAB 3: CẤU HÌNH BANNER KHUYẾN MÃI & TÀI KHOẢN VIETQR
with tab_settings:
    st.subheader("🎁 Chương trình khuyến mãi Banner")
    promo_on = st.toggle("Bật khuyến mãi Mua 2 Tặng 1 toàn cửa hàng", value=st.session_state.promo_active)
    if promo_on != st.session_state.promo_active:
        st.session_state.promo_active = promo_on
        st.rerun()

    st.subheader("🏦 Thông tin tài khoản nhận chuyển khoản (VietQR)")
    with st.form("bank_form"):
        b_id = st.text_input("Mã ngân hàng (VD: MB, VCB, TCB, ACB, BIDV)", value=st.session_state.bank_info["bank_id"])
        b_acc = st.text_input("Số tài khoản", value=st.session_state.bank_info["account_no"])
        b_name = st.text_input("Tên chủ tài khoản (viết hoa không dấu)", value=st.session_state.bank_info["account_name"])
        if st.form_submit_button("Lưu thông tin ngân hàng"):
            st.session_state.bank_info = {
                "bank_id": b_id.strip().upper(),
                "account_no": b_acc.strip(),
                "account_name": b_name.strip().upper(),
            }
            st.success("Đã cập nhật tài khoản VietQR!")
