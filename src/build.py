# -*- coding: utf-8 -*-
"""Builds the bilingual (English default + Hindi) Vedika Edit site into ./out.
Home-page CSS and the hero SVG are taken from home_source.html; text comes from i18n_*.py."""
import re
import html, json, os, shutil, sys, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
SITE_URL = os.environ.get("SITE_URL", "https://onlinelaoweb-cpu.github.io/vedikaedit").rstrip("/")
import datetime
TODAY = datetime.date.today().isoformat()
sys.path.insert(0, HERE)
from i18n_ui import UI, HOME, ABOUT, PRIVACY, REGIONAL, DEVA, CAT_Q  # noqa: E402
from i18n_guides import GUIDES  # noqa: E402
from i18n_guides2 import GUIDES2, CONTACT  # noqa: E402
from i18n_guides3 import GUIDES3  # noqa: E402
from i18n_guides4 import GUIDES4  # noqa: E402
GUIDES = GUIDES + GUIDES2 + GUIDES3 + GUIDES4

if os.path.isdir(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT)

LANGS = ["en", "hi"]
esc = lambda s: html.escape(s, quote=False)
escq = lambda s: html.escape(s, quote=True)
by_slug = {g["slug"]: g for g in GUIDES}


def rupee(n):
    if n >= 1000:
        head, tail = str(n)[:-3], str(n)[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:])
            head = head[:-2]
        if head:
            parts.insert(0, head)
        return "₹" + ",".join(parts + [tail])
    return "₹" + str(n)


from collection import COLLECTION, LISTS
import budget_shop as BS
import shop_look as SL
from articles import ARTICLES
from photo_desc import PHOTO_DESC, photo_alt


def og_for(name):
    if not name:
        return None  # product without a matching photo: site-wide og-image.png
    """1200x630 share image (og:image) made from one of our photos; returns its path, e.g. photos/og/hero1.jpg.
    Portrait photos are shown whole on a blurred copy of themselves, so the outfit is not cut off.
    The file is kept in assets/photos/og/ and only made again when the photo is newer than it."""
    from PIL import Image, ImageFilter, ImageEnhance
    src = os.path.join(HERE, "assets", "photos", name + ".webp")
    dst_dir = os.path.join(HERE, "assets", "photos", "og")
    dst = os.path.join(dst_dir, name + ".jpg")
    if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
        os.makedirs(dst_dir, exist_ok=True)
        W, H = 1200, 630
        with Image.open(src) as im:
            im = im.convert("RGB")
            w, h = im.size
            def cover(img):
                sc = max(W / img.width, H / img.height)
                img = img.resize((round(img.width * sc), round(img.height * sc)), Image.LANCZOS)
                x, y = (img.width - W) // 2, int((img.height - H) * 0.3)
                return img.crop((x, y, x + W, y + H))
            if w / h >= 1.3:
                card = cover(im)
            else:
                card = ImageEnhance.Brightness(cover(im).filter(ImageFilter.GaussianBlur(28))).enhance(0.55)
                sc = H / h
                fg = im.resize((round(w * sc), H), Image.LANCZOS)
                card.paste(fg, ((W - fg.width) // 2, 0))
            card.save(dst, "JPEG", quality=82, optimize=True, progressive=True)
    return f"photos/og/{name}.jpg"
HERO_W = (480, 720, 960)
HERO_POS = {"cat-kurti": 0.78, "hero2": 0.78, "cat-dress": 0.62, "u-couple-red-gold-river": 0.72}  # same as the object-position overrides in PHOTO_CSS  # widths made for page-top photos (the article column is at most 720 CSS px wide)
def hero_file(name, w, aspect=0.85, pos=None, q=72):
    """Smaller, cropped copy of a photo for the top of a page; returns (path, width, height).
    The .gphoto box is at most 360px tall, so a tall portrait never shows more than about w/0.85 of its height:
    the copy is cut to that aspect at the same object-position (pos), so what readers see stays the same.
    Kept in assets/photos/hero/ and only made again when the photo is newer than it."""
    from PIL import Image
    if pos is None:
        pos = HERO_POS.get(name, 0.25)
    src = os.path.join(HERE, "assets", "photos", name + ".webp")
    dst_dir = os.path.join(HERE, "assets", "photos", "hero")
    with Image.open(src) as im0:
        ow, oh = im0.size
    w = min(w, ow)
    ch = min(oh, round(ow / aspect))
    h = round(ch * w / ow)
    dst = os.path.join(dst_dir, f"{name}-{w}.webp")
    if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
        os.makedirs(dst_dir, exist_ok=True)
        with Image.open(src) as im:
            im = im.convert("RGB")
            top = round((oh - ch) * pos)
            im = im.crop((0, top, ow, top + ch)).resize((w, h), Image.LANCZOS)
            im.save(dst, "WEBP", quality=q, method=6)
    return f"photos/hero/{name}-{w}.webp", w, h
def hero_img(name, alt="", lang=None, eager=True):
    """Page-top photo (articles, guides): small files with srcset, width/height set, alt from photo_desc.py."""
    if lang:
        alt = photo_alt(name, lang)
    files = {}
    for w in HERO_W:
        p, fw, fh = hero_file(name, w)
        files[fw] = (p, fh)
    ws = sorted(files)
    big = ws[-1]
    srcset = ", ".join(f"{files[w][0]} {w}w" for w in ws)
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    if name in HERO_POS:  # keep the crop identical to the full photo with its object-position override
        load += f' style="object-position: 50% {round(HERO_POS[name] * 100)}%"'
    return (f'<img src="{files[ws[1] if len(ws) > 1 else big][0]}" srcset="{srcset}" sizes="(max-width: 760px) calc(100vw - 32px), 720px" '
            f'width="{big}" height="{files[big][1]}" alt="{escq(alt)}" {load}>')
CAT_SLUGS = ["kurti","saree","coord","dress","jhumka","bag","jutti","jacket"]


def fname(lang, kind, slug=None):
    pre = "" if lang == "en" else "hi-"
    if kind == "home":
        return "index.html" if lang == "en" else "hi.html"
    if kind == "guide":
        return f"{pre}{slug}.html"
    if kind == "article":
        return f"{pre}blog-{slug}.html"
    if kind == "product":
        return f"{pre}p-{slug}.html"
    if kind == "list":
        return f"{pre}picks-{slug}.html"
    return f"{pre}{kind}.html"  # about / privacy


def seo_head(lang, kind, slug, title, desc, crumb=None, og_img=None):
    """Canonical, hreflang, Open Graph, Twitter and JSON-LD tags. Skipped if SITE_URL is still a placeholder."""
    if "YOURDOMAIN" in SITE_URL:
        return ""
    en_f, hi_f = fname("en", kind, slug), fname("hi", kind, slug)
    def url(f):
        return SITE_URL + "/" if f == "index.html" else f"{SITE_URL}/{f}"
    me, en_u, hi_u = url(fname(lang, kind, slug)), url(en_f), url(hi_f)
    loc, alt = ("en_IN", "hi_IN") if lang == "en" else ("hi_IN", "en_IN")
    img = f"{SITE_URL}/{og_img}" if og_img else f"{SITE_URL}/og-image.png"  # og_img: 1200x630 file path, e.g. photos/x-og.jpg
    h = (f'<link rel="canonical" href="{escq(me)}">\n'
         f'<link rel="alternate" hreflang="en" href="{escq(en_u)}">\n'
         f'<link rel="alternate" hreflang="hi" href="{escq(hi_u)}">\n'
         f'<link rel="alternate" hreflang="x-default" href="{escq(en_u)}">\n'
         f'<meta property="og:site_name" content="The Vedika Edit">\n'
         f'<meta property="og:type" content="{"website" if kind == "home" else "article"}">\n'
         f'<meta property="og:title" content="{escq(title)}">\n'
         f'<meta property="og:description" content="{escq(desc)}">\n'
         f'<meta property="og:url" content="{escq(me)}">\n'
         f'<meta property="og:locale" content="{loc}">\n'
         f'<meta property="og:locale:alternate" content="{alt}">\n'
         f'<meta property="og:image" content="{escq(img)}">\n'
         f'<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
         f'<meta name="twitter:card" content="summary_large_image">\n'
         f'<meta name="twitter:title" content="{escq(title)}">\n'
         f'<meta name="twitter:description" content="{escq(desc)}">\n'
         f'<meta name="twitter:image" content="{escq(img)}">\n')
    if kind == "home":
        ld = {"@context": "https://schema.org", "@type": "WebSite", "name": "The Vedika Edit", "url": me, "inLanguage": "en-IN" if lang == "en" else "hi"}
    else:
        ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "The Vedika Edit", "item": url(fname(lang, "home"))},
            {"@type": "ListItem", "position": 2, "name": title, "item": me}]}
    h += '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>\n"
    return h


def rep(s, old, new):
    assert s.count(old) == 1, ("expected exactly one match", old[:70], s.count(old))
    return s.replace(old, new)


# ---------------------------------------------------------------- shared CSS
FONT_BODY = '"Hanken Grotesk", "Noto Sans Devanagari", "Segoe UI", system-ui, sans-serif'
FONT_DISPLAY = '"Bodoni Moda", "Tiro Devanagari Hindi", "Noto Serif Devanagari", "Didot", "Times New Roman", serif'

TOKENS = """
  :root {
    --bg: #FAF5F7; --surface: #FFFFFF; --ink: #1F0F1D; --muted: #6E5B69; --line: #EADCE3;
    --accent: #B0125B; --hero-bg: #3A0F3B; --hero-bg-2: #5A1A55; --hero-fg: #FFF7FA; --hero-muted: #D9BFD0;
    --gold: #E2B04A; --gold-line: rgba(226, 176, 74, 0.55); --shadow: rgba(58, 15, 59, 0.28);
    --font-display: %s;
    --font-body: %s;
    --font-deva: "Tiro Devanagari Hindi", "Noto Serif Devanagari", serif;
  }
  @media (prefers-color-scheme: dark) {
    :root:not([data-theme="light"]) {
      --bg: #140B13; --surface: #211420; --ink: #F6ECF2; --muted: #B9A5B3; --line: #3A2B38;
      --accent: #FF6FA8; --hero-bg: #2A0B2B; --hero-bg-2: #45143F; --shadow: rgba(0, 0, 0, 0.55);
      color-scheme: dark;
    }
  }
  :root[data-theme="dark"] {
    --bg: #140B13; --surface: #211420; --ink: #F6ECF2; --muted: #B9A5B3; --line: #3A2B38;
    --accent: #FF6FA8; --hero-bg: #2A0B2B; --hero-bg-2: #45143F; --shadow: rgba(0, 0, 0, 0.55);
    color-scheme: dark;
  }
""" % (FONT_DISPLAY, FONT_BODY)

LANG_CSS = """
  /* language switcher */
  .top { align-items: center; }
  .top-right { display: flex; align-items: center; gap: 12px 22px; flex-wrap: wrap; margin-left: auto; }
  .top-right nav { display: flex; flex-wrap: wrap; gap: 6px 20px; }
  details.lang { position: relative; border: 0; padding: 0; font-size: 0.9rem; margin-left: auto; }
  details.lang:last-of-type { border: 0; }
  .lang summary { list-style: none; cursor: pointer; display: inline-flex; align-items: center; gap: 8px; padding: 6px 14px;
    border: 1.5px solid var(--gold-line); border-radius: 999px; color: var(--hero-fg); font-weight: 500; }
  .lang summary::-webkit-details-marker { display: none; }
  .lang summary::after { content: ""; width: 7px; height: 7px; border-right: 2px solid var(--gold); border-bottom: 2px solid var(--gold); transform: rotate(45deg) translateY(-2px); }
  .lang summary:hover, .lang[open] summary { border-color: var(--gold); background: rgba(226, 176, 74, 0.12); }
  .lang-menu { position: absolute; right: 0; top: calc(100% + 8px); z-index: 30; width: 250px; max-height: 70vh; overflow-y: auto;
    background: var(--surface); color: var(--ink); border: 1px solid var(--line); border-top: 3px solid var(--gold); border-radius: 6px;
    box-shadow: 0 24px 44px -24px var(--shadow); padding: 8px; display: flex; flex-direction: column; }
  .lang-menu a { display: flex; justify-content: space-between; align-items: baseline; gap: 10px; padding: 9px 10px; border-radius: 4px; text-decoration: none; color: var(--ink); }
  .lang-menu a small { color: var(--muted); font-size: 0.75rem; }
  .lang-menu a:hover { background: var(--bg); color: var(--accent); }
  .lang-menu a[aria-current="true"] { font-weight: 600; background: var(--bg); }
  .lang-menu a.off { opacity: 0.6; }
  .lang-sep { margin: 8px 0 2px; padding: 10px 10px 4px; border-top: 1px solid var(--line); font-size: 0.72rem; color: var(--muted); }
  .lang-hint { margin: 4px 10px 6px; font-size: 0.78rem; color: var(--accent); }
  @media (max-width: 640px) { .top-right { width: 100%; justify-content: space-between; } }

  /* header stays on screen while scrolling */
  .site-head { position: sticky; top: 0; z-index: 40; background: var(--hero-bg); color: var(--hero-fg);
    padding-block: max(10px, env(safe-area-inset-top, 0px)) 10px; border-bottom: 1px solid var(--gold-line); }
  .site-head .top { padding-bottom: 0; align-items: center; }
  html { scroll-padding-top: 96px; }
  @media (max-width: 640px) {
    .site-head .top { row-gap: 8px; column-gap: 10px; }
    .site-head .brand { font-size: 1.2rem; gap: 8px; }
    .site-head .brand-mark { height: 30px; }
    .site-head .lang summary { padding: 4px 11px; }
    .site-head .top-right { display: contents; }
    .site-head details.lang { order: 2; margin-left: auto; }
    .site-head .top nav { order: 3; width: 100%; flex-wrap: nowrap; gap: 18px; overflow-x: auto; white-space: nowrap; scrollbar-width: none; }
    .site-head .top nav::-webkit-scrollbar { display: none; }
    .site-head nav a[href="#shop"], .site-head nav a[href="#notes"] { display: none; }
    html { scroll-padding-top: 116px; }
  }
  @media (max-height: 460px) { .site-head { position: static; } html { scroll-padding-top: 0; } }
"""

HI_CSS = """
  /* Hindi: Devanagari needs more line-height, no letter-spacing, and Tiro has a single weight */
  :root:lang(hi) body { line-height: 1.8; }
  :root:lang(hi) h1, :root:lang(hi) h2, :root:lang(hi) h3 { font-weight: 400; line-height: 1.3; letter-spacing: 0; }
  :root:lang(hi) h1 { max-width: 17ch; }
  :root:lang(hi) h1 em { font-style: normal; }
  :root:lang(hi) .label, :root:lang(hi) .glabel { letter-spacing: 0; text-transform: none; font-size: 0.85rem; }
  :root:lang(hi) .tbl tfoot td { font-weight: 400; }
  :root:lang(hi) .tag b, :root:lang(hi) .cap, :root:lang(hi) .total strong { font-weight: 700; }
  :root:lang(hi) .deva-line.alt { font-family: var(--font-display); font-style: italic; letter-spacing: 0.02em; }
"""

HI_GUIDE_CSS = "  :root:lang(hi) h1 { max-width: 24ch; font-size: clamp(1.8rem, 5.6vw, 3rem); }\n"


PHOTO_OF = {
 "wedding-kurta-set-under-2000":"u-pink-kurta-set","college-kurti-under-500":"g-redkurti","office-wear-under-4000":"u-black-pant-suit",
 "winter-layering-shrug-guide":"u-knit-sweater","how-to-choose-jhumkas":"cat-jhumka","saree-under-1000":"cat-saree",
 "ethnic-wear-footwear-jutti-sandals":"u-cream-beaded-jutti","online-fashion-shopping-mistakes":"g-shopping",
 "co-ord-set-styling":"cat-coord","festive-look-under-1500":"u-paithani-saree","how-to-measure-size-for-online-clothes":"u-measuring-tape",
 "party-dress-under-1500":"cat-dress","wedding-guest-outfit-under-3000":"u-cream-lehenga-black-blouse","winter-cardigan-sweater-under-1000":"u-grey-cardigan",
 "women-watches-under-2000":"u-watch-wrist","cotton-saree-daily-wear-under-1500":"p-colorsaree","daily-wear-flats-sandals-under-800":"cat-jutti",
 "kurta-set-with-dupatta-under-1500":"u-mint-kurta-set","haldi-mehendi-outfit-under-1500":"p-mehndi-friends","plus-size-kurti-under-1000":"u-navy-floral-kurta",
 "winter-jacket-shawl-under-1500":"u-rust-scarf","cotton-night-suit-under-700":"g-nightwear","palazzo-leggings-pants-for-kurti":"cat-coord",
 "oxidised-jewellery-under-500":"g-jewellery"}
def _dims(name):
    from PIL import Image
    with Image.open(os.path.join(HERE, "assets", "photos", name + ".webp")) as im: return im.size
def photo_img(name, alt="", cls="", eager=False, lang=None):
    """lang given: the alt text describes what the photo shows (photo_desc.py), not the product or article."""
    w, h = _dims(name)
    if lang:
        alt = photo_alt(name, lang)
    return (f'<img{(" class=%s" % chr(34)+cls+chr(34)) if cls else ""} src="photos/{name}.webp" width="{w}" height="{h}" alt="{escq(alt)}" '
            f'{"fetchpriority=%shigh%s" % (chr(34),chr(34)) if eager else "loading=%slazy%s decoding=%sasync%s" % (chr(34),chr(34),chr(34),chr(34))}>')
