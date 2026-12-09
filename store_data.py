import os
import base64
import streamlit as st

# Bảng màu Boutique Tiffany & Velvety Choco
COLORS = {
    "tiffany": "#0ABAB5",
    "tiffany_dark": "#078A85",
    "tiffany_light": "#81D8D0",
    "tiffany_soft": "#E8F6F5",
    "choco": "#2C1A15",
    "choco_mid": "#5A3E36",
    "choco_light": "#8C6D62",
    "cream": "#FAF7F2",
    "card_bg": "#FFFFFF",
    "border": "rgba(44, 26, 21, 0.08)",
}

TRANSLATIONS = {
    "vi": {
        "nav_store": "Cửa hàng Mint.saigon",
        "nav_admin": "Quản trị Admin",
        "lang_label": "Ngôn ngữ / Language",
        "banner_badge": "SIGNATURE OFFER • MINT.SAIGON",
        "banner_title": "Mua 2 Tặng 1 — Trọn Vị Cacao Thủ Công",
        "banner_sub": "Tự động miễn phí 1 ly có giá thấp nhất cho mỗi 3 ly trong giỏ. Giao nhanh nội thành TP.HCM.",
        "menu_heading": "Thực Đơn Cacao",
        "menu_sub": "Pha chế thủ công từ hạt cacao tuyển chọn & nguyên liệu tươi mỗi ngày",
        "filter_all": "Tất cả (10)",
        "filter_sig": "Signature & Best Seller",
        "filter_rich": "Đậm vị Cacao",
        "filter_cream": "Kem & Bánh",
        "add_to_cart": "Thêm vào giỏ",
        "out_of_stock": "Tạm hết món",
        "cart_heading": "Giỏ Hàng & Thanh Toán",
        "cart_empty_title": "Giỏ hàng của bạn đang trống",
        "cart_empty_sub": "Hãy chọn một ly cacao mát lạnh bên trái để bắt đầu thưởng thức nhé.",
        "promo_applied": "Đã áp dụng ưu đãi Mua 2 Tặng 1",
        "free_cups": "Số ly được tặng",
        "delivery_method": "Hình thức nhận hàng",
        "delivery_ship": "Giao hàng tận nơi (TP.HCM)",
        "delivery_pickup": "Nhận tại quán Mint.saigon",
        "cust_name": "Tên khách hàng",
        "cust_phone": "Số điện thoại",
        "cust_address": "Địa chỉ giao hàng",
        "cust_note": "Ghi chú pha chế (ít ngọt, nhiều đá...)",
        "payment_method": "Phương thức thanh toán",
        "pay_transfer": "Chuyển khoản ngân hàng (VietQR)",
        "pay_cod": "Tiền mặt khi nhận hàng",
        "subtotal": "Tạm tính",
        "discount": "Ưu đãi Mua 2 Tặng 1",
        "shipping_fee": "Phí giao hàng (Freeship đơn từ 150k)",
        "total": "Tổng thanh toán",
        "place_order": "Xác nhận đặt hàng & Xuất hóa đơn",
        "order_success": "Đặt hàng thành công! Mã đơn:",
        "print_btn": "🖨️ In hóa đơn",
        "download_btn": "⬇️ Tải hóa đơn (.html)",
        "qr_guide": "Quét mã VietQR để thanh toán chính xác:",
        "admin_title": "Quản Trị Cửa Hàng — Mint.saigon",
        "admin_login_prompt": "Nhập mã PIN quản trị viên (mặc định: mint2026)",
        "admin_login_btn": "Mở bảng điều khiển",
        "admin_wrong_pin": "Mã PIN chưa chính xác.",
    },
    "en": {
        "nav_store": "Mint.saigon Storefront",
        "nav_admin": "Admin Dashboard",
        "lang_label": "Language / Ngôn ngữ",
        "banner_badge": "SIGNATURE OFFER • MINT.SAIGON",
        "banner_title": "Buy 2 Get 1 Free — Artisan Cacao Menu",
        "banner_sub": "Complimentary lowest-priced drink for every 3 cups in your bag. Express delivery across HCMC.",
        "menu_heading": "Artisan Cacao Menu",
        "menu_sub": "Handcrafted daily with single-origin Vietnamese cacao & fresh toppings",
        "filter_all": "All Drinks (10)",
        "filter_sig": "Signature & Best Seller",
        "filter_rich": "Rich Cacao",
        "filter_cream": "Cream & Biscuit",
        "add_to_cart": "Add to Bag",
        "out_of_stock": "Sold Out",
        "cart_heading": "Your Bag & Checkout",
        "cart_empty_title": "Your bag is currently empty",
        "cart_empty_sub": "Select a handcrafted cacao drink from the menu to get started.",
        "promo_applied": "Buy 2 Get 1 Free Applied",
        "free_cups": "Complimentary cups",
        "delivery_method": "Delivery Option",
        "delivery_ship": "Doorstep Delivery (HCMC)",
        "delivery_pickup": "Store Pickup at Mint.saigon",
        "cust_name": "Full Name",
        "cust_phone": "Phone Number",
        "cust_address": "Delivery Address",
        "cust_note": "Barista Note (less sweet, extra ice...)",
        "payment_method": "Payment Method",
        "pay_transfer": "Bank Transfer (VietQR)",
        "pay_cod": "Cash on Delivery / Pickup",
        "subtotal": "Subtotal",
        "discount": "Buy 2 Get 1 Discount",
        "shipping_fee": "Delivery Fee (Free over 150k)",
        "total": "Total Amount",
        "place_order": "Place Order & Generate Invoice",
        "order_success": "Order confirmed! Order ID:",
        "print_btn": "🖨️ Print Invoice",
        "download_btn": "⬇️ Download Invoice (.html)",
        "qr_guide": "Scan VietQR to transfer exact amount:",
        "admin_title": "Store Management — Mint.saigon",
        "admin_login_prompt": "Enter Admin PIN (default: mint2026)",
        "admin_login_btn": "Unlock Dashboard",
        "admin_wrong_pin": "Incorrect PIN.",
    },
}

