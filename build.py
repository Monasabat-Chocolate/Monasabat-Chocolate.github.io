#!/usr/bin/env python3
# Renders index.html (Arabic, RTL) and en.html (English, LTR) for Monasbat Chocolate.
from urllib.parse import quote

PHONE = "201124345053"

def wa(msg):
    return f"https://wa.me/{PHONE}?text={quote(msg)}"

PRODUCTS = [
    {"img": "p-hazelnut", "ar": "بندق", "en": "Hazelnut"},
    {"img": "p-plain", "ar": "ساده", "en": "Plain"},
    {"img": "p-peanut", "ar": "فول سوداني", "en": "Peanut"},
    {"img": "p-almond", "ar": "شيكولاتة باللوز", "en": "Almond chocolate"},
    {"img": "p-caramel", "ar": "شيكولاتة بالحليب بكراميل القهوة", "en": "Milk chocolate with coffee caramel"},
]

GALLERY = ["box-white", "box-navy", "box-cream"]

MOTIF = ('<svg width="46" height="14" viewBox="0 0 46 14" fill="none" aria-hidden="true">'
         '<path d="M23 7l-4-4-4 4 4 4 4-4z" stroke="currentColor" stroke-width="1"/>'
         '<path d="M23 10c-1.6-1.6-1.6-4.4 0-6 1.6 1.6 1.6 4.4 0 6z" stroke="currentColor" stroke-width="1"/>'
         '<path d="M37 7l-2.5-2.5L32 7l2.5 2.5L37 7zM9 7L6.5 4.5 4 7l2.5 2.5L9 7z" stroke="currentColor" stroke-width="1"/>'
         '</svg>')

AR = {
    "lang": "ar", "dir": "rtl", "home": "index.html",
    "title": "مناسبات شوكولاتة | Monasbat Chocolate",
    "desc": "شوكولاتة مكتوب عليها اسمك، وعلب للمناسبات. التوصيل في القاهرة والجيزة.",
    "alt_logo": "مناسبات شوكولاتة",
    "nav": [("#story", "الحكاية"), ("#products", "الأصناف"), ("#gallery", "العلب"), ("#order", "اطلب أوردر")],
    "lang_label": "EN", "lang_other": "English",
    "hero_eyebrow": "شوكولاتة المناسبات",
    "hero_h1": "اسمك… حكاية من الشوكولاتة",
    "hero_p": "شوكولاتة بيتكتب عليها الاسم، وعلب بتتقدم في المناسبات. التوصيل في القاهرة والجيزة.",
    "hero_cta": "اطلب أوردر",
    "hero_alt": "شوكولاتة مناسبات بنقش زهور بارز",
    "story_eyebrow": "الحكاية",
    "story_h2": "الاسم من المناسبة",
    "story_p1": "«مناسبات» مأخوذة من المناسبة نفسها. بعض اللحظات تستحق أكثر من الكلام.",
    "story_p2": "على كل بار نكتب اسم من تحبه. وكل علبة تُصنع لتليق باللحظة.",
    "story_quote": "«اسمك… حكاية من الشوكولاتة»",
    "prod_eyebrow": "الأصناف",
    "prod_h2": "خمس نكهات",
    "prod_cta": "ابدأ حجز أوردر",
    "gal_eyebrow": "العلب",
    "gal_h2": "علب الهدايا",
    "gal_p": "صور من علب مناسبات.",
    "order_eyebrow": "الطلب",
    "order_h2": "اطلب أوردر",
    "order_lead": "اختار النكهة، وبعدها ابدأ حجز الأوردر على واتساب.",
    "order_pick": "النكهة",
    "order_btn": "ابدأ حجز أوردر",
    "order_under": "لمزيد من تفاصيل الأسعار والتوصيل",
    "meta_wa": "واتساب للأوردرات",
    "meta_mail": "شكاوى واقتراحات",
    "meta_delivery": "التوصيل",
    "meta_delivery_val": "القاهرة والجيزة",
    "f_wa": "واتساب",
    "f_mail": "الإيميل",
    "footer_copy": "© 2026 مناسبات شوكولاتة",
    "js_msg": "السلام عليكم، عايز أبدأ حجز أوردر: ",
    "chip_label": "اختار النكهة",
}