def photo_note(name, lang):
    """Caption under a photo: AI-generated or Unsplash stock, decided by the photo itself (photo_desc.py)."""
    d = PHOTO_DESC[name]
    if d.get("ai"):
        return PHOTO_NOTE_ILLUS[lang]
    if d.get("by"):  # photographer credit for Unsplash photos where we know who took them
        return (f"Illustrative stock photo by {esc(d['by'])} (Unsplash). Not the linked products." if lang == "en"
                else f"सिर्फ़ उदाहरण के लिए स्टॉक फ़ोटो: {esc(d['by'])} (Unsplash)। ये लिंक किए गए प्रोडक्ट नहीं हैं।")
    return PHOTO_NOTE[lang]


def gcard_thumb(slug, alt, lang=None):
    n = PHOTO_OF.get(slug)
    return f'<span class="gthumb">{photo_img(n, alt, lang=lang)}</span>' if n else ""
PHOTO_NOTE = {"en": "Illustrative stock photo (Unsplash). Not the linked products.", "hi": "सिर्फ़ उदाहरण के लिए स्टॉक फ़ोटो (Unsplash)। ये लिंक किए गए प्रोडक्ट नहीं हैं।"}
# For articles with "photo_note": "illustrative" (AI-generated images, not from Unsplash).
# Site-wide footer: covers both Unsplash stock photos and AI-generated images.
FOOT_PHOTO_NOTE = {"en": "Photos are illustrative (stock photos from Unsplash or AI-generated images). Not the linked products.",
                   "hi": "फ़ोटो सिर्फ़ उदाहरण के लिए हैं (Unsplash की स्टॉक फ़ोटो या AI से बनाई गई तस्वीरें)। ये लिंक किए गए प्रोडक्ट नहीं हैं।"}
PHOTO_NOTE_ILLUS = {"en": "AI-generated illustrative image. Not the linked products.", "hi": "AI से बनाई गई, सिर्फ़ उदाहरण के लिए तस्वीर। ये लिंक किए गए प्रोडक्ट नहीं हैं।"}

PICK_CSS = """
  .cgrid { display: grid; grid-template-columns: repeat(auto-fill, minmax(240px, 1fr)); gap: 20px; padding-block: 24px 16px; }
  .ccard { display: flex; flex-direction: column; background: var(--surface); border: 1px solid var(--line); border-top: 3px solid var(--gold); border-radius: 6px; overflow: hidden; min-width: 0; }
  .ccard img { width: 100%; height: auto; aspect-ratio: 4 / 5; object-fit: cover; display: block; }
  .cbody { display: flex; flex-direction: column; gap: 8px; padding: 16px; flex: 1; }
  .cbody h2, .cbody h3 { font-size: 1.05rem; line-height: 1.25; margin: 0; }
  .cbody p { margin: 0; color: var(--muted); font-size: 0.92rem; flex: 1; }
  .cbody .cwhy { color: var(--ink); font-style: italic; flex: 0; }
  .ctag { font-size: 0.72rem; font-weight: 600; letter-spacing: 0.12em; text-transform: uppercase; color: var(--accent); }
  .cbtn { align-self: flex-start; text-decoration: none; padding: 10px 16px; border: 1.5px solid var(--ink); border-radius: 999px; font-weight: 600; font-size: 0.9rem; background: var(--surface); color: var(--ink); }
  .cbtn:hover { background: var(--hero-bg); border-color: var(--hero-bg); color: var(--hero-fg); }
  .ccard .cbtn { align-self: stretch; text-align: center; background: var(--hero-bg); border-color: var(--hero-bg); color: var(--hero-fg); padding: 12px 16px; }
  .ccard .cbtn:hover { background: var(--gold); border-color: var(--gold); color: var(--ink); }
  .picks-more { padding-block: 8px; }
  .clink { font-size: 0.85rem; color: var(--accent); text-decoration: none; font-weight: 600; }
  .clink:hover { text-decoration: underline; }
  .share { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; margin-block: 18px; }
  .share span { font-size: 0.85rem; color: var(--muted); }
  .share a { display: inline-grid; place-items: center; width: 44px; height: 44px; border: 1.5px solid var(--line); border-radius: 50%; background: var(--surface); }
  .share a:hover { border-color: var(--accent); }
  .share img { width: 24px; height: 24px; }
  .pdp { display: grid; grid-template-columns: minmax(0, 340px) minmax(0, 1fr); gap: 32px; padding-block: 36px 16px; align-items: start; }
  .pdp img { width: 100%; height: auto; border-radius: 6px; display: block; }
  .pdp .cbtn { display: inline-block; background: var(--hero-bg); border-color: var(--hero-bg); color: var(--hero-fg); padding: 13px 22px; }
  .pdp .cbtn:hover { background: var(--gold); border-color: var(--gold); color: var(--ink); }
  .pdp h2 { font-size: 1.15rem; margin: 22px 0 6px; }
  .csearch { width: 100%; max-width: 420px; margin-top: 14px; padding: 11px 16px; border: 1.5px solid var(--line); border-radius: 999px; font: inherit; background: var(--surface); color: var(--ink); }
  @media (max-width: 700px) { .pdp { grid-template-columns: minmax(0, 1fr); } }
  .pdp-note { font-size: 0.8rem; color: var(--muted); margin: 6px 0 0; }
  .inline-pick { max-width: 280px; margin-block: 8px 20px; }
  .inline-pick .cgrid { display: block; padding-block: 6px; }
  @media (max-width: 560px) { .cgrid { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; } .cbody { padding: 12px; } .cbody h2, .cbody h3 { font-size: 0.95rem; } .cbody p { display: none; } .cbody .cwhy { display: none; } }
"""

PHOTO_CSS = """
  .tlab { display: flex; flex-direction: column; align-items: center; gap: 2px; text-align: center; padding-inline: 8px; }
  .tname { font-family: var(--font-display); font-weight: 700; font-size: 1.7rem; line-height: 1.1; color: #FFFFFF; text-shadow: 0 2px 8px rgba(0,0,0,.45); }
  .tsub { font-family: var(--font-deva); font-size: .95rem; line-height: 1.2; color: #F4E2C0; text-shadow: 0 1px 6px rgba(0,0,0,.5); }
  .fbox { background: var(--surface); border: 1px solid var(--line); border-top: 4px solid var(--gold); border-radius: 6px; box-shadow: 0 24px 44px -30px var(--shadow); }
  .fsum { list-style: none; cursor: pointer; display: flex; align-items: center; justify-content: space-between; gap: 14px; padding: 18px 20px; }
  .fsum::-webkit-details-marker { display: none; }
  .fsum-txt { display: flex; flex-direction: column; gap: 4px; min-width: 0; }
  .fsum h2 { font-size: clamp(1.25rem, 4.2vw, 1.7rem); }
  .fsum-btn { flex: none; font-weight: 600; font-size: .9rem; padding: 10px 16px; border-radius: 999px; background: var(--hero-bg); color: var(--hero-fg); white-space: nowrap; }
  .fsum-btn::after { content: " \\25BE"; }
  .fbox[open] .fsum-btn::after { content: " \\25B4"; }
  .fsum-btn .fc, .fbox[open] .fsum-btn .fo { display: none; }
  .fbox[open] .fsum-btn .fc { display: inline; }
  .fsum:hover .fsum-btn { background: var(--accent); }
  .fsum:focus-visible { outline: 3px solid var(--accent); outline-offset: 2px; }
  .fbox .fnow { padding: 0 20px; margin-bottom: 14px; }
  .fbox .finder { border: 0; border-top: 1px solid var(--line); box-shadow: none; border-radius: 0 0 6px 6px; }
  @media (max-width: 420px) { .fsum { flex-direction: column; align-items: flex-start; } }
  .guides.collapsed .xtra { display: none !important; }
  .more-btn { text-align: center; margin: 22px 0 0; }
  .more-btn button { font: inherit; font-weight: 600; cursor: pointer; padding: 12px 26px; border-radius: 999px; border: 1.5px solid var(--gold); background: var(--surface); color: var(--ink); }
  .more-btn button:hover { background: var(--gold); }
  .more-btn button:focus-visible { outline: 3px solid var(--gold); outline-offset: 3px; }
  @media (max-width: 599px) {
    .grid { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; }
    .swatch { min-height: 130px !important; }
    .swatch .deva { font-size: 1.3rem; }
    .cbody { padding: 10px 12px 14px; }
    .card h3 { font-size: .92rem; }
    .card p { display: none; }
    .go { margin-top: 4px; font-size: .78rem; }
    .guides .gcard:has(.gthumb) { display: grid; grid-template-columns: 96px minmax(0,1fr); column-gap: 14px; padding: 12px; align-items: start; }
    .guides .gcard:has(.gthumb) .gthumb { grid-row: 1 / span 4; margin: 0; aspect-ratio: 1; border-radius: 6px; }
    .guides .gcard:has(.gthumb) p { display: none; }
    .guides .gcard:has(.gthumb) h3 { font-size: 1rem; }
    .guides .gcard:has(.gthumb) .go { justify-self: start; }
  }
  img[src$="cat-kurti.webp"], img[src$="hero2.webp"] { object-position: 50% 78% !important; }
  img[src$="cat-dress.webp"] { object-position: 50% 62% !important; }
  .swatch { position: relative; place-items: end center !important; padding: 0 0 14px !important; min-height: 210px !important; isolation: isolate; }
  .swatch img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: 50% 18%; z-index: -2; }
  .swatch::after { content: ""; position: absolute; inset: 0; z-index: -1; background: linear-gradient(to top, rgba(30,8,30,.72), rgba(30,8,30,0) 55%); }
  .swatch .deva { font-size: 1.9rem; text-shadow: 0 2px 8px rgba(0,0,0,.45); }
  .hero-art.hp { position: static; width: 100%; max-width: 300px; opacity: 1; justify-self: center; margin-top: 8px; pointer-events: auto; }
  .hp-frame { position: relative; }
  .hp-frame .main { display: block; width: 100%; height: auto; aspect-ratio: 3 / 4; object-fit: cover; object-position: 50% 20%; border: 2px solid var(--gold); border-radius: 999px 999px 10px 10px; }
  .hp-frame .mini { height: auto; position: absolute; left: -16px; bottom: -14px; width: 38%; aspect-ratio: 3 / 4; object-fit: cover; object-position: 50% 25%; border: 3px solid var(--hero-bg); outline: 2px solid var(--gold); border-radius: 999px 999px 8px 8px; }
  @media (max-width: 819px) { .hero-art.hp { max-width: 220px; justify-self: start; margin: 4px 0 10px 16px; } }
  .gthumb { display: block; margin: -20px -20px 10px; aspect-ratio: 16 / 10; overflow: hidden; background: var(--line); border-radius: 3px 3px 0 0; }
  .gthumb img { display: block; width: 100%; height: 100%; object-fit: cover; object-position: 50% 22%; }
  .gphoto { margin: 0 0 24px; }
  .gphoto img { display: block; width: 100%; height: auto; max-height: 360px; object-fit: cover; object-position: 50% 25%; border-radius: 8px; }
  .gphoto figcaption { font-size: 0.75rem; color: var(--muted); margin-top: 6px; }
  .foot-photo { opacity: .8; font-size: .78rem; }
"""

GUIDE_CARD_CSS = """
  .guides { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 300px), 1fr)); gap: 16px; }
  .gcard { display: flex; flex-direction: column; gap: 6px; min-width: 0; padding: 20px; background: var(--surface); border: 1px solid var(--line); border-top: 3px solid var(--gold); border-radius: 6px; text-decoration: none; transition: transform .18s ease, border-color .18s ease; }
  .gcard:hover { border-color: var(--accent); transform: translateY(-2px); }
  .glabel { font-size: 0.72rem; font-weight: 600; letter-spacing: 0.14em; text-transform: uppercase; color: var(--muted); }
  .gcard h3 { font-family: var(--font-display); font-size: 1.15rem; line-height: 1.25; margin: 0; }
  .gcard p { margin: 0; color: var(--muted); font-size: 0.9rem; flex: 1; }
  .band-foot a { color: var(--hero-fg); }
  @media (prefers-reduced-motion: reduce) { .gcard { transition: none; } .gcard:hover { transform: none; } }
"""

STYLE_CSS = "/* The Vedika Edit: shared styles for guide, About and Privacy pages */\n" + TOKENS + """
  * { box-sizing: border-box; }
  body { margin: 0; background: var(--bg); color: var(--ink); font-family: var(--font-body); font-size: 16px; line-height: 1.65; }
  a { color: inherit; }
  a:focus-visible, button:focus-visible, summary:focus-visible { outline: 3px solid var(--gold); outline-offset: 3px; }
  .inner { width: 100%; max-width: 1072px; margin-inline: auto;
    padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); }

  .band-hero {
    background:
      radial-gradient(circle at 1px 1px, rgba(226, 176, 74, 0.16) 1.4px, transparent 1.7px) 0 0 / 22px 22px,
      linear-gradient(165deg, var(--hero-bg) 0%, var(--hero-bg-2) 130%);
    color: var(--hero-fg); padding-block: 18px 52px;
  }
  .top { display: flex; align-items: baseline; justify-content: space-between; gap: 16px; flex-wrap: wrap; padding-bottom: 28px; }
  .brand { font-family: "Bodoni Moda", "Didot", "Times New Roman", serif; font-weight: 700; font-size: 1.4rem; text-decoration: none; }
  .brand i { color: var(--gold); font-weight: 500; }
  .brand { display: inline-flex; align-items: center; gap: 10px; }
  .brand-mark { height: 35px; width: auto; display: block; }
  .top nav { display: flex; gap: 22px; font-size: 0.9rem; }
  .top nav a { text-decoration: none; color: var(--hero-muted); }
  .top nav a:hover { color: var(--gold); }
  .crumbs { font-size: 0.85rem; color: var(--hero-muted); margin-bottom: 18px; }
  .crumbs a { text-decoration: none; }
  .crumbs a:hover { color: var(--gold); }
  .label { font-size: 0.75rem; font-weight: 600; letter-spacing: 0.14em; text-transform: uppercase; color: var(--muted); }
  .band-hero .label { color: var(--gold); }
  h1 { font-family: var(--font-display); font-weight: 700; font-size: clamp(2rem, 6.4vw, 3.5rem); line-height: 1.08; margin: 8px 0 0; text-wrap: balance; max-width: 22ch; }
  .updated { margin: 14px 0 0; font-size: 0.82rem; color: var(--hero-muted); }

  .article { max-width: 720px; margin-inline: auto; padding-block: 48px 64px; display: flex; flex-direction: column; gap: 44px; }
  .article section { display: flex; flex-direction: column; gap: 14px; min-width: 0; }
  .article p { margin: 0; max-width: 65ch; }
  .lead p { font-size: 1.08rem; }
  h2 { font-family: var(--font-display); font-weight: 700; font-size: clamp(1.4rem, 4vw, 1.85rem); line-height: 1.15; margin: 0; text-wrap: balance; }
  .checklist { list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 14px; }
  .checklist li { position: relative; padding-left: 24px; max-width: 65ch; }
  .checklist li::before { content: ""; position: absolute; left: 0; top: 0.8em; width: 8px; height: 8px; border-radius: 50%; background: var(--gold); }
  .checklist strong { font-weight: 600; }

  .tbl-wrap { overflow-x: auto; background: var(--surface); border: 1px solid var(--line); border-top: 3px solid var(--gold); border-radius: 6px; }
  .tbl { width: 100%; border-collapse: collapse; font-size: 0.98rem; }
  .tbl th, .tbl td { padding: 11px 16px; text-align: left; border-bottom: 1px solid var(--line); }
  .tbl td:last-child, .tbl th:last-child { text-align: right; white-space: nowrap; font-variant-numeric: tabular-nums; }
  .tbl tbody tr:last-child td { border-bottom: 0; }
  .tbl tfoot td { font-weight: 700; border-top: 1px solid var(--ink); border-bottom: 0; font-family: var(--font-display); font-size: 1.1rem; }
  .tbl.mix td:last-child, .tbl.mix th:last-child { text-align: left; white-space: normal; }

  .note-small { font-size: 0.85rem; color: var(--muted); }
  .aff-top { margin: 18px 0 0; padding: 8px 12px; font-size: 0.9rem; color: var(--muted); background: var(--surface); border-left: 3px solid var(--gold); border-radius: 4px; }
  .split-bar { display: flex; gap: 3px; height: 14px; border-radius: 999px; overflow: hidden; margin: 6px 0 18px; }
  .split-bar span { min-width: 6px; }
  .dot { display: inline-block; width: 10px; height: 10px; border-radius: 50%; margin-right: 10px; vertical-align: baseline; }

  .cgrid { display: grid; grid-template-columns: repeat(auto-fill, minmax(240px, 1fr)); gap: 20px; padding-block: 40px 16px; }
  .ccard { display: flex; flex-direction: column; background: var(--surface); border: 1px solid var(--line); border-top: 3px solid var(--gold); border-radius: 6px; overflow: hidden; min-width: 0; }
  .ccard img { width: 100%; height: auto; aspect-ratio: 4 / 5; object-fit: cover; display: block; }
  .cbody { display: flex; flex-direction: column; gap: 8px; padding: 16px; flex: 1; }
  .cbody h2 { font-size: 1.1rem; line-height: 1.25; }
  .cbody p { margin: 0; color: var(--muted); font-size: 0.92rem; flex: 1; }
  .ctag { font-size: 0.72rem; font-weight: 600; letter-spacing: 0.12em; text-transform: uppercase; color: var(--accent); }
  .cbtn { align-self: flex-start; text-decoration: none; padding: 10px 16px; border: 1.5px solid var(--ink); border-radius: 999px; font-weight: 600; font-size: 0.9rem; background: var(--surface); color: var(--ink); }
  .cbtn:hover { background: var(--hero-bg); border-color: var(--hero-bg); color: var(--hero-fg); }
  .cgrid-in { padding-block: 8px; }
  .faq { border-top: 1px solid var(--line); padding: 12px 0; }
  .faq summary { cursor: pointer; font-weight: 600; }
  .faq p { margin: 8px 0 0; color: var(--muted); }
  .blog-list { padding-block: 40px 56px; }
  .chips-b { padding-top: 10px; }
  .chips { display: flex; flex-wrap: wrap; gap: 8px; padding-top: 32px; }
  .chip { text-decoration: none; padding: 7px 14px; border: 1.5px solid var(--line); border-radius: 999px; font-size: 0.88rem; font-weight: 500; color: var(--ink); background: var(--surface); }
  .chip:hover { border-color: var(--accent); }
  .chip[aria-current="true"] { background: var(--hero-bg); border-color: var(--hero-bg); color: var(--hero-fg); }
  .cempty { display: flex; flex-direction: column; align-items: flex-start; gap: 14px; padding-block: 36px 8px; }
  .cempty p { margin: 0; max-width: 55ch; color: var(--muted); }
  .ccard[hidden], .cempty[hidden] { display: none !important; }
  .cnote { padding-block: 8px 56px; }
  @media (max-width: 560px) { .cgrid { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; } .cbody { padding: 12px; } .cbody h2 { font-size: 0.98rem; } .cbody p { display: none; } }
  .amz-links { display: flex; flex-wrap: wrap; gap: 10px; }
  .bshop { padding-top: 24px; }
  .bcat[hidden] { display: none !important; }
  .bcat-h { margin: 0; font-size: 1.15rem; display: inline; }
  details.bcat { border-bottom: 1px solid var(--line); }
  details.bcat summary { padding: 14px 2px; cursor: pointer; }
  .jfilter .chips { padding-top: 14px; margin-bottom: 22px; }
  button.chip { font-family: inherit; cursor: pointer; }
  .chip[aria-pressed="true"] { background: var(--hero-bg); border-color: var(--hero-bg); color: var(--hero-fg); }
  .gcard[hidden] { display: none !important; }
  .toc { margin: 18px 0; padding: 14px 18px; background: var(--surface); border: 1px solid var(--line); border-left: 3px solid var(--gold); border-radius: 6px; }
  .toc p { margin: 0 0 6px; font-weight: 700; }
  .toc ul { margin: 0; padding-left: 18px; }
  .toc li { margin: 5px 0; }
  .toc a { color: var(--accent); text-decoration: none; }
  .article section[id] { scroll-margin-top: 16px; }
  .brow { padding: 12px 0; border-top: 1px solid var(--line); }
  .brow h3, .brow h4 { margin: 0 0 10px; font-size: 1rem; }
  .amz-b { font-size: 0.88rem; padding: 9px 14px; }
  .amz { text-decoration: none; padding: 10px 16px; border: 1.5px solid var(--ink); border-radius: 999px; font-weight: 600; font-size: 0.9rem; background: var(--surface); }
  .amz:hover { background: var(--hero-bg); border-color: var(--hero-bg); color: var(--hero-fg); }

  details { border-top: 1px solid var(--line); padding: 14px 0; }
  details:last-of-type { border-bottom: 1px solid var(--line); }
  summary { cursor: pointer; font-weight: 600; }
  details p { margin-top: 8px; color: var(--muted); }

  .cta { padding: 26px; background: var(--hero-bg); color: var(--hero-fg); border-radius: 6px; display: flex; flex-direction: column; gap: 12px; align-items: flex-start; }
  .cta h2 { color: var(--hero-fg); }
  .cta a { text-decoration: none; padding: 10px 18px; border-radius: 999px; background: var(--gold); color: #2A0B2B; font-weight: 600; }

  .go { margin-top: 10px; font-size: 0.85rem; font-weight: 600; color: var(--ink); border-bottom: 2px solid var(--gold); align-self: flex-start; }

  .band-foot { background: var(--hero-bg); color: var(--hero-muted); padding-block: 32px 36px; font-size: 0.85rem; }
  .band-foot .inner { display: flex; flex-direction: column; gap: 8px; }
  .band-foot p { margin: 0; max-width: 70ch; }
  .foot-brand { font-family: "Bodoni Moda", "Didot", "Times New Roman", serif; font-weight: 700; font-size: 1.2rem; color: var(--hero-fg); }
  .foot-brand i { color: var(--gold); font-weight: 500; }
""" + GUIDE_CARD_CSS + PHOTO_CSS + PICK_CSS + LANG_CSS + HI_CSS + HI_GUIDE_CSS

