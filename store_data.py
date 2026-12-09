import os
import base64
from datetime import datetime
import streamlit as st

# Bảng màu chủ đạo Tiffany & Choco
COLORS = {
    "tiffany": "#0ABAB5",
    "tiffany_light": "#81D8D0",
    "tiffany_bg": "#E6F8F7",
    "choco": "#3E2723",
    "choco_mid": "#5D4037",
    "cream": "#FBF8F6",
    "white": "#FFFFFF",
}

# Từ điển đa ngôn ngữ (Tiếng Việt / English)
TRANSLATIONS = {
    "vi": {
        "nav_store": "🛍️ Cửa hàng Mint.saigon",
        "nav_admin": "🔐 Quản trị Admin",
        "lang_label": "Ngôn ngữ / Language",
        "banner_badge": "ƯU ĐÃI ĐẶC BIỆT TẠI MINT.SAIGON",
        "banner_title": "MUA 2 TẶNG 1 — ÁP DỤNG TOÀN BỘ MENU CACAO!",
        "banner_sub": "Tự động miễn phí 1 ly có giá thấp nhất cho mỗi 3 ly trong giỏ hàng. Giao nhanh nội thành TP.HCM.",
        "menu_heading": "Menu Cacao Thủ Công",
        "add_to_cart": "+ Thêm vào giỏ",
        "out_of_stock": "Tạm hết món",
        "cart_heading": "Giỏ hàng & Thanh toán",
        "cart_empty": "Giỏ hàng đang trống. Hãy chọn món cacao yêu thích nhé!",
        "promo_applied": "🎉 Đã áp dụng khuyến mãi Mua 2 Tặng 1",
        "free_cups": "Số ly được tặng miễn phí",
        "delivery_method": "Hình thức nhận hàng",
        "delivery_ship": "🚚 Giao hàng tận nơi (TP.HCM)",
        "delivery_pickup": "🏪 Nhận tại quán Mint.saigon",
        "cust_name": "Tên khách hàng",
        "cust_phone": "Số điện thoại",
        "cust_address": "Địa chỉ giao hàng (Số nhà, đường, quận)",
        "cust_note": "Ghi chú (ít đường, nhiều đá...)",
        "payment_method": "Phương thức thanh toán",
        "pay_transfer": "🏦 Chuyển khoản ngân hàng (VietQR)",
        "pay_cod": "💵 Tiền mặt khi nhận hàng",
        "subtotal": "Tạm tính",
        "discount": "Khuyến mãi (Mua 2 Tặng 1)",
        "shipping_fee": "Phí giao hàng (Miễn phí đơn từ 150k)",
        "total": "Tổng thanh toán",
        "place_order": "✅ Đặt hàng & Xuất hóa đơn",
        "order_success": "Đặt hàng thành công! Mã đơn của bạn là:",
        "invoice_title": "HÓA ĐƠN BÁN HÀNG — MINT.SAIGON",
        "print_btn": "🖨️ In hóa đơn ngay",
        "download_btn": "⬇️ Tải hóa đơn (.html)",
        "qr_guide": "Quét mã VietQR bên dưới để chuyển khoản chính xác số tiền:",
        "admin_title": "Hệ thống Quản trị — Mint.saigon",
        "admin_login_prompt": "Nhập mã PIN quản trị viên (mặc định: mint2026)",
        "admin_login_btn": "Đăng nhập Admin",
        "admin_wrong_pin": "Sai mã PIN! Vui lòng thử lại.",
    },
    "en": {
        "nav_store": "🛍️ Mint.saigon Storefront",
        "nav_admin": "🔐 Admin Dashboard",
        "lang_label": "Language / Ngôn ngữ",
        "banner_badge": "EXCLUSIVE OFFER AT MINT.SAIGON",
        "banner_title": "BUY 2 GET 1 FREE — ALL ARTISAN CACAO DRINKS!",
        "banner_sub": "Automatically get 1 lowest-priced drink free for every 3 cups in your cart. Fast delivery in HCMC.",
        "menu_heading": "Artisan Cacao Menu",
        "add_to_cart": "+ Add to Cart",
        "out_of_stock": "Sold Out",
        "cart_heading": "Your Cart & Checkout",
        "cart_empty": "Your cart is empty. Pick your favorite cacao drink!",
        "promo_applied": "🎉 Buy 2 Get 1 Free Promo Applied",
        "free_cups": "Complimentary cups",
        "delivery_method": "Delivery Option",
        "delivery_ship": "🚚 Doorstep Delivery (HCMC)",
        "delivery_pickup": "🏪 Store Pickup at Mint.saigon",
        "cust_name": "Customer Name",
        "cust_phone": "Phone Number",
        "cust_address": "Delivery Address (Street, District)",
        "cust_note": "Order Note (less sugar, extra ice...)",
        "payment_method": "Payment Method",
        "pay_transfer": "🏦 Bank Transfer (VietQR)",
        "pay_cod": "💵 Cash on Delivery / Pickup",
        "subtotal": "Subtotal",
        "discount": "Promo Discount (Buy 2 Get 1)",
        "shipping_fee": "Delivery Fee (Free over 150k)",
        "total": "Grand Total",
        "place_order": "✅ Place Order & Generate Invoice",
        "order_success": "Order confirmed! Your Order ID is:",
        "invoice_title": "SALES INVOICE — MINT.SAIGON",
        "print_btn": "🖨️ Print Invoice Now",
        "download_btn": "⬇️ Download Invoice (.html)",
        "qr_guide": "Scan the VietQR code below to transfer the exact amount:",
        "admin_title": "Admin Management — Mint.saigon",
        "admin_login_prompt": "Enter Admin PIN (default: mint2026)",
        "admin_login_btn": "Login as Admin",
        "admin_wrong_pin": "Incorrect PIN! Please try again.",
    },
}

