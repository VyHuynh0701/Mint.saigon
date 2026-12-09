import base64
from pathlib import Path
import streamlit as st

COLORS = dict(tiffany="#0ABAB5", tiffany_dark="#078A85", tiffany_light="#81D8D0",
              tiffany_soft="#E8F6F5", choco="#2C1A15", choco_mid="#5A3E36",
              choco_light="#8C6D62", cream="#FAF7F2", card_bg="#FFFFFF",
              border="rgba(44, 26, 21, 0.08)")

# key | Vietnamese | English
_LABELS = """
nav_store|Cửa hàng Mint.saigon|Mint.saigon Storefront
nav_admin|Quản trị Admin|Admin Dashboard
lang_label|Ngôn ngữ / Language|Language / Ngôn ngữ
banner_badge|SIGNATURE OFFER • MINT.SAIGON|SIGNATURE OFFER • MINT.SAIGON
banner_title|Mua 2 Tặng 1 — Trọn Vị Cacao Thủ Công|Buy 2 Get 1 Free — Artisan Cacao Menu
banner_sub|Tự động miễn phí 1 ly có giá thấp nhất cho mỗi 3 ly trong giỏ. Giao nhanh nội thành TP.HCM.|Complimentary lowest-priced drink for every 3 cups in your bag. Express delivery across HCMC.
menu_heading|Thực Đơn Cacao|Artisan Cacao Menu
menu_sub|Pha chế thủ công từ hạt cacao tuyển chọn & nguyên liệu tươi mỗi ngày|Handcrafted daily with single-origin Vietnamese cacao & fresh toppings
filter_all|Tất cả (10)|All Drinks (10)
filter_sig|Signature & Best Seller|Signature & Best Seller
filter_rich|Đậm vị Cacao|Rich Cacao
filter_cream|Kem & Bánh|Cream & Biscuit
add_to_cart|Thêm vào giỏ|Add to Bag
out_of_stock|Tạm hết món|Sold Out
cart_heading|Giỏ Hàng & Thanh Toán|Your Bag & Checkout
cart_empty|Giỏ hàng của bạn đang trống|Your bag is currently empty
cart_empty_title|Giỏ hàng của bạn đang trống|Your bag is currently empty
cart_empty_sub|Hãy chọn một ly cacao mát lạnh bên trái để bắt đầu thưởng thức nhé.|Select a handcrafted cacao drink from the menu to get started.
promo_applied|Đã áp dụng ưu đãi Mua 2 Tặng 1|Buy 2 Get 1 Free Applied
free_cups|Số ly được tặng|Complimentary cups
delivery_method|Hình thức nhận hàng|Delivery Option
delivery_ship|Giao hàng tận nơi (TP.HCM)|Doorstep Delivery (HCMC)
delivery_pickup|Nhận tại quán Mint.saigon|Store Pickup at Mint.saigon
cust_name|Tên khách hàng|Full Name
cust_phone|Số điện thoại|Phone Number
cust_address|Địa chỉ giao hàng|Delivery Address
cust_note|Ghi chú pha chế (ít ngọt, nhiều đá...)|Barista Note (less sweet, extra ice...)
payment_method|Phương thức thanh toán|Payment Method
pay_transfer|Chuyển khoản ngân hàng (VietQR)|Bank Transfer (VietQR)
pay_cod|Tiền mặt khi nhận hàng|Cash on Delivery / Pickup
subtotal|Tạm tính|Subtotal
discount|Ưu đãi Mua 2 Tặng 1|Buy 2 Get 1 Discount
shipping_fee|Phí giao hàng (Freeship đơn từ 150k)|Delivery Fee (Free over 150k)
total|Tổng thanh toán|Total Amount
place_order|Xác nhận đặt hàng & Xuất hóa đơn|Place Order & Generate Invoice
order_success|Đặt hàng thành công! Mã đơn:|Order confirmed! Order ID:
print_btn|🖨️ In hóa đơn|🖨️ Print Invoice
download_btn|⬇️ Tải hóa đơn (.html)|⬇️ Download Invoice (.html)
qr_guide|Quét mã VietQR để thanh toán chính xác:|Scan VietQR to transfer exact amount:
admin_title|Quản Trị Cửa Hàng — Mint.saigon|Store Management — Mint.saigon
admin_login_prompt|Nhập mã PIN quản trị viên (mặc định: mint2026)|Enter Admin PIN (default: mint2026)
admin_login_btn|Mở bảng điều khiển|Unlock Dashboard
admin_wrong_pin|Mã PIN chưa chính xác.|Incorrect PIN.
"""
TRANSLATIONS = {"vi": {}, "en": {}}
for row in _LABELS.strip().splitlines():
    key, vi, en = row.split("|")
    TRANSLATIONS["vi"][key] = vi
    TRANSLATIONS["en"][key] = en