READ_CSS = """
  /* product cards: buttons line up at the bottom, long titles clamped (Dec 26 review) */
  .ccard .cbody .clink { margin-top: auto; }
  .cbody h2, .cbody h3 { display: -webkit-box; -webkit-box-orient: vertical; -webkit-line-clamp: 3; line-clamp: 3; overflow: hidden; }
  .inline-pick .cbody h2, .inline-pick .cbody h3 { -webkit-line-clamp: unset; line-clamp: unset; display: block; }
  .cph { position: relative; aspect-ratio: 4 / 5; width: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 10px;
    padding: 22px; text-align: center; color: var(--hero-fg); background: radial-gradient(circle at 30% 18%, rgba(201,162,77,.28), transparent 62%), var(--hero-bg); }
  .cph::before { content: ""; position: absolute; inset: 10px; border: 1px solid rgba(201,162,77,.6); border-radius: 4px; pointer-events: none; }
  .cph-tag { font-family: var(--font-display); font-size: clamp(1.25rem, 4.6vw, 1.75rem); line-height: 1.2; color: var(--gold); }
  .cph-note { font-size: 0.78rem; font-weight: 600; letter-spacing: 0.06em; opacity: .9; }
  .pdp .cph { border-radius: 6px; }
  /* readability: bigger body text and small print (audit Dec 2026) */
  body { font-size: 18px; }
  .note-small, .pdp-note { font-size: 0.95rem; }
  .gphoto figcaption { font-size: 0.9rem; }
  .foot-photo { opacity: 1; font-size: 0.9rem; }
  .band-foot { font-size: 0.95rem; }
  .label, .glabel, .ctag { font-size: 0.8rem; }
  .crumbs, .updated { font-size: 0.92rem; }
  .gcard p, .cbody p, .card p { font-size: 0.98rem; }
  .go { font-size: 0.92rem; }
  .amz, .amz-b, .cbtn { font-size: 0.95rem; }
  .lang-menu a small, .lang-sep { font-size: 0.82rem; }
  /* Shop the look */
  .look { padding-top: 24px; }
  .look-box { margin-top: 14px; padding: 16px 18px; background: var(--surface); border: 1px solid var(--line); border-left: 3px solid var(--gold); border-radius: 6px; }
  .look-box h3 { margin: 0 0 10px; font-size: 1.08rem; line-height: 1.3; }
  .look-list { list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 10px; }
  .look-list li { display: flex; align-items: center; gap: 12px; flex-wrap: wrap; }
  .look-role { min-width: 7.5em; font-size: 0.85rem; font-weight: 600; color: var(--muted); }
  .fam-card { display: grid; grid-template-columns: minmax(0, 1fr); overflow: hidden; text-decoration: none; color: var(--hero-fg);
    background: linear-gradient(135deg, var(--hero-bg), var(--hero-bg-2)); border: 1px solid var(--gold-line); border-top: 4px solid var(--gold); border-radius: 10px; box-shadow: 0 24px 44px -30px var(--shadow); }
  .fam-pics { position: relative; display: block; width: 100%; height: clamp(200px, 56vw, 280px); overflow: hidden; }
  .fam-pics .fm { display: block; width: 100%; height: 100%; object-fit: cover; object-position: 50% 45%; }
  .fam-pics .fk { position: absolute; right: 14px; bottom: 14px; width: 30%; max-width: 120px; height: auto; aspect-ratio: 4 / 5; object-fit: cover; border: 3px solid var(--hero-bg); outline: 2px solid var(--gold); border-radius: 999px 999px 8px 8px; }
  .fam-body { display: flex; flex-direction: column; gap: 8px; padding: 20px 20px 18px; }
  .fam-body .label { color: var(--gold); }
  .fam-h { font-family: var(--font-display); font-weight: 700; font-size: clamp(1.4rem, 4.6vw, 1.9rem); line-height: 1.15; color: #FFFFFF; }
  .fam-p { color: var(--hero-muted); font-size: 1rem; line-height: 1.5; }
  .fam-btn { align-self: flex-start; margin-top: 6px; padding: 11px 20px; border-radius: 999px; background: var(--gold); color: var(--hero-bg); font-weight: 700; }
  .fam-card:hover .fam-btn { background: #F4D58B; }
  .fam-card:focus-visible { outline: 3px solid var(--gold); outline-offset: 3px; }
  .fam-cr { font-size: .72rem; color: var(--hero-muted); opacity: .85; }
  .fam-journal { margin: 18px 0 8px; }
  @media (min-width: 700px) { .fam-card { grid-template-columns: minmax(0, 0.9fr) minmax(0, 1.1fr); align-items: stretch; } .fam-pics { height: auto; min-height: 260px; } .fam-body { justify-content: center; padding: 28px; } }
  .gift-link { display: block; margin: 18px 0 0; padding: 14px 16px; background: var(--surface); border: 1px solid var(--line); border-left: 3px solid var(--gold); border-radius: 6px; text-decoration: none; font-weight: 600; }
  /* cookie notice */
  .ck { position: fixed; left: 12px; right: 12px; bottom: 12px; z-index: 60; max-width: 640px; margin-inline: auto; background: var(--surface); color: var(--ink);
    border: 1px solid var(--line); border-top: 3px solid var(--gold); border-radius: 8px; box-shadow: 0 18px 40px -18px var(--shadow); padding: 14px 16px; font-size: 0.95rem; }
  .ck p { margin: 0 0 10px; }
  .ck a { color: var(--accent); }
  .ck button { font: inherit; font-weight: 600; padding: 8px 16px; border-radius: 999px; border: 1.5px solid var(--ink); background: var(--surface); color: var(--ink); cursor: pointer; margin-right: 8px; }
  .ck button.ok { background: var(--hero-bg); border-color: var(--hero-bg); color: var(--hero-fg); }
  @media (max-width: 480px) { .ck { left: 8px; right: 8px; bottom: 8px; padding: 10px 12px; font-size: 0.8rem; line-height: 1.4; } .ck p { margin-bottom: 7px; } .ck button { padding: 5px 14px; } }
  :root:lang(hi) .look-role { min-width: 6em; }
  /* Home link in the top nav */
  .top nav a[aria-current="page"] { color: var(--gold); border-bottom: 2px solid var(--gold); padding-bottom: 2px; }
  /* WhatsApp channel: brand card (plum + gold) with a WhatsApp-green button */
  .wa-btn { display: inline-flex; align-items: center; gap: 10px; padding: 12px 22px; border-radius: 999px; background: #1E7A45; color: #fff !important; font-weight: 700; font-size: 1rem; line-height: 1.2; text-decoration: none; box-shadow: 0 6px 16px -6px rgba(15, 80, 45, .55); transition: transform .15s ease, background .15s ease; }
  .wa-btn:hover, .wa-btn:focus-visible { background: #156036; transform: translateY(-1px); }
  .wa-btn:focus-visible { outline: 3px solid var(--gold); outline-offset: 3px; }
  .wa-ico { flex: none; display: block; }
  .wa-box { position: relative; display: flex; gap: 18px; align-items: flex-start; padding: 24px 22px; border-radius: 16px; color: #FFF7FA;
    background: radial-gradient(120% 140% at 100% 0%, rgba(226,176,74,.22) 0%, rgba(226,176,74,0) 45%), linear-gradient(150deg, #3A0F3B 0%, #5A1A55 100%);
    border: 1px solid rgba(226,176,74,.55); box-shadow: 0 18px 40px -22px rgba(58,15,59,.75); overflow: hidden; }
  .wa-box::before { content: ""; position: absolute; left: 22px; right: 22px; top: 0; height: 3px; background: linear-gradient(90deg, #E2B04A, rgba(226,176,74,0)); }
  .wa-badge { flex: none; display: grid; place-items: center; width: 52px; height: 52px; border-radius: 50%; background: #1E7A45; color: #fff; box-shadow: 0 0 0 4px rgba(255,255,255,.12); }
  .wa-badge .wa-ico { width: 28px; height: 28px; }
  .wa-body { display: flex; flex-direction: column; gap: 10px; align-items: flex-start; min-width: 0; }
  .wa-kicker { font-size: .8rem; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; color: #E2B04A; }
  :root:lang(hi) .wa-kicker { letter-spacing: .02em; font-size: .9rem; }
  .wa-box h2 { margin: 0; font-family: var(--font-display); font-size: clamp(1.4rem, 4.6vw, 1.8rem); line-height: 1.2; color: #FFF7FA; }
  .wa-box p { margin: 0 0 6px; color: #EBD9E4; max-width: 52ch; }
  main.inner > .wa-box { margin: 8px auto 40px; max-width: 720px; }
  @media (max-width: 520px) { .wa-box { flex-direction: column; gap: 14px; padding: 22px 18px; } .wa-btn { width: 100%; justify-content: center; } }
  .wa-mini { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 10px 16px; margin: 0; padding: 14px 16px; border-radius: 14px;
    background: linear-gradient(150deg, #3A0F3B 0%, #5A1A55 100%); border: 1px solid rgba(226,176,74,.55); box-shadow: 0 12px 28px -20px rgba(58,15,59,.7); color: #FFF7FA; }
  .wa-mini-t { font-weight: 600; flex: 1 1 14em; }
  .wa-mini .wa-btn { padding: 10px 18px; font-size: .95rem; }
  .wa-dark { margin: 16px 0 6px; background: rgba(255,255,255,.07); box-shadow: none; }
  main.inner > .wa-mini { margin: 18px 0 0; }
  @media (max-width: 520px) { .wa-mini .wa-btn { width: 100%; justify-content: center; } }
"""
STYLE_CSS += READ_CSS

FONT_CSS_FILES = []  # filled by build_fonts_css()
def build_fonts_css():
    LAT = "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD"
    EXT = "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF"
    DEV = "U+0900-097F,U+1CD0-1CF9,U+200C-200D,U+20A8,U+20B9,U+20F0,U+25CC,U+A830-A839,U+A8E0-A8FF,U+11B00-11B09"
    faces = []
    def face(fam, style, w, fn, rng):
        faces.append("@font-face{font-family:'%s';font-style:%s;font-weight:%d;font-display:swap;src:url(fonts/%s) format('woff2');unicode-range:%s}" % (fam, style, w, fn, rng))
    for st in ("normal", "italic"):
        for w in (500, 700):
            face("Bodoni Moda", st, w, f"bodoni-moda-latin-{w}-{st}.woff2", LAT)
            face("Bodoni Moda", st, w, f"bodoni-moda-latin-ext-{w}-{st}.woff2", EXT)
    for w in (400, 500, 600):
        face("Hanken Grotesk", "normal", w, f"hanken-grotesk-latin-{w}-normal.woff2", LAT)
        face("Hanken Grotesk", "normal", w, f"hanken-grotesk-latin-ext-{w}-normal.woff2", EXT)
        face("Noto Sans Devanagari", "normal", w, f"noto-sans-devanagari-devanagari-{w}-normal.woff2", DEV)
    face("Tiro Devanagari Hindi", "normal", 400, "tiro-devanagari-hindi-latin-400-normal.woff2", LAT)
    face("Tiro Devanagari Hindi", "normal", 400, "tiro-devanagari-hindi-latin-ext-400-normal.woff2", EXT)
    face("Tiro Devanagari Hindi", "normal", 400, "tiro-devanagari-hindi-devanagari-400-normal.woff2", DEV)
    return "\n".join(faces) + "\n"

FONT_LINKS = (
    '<link rel="preload" href="fonts/hanken-grotesk-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>\n'
    '<link rel="preload" href="fonts/bodoni-moda-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>\n'
    '<link rel="stylesheet" href="fonts.css">'
)