DEFAULT_MENU = [
    {
        "id": "cacao_mint",
        "name": "Cacao Mint",
        "price": 48000,
        "category": "sig",
        "desc_vi": "Cacao nguyên chất hòa quyện sốt bạc hà tươi mát lạnh đặc trưng Mint.saigon.",
        "desc_en": "Rich dark cacao swirled with refreshing fresh mint infusion.",
        "image": "images/cacao_mint.png",
        "tag": "Best Seller",
        "available": True,
    },
    {
        "id": "cacao_biscoff",
        "name": "Cacao Biscoff",
        "price": 55000,
        "category": "cream",
        "desc_vi": "Cacao sữa béo mịn kết hợp sốt caramel Biscoff và bánh quy Lotus giòn rụm.",
        "desc_en": "Velvety milk cacao with caramelized Biscoff drizzle and Lotus biscuit.",
        "image": "images/cacao_biscoff.png",
        "tag": "Signature",
        "available": True,
    },
    {
        "id": "tiramisu_cacao",
        "name": "Tiramisu Cacao",
        "price": 58000,
        "category": "cream",
        "desc_vi": "Kem phô mai mascarpone sánh mịn phủ bột cacao đắng nhẹ và bánh ladyfinger.",
        "desc_en": "Mascarpone cheese foam dusted with dark cocoa powder and ladyfinger.",
        "image": "images/tiramisu_cacao.png",
        "tag": "Must Try",
        "available": True,
    },
    {
        "id": "cacao_dua",
        "name": "Cacao Dừa",
        "price": 49000,
        "category": "sig",
        "desc_vi": "Cacao đậm đặc rót trên nền sữa dừa Bến Tre béo thơm, phủ dừa nướng giòn.",
        "desc_en": "Thick cacao layered over creamy coconut milk with toasted coconut flakes.",
        "image": "images/cacao_dua.png",
        "tag": "Local Fav",
        "available": True,
    },
    {
        "id": "cacao_banana",
        "name": "Cacao Banana",
        "price": 45000,
        "category": "sig",
        "desc_vi": "Chuối chín tự nhiên xay mịn cùng cacao nguyên chất thơm lừng, ngọt dịu.",
        "desc_en": "Ripe tropical banana blended smoothly with single-origin dark cacao.",
        "image": "images/cacao_banana.png",
        "tag": "Fruity",
        "available": True,
    },
    {
        "id": "milk_cacao",
        "name": "Milk Cacao",
        "price": 42000,
        "category": "rich",
        "desc_vi": "Cacao truyền thống pha cùng sữa tươi thanh trùng chuẩn vị cân bằng.",
        "desc_en": "Classic house cacao balanced with fresh pasteurized milk.",
        "image": "images/milk_cacao.png",
        "tag": "Classic",
        "available": True,
    },
    {
        "id": "dou_cacao",
        "name": "Dou Cacao",
        "price": 49000,
        "category": "rich",
        "desc_vi": "Nhân đôi lượng cacao nguyên chất cho tín đồ yêu vị đắng thanh đậm đà.",
        "desc_en": "Double shot of pure roasted cacao for bold chocolate lovers.",
        "image": "images/dou_cacao.png",
        "tag": "Double Shot",
        "available": True,
    },
    {
        "id": "triple_cacao",
        "name": "Triple Cacao",
        "price": 56000,
        "category": "rich",
        "desc_vi": "Ba tầng trải nghiệm: cốt cacao đặc, sữa cacao và vụn socola đen nguyên hạt.",
        "desc_en": "Triple intensity: dense cocoa shot, chocolate milk & dark cacao nibs.",
        "image": "images/triple_cacao.png",
        "tag": "Extra Dark",
        "available": True,
    },
    {
        "id": "cacao_oreo",
        "name": "Cacao Oreo",
        "price": 50000,
        "category": "cream",
        "desc_vi": "Cacao đá xay kết hợp bánh quy Oreo giòn tan và lớp kem sữa mịn màng.",
        "desc_en": "Iced cacao topped with crushed Oreo cookies and sweet cream.",
        "image": "images/cacao_oreo.png",
        "tag": "Crunchy",
        "available": True,
    },
    {
        "id": "cacao_cheese_foam",
        "name": "Cacao Cheese Foam",
        "price": 52000,
        "category": "cream",
        "desc_vi": "Cacao đậm vị phủ lớp kem phô mai mặn béo đặc trưng tan ngay đầu lưỡi.",
        "desc_en": "Bold iced cacao crowned with savory-sweet whipped cheese foam.",
        "image": "images/cacao_cheese_foam.png",
        "tag": "Popular",
        "available": True,
    },
]


