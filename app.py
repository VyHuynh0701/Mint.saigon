"""MINT-V3.2 | Mint.saigon | Artisan Cacao. Start with streamlit run app.py."""
import base64
import json
import logging
import os
from base64 import b64decode, b64encode
from datetime import datetime
from html import escape
from io import BytesIO
from urllib.parse import urlencode
from uuid import uuid4

import streamlit as st
import streamlit.components.v1 as components
from PIL import Image, ImageOps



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