CONFIG_JS = r"""/* Site settings. Yahan sirf 2 cheezein badalni hain (tag aur email). */
window.VE_CONFIG = {
  // Amazon Associates tracking ID (jaise "vedikaedit-21"). Approval ke baad yahan daalo.
  tag: "thevedikaedit-21",
  // Contact email (About page aur footer mein dikhega). Khali chhodo to nahi dikhega.
  email: "thevedikaedit@gmail.com",
  // Microsoft Clarity project ID (free analytics). Khali chhodo to Clarity band rahega.
  clarity: "zoi0193k1g",
  // Google Analytics 4 Measurement ID (G-XXXXXXXXXX). Khali chhodo to GA band rahega.
  ga: "G-4WRLC140NR"
};
(function () {
  var cfg = window.VE_CONFIG;
  // Cookie notice: analytics run unless the visitor chose "No thanks" (stored on this device).
  var CK = "ve_cookie_choice", choice = null;
  try { choice = localStorage.getItem(CK); } catch (e) {}
  if (choice === "no") { cfg.clarity = ""; cfg.ga = ""; }
  function cookieNotice() {
    if (choice) return;
    var hi = (document.documentElement.lang || "").indexOf("hi") === 0;
    var box = document.createElement("div");
    box.className = "ck"; box.setAttribute("role", "region"); box.setAttribute("aria-label", hi ? "कुकी सूचना" : "Cookie notice");
    box.innerHTML = hi
      ? '<p>हम यह समझने के लिए कुकीज़ और एनालिटिक्स (Google Analytics, Microsoft Clarity) इस्तेमाल करते हैं कि कौन-से पेज काम आते हैं। <a href="hi-privacy.html">प्राइवेसी पॉलिसी</a></p><button type="button" class="ok">ठीक है</button><button type="button" class="no">नहीं, धन्यवाद</button>'
      : '<p>We use cookies and analytics (Google Analytics, Microsoft Clarity) to see which pages help readers. <a href="privacy.html">Privacy policy</a></p><button type="button" class="ok">OK</button><button type="button" class="no">No thanks</button>';
    function done(v) {
      try { localStorage.setItem(CK, v); } catch (e) {}
      if (v === "no") {
        if (window.VE_GA_ID) window["ga-disable-" + window.VE_GA_ID] = true;
        if (window.clarity) window.clarity("consent", false);
      }
      box.remove();
    }
    box.querySelector(".ok").addEventListener("click", function () { done("yes"); });
    box.querySelector(".no").addEventListener("click", function () { done("no"); });
    document.body.appendChild(box);
  }
  window.VE_GA_ID = cfg.ga;

  // Microsoft Clarity analytics (loads only if an ID is set above).
  if (cfg.clarity && /^[a-z0-9]{6,12}$/.test(cfg.clarity)) {
    (function (c, l, a, r, i, t, y) {
      c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); };
      t = l.createElement(r); t.async = 1; t.src = "https://www.clarity.ms/tag/" + i;
      y = l.getElementsByTagName(r)[0]; y.parentNode.insertBefore(t, y);
    })(window, document, "clarity", "script", cfg.clarity);
  }

  // Google Analytics 4 (loads only if an ID is set above).
  if (cfg.ga && /^G-[A-Z0-9]{6,12}$/.test(cfg.ga)) {
    var gs = document.createElement("script");
    gs.async = true; gs.src = "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(cfg.ga);
    document.head.appendChild(gs);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag("js", new Date());
    window.gtag("config", cfg.ga, { anonymize_ip: true });
    // Count every outbound Amazon click: which product / which page block sent it.
    document.addEventListener("click", function (e) {
      var a = e.target.closest ? e.target.closest("a[data-pick], a[data-q], a[data-band]") : null;
      if (!a) return;
      var pick = a.getAttribute("data-pick");
      window.gtag("event", "affiliate_click", {
        item: pick || ("search: " + (a.getAttribute("data-q") || a.textContent.trim())).slice(0, 90),
        kind: pick ? "product" : "search",
        placement: a.getAttribute("data-where") || "other",
        category: a.getAttribute("data-cat") || "",
        page: location.pathname.slice(0, 80),
        transport_type: "beacon"
      });
    }, true);
  }

  // Regional languages: open the current page through Google Translate's translate.goog proxy.
  // Works only on the live public site (not on file:// or localhost).
  function translateHref(code) {
    var loc = window.location;
    if (loc.protocol !== "http:" && loc.protocol !== "https:") return null;
    var host = loc.hostname;
    if (/\.translate\.goog$/.test(host) || host === "localhost" || /^[\d.]+$/.test(host)) return null;
    var sl = (document.documentElement.lang || "en").split("-")[0];
    var proxy = host.replace(/-/g, "--").replace(/\./g, "-") + ".translate.goog";
    return "https://" + proxy + loc.pathname + "?_x_tr_sl=" + sl + "&_x_tr_tl=" + code + "&_x_tr_hl=" + code + "&_x_tr_pto=wapp";
  }

  function apply() {
    var i, links = document.querySelectorAll("a[data-q]");
    for (i = 0; i < links.length; i++) {
      var q = links[i].getAttribute("data-q");
      links[i].href = "https://www.amazon.in/s?k=" + encodeURIComponent(q) + "&tag=" + encodeURIComponent(cfg.tag);
    }
    if (cfg.email) {
      var boxes = document.querySelectorAll("[data-contact]");
      for (i = 0; i < boxes.length; i++) {
        boxes[i].textContent = (boxes[i].getAttribute("data-label") || "") + cfg.email;
        boxes[i].hidden = false;
      }
    }
    var tl = document.querySelectorAll("a[data-tl]");
    for (i = 0; i < tl.length; i++) {
      (function (a) {
        var href = translateHref(a.getAttribute("data-tl"));
        if (href) { a.href = href; a.rel = "noopener"; return; }
        a.classList.add("off");
        a.setAttribute("aria-disabled", "true");
        a.addEventListener("click", function (e) {
          e.preventDefault();
          var hint = document.querySelector(".lang-hint");
          if (hint) hint.hidden = false;
        });
      })(tl[i]);
    }
  }
  if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", apply); document.addEventListener("DOMContentLoaded", cookieNotice); }
  else { apply(); cookieNotice(); }

  // Close the language menu on outside click or Escape.
  document.addEventListener("click", function (e) {
    var open = document.querySelectorAll("details.lang[open]");
    for (var i = 0; i < open.length; i++) if (!open[i].contains(e.target)) open[i].removeAttribute("open");
  });
  document.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    var open = document.querySelectorAll("details.lang[open]");
    for (var i = 0; i < open.length; i++) { open[i].removeAttribute("open"); var s = open[i].querySelector("summary"); if (s) s.focus(); }
  });
})();
"""


# ---------------------------------------------------------------- shared HTML pieces
def lang_switcher(lang, en_file, hi_file):
    u = UI[lang]
    cur_en = ' aria-current="true"' if lang == "en" else ""
    cur_hi = ' aria-current="true"' if lang == "hi" else ""
    reg = "".join(
        f'<a href="#" data-tl="{c}" lang="{c}">{native}<small>{eng}</small></a>' for c, native, eng in REGIONAL)
    return (f'<details class="lang"><summary aria-label="{escq(u["lang_label"])}"><span aria-hidden="true">&#127760;</span> {esc(u["name"])}</summary>'
            f'<div class="lang-menu">'
            f'<a href="{en_file}" lang="en" hreflang="en"{cur_en}>English</a>'
            f'<a href="{hi_file}" lang="hi" hreflang="hi"{cur_hi}>हिन्दी<small>Hindi</small></a>'
            f'<div class="lang-sep">{esc(u["lang_more"])}</div>'
            f'<p class="lang-hint" hidden>{esc(u["lang_hint"])}</p>{reg}'
            f'</div></details>')


WA_CHANNEL = "https://whatsapp.com/channel/0029VbEze9UKwqSXC6YCDp1p"  # The Vedika Edit WhatsApp channel (owner's link, Dec 26 2026)
WA_ICON = ('<svg class="wa-ico" viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" focusable="false">'
           '<path fill="currentColor" d="M12 2.2a9.8 9.8 0 0 0-8.4 14.8L2.2 21.8l4.9-1.3A9.8 9.8 0 1 0 12 2.2zm0 1.8a8 8 0 1 1-4.1 14.9l-.3-.2-2.9.8.8-2.8-.2-.3A8 8 0 0 1 12 4z"/>'
           '<path fill="currentColor" d="M9.1 7.3c-.2-.4-.4-.4-.6-.4h-.5c-.2 0-.5.1-.7.3-.3.3-.9.9-.9 2.2s.9 2.5 1 2.7c.1.2 1.8 2.9 4.5 4 2.2.9 2.7.7 3.2.7.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.2-.2-.5-.3l-1.7-.8c-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1-.3-.1-1.1-.4-2.1-1.3-.8-.7-1.3-1.5-1.4-1.8-.1-.2 0-.4.1-.5l.4-.5.3-.4c.1-.2 0-.3 0-.5l-.7-1.7z"/></svg>')
WA_TXT = {
    "en": {"k": "Free on WhatsApp", "h": "New looks, straight to your phone",
           "p": "Outfit ideas, seasonal guides and budget picks from The Vedika Edit, on our WhatsApp channel. Joining is free, and you can leave any time.",
           "btn": "Join WhatsApp channel", "foot": "WhatsApp channel", "mini": "New outfit ideas and budget picks, free on WhatsApp."},
    "hi": {"k": "व्हाट्सऐप पर मुफ़्त", "h": "नए लुक, सीधे आपके फ़ोन पर",
           "p": "आउटफ़िट आइडिया, मौसमी गाइड और बजट पिक्स, द वेदिका एडिट के व्हाट्सऐप चैनल पर। जॉइन करना मुफ़्त है, और जब चाहें छोड़ सकती हैं।",
           "btn": "व्हाट्सऐप चैनल जॉइन करें", "foot": "व्हाट्सऐप चैनल", "mini": "नए आउटफ़िट आइडिया और बजट पिक्स, व्हाट्सऐप पर मुफ़्त।"},
}
def _wa_btn(lang, where):
    t = WA_TXT[lang]
    return f'<a class="wa-btn" href="{WA_CHANNEL}" target="_blank" rel="noopener" data-where="{escq(where)}">{WA_ICON}<span>{esc(t["btn"])}</span></a>'
def wa_follow(lang, where):
    t = WA_TXT[lang]
    return (f'<section class="wa-box" aria-label="{escq(t["foot"])}"><span class="wa-badge">{WA_ICON}</span>'
            f'<div class="wa-body"><span class="wa-kicker">{esc(t["k"])}</span><h2>{esc(t["h"])}</h2><p>{esc(t["p"])}</p>{_wa_btn(lang, where)}</div></section>')


def wa_mini(lang, where, dark=False):
    """Compact one-line version near the top of a page (home hero, Collection, after an article's intro)."""
    t = WA_TXT[lang]
    return (f'<div class="wa-mini{" wa-dark" if dark else ""}"><span class="wa-mini-t">{esc(t["mini"])}</span>{_wa_btn(lang, where)}</div>')


HOW_PICK = {"en": "How we pick", "hi": "हम कैसे चुनते हैं"}


def footer(lang):
    u = UI[lang]
    return f"""<footer class="band-foot">
  <div class="inner">
    <span class="foot-brand">The Vedika <i>Edit</i></span>
    <p>{esc(u['foot_assoc'])}</p>
    <p>{esc(u['foot_disc'])}</p>
    <p>{COLL_FOOT(lang)}{BLOG_FOOT(lang)}<a href="{fname(lang, 'about')}">{esc(u['about'])}</a> &middot; <a href="{fname(lang, 'about')}#how-we-pick">{HOW_PICK[lang]}</a> &middot; <a href="{fname(lang, 'privacy')}">{esc(u['privacy'])}</a> &middot; <a href="{fname(lang, 'contact')}">{esc(u['contact_h'])}</a> &middot; <a href="{WA_CHANNEL}" target="_blank" rel="noopener">{esc(WA_TXT[lang]['foot'])}</a></p>
    <p data-contact data-label="{escq(u['contact_label'])}" hidden></p>
    <p class="foot-photo">{FOOT_PHOTO_NOTE[lang]}</p>
    <p>&copy; {TODAY[:4]} The Vedika Edit</p>
  </div>
</footer>"""


def amazon_href(q):
    return "https://www.amazon.in/s?k=" + urllib.parse.quote_plus(q) + "&tag=thevedikaedit-21"


def budget_rows(lang, keys, where, h="h3"):
    """Rows of three tagged Amazon price-range searches (budget / mid / premium) for each group key."""
    rows = ""
    for k in keys:
        g = BS.BY_KEY[k]
        name = g[5] if lang == "en" else g[6]
        links = "".join(
            f'<a class="amz amz-b" data-band="{bid}" data-where="{where}" href="{escq(url)}" target="_blank" rel="noopener noreferrer sponsored nofollow">{esc(BS.label(k, i, lang))} &rarr;</a>'
            for i, (bid, url) in enumerate(BS.band_links(k)))
        rows += f'<div class="brow" data-cat="{g[1]}"><{h}>{esc(name)}</{h}><div class="amz-links">{links}</div></div>'
    return rows


def budget_section(lang, keys, where):
    if not keys:
        return ""
    t = BS.TXT[lang]
    return (f'<section class="bshop"><h2>{esc(t["h"])}</h2><p class="note-small">{esc(t["p"])} {esc(UI[lang]["aff_note"])}</p>'
            f'{budget_rows(lang, keys, where)}</section>')


def look_section(lang, keys, where):
    """'Shop the look': one complete outfit as tagged Amazon searches, one row per piece."""
    if not keys:
        return ""
    t = SL.TXT[lang]
    i = 0 if lang == "en" else 1
    boxes = ""
    for k in keys:
        name_en, name_hi, items = SL.LOOKS[k]
        rows = "".join(
            f'<li><span class="look-role">{esc(SL.ROLE[r][i])}</span><a class="amz" data-q="{escq(q)}" data-where="{where}" href="{escq(amazon_href(q))}" target="_blank" rel="noopener noreferrer sponsored nofollow">{esc(en if lang == "en" else hi)} &rarr;</a></li>'
            for r, en, hi, q in items)
        boxes += f'<div class="look-box"><h3>{esc(name_en if lang == "en" else name_hi)}</h3><ul class="look-list">{rows}</ul></div>'
    return (f'<section class="look"><h2>{esc(t["h"])}</h2><p class="note-small">{esc(t["p"])} {esc(UI[lang]["aff_note"])}</p>{boxes}</section>')


def gift_section(lang, slug):
    tiers = SL.GIFTS.get(slug)
    if not tiers:
        return ""
    t = SL.GIFT_TXT[lang]
    out = ""
    for lo, hi, items in tiers:
        links = "".join(
            f'<a class="amz amz-b" data-band="gift" data-where="gift-{hi}" href="{escq(SL.search_url(q, lo, hi))}" target="_blank" rel="noopener noreferrer sponsored nofollow">{esc(en if lang == "en" else hn)} &rarr;</a>'
            for en, hn, q in items)
        out += f'<div class="brow"><h3>{esc(SL.gift_heading(lo, hi, lang))}</h3><div class="amz-links">{links}</div></div>'
    return f'<section class="bshop gift" id="gifts"><h2>{esc(t["h"])}</h2><p class="note-small">{esc(t["p"])} {esc(UI[lang]["aff_note"])}</p>{out}</section>'


def bullet_html(text):
    if ": " in text:
        head, rest = text.split(": ", 1)
        if len(head) <= 40:
            return f"<li><strong>{esc(head)}:</strong> {esc(rest)}</li>"
    return f"<li>{esc(text)}</li>"


def document(lang, title, desc, body, extra_head="", kind=None, slug=None, og_img=None):
    assert len(desc) <= 175, (title, len(desc))
    if kind:
        extra_head = seo_head(lang, kind, slug, title, desc, og_img=og_img) + extra_head
    if kind != "home" and "amazon.in/" in body:
        assert '<main class="inner">' in body, title
        body = body.replace('<main class="inner">', f'<main class="inner"><p class="aff-top">{esc(UI[lang]["disclosure"])}</p>', 1)
    full = f"{title} | The Vedika Edit"
    page_title = full if len(full) <= 62 else title
    return f"""<!doctype html>
<html lang="{UI[lang]['htmllang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(page_title)}</title>
<meta name="description" content="{escq(desc)}">
<meta name="p:domain_verify" content="4a6755aecb58f4907e9792dc07021c1c"/>
{FONT_LINKS}
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="stylesheet" href="style.css">
{extra_head}<script src="config.js" defer></script>
</head>
<body>
{body}
</body>
</html>
"""


def header_band(lang, en_file, hi_file, label, h1, updated=True):
    u = UI[lang]
    home = fname(lang, "home")
    upd = f'<p class="updated">{esc(u["g_updated"])}</p>' if updated else ""
    return f"""<div class="band-hero">
  <div class="inner">
    <header class="top">
      <a class="brand" href="{home}"><img class="brand-mark" src="logo-mark.png" width="26" height="35" alt="">The Vedika <i>Edit</i></a>
      <div class="top-right">
        <nav aria-label="{escq(u['nav_aria'])}"><a class="nav-home" href="{home}">{esc(u['g_home'])}</a><a href="{home}#finder">{esc(u['nav_finder'])}</a><a href="{home}#guides">{esc(u['nav_guides'])}</a>{COLL_NAV(lang)}{FAM_NAV(lang)}{BLOG_NAV(lang)}</nav>
        {lang_switcher(lang, en_file, hi_file)}
      </div>
    </header>
    <nav class="crumbs" aria-label="{escq(u['crumb_aria'])}"><a href="{home}">{esc(u['g_home'])}</a> &rsaquo; <a href="{home}#guides">{esc(u['g_guides'])}</a> &rsaquo; {esc(h1)}</nav>
    <span class="label">{esc(label)}</span>
    <h1>{esc(h1)}</h1>
    {upd}
  </div>
</div>"""


def table_split(lang, title, names, amounts, total):
    u = UI[lang]
    assert len(names) == len(amounts) and sum(amounts) == total, (title, sum(amounts), total)
    cols = ["#B0125B", "#E2B04A", "#1F7A6E", "#5A1A55", "#C2410C", "#3B5BA9"]
    rows = "".join(f'<tr><td><i class="dot" style="background:{cols[i % 6]}"></i>{esc(n)}</td><td>{rupee(a)}</td></tr>' for i, (n, a) in enumerate(zip(names, amounts)))
    bar = "".join(f'<span style="flex:{a};background:{cols[i % 6]}"></span>' for i, a in enumerate(amounts))
    return f"""<section>
  <h2>{esc(title)}</h2>
  <div class="split-bar" aria-hidden="true">{bar}</div>
  <div class="tbl-wrap"><table class="tbl"><thead><tr><th>{esc(u['th_item'])}</th><th>{esc(u['th_budget'])}</th></tr></thead><tbody>{rows}</tbody>
  <tfoot><tr><td>{esc(u['total'])}</td><td>{rupee(total)}</td></tr></tfoot></table></div>
  <p class="note-small">{esc(u['split_note'])}</p>
</section>"""


def table_mix(lang, title, rows):
    u = UI[lang]
    body = "".join(f"<tr><td>{esc(a)}</td><td>{esc(b)}</td></tr>" for a, b in rows)
    return f"""<section>
  <h2>{esc(title)}</h2>
  <div class="tbl-wrap"><table class="tbl mix"><thead><tr><th>{esc(u['th_day'])}</th><th>{esc(u['th_look'])}</th></tr></thead><tbody>{body}</tbody></table></div>
</section>"""