def init_state():
    os.makedirs("images", exist_ok=True)
    if "lang" not in st.session_state:
        st.session_state.lang = "vi"
    if "menu" not in st.session_state:
        st.session_state.menu = [item.copy() for item in DEFAULT_MENU]
    if "cart" not in st.session_state:
        st.session_state.cart = {}
    if "orders" not in st.session_state:
        st.session_state.orders = [
            {
                "order_id": "MINT-1001",
                "created_at": "10/12/2026 09:15",
                "customer": "Nguyễn Minh Anh",
                "phone": "0909 123 456",
                "delivery_type": "Giao hàng tận nơi",
                "address": "120 Nguyễn Huệ, Quận 1, TP.HCM",
                "payment": "Chuyển khoản (VietQR)",
                "items": [
                    {"name": "Cacao Mint", "qty": 2, "price": 48000},
                    {"name": "Cacao Dừa", "qty": 1, "price": 49000},
                ],
                "subtotal": 145000,
                "discount": 48000,
                "shipping": 20000,
                "total": 117000,
                "status": "Hoàn thành",
            }
        ]
    if "promo_active" not in st.session_state:
        st.session_state.promo_active = True
    if "bank_info" not in st.session_state:
        st.session_state.bank_info = {
            "bank_id": "MB",
            "account_no": "9991183939999",
            "account_name": "MINT SAIGON CACAO",
        }
    if "admin_authenticated" not in st.session_state:
        st.session_state.admin_authenticated = False
    if "last_invoice" not in st.session_state:
        st.session_state.last_invoice = None


def t(key: str) -> str:
    return TRANSLATIONS[st.session_state.lang].get(key, key)


def format_vnd(amount: int) -> str:
    return f"{amount:,.0f}₫".replace(",", ".")