EN = {
    "lang": "en", "dir": "ltr", "home": "en.html",
    "title": "Monasbat Chocolate",
    "desc": "Chocolate with a name written on it, and boxes made for the occasion. Delivery in Cairo and Giza.",
    "alt_logo": "Monasbat Chocolate",
    "nav": [("#story", "Story"), ("#products", "Range"), ("#gallery", "Boxes"), ("#order", "Place an order")],
    "lang_label": "ع", "lang_other": "العربية",
    "hero_eyebrow": "CHOCOLATE FOR OCCASIONS",
    "hero_h1": "Your name… a story made of chocolate.",
    "hero_p": "Chocolate with a name written on it, and boxes made for the occasion. Delivery in Cairo and Giza.",
    "hero_cta": "Place an order",
    "hero_alt": "Monasbat chocolate bar with an embossed floral pattern",
    "story_eyebrow": "The story",
    "story_h2": "The name comes from the occasion",
    "story_p1": "Monasbat is the Arabic word for occasions. Some moments deserve more than words: a piece of chocolate placed in someone's hand, and remembered afterwards.",
    "story_p2": "That is the idea the brand is built on: a bar of chocolate with the name of the person you are giving it to.",
    "story_quote": "“Your name… a story made of chocolate.”",
    "prod_eyebrow": "The range",
    "prod_h2": "Five flavours",
    "prod_cta": "Start your order",
    "gal_eyebrow": "The boxes",
    "gal_h2": "Gift boxes",
    "gal_p": "Photographs of Monasbat boxes.",
    "order_eyebrow": "Order",
    "order_h2": "Place an order",
    "order_lead": "Choose the flavour, then start your order on WhatsApp.",
    "order_pick": "Flavour",
    "order_btn": "Start your order",
    "order_under": "For more details on prices and delivery",
    "meta_wa": "WhatsApp orders",
    "meta_mail": "Complaints & suggestions",
    "meta_delivery": "Delivery",
    "meta_delivery_val": "Cairo and Giza",
    "f_wa": "WhatsApp",
    "f_mail": "Email",
    "footer_copy": "© 2026 Monasbat Chocolate",
    "js_msg": "Hello, I would like to start an order: ",
    "chip_label": "Choose the flavour",
}

TEMPLATE = """<!doctype html>
<html lang="{lang}" dir="{dir}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#FCF2E9">
<link rel="icon" type="image/png" href="img/favicon.png">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="img/og.jpg">
<link rel="alternate" hreflang="{alt_lang}" href="{alt_href}">
<link rel="stylesheet" href="assets/fonts.css">
<link rel="stylesheet" href="assets/styles.css">
</head>
<body>

<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="{home}" aria-label="{alt_logo}">
      <img src="img/mark.png" alt="{alt_logo}">
      <span class="brand-text">
        <span class="brand-name">Monasbat</span>
        <span class="brand-sub">CHOCOLATE</span>
      </span>
    </a>
    <nav class="nav">
      {nav}
      <a class="lang" href="{lang_href}" hreflang="{lang_hreflang}" lang="{lang_code}" title="{lang_title}">{lang_label}</a>
    </nav>
  </div>
</header>

<main>

  <section class="hero">
    <div class="wrap hero-grid">
      <div class="hero-copy">
        <span class="eyebrow">{hero_eyebrow}</span>
        <h1>{hero_h1}</h1>
        <p>{hero_p}</p>
        <div class="hero-actions">
          <a class="btn btn-solid" href="#order">{hero_cta}</a>
        </div>
      </div>
      <div class="hero-art">
        <img src="img/hero-bar.jpg" alt="{hero_alt}">
      </div>
    </div>
  </section>

  <section id="story" class="band story">
    <div class="wrap story-grid">
      <div class="story-art"><img src="img/logo.png" alt="{alt_logo}"></div>
      <div class="story-copy">
        <span class="eyebrow">{story_eyebrow}</span>
        <h2>{story_h2}</h2>
        <p>{story_p1}</p>
        <p>{story_p2}</p>
        <p class="quote">{story_quote}</p>
      </div>
    </div>
  </section>

  <section id="products" class="section">
    <div class="wrap">
      <div class="section-head">
        <span class="eyebrow">{prod_eyebrow}</span>
        <h2>{prod_h2}</h2>
        <div class="motif">{motif}</div>
      </div>
      <div class="products-grid">
{cards}
      </div>
    </div>
  </section>

  <section id="gallery" class="band section">
    <div class="wrap">
      <div class="section-head">
        <span class="eyebrow">{gal_eyebrow}</span>
        <h2>{gal_h2}</h2>
        <p>{gal_p}</p>
      </div>
      <div class="gallery">
{gallery}
      </div>
    </div>
  </section>

  <section id="order" class="order">
    <div class="wrap">
      <div class="order-panel">
        <span class="eyebrow">{order_eyebrow}</span>
        <h2>{order_h2}</h2>
        <p>{order_lead}</p>

        <div class="picker" role="radiogroup" aria-label="{chip_label}">
{chips}
        </div>

        <button class="btn btn-cream" id="start-order" type="button">{order_btn}</button>
        <p class="under">{order_under}</p>

        <div class="order-meta">
          <div><span class="lbl">{meta_wa}</span><a class="num" href="https://wa.me/{phone}" target="_blank" rel="noopener">+20 11 24345053</a></div>
          <div><span class="lbl">{meta_mail}</span><a href="mailto:monasabatbykaram@gmail.com">monasabatbykaram@gmail.com</a></div>
          <div><span class="lbl">{meta_delivery}</span>{meta_delivery_val}</div>
        </div>
      </div>
    </div>
  </section>

</main>

<footer class="site-footer">
  <div class="wrap">
    <div class="name">Monasbat</div>
    <div class="sub">CHOCOLATE</div>
    <div class="links">
      <a href="https://wa.me/{phone}" target="_blank" rel="noopener">{f_wa}</a>
      <a href="mailto:monasabatbykaram@gmail.com">{f_mail}</a>
      <a href="{lang_href}" hreflang="{lang_hreflang}" lang="{lang_code}">{lang_other}</a>
    </div>
    <div class="copy">{footer_copy}</div>
  </div>
</footer>

<script>
(function(){{
  var PHONE = '{phone}';
  var PREFIX = '{js_msg}';
  var btn = document.getElementById('start-order');
  btn.addEventListener('click', function(){{
    var picked = document.querySelector('.picker input:checked');
    var flavour = picked ? picked.value : '';
    window.open('https://wa.me/' + PHONE + '?text=' + encodeURIComponent(PREFIX + flavour), '_blank', 'noopener');
  }});
}})();
</script>
</body>
</html>
"""