def guide_page(g, lang):
    u, t = UI[lang], g[lang]
    assert len(g["qs"]) == len(t["links"]), g["slug"]
    parts = ['<section class="lead">' + "".join(f"<p>{esc(p)}</p>" for p in t["intro"]) + "</section>"]
    for s in t["sections"]:
        inner = ""
        if s.get("paras"):
            inner += "".join(f"<p>{esc(p)}</p>" for p in s["paras"])
        if s.get("bullets"):
            inner += '<ul class="checklist">' + "".join(bullet_html(b) for b in s["bullets"]) + "</ul>"
        parts.append(f"<section><h2>{esc(s['h'])}</h2>{inner}</section>")
    if t.get("mix"):
        parts.append(table_mix(lang, *t["mix"]))
    if t.get("split"):
        parts.append(table_split(lang, t["split"][0], t["split"][1], g["amounts"], g["total"]))
    if t.get("mistakes"):
        parts.append(f"<section><h2>{esc(u['mistakes_h'])}</h2><ul class=\"checklist\">" + "".join(bullet_html(m) for m in t["mistakes"]) + "</ul></section>")
    links = "".join(
        f'<a class="amz" data-q="{escq(q)}" href="{escq(amazon_href(q))}" target="_blank" rel="noopener noreferrer sponsored nofollow">{esc(l)} &rarr;</a>'
        for l, q in zip(t["links"], g["qs"]))
    _lk = look_section(lang, SL.GUIDE_LOOKS.get(g["slug"], []), "look-" + g["slug"][:30])
    if _lk:
        parts.append(_lk)
    _bs = budget_section(lang, BS.groups_for_guide(g["slug"]), "guide-" + g["slug"][:30])
    if _bs:
        parts.append(_bs)
    parts.append(f"""<section>
  <h2>{esc(u['amazon_h'])}</h2>
  <p class="note-small">{esc(u['aff_note'])}</p>
  <div class="amz-links">{links}</div>
</section>""")
    faq = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in t["faq"])
    parts.append(f"<section><h2>{esc(u['faq_h'])}</h2><div>{faq}</div></section>")
    parts.append(wa_follow(lang, "guide-" + g["slug"][:30]))
    parts.insert(1, wa_mini(lang, "guide-top-" + g["slug"][:26]))
    parts.append(f"""<section class="cta"><h2>{esc(u['cta_h'])}</h2>
  <p>{esc(u['cta_p'])}</p>
  <a href="{fname(lang, 'home')}#finder">{esc(u['cta_btn'])}</a></section>""")
    rel = "".join(
        f'<a class="gcard" href="{fname(lang, "guide", r)}">{gcard_thumb(r, by_slug[r][lang]["h1"], lang)}<span class="glabel">{esc(by_slug[r][lang]["label"])}</span><h3>{esc(by_slug[r][lang]["h1"])}</h3><p>{esc(by_slug[r][lang]["card"])}</p><span class="go">{esc(u["read"])} &rarr;</span></a>'
        for r in g["related"])
    parts.append(f'<section><h2>{esc(u["related_h"])}</h2><div class="guides">{rel}</div></section>')

    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}
    ld = json.dumps(faq_ld, ensure_ascii=False).replace("</", "<\\/")
    extra = f'<script type="application/ld+json">{ld}</script>\n'
    body = (header_band(lang, fname("en", "guide", g["slug"]), fname("hi", "guide", g["slug"]), t["label"], t["h1"])
            + '\n<main class="inner"><article class="article">\n' + (f'<figure class="gphoto">{hero_img(PHOTO_OF[g["slug"]], t["h1"], lang=lang)}<figcaption>{photo_note(PHOTO_OF[g["slug"]], lang)}</figcaption></figure>\n' if g["slug"] in PHOTO_OF else "") + "\n".join(parts) + "\n</article></main>\n" + footer(lang))
    return document(lang, t["h1"], t["desc"], body, extra, "guide", g["slug"], og_img=og_for(PHOTO_OF[g["slug"]]) if g["slug"] in PHOTO_OF else None)



COLL_TXT = {
    "en": {"nav": "Collection", "h1": "Our Collection", "label": "Hand-picked",
           "title": "Our Collection: hand-picked Amazon fashion finds",
           "desc": "Hand-picked budget fashion finds from Amazon India, added one by one by the Vedika Edit team.",
           "lede": "Pieces we like, added one at a time. Each button opens the product on Amazon.",
           "btn": "Check price on Amazon", "lists_h": "Browse by occasion", "tips_h": "How to choose", "faq_h": "Quick answers", "in_lists": "Also see", "picks_in": "Our picks", "arts_h": "Read next", "details": "Details", "facts_h": "What to know", "before_h": "Before you buy", "before": "Check the size chart, the return window and recent reviews on the Amazon page. Price and stock change, so look at the live page.", "share": "Share", "wa": "WhatsApp", "pin": "Pinterest", "more": "More like this", "back": "Back to the Collection", "search_ph": "Search the collection (kurta, green, lehenga...)", "nomatch": "Nothing matches your search yet.", "ptitle": "%s: details and where to buy",  "all": "All", "cats_aria": "Filter by category", "bands_aria": "Filter by budget", "picks_h": "Fresh picks", "picks_p": "The newest pieces we added. Tap to see the latest price on Amazon.", "picks_all": "See the full collection", "why": "Our note", "empty": "No picks in this category yet. We are adding them one by one. Meanwhile you can browse it on Amazon.",
           "note": "Price and availability change on Amazon, so check the product page. As an Amazon Associate I earn from qualifying purchases."},
    "hi": {"nav": "कलेक्शन", "h1": "हमारा कलेक्शन", "label": "चुनी हुई पसंद",
           "title": "हमारा कलेक्शन: अमेज़न से चुने हुए फैशन फाइंड्स",
           "desc": "अमेज़न इंडिया से बजट फैशन की चुनी हुई चीज़ें, जो द वेदिका एडिट टीम एक-एक करके जोड़ती है।",
           "lede": "वो चीज़ें जो हमें पसंद हैं, एक-एक करके जोड़ी गई। हर बटन अमेज़न पर प्रोडक्ट खोलता है।",
           "btn": "अमेज़न पर कीमत देखें", "lists_h": "मौके के हिसाब से देखें", "tips_h": "कैसे चुनें", "faq_h": "छोटे जवाब", "in_lists": "यह भी देखें", "picks_in": "हमारे पिक्स", "arts_h": "आगे पढ़ें", "details": "विवरण", "facts_h": "जानने लायक बातें", "before_h": "खरीदने से पहले", "before": "अमेज़न पेज पर साइज़ चार्ट, रिटर्न की अवधि और हाल के रिव्यू ज़रूर देखें। कीमत और स्टॉक बदलते रहते हैं, इसलिए लाइव पेज देखें।", "share": "शेयर करें", "wa": "WhatsApp", "pin": "Pinterest", "more": "ऐसे और पिक्स", "back": "कलेक्शन पर वापस", "search_ph": "कलेक्शन में खोजें (कुर्ता, हरा, लहंगा...)", "nomatch": "आपकी खोज से अभी कुछ नहीं मिला।", "ptitle": "%s: विवरण और कहाँ से खरीदें",  "all": "सभी", "cats_aria": "कैटेगरी से फ़िल्टर करें", "bands_aria": "बजट से फ़िल्टर करें", "picks_h": "आज के नए पिक्स", "picks_p": "सबसे नए जोड़े गए प्रोडक्ट। अमेज़न पर ताज़ा कीमत देखने के लिए टैप करें।", "picks_all": "पूरा कलेक्शन देखें", "why": "हमारी राय", "empty": "इस कैटेगरी में अभी कोई पसंद नहीं जुड़ी है। हम एक-एक करके जोड़ रहे हैं। तब तक आप इसे अमेज़न पर देख सकते हैं।",
           "note": "कीमत और उपलब्धता अमेज़न पर बदलती रहती है, इसलिए प्रोडक्ट पेज देख लें। एक अमेज़न एसोसिएट के रूप में मैं योग्य खरीदारी से कमाई करती हूँ।"},
}


def COLL_NAV(lang):
    return f'<a href="{fname(lang, "collection")}">{esc(COLL_TXT[lang]["nav"])}</a>' if COLLECTION else ""


def COLL_FOOT(lang):
    return f'<a href="{fname(lang, "collection")}">{esc(COLL_TXT[lang]["nav"])}</a> &middot; ' if COLLECTION else ""


def _coll_href(url):
    host = urllib.parse.urlparse(url).netloc.lower()
    assert host in ("amzn.to", "amzn.in", "www.amazon.in", "amazon.in"), url
    if host.endswith("amazon.in") and "tag=" not in url:
        url += ("&" if "?" in url else "?") + "tag=thevedikaedit-21"
    return url


PH_NOTE = {"en": "See the real photos on Amazon", "hi": "असली फ़ोटो Amazon पर देखें"}
PH_ALT = {"en": "No photo shown for this pick. See the real product photos on Amazon.",
          "hi": "इस पिक की फ़ोटो यहाँ नहीं है। प्रोडक्ट की असली फ़ोटो Amazon पर देखें।"}


def product_visual(p, lang, eager=False):
    """Card / product-page picture. A product gets a stock photo only when the photo shows the same kind of
    garment in the same colour; otherwise "photo": None and a plain category tile (never a different product)."""
    if p.get("photo"):
        return photo_img(p["photo"], p[lang]["name"], eager=eager, lang=lang)
    return (f'<div class="cph" role="img" aria-label="{escq(PH_ALT[lang])}"><span class="cph-tag">{esc(p[lang]["tag"])}</span>'
            f'<span class="cph-note">{esc(PH_NOTE[lang])}</span></div>')


BAND_TXT = {"budget": ("Budget-friendly", "बजट में"), "mid": ("Mid-range", "मिड-रेंज"), "premium": ("Premium", "प्रीमियम")}


def pcard(p, lang, where, h="h3", note=True):
    """One affiliate product card (photo, tag, name, note, optional own opinion, tracked button)."""
    import re as _re
    t = p[lang]
    m = _re.search(r"/dp/([A-Z0-9]{10})", p["url"])
    asin = m.group(1) if m else "x"
    why = p.get("why", {}).get(lang, "")
    why_html = f'<p class="cwhy">{esc(COLL_TXT[lang]["why"])}: {esc(why)}</p>' if why else ""
    note_html = f'<p>{esc(t["note"])}</p>' if note else ""
    band = f' data-band="{p["band"]}"' if p.get("band") else ""
    return (f'<article class="ccard" data-cat="{p["cat"]}"{band}>{product_visual(p, lang)}'
            f'<div class="cbody"><span class="ctag">{esc(t["tag"])}</span><{h}>{esc(t["name"])}</{h}>{note_html}{why_html}'
            f'<a class="clink" href="{fname(lang, "product", asin.lower())}">{esc(COLL_TXT[lang]["details"])} &rarr;</a>'
            f'<a class="cbtn" data-pick="{asin}" data-where="{where}" data-cat="{p["cat"]}" href="{escq(_coll_href(p["url"]))}" target="_blank" rel="noopener noreferrer sponsored nofollow">{esc(COLL_TXT[lang]["btn"])} &rarr;</a></div></article>')


def picks_section(lang, n=4):
    if not COLLECTION:
        return ""
    c = COLL_TXT[lang]
    items = list(reversed(COLLECTION))[:n]
    cards = "".join(pcard(p, lang, "home", note=False) for p in items)
    return (f'<section id="picks" aria-labelledby="picks-h"><div class="section-head"><span class="label">{esc(c["label"])}</span>'
            f'<h2 id="picks-h">{esc(c["picks_h"])}</h2><p class="now">{esc(c["picks_p"])}</p></div>'
            f'<div class="cgrid">{cards}</div>'
            f'<p class="picks-more"><a class="cbtn" href="{fname(lang, "collection")}">{esc(c["picks_all"])} &rarr;</a></p></section>')


def share_row(lang, page_file, text, photo):
    c = COLL_TXT[lang]
    page = f"{SITE_URL}/{page_file}"
    q = lambda v: urllib.parse.quote(v, safe="")
    links = [("WhatsApp", "whatsapp", "https://wa.me/?text=" + q(f"{text} {page}")),
             ("Facebook", "facebook", "https://www.facebook.com/sharer/sharer.php?u=" + q(page)),
             ("X", "x", f"https://twitter.com/intent/tweet?text={q(text)}&url={q(page)}"),
             ("Telegram", "telegram", f"https://t.me/share/url?url={q(page)}&text={q(text)}")]
    out = []
    for name, icon, url in links:
        img = f'<img src="share/{icon}.png" alt="" width="24" height="24" loading="lazy">'
        if icon == "x":  # black logo on light theme, white logo on dark theme
            img = f'<picture><source srcset="share/x-white.png" media="(prefers-color-scheme: dark)">{img}</picture>'
        out.append(f'<a href="{escq(url)}" target="_blank" rel="noopener noreferrer" aria-label="{esc(c["share"])}: {name}" title="{name}">{img}</a>')
    return f'<div class="share"><span>{esc(c["share"])}:</span>{"".join(out)}</div>'


PDP_PHOTO_NOTE = {"en": "Illustrative stock photo (Unsplash), not this product. See the real photos on Amazon.",
                  "hi": "सिर्फ़ उदाहरण के लिए स्टॉक फ़ोटो (Unsplash), यह प्रोडक्ट नहीं। असली फ़ोटो Amazon पर देखें।"}


def pdp_note(name, lang):
    by = PHOTO_DESC[name].get("by")
    if not by:
        return PDP_PHOTO_NOTE[lang]
    return (f"Illustrative stock photo by {esc(by)} (Unsplash), not this product. See the real photos on Amazon." if lang == "en"
            else f"सिर्फ़ उदाहरण के लिए स्टॉक फ़ोटो: {esc(by)} (Unsplash), यह प्रोडक्ट नहीं। असली फ़ोटो Amazon पर देखें।")