def get_drink_image_uri(image_path: str, drink_name: str, drink_id: str = "") -> str:
    """Ưu tiên ảnh thật trong images/; nếu chưa có, render minh họa ly thủy tinh boutique."""
    if image_path and os.path.exists(image_path):
        with open(image_path, "rb") as f:
            encoded = base64.b64encode(f.read()).decode("utf-8")
        ext = os.path.splitext(image_path)[1].lower().replace(".", "") or "png"
        return f"data:image/{ext};base64,{encoded}"

    # Tuỳ biến lớp topping & màu sắc theo từng món cacao
    foam_layer = ""
    garnish = ""
    liquid_top = "#6D4C41"
    liquid_bot = "#3E2723"

    if "mint" in drink_id:
        liquid_top = "#81D8D0"
        garnish = '<ellipse cx="222" cy="76" rx="16" ry="8" transform="rotate(-25 222 76)" fill="#2E7D32"/><ellipse cx="236" cy="82" rx="13" ry="6" transform="rotate(20 236 82)" fill="#43A047"/>'
    elif "biscoff" in drink_id:
        foam_layer = '<path d="M158 96 Q200 84 242 96 L240 112 Q200 105 160 112 Z" fill="#FFF8EE"/>'
        garnish = '<rect x="210" y="66" width="28" height="38" rx="5" transform="rotate(18 210 66)" fill="#C67C3B" stroke="#8D5524" stroke-width="2"/>'
    elif "tiramisu" in drink_id or "cheese" in drink_id:
        foam_layer = '<path d="M157 94 Q200 82 243 94 L241 116 Q200 110 159 116 Z" fill="#FFFDF7"/><circle cx="185" cy="96" r="2" fill="#4E342E"/><circle cx="202" cy="93" r="2.5" fill="#4E342E"/><circle cx="216" cy="97" r="2" fill="#4E342E"/>'
    elif "dua" in drink_id:
        liquid_top = "#F5F5F0"
        garnish = '<path d="M180 86 Q200 76 220 86" stroke="#D7A86E" stroke-width="5" fill="none" stroke-linecap="round"/>'
    elif "banana" in drink_id:
        liquid_top = "#E6C97A"
        garnish = '<circle cx="228" cy="84" r="14" fill="#F9E076" stroke="#D4AC0D" stroke-width="2"/>'
    elif "oreo" in drink_id:
        foam_layer = '<path d="M158 96 Q200 84 242 96 L240 112 Q200 105 160 112 Z" fill="#FFFFFF"/>'
        garnish = '<circle cx="224" cy="82" r="15" fill="#212121" stroke="#424242" stroke-width="2"/>'
    elif "triple" in drink_id or "dou" in drink_id:
        liquid_top = "#4E342E"
        liquid_bot = "#1B0F0D"

    svg = f"""
    <svg xmlns="http://www.w3.org/2000/svg" width="400" height="270" viewBox="0 0 400 270">
      <defs>
        <linearGradient id="cardGrad" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#E6F6F5"/>
          <stop offset="100%" stop-color="#CBECE9"/>
        </linearGradient>
        <linearGradient id="drinkGrad" x1="0%" y1="0%" x2="0%" y2="100%">
          <stop offset="0%" stop-color="{liquid_top}"/>
          <stop offset="100%" stop-color="{liquid_bot}"/>
        </linearGradient>
      </defs>
      <rect width="400" height="270" fill="url(#cardGrad)"/>
      <!-- Vòng trang trí nền -->
      <circle cx="200" cy="145" r="92" fill="#FFFFFF" opacity="0.55"/>
      <!-- Bóng đổ dưới đáy ly -->
      <ellipse cx="200" cy="226" rx="46" ry="8" fill="#2C1A15" opacity="0.16"/>
      <!-- Ống hút pastel -->
      <rect x="176" y="48" width="7" height="80" rx="3.5" transform="rotate(-14 176 48)" fill="#0ABAB5"/>
      <!-- Thân ly thủy tinh -->
      <path d="M152 84 L248 84 L236 218 Q235 224 228 224 L172 224 Q165 224 164 218 Z"
            fill="url(#drinkGrad)" stroke="#FFFFFF" stroke-width="3"/>
      <!-- Vân sữa hòa quyện -->
      <path d="M164 140 Q188 125 205 148 T238 145 L234 190 Q205 175 182 195 T165 185 Z"
            fill="#F5EBE0" opacity="0.32"/>
      <!-- Viên đá lạnh -->
      <rect x="172" y="108" width="22" height="22" rx="5" transform="rotate(12 172 108)" fill="#FFFFFF" opacity="0.28"/>
      <rect x="204" y="114" width="20" height="20" rx="5" transform="rotate(-15 204 114)" fill="#FFFFFF" opacity="0.24"/>
      {foam_layer}
      {garnish}
      <!-- Ánh phản chiếu thủy tinh -->
      <line x1="163" y1="96" x2="171" y2="210" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" opacity="0.45"/>
    </svg>
    """.strip()
    return f"data:image/svg+xml;base64,{base64.b64encode(svg.encode('utf-8')).decode('utf-8')}"