def render(c):
    is_ar = c["lang"] == "ar"
    nav_cls = ["hide-sm", "hide-sm", "hide-sm", "nav-cta"]
    nav = "\n      ".join(
        f'<a href="{h}"' + (f' class="{nav_cls[i]}"' if i < len(nav_cls) and nav_cls[i] else '') + f'>{t}</a>'
        for i, (h, t) in enumerate(c["nav"])
    )
    cards = []
    for p in PRODUCTS:
        name = p["ar"] if is_ar else p["en"]
        msg = c["js_msg"] + name
        cards.append(
            '        <article class="prod">\n'
            f'          <div class="prod-img"><img src="img/{p["img"]}.jpg" alt="{name}" loading="lazy"></div>\n'
            f'          <h3>{name}</h3>\n'
            f'          <a class="prod-cta" href="{wa(msg)}" target="_blank" rel="noopener">{c["prod_cta"]}</a>\n'
            '        </article>'
        )
    chips = []
    for i, p in enumerate(PRODUCTS):
        name = p["ar"] if is_ar else p["en"]
        checked = " checked" if i == 0 else ""
        chips.append(
            f'          <label class="chip"><input type="radio" name="flavour" value="{name}"{checked}>'
            f'<span>{name}</span></label>'
        )
    gal = [f'        <figure><img src="img/{g}.jpg" alt="" loading="lazy"></figure>' for g in GALLERY]
    return TEMPLATE.format(
        lang=c["lang"], dir=c["dir"], title=c["title"], desc=c["desc"], alt_logo=c["alt_logo"],
        home=c["home"], nav=nav,
        lang_href=("en.html" if is_ar else "index.html"), lang_hreflang=("en" if is_ar else "ar"),
        lang_code=("en" if is_ar else "ar"), lang_title=("English version" if is_ar else "النسخة العربية"),
        lang_label=c["lang_label"], lang_other=c["lang_other"],
        alt_lang=("en" if is_ar else "ar"), alt_href=("en.html" if is_ar else "index.html"),
        hero_eyebrow=c["hero_eyebrow"], hero_h1=c["hero_h1"], hero_p=c["hero_p"],
        hero_cta=c["hero_cta"], hero_alt=c["hero_alt"],
        story_eyebrow=c["story_eyebrow"], story_h2=c["story_h2"], story_p1=c["story_p1"],
        story_p2=c["story_p2"], story_quote=c["story_quote"],
        prod_eyebrow=c["prod_eyebrow"], prod_h2=c["prod_h2"], prod_cta=c["prod_cta"], motif=MOTIF,
        cards="\n".join(cards), gallery="\n".join(gal),
        gal_eyebrow=c["gal_eyebrow"], gal_h2=c["gal_h2"], gal_p=c["gal_p"],
        order_eyebrow=c["order_eyebrow"], order_h2=c["order_h2"], order_lead=c["order_lead"],
        order_btn=c["order_btn"], order_under=c["order_under"], chip_label=c["chip_label"],
        chips="\n".join(chips),
        meta_wa=c["meta_wa"], meta_mail=c["meta_mail"], meta_delivery=c["meta_delivery"],
        meta_delivery_val=c["meta_delivery_val"],
        f_wa=c["f_wa"], f_mail=c["f_mail"], footer_copy=c["footer_copy"],
        js_msg=c["js_msg"], phone=PHONE,
    )


open("index.html", "w", encoding="utf-8").write(render(AR))
open("en.html", "w", encoding="utf-8").write(render(EN))
print("built index.html + en.html")