def product_page(p, lang):
    import re as _re
    c = COLL_TXT[lang]
    t = p[lang]
    asin = _re.search(r"/dp/([A-Z0-9]{10})", p["url"]).group(1)
    home = fname(lang, "home")
    crumbs = (f'<a href="{home}">{esc(UI[lang]["g_home"])}</a> &rsaquo; <a href="{fname(lang, "collection")}">{esc(c["nav"])}</a> &rsaquo; {esc(t["tag"])}')
    facts = p.get("facts", {}).get(lang, [])
    facts_html = (f'<h2>{esc(c["facts_h"])}</h2><ul class="checklist">' + "".join(bullet_html(x) for x in facts) + "</ul>") if facts else ""
    why = p.get("why", {}).get(lang, "")
    why_html = f'<p><em>{esc(c["why"])}: {esc(why)}</em></p>' if why else ""
    faq = p.get("faq", {}).get(lang, [])
    faq_html = (f'<h2>{esc(c["faq_h"])}</h2>' + "".join(f'<details class="faq"><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faq)) if faq else ""
    in_lists = [L for L in LISTS if L["occ"] in p.get("occ", [])]
    lists_html = (f'<p class="note-small">{esc(c["in_lists"])}: ' + " &middot; ".join(f'<a class="clink" href="{fname(lang, "list", L["slug"])}">{esc(L[lang]["h1"])}</a>' for L in in_lists) + "</p>") if in_lists else ""
    others = [q for q in COLLECTION if q["cat"] == p["cat"] and q is not p][:3]
    more = (f'<section><h2>{esc(c["more"])}</h2><div class="cgrid cgrid-in">' + "".join(pcard(q, lang, "product-more", note=False) for q in others) + "</div></section>") if others else ""
    # Thin-page fix: same-category Journal articles and budget searches (no new claims about this product)
    arts = sorted([x for x in ARTICLES if x["cat"] == p["cat"]], key=lambda x: x["date"], reverse=True)[:3]
    if arts:
        more += f'<section><h2>{esc(c["arts_h"])}</h2><div class="guides">' + "".join(article_card(lang, x) for x in arts) + "</div></section>"
    more += budget_section(lang, BS.CAT_DEFAULT.get(p["cat"], []), "product-budget")
    body = (journal_band(lang, "product", asin.lower(), crumbs, t["tag"], t["name"])
            + f'\n<main class="inner"><div class="pdp"><div>{product_visual(p, lang, eager=True)}{('<p class="pdp-note">' + pdp_note(p["photo"], lang) + '</p>') if p.get("photo") else ""}</div><div>'
            f'<p>{esc(t["note"])}</p>{why_html}{facts_html}'
            f'{faq_html}<h2>{esc(c["before_h"])}</h2><p>{esc(c["before"])}</p>'
            f'<p><a class="cbtn" data-pick="{asin}" data-where="product" data-cat="{p["cat"]}" href="{escq(_coll_href(p["url"]))}" target="_blank" rel="noopener noreferrer sponsored nofollow">{esc(c["btn"])} &rarr;</a></p>'
            f'{share_row(lang, fname(lang, "product", asin.lower()), t["name"], p.get("photo") or "hero1")}'
            f'{lists_html}<p class="note-small">{esc(c["note"])}</p></div></div>{more}'
            f'<p><a class="clink" href="{fname(lang, "collection")}">&larr; {esc(c["back"])}</a></p></main>\n' + footer(lang))
    title = (c["ptitle"] % t["name"])
    desc = (t["note"] if len(t["note"]) <= 170 else t["note"][:167] + "...")
    extra = ""
    if faq:
        ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
        extra = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>\n"
    return document(lang, title if len(title) <= 70 else t["name"], desc, body, extra, "product", asin.lower(), og_img=og_for(p["photo"]))


def list_page(L, lang):
    c = COLL_TXT[lang]
    t = L[lang]
    home = fname(lang, "home")
    items = [p for p in COLLECTION if L["occ"] in p.get("occ", [])]
    crumbs = (f'<a href="{home}">{esc(UI[lang]["g_home"])}</a> &rsaquo; <a href="{fname(lang, "collection")}">{esc(c["nav"])}</a> &rsaquo; {esc(t["h1"])}')
    cards = "".join(pcard(p, lang, "list-" + L["slug"], h="h2") for p in items)
    tips = '<ul class="checklist">' + "".join(bullet_html(x) for x in t["tips"]) + "</ul>"
    by = {x["slug"]: x for x in ARTICLES}
    arts = [by[r] for r in L.get("cat_articles", []) if r in by]
    arts_html = (f'<section><h2>{esc(c["arts_h"])}</h2><div class="guides">' + "".join(article_card(lang, a) for a in arts) + "</div></section>") if arts else ""
    body = (journal_band(lang, "list", L["slug"], crumbs, c["picks_in"], t["h1"])
            + f'\n<main class="inner">{wa_mini(lang, "picks-top")}<article class="article">' + "".join(f"<p>{esc(x)}</p>" for x in t["intro"]) + "</article>"
            + f'<div class="cgrid">{cards}</div>'
            + f'<article class="article"><section><h2>{esc(c["tips_h"])}</h2>{tips}</section></article>'
            + arts_html
            + share_row(lang, fname(lang, "list", L["slug"]), t["h1"], (items[0].get("photo") or "hero1") if items else "hero1")
            + f'<p class="note-small">{esc(c["note"])}</p><p><a class="clink" href="{fname(lang, "collection")}">&larr; {esc(c["back"])}</a></p></main>\n' + footer(lang))
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": t["h1"], "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": p[lang]["name"], "url": f"{SITE_URL}/{fname(lang, 'product', re.search(r'/dp/([A-Z0-9]{10})', p['url']).group(1).lower())}"} for i, p in enumerate(items)]}
    extra = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>\n"
    return document(lang, t["title"], t["desc"], body, extra, "list", L["slug"], og_img=og_for(items[0].get("photo")) if items else None)


GIFT_SLUG = "gift-ideas-for-women-under-500-1000-2000"
GIFT_LINK_TXT = {"en": "New: January gift guide, ideas under ₹500, ₹1,000 and ₹2,000",
                 "hi": "नया: जनवरी गिफ़्ट गाइड, ₹500, ₹1,000 और ₹2,000 तक के तोहफ़े"}


def gift_link(lang):
    if not any(a["slug"] == GIFT_SLUG for a in ARTICLES):
        return ""
    return f'<a class="gift-link" href="{fname(lang, "article", GIFT_SLUG)}">{esc(GIFT_LINK_TXT[lang])} &rarr;</a>'


def collection_page(lang):
    from i18n_ui import CAT_Q
    c = COLL_TXT[lang]
    u = UI[lang]
    names = [n for n, _ in HOME[lang]["cats"]]
    cards = ""
    for p in COLLECTION:
        assert p["cat"] in CAT_SLUGS, p["cat"]
        assert not p.get("photo") or os.path.exists(os.path.join(HERE, "assets", "photos", p["photo"] + ".webp")), p["photo"]
        cards += pcard(p, lang, "collection", h="h2")
    counts = {s: sum(1 for p in COLLECTION if p["cat"] == s) for s in CAT_SLUGS}
    chips = f'<a class="chip" href="#all" data-f="all">{esc(c["all"])}</a>' + "".join(
        f'<a class="chip" href="#{s}" data-f="{s}">{esc(n)}</a>' for s, n in zip(CAT_SLUGS, names))
    lists_row = ('<p class="note-small">' + esc(c["lists_h"]) + ": " + " &middot; ".join(f'<a class="clink" href="{fname(lang, "list", L["slug"])}">{esc(L[lang]["h1"])}</a>' for L in LISTS) + "</p>") if LISTS else ""
    bands_present = [b for b in ("budget", "mid", "premium") if any(p.get("band") == b for p in COLLECTION)]
    bi = 0 if lang == "en" else 1
    bchips = ('<div class="chips chips-b" role="navigation" aria-label="' + escq(c["bands_aria"]) + '">' + "".join(
        f'<a class="chip" href="#b-{b}" data-f="b-{b}">{esc(BAND_TXT[b][bi])}</a>' for b in bands_present) + "</div>") if bands_present else ""
    empties = "".join(
        f'<div class="cempty" data-empty="{s}" hidden><p>{esc(c["empty"])}</p>'
        f'<a class="cbtn" data-q="{escq(q)}" href="{escq(amazon_href(q))}" target="_blank" rel="noopener noreferrer sponsored nofollow">{esc(n)} &rarr; Amazon</a></div>'
        for s, n, q in zip(CAT_SLUGS, names, CAT_Q) if counts[s] == 0)
    bt = BS.TXT[lang]
    bshop = ""
    for s, n in zip(CAT_SLUGS, names):
        keys = [g[0] for g in BS.GROUPS if g[1] == s and g[0] not in BS.ARTICLE_ONLY]
        if keys:
            bshop += f'<details class="bcat" data-cat="{s}"><summary><h3 class="bcat-h">{esc(n)}</h3></summary>{budget_rows(lang, keys, "collection-budget", h="h4")}</details>'
    bshop = (f'<section class="bshop" id="budget" aria-labelledby="budget-h"><h2 id="budget-h">{esc(bt["h"])}</h2>'
             f'<p class="note-small">{esc(bt["p"])}</p>{bshop}</section>')
    js = """<script>
(function () {
  var qb = document.getElementById("cq"), nm = document.getElementById("cnomatch"), chips = document.querySelectorAll(".chip"), cards = document.querySelectorAll(".ccard"), empties = document.querySelectorAll(".cempty");
  function show() {
    var f = (location.hash || "#all").slice(1) || "all", n = 0, i, term = (qb.value || "").trim().toLowerCase();
    if (!document.querySelector('.chip[data-f="' + f + '"]')) f = "all";
    for (i = 0; i < cards.length; i++) { var on = f === "all" || cards[i].getAttribute("data-cat") === f || "b-" + cards[i].getAttribute("data-band") === f;
      if (on && term && cards[i].textContent.toLowerCase().indexOf(term) < 0) on = false; cards[i].hidden = !on; if (on) n++; }
    var bc = document.querySelectorAll(".bcat");
    for (i = 0; i < bc.length; i++) { bc[i].hidden = !(f === "all" || f.indexOf("b-") === 0 || bc[i].getAttribute("data-cat") === f); if (bc[i].getAttribute("data-cat") === f) bc[i].open = true; }
    for (i = 0; i < empties.length; i++) empties[i].hidden = !(n === 0 && !term && empties[i].getAttribute("data-empty") === f);
    nm.hidden = !(n === 0 && term);
    for (i = 0; i < chips.length; i++) { if (chips[i].getAttribute("data-f") === f) chips[i].setAttribute("aria-current", "true"); else chips[i].removeAttribute("aria-current"); }
  }
  window.addEventListener("hashchange", show); qb.addEventListener("input", show); show();
})();
</script>"""
    home = fname(lang, "home")
    body = f"""<div class="band-hero">
  <div class="inner">
    <header class="top">
      <a class="brand" href="{home}"><img class="brand-mark" src="logo-mark.png" width="26" height="35" alt="">The Vedika <i>Edit</i></a>
      <div class="top-right">
        <nav aria-label="{escq(u['nav_aria'])}"><a class="nav-home" href="{home}">{esc(u['g_home'])}</a><a href="{home}#finder">{esc(u['nav_finder'])}</a><a href="{home}#guides">{esc(u['nav_guides'])}</a>{COLL_NAV(lang)}{FAM_NAV(lang)}{BLOG_NAV(lang)}</nav>
        {lang_switcher(lang, fname('en', 'collection'), fname('hi', 'collection'))}
      </div>
    </header>
    <nav class="crumbs" aria-label="{escq(u['crumb_aria'])}"><a href="{home}">{esc(u['g_home'])}</a> &rsaquo; {esc(c['h1'])}</nav>
    <span class="label">{esc(c['label'])}</span>
    <h1>{esc(c['h1'])}</h1>
    <p class="updated">{esc(c['lede'])}</p>
  </div>
</div>
<main class="inner">{wa_mini(lang, "collection-top")}{gift_link(lang)}{family_link(lang)}{lists_row}<input class="csearch" id="cq" type="search" placeholder="{escq(c['search_ph'])}" aria-label="{escq(c['search_ph'])}"><div class="chips" role="navigation" aria-label="{escq(c['cats_aria'])}">{chips}</div>{bchips}
{"".join(f'<span id="{s}"></span>' for s in ["all"] + CAT_SLUGS + ["b-" + b for b in bands_present])}<div class="cgrid">{cards}</div>{empties}
<div class="cempty" id="cnomatch" hidden><p>{esc(c['nomatch'])}</p></div>{bshop}<p class="note-small cnote">{esc(c['note'])}</p></main>
""" + footer(lang) + js
    return document(lang, c["title"], c["desc"], body, "", "collection")


BLOG_TXT = {
    "en": {"nav": "Journal", "h1": "The Journal", "label": "Style notes",
           "title": "The Journal: budget fashion advice for Indian women",
           "desc": "Simple, honest advice on kurtis, sarees, fabrics and festive outfits from The Vedika Edit, written with the help of AI tools.",
           "lede": "Plain, useful advice on what to wear and what to check before you buy.",
           "read": "Read", "crumb": "Journal", "coll_h": "Picks from our Collection", "coll_p": "Hand-picked pieces related to this article.",
           "coll_all": "See the whole Collection", "shop_h": "Browse on Amazon", "faq_h": "Quick answers", "more_h": "More from the Journal",
           "pub": "Published", "upd": "Updated", "by": "By Priya", "months": ["January","February","March","April","May","June","July","August","September","October","November","December"]},
    "hi": {"nav": "जर्नल", "h1": "द जर्नल", "label": "स्टाइल नोट्स",
           "title": "द जर्नल: भारतीय महिलाओं के लिए बजट फैशन की सलाह",
           "desc": "कुर्ती, साड़ी, फैब्रिक और त्योहारी आउटफिट पर द वेदिका एडिट की सरल और ईमानदार सलाह, AI टूल्स की मदद से लिखी गई।",
           "lede": "क्या पहनें और खरीदने से पहले क्या देखें, इस पर सीधी और काम की सलाह।",
           "read": "पढ़ें", "crumb": "जर्नल", "coll_h": "हमारे कलेक्शन से चुनी हुई चीज़ें", "coll_p": "इस लेख से जुड़ी चुनी हुई चीज़ें।",
           "coll_all": "पूरा कलेक्शन देखें", "shop_h": "अमेज़न पर देखें", "faq_h": "छोटे जवाब", "more_h": "जर्नल से और पढ़ें",
           "pub": "प्रकाशित", "upd": "अपडेट", "by": "लेखक: प्रिया", "months": ["जनवरी","फ़रवरी","मार्च","अप्रैल","मई","जून","जुलाई","अगस्त","सितंबर","अक्टूबर","नवंबर","दिसंबर"]},
}


def BLOG_NAV(lang):
    return f'<a href="{fname(lang, "blog")}">{esc(BLOG_TXT[lang]["nav"])}</a>' if ARTICLES else ""


def BLOG_FOOT(lang):
    return f'<a href="{fname(lang, "blog")}">{esc(BLOG_TXT[lang]["nav"])}</a> &middot; ' if ARTICLES else ""


def _pub(lang, iso):
    y, m, d = iso.split("-")
    return f'{int(d)} {BLOG_TXT[lang]["months"][int(m) - 1]} {y}'


def journal_band(lang, kind, slug, crumbs, label, h1, sub=""):
    u = UI[lang]
    home = fname(lang, "home")
    sub_html = f'<p class="updated">{esc(sub)}</p>' if sub else ""
    return f"""<div class="band-hero">
  <div class="inner">
    <header class="top">
      <a class="brand" href="{home}"><img class="brand-mark" src="logo-mark.png" width="26" height="35" alt="">The Vedika <i>Edit</i></a>
      <div class="top-right">
        <nav aria-label="{escq(u['nav_aria'])}"><a class="nav-home" href="{home}">{esc(u['g_home'])}</a><a href="{home}#finder">{esc(u['nav_finder'])}</a><a href="{home}#guides">{esc(u['nav_guides'])}</a>{COLL_NAV(lang)}{FAM_NAV(lang)}{BLOG_NAV(lang)}</nav>
        {lang_switcher(lang, fname('en', kind, slug), fname('hi', kind, slug))}
      </div>
    </header>
    <nav class="crumbs" aria-label="{escq(u['crumb_aria'])}">{crumbs}</nav>
    <span class="label">{esc(label)}</span>
    <h1>{esc(h1)}</h1>
    {sub_html}
  </div>
</div>"""


JF = {"en": {"all": "All", "history": "Fashion history", "look": "Get the look", "season": "Festivals & seasons", "style": "Style & care", "family": "Family & gifts",
             "ph": "Search articles (saree, jhumka, winter…)", "none": "No article matches. Try another word.", "aria": "Article topics", "toc": "In this article"},
      "hi": {"all": "सभी", "history": "फ़ैशन इतिहास", "look": "गेट द लुक", "season": "त्योहार और मौसम", "style": "स्टाइल और देखभाल", "family": "परिवार और तोहफ़े",
             "ph": "लेख खोजें (साड़ी, झुमका, सर्दी…)", "none": "कोई लेख नहीं मिला। दूसरा शब्द आज़माएँ।", "aria": "लेखों के विषय", "toc": "इस लेख में"}}


def art_group(a):
    label = a["en"]["label"].lower()
    if "history" in label:
        return "history"
    if "get the look" in label:
        return "look"
    if a.get("family") or "gift" in label:
        return "family"
    return "season" if "season" in label else "style"


def article_card(lang, a):
    t = a[lang]
    return (f'<a class="gcard" data-g="{art_group(a)}" href='
            f'"{fname(lang, "article", a["slug"])}"><span class="gthumb">{photo_img(a["photo"], t["title"], lang=lang)}</span>'
            f'<span class="glabel">{esc(t["label"])}</span><h3>{esc(t["title"])}</h3><p>{esc(t["card"])}</p>'
            f'<span class="go">{esc(BLOG_TXT[lang]["read"])} &rarr;</span></a>')




def blog_filters(lang):
    c = JF[lang]
    have = {art_group(a) for a in ARTICLES}
    chips = "".join(f'<button type="button" class="chip" data-j="{k}" aria-pressed="{"true" if k == "all" else "false"}">{esc(c[k])}</button>'
                    for k in ("all", "history", "look", "season", "style", "family") if k == "all" or k in have)
    return (f'<div class="jfilter" hidden><input class="csearch" id="jq" type="search" placeholder="{escq(c["ph"])}" aria-label="{escq(c["ph"])}">'
            f'<div class="chips" role="group" aria-label="{escq(c["aria"])}">{chips}</div><p class="note-small" id="jnone" hidden>{esc(c["none"])}</p></div>')


JF_JS = """<script>
(function () {
  var box = document.querySelector(".jfilter"), q = document.getElementById("jq"), chips = box.querySelectorAll(".chip"),
    cards = document.querySelectorAll(".blog-list .gcard"), none = document.getElementById("jnone"), f = "all";
  function show() {
    var term = q.value.trim().toLowerCase(), n = 0, i;
    for (i = 0; i < cards.length; i++) { var on = (f === "all" || cards[i].getAttribute("data-g") === f) && (!term || cards[i].textContent.toLowerCase().indexOf(term) >= 0); cards[i].hidden = !on; if (on) n++; }
    for (i = 0; i < chips.length; i++) chips[i].setAttribute("aria-pressed", chips[i].getAttribute("data-j") === f ? "true" : "false");
    none.hidden = n > 0;
  }
  for (var i = 0; i < chips.length; i++) chips[i].addEventListener("click", function () { f = this.getAttribute("data-j"); show(); });
  q.addEventListener("input", show); box.hidden = false; show();
})();
</script>"""


ARTICLE_LASTMOD_FLOOR = "2026-12-26"  # last change made to every article (byline, Shop by budget / Shop the look); bump when all articles change again
def art_modified(a):
    return max(a["date"], a.get("updated", ""), ARTICLE_LASTMOD_FLOOR)


def art_sortdate(a):  # Journal order: a big rewrite ("updated") counts as new
    return max(a["date"], a.get("updated", ""))


def article_page(a, lang):
    c = BLOG_TXT[lang]
    t = a[lang]
    home = fname(lang, "home")
    parts = ['<section class="lead">' + "".join(f"<p>{esc(p)}</p>" for p in t["intro"]) + "</section>"]
    for n, s in enumerate(t["sections"], 1):
        inner = "".join(f"<p>{esc(p)}</p>" for p in s.get("paras", []))
        if s.get("bullets"):
            inner += '<ul class="checklist">' + "".join(bullet_html(x) for x in s["bullets"]) + "</ul>"
        parts.append(f'<section id="s{n}"><h2>{esc(s["h"])}</h2>{inner}</section>')
    note = photo_note(a["photo"], lang)
    # Optional extra photos inside the body: {"photo": name, "after": section index, "alt": {"en":..,"hi":..}}
    for bp in sorted(a.get("body_photos", []), key=lambda x: -x["after"]):
        parts.insert(bp["after"] + 2, f'<figure class="gphoto">{hero_img(bp["photo"], bp.get("alt", {}).get(lang, ""), lang=lang, eager=False)}<figcaption>{photo_note(bp["photo"], lang)}</figcaption></figure>')
    _gift = gift_section(lang, a["slug"])
    if _gift:
        parts.append(_gift)
    _look = look_section(lang, SL.ARTICLE_LOOKS.get(a["slug"], []), "look-" + a["slug"][:30])
    if _look:
        parts.append(_look)
    picks = [] if a.get("family") else sorted([p for p in COLLECTION if p["cat"] == a["cat"]], key=lambda p: not p.get("photo"))[:3]  # women's picks do not fit Family articles
    if picks:
        cards = "".join(pcard(p, lang, "article-" + a["slug"][:30]) for p in picks)
        if len(parts) >= 3:
            parts.insert(2, f'<aside class="inline-pick"><p class="note-small">{esc(c["coll_h"])}</p><div class="cgrid cgrid-in">{pcard(picks[0], lang, "article-mid-" + a["slug"][:24])}</div></aside>')
        parts.append(f'<section><h2>{esc(c["coll_h"])}</h2><p class="note-small">{esc(c["coll_p"])}</p><div class="cgrid cgrid-in">{cards}</div>'
                     f'<a class="cbtn" href="{fname(lang, "collection")}#{a["cat"]}">{esc(c["coll_all"])} &rarr;</a></section>')
    links = "".join(
        f'<a class="amz" data-q="{escq(q)}" href="{escq(amazon_href(q))}" target="_blank" rel="noopener noreferrer sponsored nofollow">{esc(l_en if lang == "en" else l_hi)} &rarr;</a>'
        for l_en, l_hi, q in a["links"])
    if not _gift:
        parts.append(budget_section(lang, BS.groups_for_article(a["slug"], a["cat"]), "article-" + a["slug"][:30]))
    parts.append(share_row(lang, fname(lang, "article", a["slug"]), t["title"], a["photo"]))
    parts.append(f'<section><h2>{esc(c["shop_h"])}</h2><p class="note-small">{esc(UI[lang]["aff_note"])}</p><div class="amz-links">{links}</div></section>')
    parts.append(f'<section><h2>{esc(c["faq_h"])}</h2>' + "".join(f'<details class="faq"><summary>{esc(q)}</summary><p>{esc(ans)}</p></details>' for q, ans in t["faq"]) + "</section>")
    parts.append(wa_follow(lang, "article-" + a["slug"][:30]))
    parts.insert(1, wa_mini(lang, "article-top-" + a["slug"][:26]))
    toc = "".join(f'<li><a href="#s{n}">{esc(s["h"])}</a></li>' for n, s in enumerate(t["sections"], 1))
    parts.insert(1, f'<nav class="toc" aria-label="{escq(JF[lang]["toc"])}"><p>{esc(JF[lang]["toc"])}</p><ul>{toc}</ul></nav>')
    by = {x["slug"]: x for x in ARTICLES}
    rel = [by[r] for r in a.get("related", []) if r in by]
    if rel:
        parts.append(f'<section><h2>{esc(c["more_h"])}</h2><div class="guides">' + "".join(article_card(lang, r) for r in rel) + "</div></section>")
    page_url = f"{SITE_URL}/{fname(lang, 'article', a['slug'])}"
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": t["title"], "description": t["desc"],
           "datePublished": a["date"], "dateModified": art_modified(a), "inLanguage": "en-IN" if lang == "en" else "hi",
           "author": {"@type": "Person", "name": "Priya" if lang == "en" else "प्रिया"}, "publisher": {"@type": "Organization", "name": "The Vedika Edit"},
           "mainEntityOfPage": page_url, "image": f"{SITE_URL}/{a.get('og') or og_for(a['photo'])}"},
          {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in t["faq"]]}]
    extra = "".join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False).replace("</", "<\\/") + "</script>\n" for x in ld)
    fam = f' &rsaquo; <a href="{fname(lang, "family")}">{esc(FAMILY_TXT[lang]["crumb"])}</a>' if a.get("family") else ""
    crumbs = f'<a href="{home}">{esc(UI[lang]["g_home"])}</a> &rsaquo; <a href="{fname(lang, "blog")}">{esc(c["crumb"])}</a>{fam} &rsaquo; {esc(t["title"])}'
    body = (journal_band(lang, "article", a["slug"], crumbs, t["label"], t["title"], f'{c["by"]} · {c["pub"]}: {_pub(lang, a["date"])}' + (f' · {c["upd"]}: {_pub(lang, a["updated"])}' if a.get("updated") else ""))
            + '\n<main class="inner"><article class="article">\n'
            + f'<figure class="gphoto">{hero_img(a["photo"], t.get("photo_alt", t["title"]), lang=lang)}<figcaption>{note}</figcaption></figure>\n'
            + "\n".join(parts) + (family_link(lang) if a["slug"] == GIFT_SLUG else "") + "\n</article></main>\n" + footer(lang))
    return document(lang, t["title"], t["desc"], body, extra, "article", a["slug"], og_img=a.get("og") or og_for(a["photo"]))