DEFAULT_MENU = [
    {
        "id": "cacao_mint",
        "name": "Cacao Mint",
        "price": 48000,
        "desc_vi": "Cacao nguyên chất hòa quyện cùng sốt bạc hà tươi mát lạnh đặc trưng Mint.saigon.",
        "desc_en": "Rich dark cacao blended with refreshing fresh mint infusion — Mint.saigon signature.",
        "image": "images/cacao_mint.png",
        "tag": "Best Seller",
        "available": True,
    },
    {
        "id": "cacao_biscoff",
        "name": "Cacao Biscoff",
        "price": 55000,
        "desc_vi": "Cacao sữa béo mịn kết hợp sốt caramel Biscoff và vụn bánh quy Lotus giòn rụm.",
        "desc_en": "Velvety milk cacao swirled with caramelized Biscoff spread and crunchy Lotus crumbs.",
        "image": "images/cacao_biscoff.png",
        "tag": "Signature",
        "available": True,
    },
    {
        "id": "tiramisu_cacao",
        "name": "Tiramisu Cacao",
        "price": 58000,
        "desc_vi": "Lớp kem phô mai mascarpone sánh mịn phủ bột cacao đắng nhẹ và bánh ladyfinger.",
        "desc_en": "Creamy mascarpone cheese foam dusted with dark cocoa powder and ladyfinger biscuit.",
        "image": "images/tiramisu_cacao.png",
        "tag": "Must Try",
        "available": True,
    },
    {
        "id": "cacao_dua",
        "name": "Cacao Dừa",
        "price": 49000,
        "desc_vi": "Cacao đậm đặc rót trên nền sữa dừa Bến Tre béo thơm, phủ dừa nướng giòn.",
        "desc_en": "Thick artisan cacao poured over creamy coconut milk, topped with toasted coconut flakes.",
        "image": "images/cacao_dua.png",
        "tag": "Local Fav",
        "available": True,
    },
    {
        "id": "cacao_banana",
        "name": "Cacao Banana",
        "price": 45000,
        "desc_vi": "Sinh tố chuối chín tự nhiên xay mịn cùng cacao nguyên chất thơm lừng.",
        "desc_en": "Ripe tropical banana blended smoothly with rich dark cacao.",
        "image": "images/cacao_banana.png",
        "tag": "Fruity",
        "available": True,
    },
    {
        "id": "milk_cacao",
        "name": "Milk Cacao",
        "price": 42000,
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
        "desc_vi": "Nhân đôi lượng cacao nguyên chất cho tín đồ yêu vị đắng thanh đậm đà.",
        "desc_en": "Double shot of pure roasted cacao for bold chocolate lovers.",
        "image": "images/dou_cacao.png",
        "tag": "Rich",
        "available": True,
    },
    {
        "id": "triple_cacao",
        "name": "Triple Cacao",
        "price": 56000,
        "desc_vi": "Ba tầng trải nghiệm: cốt cacao đặc, sữa cacao và vụn socola đen nguyên hạt.",
        "desc_en": "Triple cacao intensity: dense cocoa shot, chocolate milk, and dark nibs.",
        "image": "images/triple_cacao.png",
        "tag": "Extra Dark",
        "available": True,
    },
    {
        "id": "cacao_oreo",
        "name": "Cacao Oreo",
        "price": 50000,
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
        "desc_vi": "Cacao đậm vị phủ lớp kem phô mai mặn béo đặc trưng tan ngay đầu lưỡi.",
        "desc_en": "Bold iced cacao crowned with savory-sweet whipped cheese foam.",
        "image": "images/cacao_cheese_foam.png",
        "tag": "Popular",
        "available": True,
    },
]