def calculate_cart_totals():
    menu_map = {item["id"]: item for item in st.session_state.menu}
    unit_prices = []
    line_items = []
    subtotal = 0

    for item_id, qty in st.session_state.cart.items():
        if qty > 0 and item_id in menu_map:
            item = menu_map[item_id]
            line_total = item["price"] * qty
            subtotal += line_total
            unit_prices.extend([item["price"]] * qty)
            line_items.append({
                "id": item_id,
                "name": item["name"],
                "qty": qty,
                "price": item["price"],
                "line_total": line_total,
            })

    total_cups = len(unit_prices)
    free_cups = (total_cups // 3) if st.session_state.promo_active else 0
    discount = sum(sorted(unit_prices)[:free_cups]) if free_cups > 0 else 0

    return {
        "line_items": line_items,
        "total_cups": total_cups,
        "free_cups": free_cups,
        "subtotal": subtotal,
        "discount": discount,
    }


def render_invoice_html(order: dict) -> str:
    rows_html = ""
    for it in order["items"]:
        rows_html += f"""
        <tr>
            <td style="padding:8px 0;border-bottom:1px dashed #E0D6D1;">{it['name']}</td>
            <td style="padding:8px 0;text-align:center;border-bottom:1px dashed #E0D6D1;">{it['qty']}</td>
            <td style="padding:8px 0;text-align:right;border-bottom:1px dashed #E0D6D1;">{format_vnd(it['price'] * it['qty'])}</td>
        </tr>
        """

    return f"""
    <div style="max-width:420px;margin:12px auto;padding:24px;border:1px solid #0ABAB5;
         border-radius:18px;background:#FFFFFF;color:#2C1A15;font-family:'Be Vietnam Pro',sans-serif;
         box-shadow:0 12px 30px rgba(44,26,21,0.08);">
        <div style="text-align:center;border-bottom:1.5px solid #2C1A15;padding-bottom:12px;">
            <div style="font-size:24px;font-weight:700;color:#2C1A15;letter-spacing:1.5px;">MINT.SAIGON</div>
            <div style="font-size:11px;color:#078A85;letter-spacing:1px;text-transform:uppercase;margin-top:2px;">
                Artisan Cacao &amp; Chocolate Bar
            </div>
        </div>
        <div style="font-size:12.5px;margin:14px 0;line-height:1.7;color:#5A3E36;">
            <div><strong style="color:#2C1A15;">Mã đơn:</strong> {order['order_id']}</div>
            <div><strong style="color:#2C1A15;">Thời gian:</strong> {order['created_at']}</div>
            <div><strong style="color:#2C1A15;">Khách hàng:</strong> {order['customer']} • {order['phone']}</div>
            <div><strong style="color:#2C1A15;">Nhận hàng:</strong> {order['delivery_type']}</div>
            <div><strong style="color:#2C1A15;">Địa chỉ:</strong> {order['address']}</div>
            <div><strong style="color:#2C1A15;">Thanh toán:</strong> {order['payment']}</div>
        </div>
        <table style="width:100%;border-collapse:collapse;font-size:13px;">
            <thead>
                <tr style="border-bottom:1.5px solid #0ABAB5;color:#2C1A15;">
                    <th style="text-align:left;padding-bottom:6px;">Món</th>
                    <th style="text-align:center;padding-bottom:6px;">SL</th>
                    <th style="text-align:right;padding-bottom:6px;">Thành tiền</th>
                </tr>
            </thead>
            <tbody>{rows_html}</tbody>
        </table>
        <div style="margin-top:14px;font-size:13px;line-height:1.8;">
            <div style="display:flex;justify-content:space-between;">
                <span>Tạm tính:</span><span>{format_vnd(order['subtotal'])}</span>
            </div>
            <div style="display:flex;justify-content:space-between;color:#078A85;font-weight:600;">
                <span>Ưu đãi Mua 2 Tặng 1:</span><span>-{format_vnd(order['discount'])}</span>
            </div>
            <div style="display:flex;justify-content:space-between;">
                <span>Phí giao hàng:</span><span>{format_vnd(order['shipping'])}</span>
            </div>
            <div style="display:flex;justify-content:space-between;font-size:16px;font-weight:700;
                        border-top:1.5px solid #2C1A15;padding-top:8px;margin-top:6px;">
                <span>TỔNG CỘNG:</span><span>{format_vnd(order['total'])}</span>
            </div>
        </div>
        <p style="text-align:center;font-size:11.5px;color:#8C6D62;margin:16px 0 0 0;">
            Cảm ơn bạn đã đồng hành cùng <strong>Mint.saigon</strong>
        </p>
    </div>
    """