FAMILY_TXT = {
    "en": {"nav": "Family", "crumb": "Family", "label": "For your family", "h1": "Family",
           "title": "Family: kids' ethnic wear, matching outfits and gifts for him",
           "desc": "Guides for the women who shop for the whole family: kids' ethnic wear for weddings and festivals, couple and family matching outfits, and gift ideas for husband or father.",
           "lede": "The Vedika Edit is about women's fashion. These guides help when you are also shopping for your kids, your husband or your father.",
           "link": "Family: kids' ethnic wear, matching outfits and gifts for him"},
    "hi": {"nav": "परिवार", "crumb": "परिवार", "label": "आपके परिवार के लिए", "h1": "परिवार",
           "title": "परिवार: बच्चों के एथनिक कपड़े, मैचिंग आउटफ़िट और उनके लिए तोहफ़े",
           "desc": "पूरे परिवार की खरीदारी करने वाली महिलाओं के लिए गाइड: शादी और त्योहार के लिए बच्चों के एथनिक कपड़े, कपल और परिवार के मैचिंग आउटफ़िट, और पति या पिता के लिए तोहफ़ों के आइडिया।",
           "lede": "द वेदिका एडिट महिलाओं के फ़ैशन के बारे में है। जब आप बच्चों, पति या पिता के लिए भी खरीदारी करती हैं, तब ये गाइड काम आती हैं।",
           "link": "परिवार: बच्चों के एथनिक कपड़े, मैचिंग आउटफ़िट और उनके लिए तोहफ़े"},
}
FAMILY = [a for a in ARTICLES if a.get("family")]


def FAM_NAV(lang):
    return f'<a href="{fname(lang, "family")}">{esc(FAMILY_TXT[lang]["nav"])}</a>' if FAMILY else ""


FAM_CARD = {
    "en": {"label": "For your family", "h": "Shopping for the family too?",
           "p": "Kids' ethnic wear for weddings and festivals, couple matching outfits, and gift ideas for your husband or father.",
           "btn": "See Family guides", "cr": "Illustrative stock photos by Amish Thakkar and Joydeep Sensarma (Unsplash)."},
    "hi": {"label": "आपके परिवार के लिए", "h": "परिवार के लिए भी खरीदारी कर रही हैं?",
           "p": "शादी और त्योहार के लिए बच्चों के एथनिक कपड़े, कपल मैचिंग आउटफ़िट, और पति या पिता के लिए तोहफ़ों के आइडिया।",
           "btn": "परिवार गाइड देखें", "cr": "सिर्फ़ उदाहरण के लिए स्टॉक फ़ोटो: Amish Thakkar और Joydeep Sensarma (Unsplash)।"},
}


def family_card(lang, where="home"):
    """Photo banner to the Family section (home after categories, Journal top)."""
    if not FAMILY:
        return ""
    c = FAM_CARD[lang]
    m1, m2 = hero_file("u-couple-red-gold-pool", 360, 0.75, 0.45, 72), hero_file("u-couple-red-gold-pool", 640, 0.75, 0.45, 72)
    k = hero_file("u-girl-red-lehenga-dandiya", 220, 1.25, 0.30, 72)
    return (f'<section class="fam-sec fam-{where}" aria-labelledby="fam-h-{where}"><a class="fam-card" href="{fname(lang, "family")}">'
            f'<span class="fam-pics" aria-hidden="true"><img class="fm" src="{m2[0]}" srcset="{m1[0]} 360w, {m2[0]} 640w" sizes="(max-width: 700px) calc(100vw - 32px), 360px" width="{m2[1]}" height="{m2[2]}" alt="" loading="lazy" decoding="async">'
            f'<img class="fk" src="{k[0]}" width="{k[1]}" height="{k[2]}" alt="" loading="lazy" decoding="async"></span>'
            f'<span class="fam-body"><span class="label">{esc(c["label"])}</span><span class="fam-h" id="fam-h-{where}" role="heading" aria-level="2">{esc(c["h"])}</span>'
            f'<span class="fam-p">{esc(c["p"])}</span><span class="fam-btn">{esc(c["btn"])} &rarr;</span><small class="fam-cr">{esc(c["cr"])}</small></span></a></section>')


def family_link(lang):
    return f'<a class="gift-link" href="{fname(lang, "family")}">{esc(FAMILY_TXT[lang]["link"])} &rarr;</a>' if FAMILY else ""


def family_page(lang):
    c = FAMILY_TXT[lang]
    home = fname(lang, "home")
    crumbs = (f'<a href="{home}">{esc(UI[lang]["g_home"])}</a> &rsaquo; <a href="{fname(lang, "blog")}">{esc(BLOG_TXT[lang]["crumb"])}</a>'
              f' &rsaquo; {esc(c["crumb"])}')
    cards = "".join(article_card(lang, a) for a in sorted(FAMILY, key=lambda x: (x["date"], x["slug"]), reverse=True))
    body = (journal_band(lang, "family", None, crumbs, c["label"], c["h1"], c["lede"])
            + f'\n<main class="inner">{wa_mini(lang, "family-top")}<div class="guides blog-list">{cards}</div></main>\n' + footer(lang))
    return document(lang, c["title"], c["desc"], body, "", "family")


def blog_page(lang):
    c = BLOG_TXT[lang]
    home = fname(lang, "home")
    crumbs = f'<a href="{home}">{esc(UI[lang]["g_home"])}</a> &rsaquo; {esc(c["crumb"])}'
    cards = "".join(article_card(lang, a) for a in sorted(ARTICLES, key=art_sortdate, reverse=True))
    body = (journal_band(lang, "blog", None, crumbs, c["label"], c["h1"], c["lede"])
            + f'\n<main class="inner">{wa_mini(lang, "journal-top")}{blog_filters(lang)}<div class="guides blog-list">{cards}</div>{family_card(lang, "journal")}{JF_JS}</main>\n' + footer(lang))
    return document(lang, c["title"], c["desc"], body, "", "blog")


def simple_page(lang, kind, data, label, contact=False):
    u = UI[lang]
    secs = "".join(f'<section{(chr(32) + "id=" + chr(34) + x[2] + chr(34)) if len(x) > 2 else ""}><h2>{esc(x[0])}</h2><p>{esc(x[1])}</p></section>' for x in data["paras"])
    if contact:
        secs += (f'<section><h2>{esc(u["contact_h"])}</h2><p data-contact data-label="{escq(u["contact_label"])}" hidden></p>'
                 f'<p class="note-small">{esc(u["contact_note"])}</p></section>')
    body = (header_band(lang, fname("en", kind), fname("hi", kind), label, data["title"], updated=False)
            + '\n<main class="inner"><article class="article">\n' + secs + "\n</article></main>\n" + footer(lang))
    return document(lang, data["title"], data["desc"], body, "", kind)


import hashlib
_HEADER_RE = re.compile(r'<div class="band-hero">(\s*<div class="inner">)\s*(<header class="top">.*?</header>)', re.S)

def sticky_header(content):
    """Move the header out of the hero band so it stays on screen while scrolling."""
    return _HEADER_RE.sub(lambda m: f'<div class="site-head"><div class="inner">{m.group(2)}</div></div>\n<div class="band-hero">{m.group(1)}', content, count=1)


def nav_current(name, content):
    """Mark the top-nav item for the current section (Journal, Collection, Guides); Home is marked on the home pages."""
    if name in ("index.html", "hi.html", "index.fragment.html"):
        return content
    pre = "hi-" if name.startswith("hi-") else ""
    base = name[len(pre):]
    if base.startswith("blog") or base == "family.html":
        target = f'href="{pre}blog.html"'
    elif base == "collection.html" or base.startswith(("p-", "picks-")):
        target = f'href="{pre}collection.html"'
    elif base[:-5] in {g["slug"] for g in GUIDES}:
        target = f'href="{"hi.html" if pre else "index.html"}#guides"'
    else:
        return content
    a = content.find('<nav aria-label="')
    b = content.find("</nav>", a)
    if a < 0 or b < 0:
        return content
    nav = content[a:b].replace(f"<a {target}>", f'<a {target} aria-current="page">', 1)
    return content[:a] + nav + content[b:]


def write(name, content):
    if name.endswith(".html"):
        content = nav_current(name, sticky_header(content))
        # new address whenever the CSS changes, so phones don't keep the old cached stylesheet
        ver = hashlib.md5(STYLE_CSS.encode("utf-8")).hexdigest()[:8]
        content = content.replace('href="style.css"', f'href="style.css?v={ver}"')
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content)


# ---------------------------------------------------------------- home page
SRC = open(os.path.join(HERE, "home_source.html"), encoding="utf-8").read()
_s0 = SRC.index("<style>") + len("<style>")
_s1 = SRC.index("</style>")
HOME_CSS = SRC[_s0:_s1]
HOME_CSS = rep(HOME_CSS, '--font-display: "Bodoni Moda", "Didot", "Times New Roman", serif;', f"--font-display: {FONT_DISPLAY};")
HOME_CSS = rep(HOME_CSS, '--font-body: "Hanken Grotesk", "Segoe UI", system-ui, sans-serif;', f"--font-body: {FONT_BODY};")
HOME_CSS = rep(HOME_CSS, "  .brand { font-family: var(--font-display);", '  .brand { font-family: "Bodoni Moda", "Didot", "Times New Roman", serif;')
HOME_CSS = rep(HOME_CSS, "  .foot-brand { font-family: var(--font-display);", '  .foot-brand { font-family: "Bodoni Moda", "Didot", "Times New Roman", serif;')
HOME_CSS = HOME_CSS + GUIDE_CARD_CSS + PHOTO_CSS + PICK_CSS + LANG_CSS + HI_CSS + READ_CSS
_h1a, _h1b, _h2 = hero_file("hero1", 400, 0.75, 0.20, 75), hero_file("hero1", 600, 0.75, 0.20, 75), hero_file("hero2", 240, 0.75, 0.78, 75)
HERO_ART = ('      <div class="hero-art hp" aria-hidden="true"><div class="hp-frame">'
            f'<img class="main" src="{_h1b[0]}" srcset="{_h1a[0]} 400w, {_h1b[0]} 600w" sizes="(max-width: 819px) 220px, 300px" width="{_h1b[1]}" height="{_h1b[2]}" alt="" fetchpriority="high">'
            f'<img class="mini" src="{_h2[0]}" width="{_h2[1]}" height="{_h2[2]}" alt="" loading="lazy" decoding="async"></div></div>\n')


HOME_JS = r"""
  var D = __DATA__;
  var AFFILIATE_TAG = (window.VE_CONFIG && window.VE_CONFIG.tag) || "YOURTAG-21";
  var BANDS = D.bands, CATS = D.cats, NOTES = D.notes, OCCS = D.occs, UI = D.ui;
  var QUICK_BUDGETS = [1500, 3000, 5000, 8000];
  var state = { band: "999" };
  var fin = { occ: "shaadi", budget: 3000 };

  function link(q, band) {
    var query = band.suffix ? q + " " + band.suffix : q;
    return "https://www.amazon.in/s?k=" + encodeURIComponent(query) + "&tag=" + encodeURIComponent(AFFILIATE_TAG);
  }
  function currentBand() {
    for (var i = 0; i < BANDS.length; i++) if (BANDS[i].id === state.band) return BANDS[i];
    return BANDS[0];
  }
  function rupee(n) { return "₹" + n.toLocaleString("en-IN"); }

  function renderBands() {
    var ul = document.getElementById("bands");
    ul.innerHTML = "";
    BANDS.forEach(function (b) {
      var li = document.createElement("li");
      var btn = document.createElement("button");
      btn.type = "button";
      btn.className = "tag";
      btn.id = "band-" + b.id;
      btn.setAttribute("aria-pressed", String(b.id === state.band));
      btn.innerHTML = "<b>" + b.num + "</b><span>" + b.sub + "</span>";
      btn.addEventListener("click", function () {
        state.band = b.id; renderBands(); renderShop();
        var sh = document.getElementById("shop");
        if (sh && sh.getBoundingClientRect().top > window.innerHeight * 0.6) {
          var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
          sh.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "start" });
          var nb = document.getElementById("band-" + b.id); if (nb) nb.focus({ preventScroll: true });
        }
      });
      li.appendChild(btn);
      ul.appendChild(li);
    });
  }

  function renderShop() {
    var band = currentBand();
    document.getElementById("now").innerHTML = UI.now.replace("%s", band.say);
    var grid = document.getElementById("grid");
    grid.innerHTML = "";
    CATS.forEach(function (c) {
      var a = document.createElement("a");
      a.className = "card";
      if (c.coll) { a.href = c.coll; }
      else { a.href = link(c.q, band); a.target = "_blank"; a.rel = "noopener noreferrer sponsored nofollow"; }
      a.innerHTML = '<span class="swatch"><img src="photos/' + c.img + '.webp" alt="" loading="lazy" decoding="async"><span class="tlab"><span class="' + (c.tmain_hi ? "deva" : "tname") + '" lang="' + (c.tmain_hi ? "hi" : "en") + '">' + c.tmain + '</span>' + (c.tsub ? '<span class="tsub" lang="hi">' + c.tsub + '</span>' : '') + '</span></span><span class="cbody"><h3>' + c.name + "</h3><p>" + c.hint + '</p><span class="go">' + UI.see + " &rarr;</span></span>";
      grid.appendChild(a);
    });
  }

  function renderNotes() {
    var wrap = document.getElementById("notesGrid");
    NOTES.forEach(function (n) {
      var d = document.createElement("article");
      d.className = "note";
      d.innerHTML = "<h3>" + n.h + "</h3><p>" + n.p + '</p><a href="' + link(n.q, BANDS[3]) + '" target="_blank" rel="noopener noreferrer sponsored nofollow">' + n.cta + " &rarr;</a>";
      wrap.appendChild(d);
    });
  }

  function renderFinder() {
    var occUl = document.getElementById("occs");
    occUl.innerHTML = "";
    OCCS.forEach(function (o) {
      var li = document.createElement("li");
      var b = document.createElement("button");
      b.type = "button"; b.className = "pill"; b.textContent = o.label;
      b.setAttribute("aria-pressed", String(o.id === fin.occ));
      b.addEventListener("click", function () { fin.occ = o.id; renderFinder(); });
      li.appendChild(b); occUl.appendChild(li);
    });

    var bUl = document.getElementById("budgets");
    bUl.innerHTML = "";
    QUICK_BUDGETS.forEach(function (n) {
      var li = document.createElement("li");
      var b = document.createElement("button");
      b.type = "button"; b.className = "pill"; b.textContent = rupee(n);
      b.setAttribute("aria-pressed", String(n === fin.budget));
      b.addEventListener("click", function () { fin.budget = n; renderFinder(); });
      li.appendChild(b); bUl.appendChild(li);
    });

    var inp = document.getElementById("budget");
    if (document.activeElement !== inp) inp.value = fin.budget;

    var occ = OCCS[0];
    for (var i = 0; i < OCCS.length; i++) if (OCCS[i].id === fin.occ) occ = OCCS[i];
    var list = document.getElementById("look");
    list.innerHTML = "";
    var sum = 0;
    occ.items.forEach(function (it) {
      var cap = Math.max(150, Math.round(fin.budget * it.w / 100 / 50) * 50);
      sum += cap;
      var li = document.createElement("li");
      var a = document.createElement("a");
      a.href = link(it.q, { suffix: "under " + cap });
      a.target = "_blank";
      a.rel = "noopener noreferrer sponsored nofollow";
      a.innerHTML = '<span class="nm">' + it.name + '</span><span class="cap">' + rupee(cap) + '</span><span class="sub">' + it.tip + " &middot; " + UI.see + " &rarr;</span>";
      li.appendChild(a); list.appendChild(li);
    });
    document.getElementById("total").textContent = UI.total + rupee(sum);
  }

  document.getElementById("budget").addEventListener("input", function (e) {
    var v = parseInt(e.target.value, 10);
    if (v >= 500 && v <= 50000) { fin.budget = v; renderFinder(); }
  });

  function openFinder() { var fb = document.getElementById("finderBox"); if (fb) fb.open = true; }
  if (location.hash === "#finder") openFinder();
  window.addEventListener("hashchange", function () { if (location.hash === "#finder") openFinder(); });
  Array.prototype.forEach.call(document.querySelectorAll('a[href="#finder"]'), function (a) { a.addEventListener("click", openFinder); });

  var sm = document.getElementById("showMore");
  if (sm) sm.addEventListener("click", function () {
    document.getElementById("guideList").classList.remove("collapsed");
    sm.parentNode.hidden = true;
  });

  renderBands();
  renderFinder();
  renderShop();
  renderNotes();
"""


