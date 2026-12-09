from base64 import b64encode
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent
STYLE = """
<style>
.mint-shell,.mint-shell *{box-sizing:border-box}
.mint-shell{--ink:#39251f;--sea:#81d8d0;color:var(--ink);font-family:Arial,sans-serif}
.mint-top{display:flex;align-items:center;justify-content:space-between;padding:18px 4%;gap:12px;border-bottom:1px solid #39251f38;background:#fbf6ed}
.mint-brand{display:flex;align-items:center;gap:10px;font:bold 26px Georgia,serif;letter-spacing:-1.5px}
.mint-brand img{width:76px;height:auto}
.mint-top nav{display:flex;gap:22px;align-items:center}
.mint-shell a{color:var(--ink)!important;text-decoration:none!important}
.mint-top nav a{font-size:14px;font-weight:600}
.mint-top nav a:hover,.mint-top nav a:focus-visible{text-decoration:underline!important}
.mint-hero{position:relative;isolation:isolate;overflow:hidden;display:grid;grid-template-columns:1fr 1fr;align-items:center;min-height:460px;gap:2%;background:#a9e6de;padding:5%}
.mint-hero:before{content:"";position:absolute;inset:0;pointer-events:none;z-index:-1;background:radial-gradient(ellipse at 85% 25%,#d8f4e9,transparent 58%)}
.mint-kicker{font-size:11px;font-weight:700;letter-spacing:2px;text-transform:uppercase}
.mint-shell .mint-title{color:var(--ink);font:normal clamp(54px,7vw,112px)/.98 Georgia,serif;letter-spacing:-.065em;margin:26px 0;padding:0}
.mint-title em{font-weight:normal}
.mint-shell .mint-button{display:inline-block;margin-top:4px;background:var(--ink);padding:13px 22px;border-radius:26px;color:#fff8e9!important;font-size:15px}
.mint-button:hover{background:#584034}
.mint-art{position:relative;padding:20% 0 10%}
.mint-art:before{content:"";position:absolute;inset:0 4%;z-index:-1;border-radius:50%;transform:rotate(-10deg);background:#fff1d8;border:1px solid #39251f33;box-shadow:7px 9px 0 #79bfb5}
.mint-art img{width:100%;display:block;transform:rotate(-4deg)}
.mint-rule{height:10px;background:repeating-linear-gradient(120deg,#432a23 0 9px,#a9e6de 9px 18px)}
@media(max-width:690px){.mint-top{flex-wrap:wrap}.mint-brand{font-size:23px}.mint-brand img{width:55px}.mint-top nav{gap:12px}.mint-hero{grid-template-columns:1fr;padding:32px 6%;gap:24px}.mint-art{width:88%;margin:auto;padding:12% 0 7%}.mint-shell .mint-title{font-size:clamp(50px,12vw,76px);margin:17px 0}}
@media(prefers-reduced-motion:no-preference){.mint-button{transition:background .18s}}

@media(min-width:900px){.mint-top{display:grid;grid-template-columns:1fr auto 1fr;padding-block:20px}.mint-top nav{grid-column:2}.mint-hero{min-height:clamp(480px,39vw,650px);grid-template-columns:46% 54%;align-items:end}.mint-art{align-self:center}.mint-kicker{position:absolute;top:28px;left:5%}}
</style>
"""


def load_logo():
    with Image.open(ROOT / "logo.png") as original:
        rgba = original.convert("RGBA")
    paper = Image.new("RGBA", rgba.size, "white")
    paper.alpha_composite(rgba)
    gray = ImageOps.grayscale(paper)
    ink = gray.point(lambda p: max(0, min(255, (248 - p) * 1.15)))
    bounds = gray.point(lambda p: 255 if p < 150 else 0).getbbox()
    logo = Image.new("RGBA", gray.size, "#39251f")
    logo.putalpha(ink)
    if bounds:
        logo = logo.crop(bounds)
    logo.thumbnail((1100, 500), Image.Resampling.LANCZOS)
    return logo


def hero(logo, vi):
    buffer = BytesIO()
    logo.save(buffer, format="PNG")
    src = "data:image/png;base64," + b64encode(buffer.getvalue()).decode()
    guide = "Cách đặt món" if vi else "How to order"
    headline = "Một chút mint.<br><em>Một ngụm cacao.</em>" if vi else "A little mint.<br><em>A sip of cacao.</em>"
    menu = "Xem menu" if vi else "View menu"
    return STYLE + f"""
<div class="mint-shell">
<header class="mint-top"><div class="mint-brand"><img src="{src}" alt="">Mint.saigon</div><nav aria-label="Menu"><a href="#mint-menu">Menu</a><a href="#mint-guide">{guide}</a></nav></header>
<section class="mint-hero"><div><div class="mint-kicker">Artisan cacao bar · Sài Gòn</div><h1 class="mint-title">{headline}</h1><a class="mint-button" href="#mint-menu">{menu} &nbsp;↓</a></div><div class="mint-art"><img src="{src}" alt="Mint.saigon · Sloth"></div></section>
<div class="mint-rule"></div></div>
"""


def main():
    import streamlit as st

    logo = load_logo()
    icon = Image.new("RGBA", (128, 128))
    small = logo.copy()
    small.thumbnail(icon.size, Image.Resampling.LANCZOS)
    icon.paste(small, ((128-small.width)//2, (128-small.height)//2))
    st.set_page_config(page_title="Mint.saigon | Artisan Cacao", page_icon=icon,
                       layout="wide", initial_sidebar_state="collapsed")

    project = (ROOT / "store_data.py").is_file()
    if project:
        from store_data import init_state, t
        init_state()
    st.session_state.setdefault("lang", "vi")
    lang = st.sidebar.selectbox("Ngôn ngữ / Language", ["vi", "en"],
        index=int(st.session_state.lang == "en"),
        format_func=lambda code: "Tiếng Việt" if code == "vi" else "English")
    st.session_state.lang = lang
    vi = lang == "vi"

    def preview_menu():
        st.caption("Khu vực hiển thị thực đơn của cửa hàng." if vi else "Your store menu appears here.")

    store_path = "pages/1_Storefront.py"
    store = st.Page(store_path if (ROOT / store_path).is_file() else preview_menu,
                    title=t("nav_store") if project else "Menu", icon="🛍️", default=True)
    pages = [store]
    if (ROOT / "pages/2_Admin.py").is_file():
        pages.append(st.Page("pages/2_Admin.py", title=t("nav_admin") if project else "Admin", icon="🔐"))
    page = st.navigation(pages)
    stylesheet = ROOT / "style.css"
    if stylesheet.is_file():
        st.markdown("<style>" + stylesheet.read_text(encoding="utf-8") + "</style>", unsafe_allow_html=True)
    if page.url_path == store.url_path:
        st.markdown(hero(logo, vi), unsafe_allow_html=True)
        st.markdown('<div id="mint-guide"></div>', unsafe_allow_html=True)
        with st.expander("Cách đặt món" if vi else "How to order"):
            st.write("Mở menu bên dưới, chọn món bạn thích rồi làm theo hướng dẫn của cửa hàng."
                     if vi else "Browse the menu below, choose your items and follow the store instructions.")
        st.markdown('<div id="mint-menu"></div>', unsafe_allow_html=True)
    page.run()


if __name__ == "__main__":
    main()