_PRODUCTS = [
    ("cacao_mint","Cacao Mint",48000,"sig","Best Seller","Cacao nguyên chất hòa quyện sốt bạc hà tươi mát lạnh đặc trưng Mint.saigon.","Rich dark cacao swirled with refreshing fresh mint infusion."),
    ("cacao_biscoff","Cacao Biscoff",55000,"cream","Signature","Cacao sữa béo mịn kết hợp sốt caramel Biscoff và bánh quy Lotus giòn rụm.","Velvety milk cacao with caramelized Biscoff drizzle and Lotus biscuit."),
    ("tiramisu_cacao","Tiramisu Cacao",58000,"cream","Must Try","Kem phô mai mascarpone sánh mịn phủ bột cacao đắng nhẹ và bánh ladyfinger.","Mascarpone cheese foam dusted with dark cocoa powder and ladyfinger."),
    ("cacao_dua","Cacao Dừa",49000,"sig","Local Fav","Cacao đậm đặc rót trên nền sữa dừa Bến Tre béo thơm, phủ dừa nướng giòn.","Thick cacao layered over creamy coconut milk with toasted coconut flakes."),
    ("cacao_banana","Cacao Banana",45000,"sig","Fruity","Chuối chín tự nhiên xay mịn cùng cacao nguyên chất thơm lừng, ngọt dịu.","Ripe tropical banana blended smoothly with single-origin dark cacao."),
    ("milk_cacao","Milk Cacao",42000,"rich","Classic","Cacao truyền thống pha cùng sữa tươi thanh trùng chuẩn vị cân bằng.","Classic house cacao balanced with fresh pasteurized milk."),
    ("dou_cacao","Dou Cacao",49000,"rich","Double Shot","Nhân đôi lượng cacao nguyên chất cho tín đồ yêu vị đắng thanh đậm đà.","Double shot of pure roasted cacao for bold chocolate lovers."),
    ("triple_cacao","Triple Cacao",56000,"rich","Extra Dark","Ba tầng trải nghiệm: cốt cacao đặc, sữa cacao và vụn socola đen nguyên hạt.","Triple intensity: dense cocoa shot, chocolate milk & dark cacao nibs."),
    ("cacao_oreo","Cacao Oreo",50000,"cream","Crunchy","Cacao đá xay kết hợp bánh quy Oreo giòn tan và lớp kem sữa mịn màng.","Iced cacao topped with crushed Oreo cookies and sweet cream."),
    ("cacao_cheese_foam","Cacao Cheese Foam",52000,"cream","Popular","Cacao đậm vị phủ lớp kem phô mai mặn béo đặc trưng tan ngay đầu lưỡi.","Bold iced cacao crowned with savory-sweet whipped cheese foam."),
]
DEFAULT_MENU = [
    dict(id=i, name=n, price=p, category=c, tag=tag, desc_vi=vi, desc_en=en,
         image=f"images/{i}.png", available=True)
    for i,n,p,c,tag,vi,en in _PRODUCTS
]


def init_state():
    Path("images").mkdir(exist_ok=True)
    defaults = dict(lang="vi", menu=[item.copy() for item in DEFAULT_MENU], cart={},
                    promo_active=True, admin_authenticated=False, last_invoice=None,
                    bank_info=dict(bank_id="MB", account_no="9991183939999", account_name="MINT SAIGON CACAO"),
                    orders=[dict(order_id="MINT-1001", created_at="10/12/2026 09:15", customer="Nguyễn Minh Anh",
                                 phone="0909 123 456", delivery_type="Giao hàng tận nơi", address="120 Nguyễn Huệ, Quận 1, TP.HCM",
                                 payment="Chuyển khoản (VietQR)", items=[dict(name="Cacao Mint",qty=2,price=48000),
                                 dict(name="Cacao Dừa",qty=1,price=49000)], subtotal=145000,discount=48000,
                                 shipping=20000,total=117000,status="Hoàn thành")])
    for key, value in defaults.items():
        st.session_state.setdefault(key, value)


def t(key):
    return TRANSLATIONS[st.session_state.lang].get(key, key)