def init_state():
    """Khởi tạo dữ liệu trong session_state."""
    os.makedirs("images", exist_ok=True)
    if "lang" not in st.session_state:
        st.session_state.lang = "vi"
    if "menu" not in st.session_state:
        st.session_state.menu = [item.copy() for item in DEFAULT_MENU]
    if "cart" not in st.session_state:
        st.session_state.cart = {}  # {item_id: qty}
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
            "bank_id": "MB",              # Mã ngân hàng VietQR (VD: MB, VCB, TCB, ACB)
            "account_no": "9991183939999", # Số tài khoản cửa hàng
            "account_name": "MINT SAIGON CACAO",
        }
    if "admin_authenticated" not in st.session_state:
        st.session_state.admin_authenticated = False
    if "last_invoice" not in st.session_state:
        st.session_state.last_invoice = None


def t(key: str) -> str:
    return TRANSLATIONS[st.session_state.lang].get(key, key)


def format_vnd(amount: int) -> str:
    return f"{amount:,.0f}đ".replace(",", ".")


def get_drink_image_uri(image_path: str, drink_name: str) -> str:
    """Trả về ảnh thật nếu có trong thư mục images/, ngược lại tạo ảnh SVG tone Tiffany - Choco."""
    if image_path and os.path.exists(image_path):
        with open(image_path, "rb") as f:
            encoded = base64.b64encode(f.read()).decode("utf-8")
        ext = os.path.splitext(image_path)[1].lower().replace(".", "") or "png"
        return f"data:image/{ext};base64,{encoded}"

    svg = f"""
    <svg xmlns="http://www.w3.org/2000/svg" width="400" height="300" viewBox="0 0 400 300">
      <defs>
        <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#81D8D0"/>
          <stop offset="100%" stop-color="#0ABAB5"/>
        </linearGradient>
      </defs>
      <rect width="400" height="300" fill="url(#bg)"/>
      <circle cx="200" cy="135" r="78" fill="#3E2723"/>
      <circle cx="200" cy="135" r="64" fill="#5D4037"/>
      <path d="M155 120 Q200 95 245 120 Q235 165 200 172 Q165 165 155 120 Z" fill="#FBF8F6"/>
      <text x="200" y="245" font-family="sans-serif" font-size="20" font-weight="bold"
            fill="#3E2723" text-anchor="middle">{drink_name}</text>
      <text x="200" y="270" font-family="sans-serif" font-size="13"
            fill="#FFFFFF" text-anchor="middle">Mint.saigon Artisan Cacao</text>
    </svg>
    """.strip()
    return f"data:image/svg+xml;base64,{base64.b64encode(svg.encode('utf-8')).decode('utf-8')}"