TILE_EN = ["Kurtis", "Sarees", "Co-ords", "Dresses", "Jhumkas", "Bags", "Juttis", "Jackets"]
CAT_IMG = ["cat-kurti","cat-saree","cat-coord","cat-dress","cat-jhumka","cat-bag","cat-jutti","cat-jacket"]

def home_data(lang):
    h, u = HOME[lang], UI[lang]
    assert len(h["cats"]) == 8 == len(DEVA) == len(CAT_Q)
    d = {
        "bands": [dict(id=a, num=b, sub=c, suffix=s, say=say) for a, b, c, s, say in h["bands"]],
        "cats": [dict(deva=DEVA[i], tmain=(TILE_EN[i] if lang == "en" else DEVA[i]), tmain_hi=(lang != "en"), tsub=(DEVA[i] if lang == "en" else ""), name=n, hint=t, q=CAT_Q[i], img=CAT_IMG[i], coll=(fname(lang, "collection") + "#" + CAT_SLUGS[i]) if any(p["cat"] == CAT_SLUGS[i] for p in COLLECTION) else "") for i, (n, t) in enumerate(h["cats"])],
        "notes": [dict(h=a, p=b, q=c, cta=e) for a, b, c, e in h["notes"]],
        "occs": [dict(id=i, label=l, items=[dict(name=n, q=q, w=w, tip=t) for n, q, w, t in items]) for i, l, items in h["occs"]],
        "ui": {"now": u["now_tpl"], "see": u["see_amazon"], "total": u["total_prefix"]},
    }
    for o in d["occs"]:
        assert sum(it["w"] for it in o["items"]) == 100, o["id"]
    return d


def home_parts(lang):
    """Returns (head_meta, body_and_script) for the home page of a language."""
    u = UI[lang]
    home, en_file, hi_file = fname(lang, "home"), fname("en", "home"), fname("hi", "home")
    cards = "".join(
        f'<a class="gcard" href="{fname(lang, "guide", g["slug"])}">{gcard_thumb(g["slug"], g[lang]["h1"], lang)}<span class="glabel">{esc(g[lang]["label"])}</span><h3>{esc(g[lang]["h1"])}</h3><p>{esc(g[lang]["card"])}</p><span class="go">{esc(u["read"])} &rarr;</span></a>\n      '
        for g in GUIDES)
    _more = {"en": "Show all %d guides", "hi": "सभी %d गाइड देखें"}[lang] % len(GUIDES)
    _p = cards.split('<a class="gcard"')
    cards = _p[0] + "".join(('<a class="gcard xtra"' if i >= 4 else '<a class="gcard"') + x for i, x in enumerate(_p[1:]))
    more_btn = f'<p class="more-btn"><button type="button" id="showMore" aria-expanded="false">{_more}</button></p>'
    data = json.dumps(home_data(lang), ensure_ascii=False).replace("</", "<\\/")
    js = HOME_JS.replace("__DATA__", data)
    head = (f'<title>{esc(u["home_title"])}</title>\n'
            f'<meta name="description" content="{escq(u["home_desc"])}">\n'
            '<meta name="p:domain_verify" content="4a6755aecb58f4907e9792dc07021c1c"/>\n'
            + seo_head(lang, "home", None, u["home_title"], u["home_desc"]))
    body = f"""<div class="band-hero">
  <div class="inner">
    <header class="top">
      <a class="brand" href="#top"><img class="brand-mark" src="logo-mark.png" width="26" height="35" alt="">The Vedika <i>Edit</i></a>
      <div class="top-right">
        <nav aria-label="{escq(u['nav_aria'])}">
          <a class="nav-home" href="#top" aria-current="page">{esc(u['g_home'])}</a>
          <a href="#finder">{esc(u['nav_finder'])}</a>
          <a href="#shop">{esc(u['nav_shop'])}</a>
          <a href="#guides">{esc(u['nav_guides'])}</a>
          <a href="#notes">{esc(u['nav_notes'])}</a>
          {COLL_NAV(lang)}
          {FAM_NAV(lang)}
          {BLOG_NAV(lang)}
        </nav>
        {lang_switcher(lang, en_file, hi_file)}
      </div>
    </header>

    <section class="hero" id="top">
      <div class="hero-copy">
        <span class="label">{u['hero_label']}</span>
        <h1>{u['h1']}</h1>
        {u['alt_line']}
        <p class="lede">{esc(u['lede'])}</p>
        <ul class="tags" id="bands" aria-label="{escq(u['bands_aria'])}"></ul>
        {wa_mini(lang, "home-top", dark=True)}
        <p class="disclosure">{esc(u['disclosure'])}</p>
      </div>
{HERO_ART}    </section>
  </div>
</div>

<main class="inner stack">
  {picks_section(lang)}
  <section id="shop" aria-labelledby="shop-h">
    <div class="section-head">
      <span class="label">{esc(u['shop_label'])}</span>
      <h2 id="shop-h">{esc(u['shop_h'])}</h2>
      <p class="now" id="now" aria-live="polite"></p>
    </div>
    <div class="grid" id="grid"></div>
  </section>
  {family_card(lang)}

  <section id="finder" aria-labelledby="finder-h">
    <details class="fbox" id="finderBox">
    <summary class="fsum">
      <span class="fsum-txt"><span class="label">{esc(u['finder_label'])}</span>
      <h2 id="finder-h">{esc(u['finder_h'])}</h2></span>
      <span class="fsum-btn"><span class="fo">{esc(u['finder_open'])}</span><span class="fc">{esc(u['finder_close'])}</span></span>
    </summary>
    <p class="now fnow">{esc(u['finder_now'])}</p>
    <div class="finder">
      <div class="f-row">
        <span class="label" id="occ-label">{esc(u['occ_label'])}</span>
        <ul class="pills" id="occs" aria-labelledby="occ-label"></ul>
      </div>
      <div class="f-row">
        <label class="label" for="budget">{esc(u['budget_label'])}</label>
        <div class="budget-input">
          <ul class="pills" id="budgets" aria-label="{escq(u['budget_label'])}"></ul>
          <span>{u['budget_or']}</span>
          <input id="budget" type="number" inputmode="numeric" min="500" max="50000" step="100" value="3000">
        </div>
      </div>
      <ul class="look" id="look" aria-live="polite"></ul>
      <div class="total"><span>{esc(u['finder_note'])}</span><strong id="total"></strong></div>
    </div>
    </details>
  </section>

  <section id="guides" aria-labelledby="guides-h">
    <div class="section-head">
      <span class="label">{esc(u['guides_label'])}</span>
      <h2 id="guides-h">{esc(u['guides_h'])}</h2>
      <p class="now">{esc(u['guides_now'])}</p>
    </div>
    <div class="guides collapsed" id="guideList">
      {cards}</div>
    {more_btn}
  </section>

  <section id="notes" aria-labelledby="notes-h">
    <div class="section-head">
      <span class="label">{u['notes_label']}</span>
      <h2 id="notes-h">{esc(u['notes_h'])}</h2>
    </div>
    <div class="notes" id="notesGrid"></div>
  </section>
  {wa_follow(lang, "home")}
</main>

{footer(lang)}

<script src="config.js"></script>
<script>{js}</script>
"""
    return head, body


FRAG_FONTS = FONT_LINKS + "\n"

# English home: fragment (artifact preview) + standalone; Hindi home: standalone.
head_en, body_en = home_parts("en")
write("index.fragment.html", head_en + '<meta name="claude:viewport-fit-sides" content="cover">\n' + FRAG_FONTS + "<style>" + HOME_CSS + "</style>\n\n" + body_en)
for lang in LANGS:
    head, body = home_parts(lang)
    write(fname(lang, "home"),
          f'<!doctype html>\n<html lang="{UI[lang]["htmllang"]}">\n<head>\n<meta charset="utf-8">\n'
          '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
          + head + '<link rel="icon" href="favicon.svg" type="image/svg+xml">\n<link rel="apple-touch-icon" href="apple-touch-icon.png">\n' + FRAG_FONTS + "<style>" + HOME_CSS + "</style>\n</head>\n<body>\n" + body + "</body>\n</html>\n")

# ---------------------------------------------------------------- other pages
for lang in LANGS:
    for g in GUIDES:
        write(fname(lang, "guide", g["slug"]), guide_page(g, lang))
    write(fname(lang, "about"), simple_page(lang, "about", ABOUT[lang], UI[lang]["about"], contact=True))
    write(fname(lang, "privacy"), simple_page(lang, "privacy", PRIVACY[lang], UI[lang]["privacy"]))
    write(fname(lang, "contact"), simple_page(lang, "contact", CONTACT[lang], UI[lang]["contact_h"], contact=True))
    if COLLECTION:
        write(fname(lang, "collection"), collection_page(lang))
        for _p in COLLECTION:
            _a = re.search(r"/dp/([A-Z0-9]{10})", _p["url"]).group(1).lower()
            write(fname(lang, "product", _a), product_page(_p, lang))
        for _L in LISTS:
            write(fname(lang, "list", _L["slug"]), list_page(_L, lang))
    if ARTICLES:
        write(fname(lang, "blog"), blog_page(lang))
        if FAMILY:
            write(fname(lang, "family"), family_page(lang))
        for a in ARTICLES:
            write(fname(lang, "article", a["slug"]), article_page(a, lang))
write("style.css", STYLE_CSS)
write("config.js", CONFIG_JS)

FAVICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#3A0F3B"/>'
           '<path d="M10 56V30a22 22 0 0 1 44 0v26z" fill="none" stroke="#E2B04A" stroke-width="3"/>'
           '<text x="32" y="45" text-anchor="middle" font-family="Georgia,serif" font-size="30" font-weight="700" fill="#E2B04A">V</text></svg>\n')

_nf = {l: UI[l] for l in LANGS}
NOT_FOUND = f"""<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Page not found | The Vedika Edit</title>
<meta name="robots" content="noindex">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<style>
  body {{ margin: 0; min-height: 100vh; display: grid; place-items: center; padding: 24px; background: #3A0F3B; color: #FFF7FA; font-family: "Hanken Grotesk", "Noto Sans Devanagari", system-ui, sans-serif; line-height: 1.7; text-align: center; }}
  h1 {{ font-family: Georgia, "Times New Roman", serif; font-size: clamp(2rem, 8vw, 3.2rem); margin: 0 0 8px; }}
  h1 i {{ color: #E2B04A; font-weight: 500; }}
  p {{ margin: 6px 0; color: #D9BFD0; }}
  a {{ display: inline-block; margin: 14px 8px 0; padding: 10px 20px; border-radius: 999px; background: #E2B04A; color: #2A0B2B; font-weight: 600; text-decoration: none; }}
</style>
</head>
<body>
<main>
  <h1>Page not <i>found</i></h1>
  <p>This page doesn't exist or has moved.</p>
  <p lang="hi">यह पेज मौजूद नहीं है या हट गया है।</p>
  <a href="/">Go to home</a><a href="/hi.html" lang="hi">होम पर जाएँ</a>
</main>
</body>
</html>
"""

# ---------------------------------------------------------------- sitemap (with hreflang alternates) + robots
pairs = [("", "hi.html")]  # en home is "/", hi home is hi.html
pairs += [(g["slug"] + ".html", "hi-" + g["slug"] + ".html") for g in GUIDES]
pairs += ([("collection.html", "hi-collection.html")] if COLLECTION else [])
pairs += [(f"picks-{L['slug']}.html", f"hi-picks-{L['slug']}.html") for L in LISTS]
pairs += [(f"p-{re.search(r'/dp/([A-Z0-9]{10})', p['url']).group(1).lower()}.html", f"hi-p-{re.search(r'/dp/([A-Z0-9]{10})', p['url']).group(1).lower()}.html") for p in COLLECTION]
pairs += ([("blog.html", "hi-blog.html")] + [(f"blog-{a['slug']}.html", f"hi-blog-{a['slug']}.html") for a in ARTICLES] if ARTICLES else [])
pairs += ([("family.html", "hi-family.html")] if FAMILY else [])
pairs += [("about.html", "hi-about.html"), ("privacy.html", "hi-privacy.html"), ("contact.html", "hi-contact.html")]


GUIDE_LASTMOD = "2026-12-26"  # matches the "Updated December 2026" line on guide pages; bump together with g_updated in i18n_ui.py
SITE_LASTMOD = "2026-12-26"  # home, Collection, Journal, product, About/Privacy/Contact pages: cookie notice, text size, budget rows, related articles (Dec 26)


def sm_entry(loc, en_url, hi_url, lastmod=None):
    return (f"  <url><loc>{loc}</loc><lastmod>{lastmod or SITE_LASTMOD}</lastmod>\n"
            f'    <xhtml:link rel="alternate" hreflang="en" href="{en_url}"/>\n'
            f'    <xhtml:link rel="alternate" hreflang="hi" href="{hi_url}"/>\n'
            f'    <xhtml:link rel="alternate" hreflang="x-default" href="{en_url}"/>\n  </url>\n')


entries = ""
for en_f, hi_f in pairs:
    en_url, hi_url = f"{SITE_URL}/{en_f}", f"{SITE_URL}/{hi_f}"
    lm = GUIDE_LASTMOD if en_f.removesuffix(".html") in {g["slug"] for g in GUIDES} else SITE_LASTMOD
    _bs = en_f.removesuffix(".html").removeprefix("blog-")
    if en_f.startswith("blog-") and _bs in {a["slug"] for a in ARTICLES}:
        lm = art_modified(next(a for a in ARTICLES if a["slug"] == _bs))
    entries += sm_entry(en_url, en_url, hi_url, lm) + sm_entry(hi_url, en_url, hi_url, lm)
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + entries + "</urlset>\n")
write("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /src/\n\nSitemap: {SITE_URL}/sitemap.xml\n")
write("favicon.svg", FAVICON)
shutil.copy(os.path.join(HERE, "assets", "og-image.png"), os.path.join(OUT, "og-image.png"))
_no_desc = [f[:-5] for f in os.listdir(os.path.join(HERE, "assets", "photos")) if f.endswith(".webp") and f[:-5] not in PHOTO_DESC]
assert not _no_desc, ("add these photos to photo_desc.py", _no_desc)
shutil.copytree(os.path.join(HERE,"assets","photos"), os.path.join(OUT,"photos"))
shutil.copytree(os.path.join(HERE,"assets","fonts"), os.path.join(OUT,"fonts"))
shutil.copytree(os.path.join(HERE,"assets","share"), os.path.join(OUT,"share"))
write("fonts.css", build_fonts_css())
for _f in ("logo.png","logo-mark.png","apple-touch-icon.png"): shutil.copy(os.path.join(HERE,"assets",_f), os.path.join(OUT,_f))
write("404.html", NOT_FOUND)
print("built", len(os.listdir(OUT)), "files in", OUT)