def calculate_cart_totals():
    """Tính tiền giỏ hàng và tự động áp dụng khuyến mãi Mua 2 Tặng 1."""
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
    # Tặng miễn phí các ly có đơn giá thấp nhất trong giỏ
    discount = sum(sorted(unit_prices)[:free_cups]) if free_cups > 0 else 0

    return {
        "line_items": line_items,
        "total_cups": total_cups,
        "free_cups": free_cups,
        "subtotal": subtotal,
        "discount": discount,
    }


def render_invoice_html(order: dict) -> str:
    """Tạo mã HTML hóa đơn chuẩn in ấn."""
    rows_html = ""
    for it in order["items"]:
        rows_html += f"""
        <tr>
            <td style="padding:6px 0;border-bottom:1px dashed #ccc;">{it['name']}</td>
            <td style="padding:6px 0;text-align:center;border-bottom:1px dashed #ccc;">{it['qty']}</td>
            <td style="padding:6px 0;text-align:right;border-bottom:1px dashed #ccc;">{format_vnd(it['price'] * it['qty'])}</td>
        </tr>
        """

    return f"""
    <div id="mint-invoice" style="max-width:420px;margin:0 auto;padding:20px;border:2px solid #0ABAB5;
         border-radius:14px;background:#FFFFFF;color:#3E2723;font-family:'Segoe UI',sans-serif;">
        <div style="text-align:center;border-bottom:2px solid #3E2723;padding-bottom:10px;">
            <h2 style="margin:0;color:#0ABAB5;letter-spacing:1px;">MINT.SAIGON</h2>
            <p style="margin:2px 0;font-size:12px;color:#5D4037;">Artisan Cacao &amp; Chocolate Bar • TP. Hồ Chí Minh</p>
            <h4 style="margin:8px 0 0 0;color:#3E2723;">HÓA ĐƠN THANH TOÁN</h4>
        </div>
        <div style="font-size:13px;margin:12px 0;line-height:1.6;">
            <div><strong>Mã đơn:</strong> {order['order_id']}</div>
            <div><strong>Thời gian:</strong> {order['created_at']}</div>
            <div><strong>Khách hàng:</strong> {order['customer']} ({order['phone']})</div>
            <div><strong>Hình thức:</strong> {order['delivery_type']}</div>
            <div><strong>Địa chỉ:</strong> {order['address']}</div>
            <div><strong>Thanh toán:</strong> {order['payment']}</div>
        </div>
        <table style="width:100%;border-collapse:collapse;font-size:13px;margin-top:8px;">
            <thead>
                <tr style="border-bottom:2px solid #0ABAB5;color:#3E2723;">
                    <th style="text-align:left;padding-bottom:6px;">Món</th>
                    <th style="text-align:center;padding-bottom:6px;">SL</th>
                    <th style="text-align:right;padding-bottom:6px;">Thành tiền</th>
                </tr>
            </thead>
            <tbody>{rows_html}</tbody>
        </table>
        <div style="margin-top:12px;font-size:13px;line-height:1.8;">
            <div style="display:flex;justify-content:space-between;">
                <span>Tạm tính:</span><span>{format_vnd(order['subtotal'])}</span>
            </div>
            <div style="display:flex;justify-content:space-between;color:#0ABAB5;font-weight:600;">
                <span>Ưu đãi Mua 2 Tặng 1:</span><span>-{format_vnd(order['discount'])}</span>
            </div>
            <div style="display:flex;justify-content:space-between;">
                <span>Phí giao hàng:</span><span>{format_vnd(order['shipping'])}</span>
            </div>
            <div style="display:flex;justify-content:space-between;font-size:16px;font-weight:bold;
                        border-top:2px solid #3E2723;padding-top:6px;margin-top:6px;">
                <span>TỔNG CỘNG:</span><span style="color:#3E2723;">{format_vnd(order['total'])}</span>
            </div>
        </div>
        <p style="text-align:center;font-size:12px;color:#5D4037;margin-top:16px;">
            Cảm ơn bạn đã thưởng thức cacao tại <strong>Mint.saigon</strong>! 🤎🩵
        </p>
    </div>
    """
