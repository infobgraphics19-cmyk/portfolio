import json, math, pathlib, sys

OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent
CDN = "https://ponohawaiiangrill.com/cdn/shop/files/"

def img(name, w=1200):
    return f"{CDN}{name}?width={w}"

LOGO = img("CIRCLE_LOGO_NO_BACKGROUND_8d7ee2e7-dba5-4a19-90d0-bb8d91e96e1e.png", 240)

DAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
DAYNAMES = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]

LOCS = {
    "dtsc": dict(
        key="dtsc", slug="santa-cruz.html", name="Downtown Santa Cruz", short="Downtown",
        street="120 Union Street", city="Santa Cruz", zip="95060",
        phone="(831) 621-7448", tel="+18316217448", email="dtsc@ponohawaiiangrill.com",
        order="https://order.toasttab.com/online/pono-hawaiian-grill-120-union-street",
        catering="https://www.toasttab.com/catering/pono-hawaiian-grill-120-union-street",
        book="https://ponohawaiiangrill.com/pages/event-form",
        maps="https://www.google.com/maps/dir/?api=1&destination=120+Union+St+Santa+Cruz+CA+95060",
        embed="https://www.google.com/maps?q=Pono+Hawaiian+Grill+120+Union+St+Santa+Cruz+CA+95060&output=embed",
        ig="ogponohawaiian", igurl="https://instagram.com/ogponohawaiian",
        hours=[("11:00", "21:00"), None, ("11:00", "21:30"), ("11:00", "21:30"), ("11:00", "21:30"), ("11:00", "22:00"), ("11:00", "22:00")],
        hero=img("dtsc_inside_1.jpg", 2000), card=img("IMG_5993.jpg", 1200),
        tag="Stage · Full bar · 15 taps",
        vibe="Downtown's island-style hangout: a full tropical bar, a real stage for live music, game day on the big screens, and room for the whole crew.",
        lede="Island-style street food straight from Maui, 15 craft beers on tap, a full tropical bar, and a stage that's hosted Willie K, John Cruz, Makana and Led Kaapana. A place for all. Aloha vibes only.",
        stats=[("15", "craft beers on tap"), ("7", "big screens for game day"), ("Fri", "Aloha Fridays: live island music")],
        gallery=[img("StageDTSC_097595c9-8eae-4dd4-8434-a91b2ea155b4.jpg", 1400), img("drinks_home.jpg", 700), img("community.jpg", 700), img("cocktail.jpg", 700), img("IMG_5993.jpg", 700)],
        dishes=[("Shoyu Ahi Poke Bowl", "PokeBowl_SHOYU.jpg", "Fresh ahi, shoyu marinade, seaweed salad, edamame, rice.", "Pono favorite"),
                ("Hawaiian BBQ Combo", "bbqcombo.jpg", "Kal-bi and teri chicken, two scoops rice, mac salad.", ""),
                ("Beef Teriyaki Bowl", "Beef_Teriyaki_Bowl.jpg", "Grilled teri beef, green onion, sesame, house sauce.", ""),
                ("Pupu Platter", "pupuplatter.jpg", "Coconut shrimp, cone sushi and dipping sauces for the table.", "Share it")],
        features=["Full tropical cocktail bar", "Stage + Aloha Fridays live music", "7 big screens, game-day specials", "Large groups, birthdays, private parties", "Family friendly"],
    ),
    "cap": dict(
        key="cap", slug="capitola.html", name="Capitola Kitchen & Tap", short="Capitola",
        street="3744 Capitola Road", city="Santa Cruz", zip="95062",
        phone="(831) 476-7458", tel="+18314767458", email="phkt@ponohawaiiangrill.com",
        order="https://order.toasttab.com/online/pono-hawaiian-kitchen-and-tap-capitola-3744-capitola-rd",
        catering="https://www.toasttab.com/catering/pono-hawaiian-kitchen-and-tap-capitola-3744-capitola-rd?mode=fulfillment",
        book="https://www.toasttab.com/invoice/lead?rx=960efe21-6fd6-4855-ba87-0c0d1a6f7b98&ot=21d122e8-526f-4ca4-9116-d223d686e3f2",
        maps="https://www.google.com/maps/dir/?api=1&destination=3744+Capitola+Rd+Santa+Cruz+CA+95062",
        embed="https://www.google.com/maps?q=Pono+Hawaiian+Kitchen+and+Tap+3744+Capitola+Rd+Santa+Cruz+CA+95062&output=embed",
        ig="ponokitchenandtap", igurl="https://www.instagram.com/ponokitchenandtap/",
        hours=[("11:30", "20:00"), ("11:30", "21:00"), None, ("11:30", "21:00"), ("11:30", "21:00"), ("11:30", "21:00"), ("11:30", "21:00")],
        hero=img("IMG_5991.jpg", 2000), card=img("IMG_5991.jpg", 1200),
        tag="Patio · 16 taps · Ohana spot",
        vibe="The Eastside's backyard: sunny patio, 16 craft beers on tap, sake cocktails and kombucha, and plenty of room to bring the whole 'ohana.",
        lede="The place to be on the Eastside. Hawaiian-style street food, 16 craft beers on tap, sake cocktails, local wine and kombucha, and a sunny patio made for the whole 'ohana. Aloha served daily.",
        stats=[("16", "craft beers on tap"), ("4", "big screens + watch parties"), ("Patio", "outdoor seating, groups welcome")],
        gallery=[img("Cheers2.jpg", 1400), img("tropicalpoke.jpg", 700), img("CHEERS_dark1.jpg", 700), img("SLIDERS2.jpg", 700), img("IMG_5991.jpg", 700)],
        dishes=[("Pono Poke Combo", "pokeCOMBO.jpg", "Kalua pork, ahi poke, two scoops rice, mac salad, lomi salmon.", "Pono favorite"),
                ("Tropical Poke", "tropicalpoke.jpg", "Ahi, sweet onion, green onion, a little heat.", ""),
                ("Salmon Elements Bowl", "salmonelements.jpg", "Salmon, pickled ginger, avocado, seaweed, furikake.", ""),
                ("Kalua Pork Sliders", "SLIDERS2.jpg", "Smoky kalua pork, island slaw, sweet rolls.", "Game day")],
        features=["Sunny outdoor patio", "16 taps, sake cocktails, kombucha", "4 big screens + watch parties", "Family & large-group friendly", "Private parties"],
    ),
}

MERCH = [
    ("YESSAH TEE", "28.00", "1_dd2647fc-522d-4e3c-bce6-5ad6c8440a66.png", "yessah-tee-1"),
    ("Da Poke Bowl Hoodie by Shaun Logan", "48.00", "1_b16a5287-84f7-4aa8-b4aa-c96218ade1a4.png", "mens-poke-bowl-hoodie"),
    ("Pono Hawaiian Grill Shop Hat", "25.00", "1_b80ed875-ddb1-47a8-b0d5-460da9264d19.png", "pono-hawaiian-grill-shop-hat"),
    ("BT's Own Pono Shaka SC Tee", "28.00", "1_cab535e4-6995-4e9e-926e-af17aa4cc68b.png", "fitted-cotton-poly-t-shirt-by-next-level-2"),
    ("Ocean Mist Tie Dye T-Shirt", "35.00", "spod-1065808926-1121-2.png", "ocean-mist-tie-dye-t-shirt"),
    ("Kope Mug", "20.00", "spod-1066191472-2-3.png", "kope-mug"),
]

def fmt(t):
    h, m = map(int, t.split(":"))
    ap = "pm" if h >= 12 else "am"
    h = h % 12 or 12
    return f"{h}:{m:02d}{ap}" if m else f"{h}{ap}"

def hours_rows(loc, short=False):
    rows = []
    for i in [1, 2, 3, 4, 5, 6, 0]:
        h = loc["hours"][i]
        label = DAYS[i] if short else DAYNAMES[i]
        val = f"{fmt(h[0])} – {fmt(h[1])}" if h else "Closed"
        rows.append(f'<tr data-day="{i}"><td>{label}</td><td>{val}</td></tr>')
    return "\n".join(rows)

def schema(loc):
    spec = []
    for i, h in enumerate(loc["hours"]):
        if h:
            spec.append({"@type": "OpeningHoursSpecification", "dayOfWeek": DAYNAMES[i], "opens": h[0], "closes": h[1]})
    return json.dumps({
        "@context": "https://schema.org", "@type": "Restaurant",
        "name": f"Pono Hawaiian Grill: {loc['name']}",
        "servesCuisine": ["Hawaiian", "Poke"], "priceRange": "$$",
        "telephone": loc["tel"], "email": loc["email"],
        "address": {"@type": "PostalAddress", "streetAddress": loc["street"], "addressLocality": loc["city"], "addressRegion": "CA", "postalCode": loc["zip"], "addressCountry": "US"},
        "url": f"https://ponohawaiiangrill.com/pages/{loc['slug'].replace('.html', '')}",
        "hasMenu": loc["order"], "acceptsReservations": False,
        "image": loc["hero"], "openingHoursSpecification": spec,
        "brand": {"@type": "Brand", "name": "Pono Hawaiian Grill"},
        "sameAs": [loc["igurl"], "https://www.facebook.com/Ogponohawaiian"],
    }, indent=2)

def head(title, desc, extra=""):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="{LOGO}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=Bowlby+One&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/styles.css">
{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""

def utility():
    d, c = LOCS["dtsc"], LOCS["cap"]
    return f"""<div class="utility">
  <div class="wrap">
    <div class="utility__locs">
      <div class="utility__loc"><b>Downtown</b> <span class="status" data-status="dtsc">Hours</span> <a class="ph" href="tel:{d['tel']}">{d['phone']}</a></div>
      <div class="utility__loc"><b>Capitola</b> <span class="status" data-status="cap">Hours</span> <a class="ph" href="tel:{c['tel']}">{c['phone']}</a></div>
    </div>
    <div class="utility__note">Order direct and $ave. No third-party markups.</div>
  </div>
</div>
"""

def header(active=""):
    def cur(k): return ' aria-current="page"' if active == k else ""
    return f"""<header class="header">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="Pono Hawaiian Grill home">
      <img src="{LOGO}" alt="" width="58" height="58">
      <span>Pono<small>Hawaiian Grill</small></span>
    </a>
    <nav class="nav" aria-label="Main">
      <div class="nav__drop">
        <button type="button" aria-expanded="false">Locations</button>
        <div class="nav__menu">
          <a href="santa-cruz.html"><b>Downtown Santa Cruz</b><span>120 Union St · bar, stage, 15 taps</span></a>
          <a href="capitola.html"><b>Capitola Kitchen &amp; Tap</b><span>3744 Capitola Rd · patio, 16 taps</span></a>
        </div>
      </div>
      <a href="index.html#menu"{cur('menu')}>Menu</a>
      <a href="catering.html"{cur('catering')}>Catering</a>
      <a href="index.html#happening"{cur('events')}>Music &amp; Sports</a>
      <a href="index.html#shop">Shop</a>
    </nav>
    <button class="menu-toggle" type="button" aria-expanded="false">Menu</button>
    <a class="btn header__cta" href="https://ponohawaiiangrill.com/pages/order-online" data-order>Order Online</a>
  </div>
</header>
"""

def order_dialog():
    opts = ""
    for k in ("dtsc", "cap"):
        l = LOCS[k]
        opts += f"""    <a class="order-opt" href="{l['order']}" target="_blank" rel="noopener">
      <b>{l['name']}</b>
      <span>{l['street']} · <span class="status" data-status="{k}">Hours</span></span>
      <em class="btn btn--sm">Order</em>
    </a>
"""
    return f"""<dialog class="order-dialog" id="order-dialog" aria-labelledby="order-title">
  <div class="order-dialog__head">
    <h2 id="order-title">Where are we cooking?</h2>
    <button class="order-dialog__close" type="button" aria-label="Close">✕</button>
  </div>
  <div class="order-dialog__list">
{opts}  </div>
  <p class="order-dialog__foot">Pickup or delivery through Toast. Ordering direct costs less than the delivery apps and the money stays local. Mahalo!</p>
</dialog>
"""

def footer():
    cols = ""
    for k in ("dtsc", "cap"):
        l = LOCS[k]
        cols += f"""      <div>
        <h3>{l['name']}</h3>
        <address>{l['street']}<br>{l['city']}, CA {l['zip']}<br><a href="tel:{l['tel']}">{l['phone']}</a></address>
        <table class="hours">{hours_rows(l, short=True)}</table>
      </div>
"""
    return f"""<footer class="footer">
  <div class="wrap">
    <div class="footer__grid">
      <div class="footer__brand">
        <img src="{img('pono_mainlogo.png', 300)}" alt="Pono Hawaiian Grill">
        <p>Serving up island-style cuisine &amp; craft beer with aloha spirit.</p>
        <ul>
          <li><a href="https://instagram.com/ogponohawaiian">Instagram: @ogponohawaiian</a></li>
          <li><a href="https://www.instagram.com/ponokitchenandtap/">Instagram: @ponokitchenandtap</a></li>
          <li><a href="https://www.facebook.com/Ogponohawaiian">Facebook</a></li>
        </ul>
      </div>
{cols}      <div>
        <h3>More Pono</h3>
        <ul>
          <li><a href="catering.html">Catering</a></li>
          <li><a href="https://ponohawaiiangrill.com/pages/event-form">Book a party</a></li>
          <li><a href="https://ponohawaiiangrill.com/collections/pono-hawaiian-grill">Apparel</a></li>
          <li><a href="https://www.ponohawaiianfoods.com">Pono Hawaiian Foods</a></li>
          <li><a href="https://adoboloco.com/">Adoboloco hot sauce</a></li>
          <li><a href="https://ponohawaiiangrill.com/pages/contact">Contact</a></li>
        </ul>
      </div>
    </div>
    <div class="footer__base">
      <span>© <span id="year">2026</span> Pono Hawaiian Grill · Santa Cruz &amp; Capitola, CA</span>
      <nav aria-label="Legal"><a href="https://ponohawaiiangrill.com/pages/privacy-policy">Privacy</a><a href="https://ponohawaiiangrill.com/pages/shipping-policy">Shipping</a><a href="https://ponohawaiiangrill.com/pages/return-and-refund-policy">Returns</a></nav>
    </div>
  </div>
</footer>
"""

def actionbar(loc=None):
    if loc:
        call = f'<a href="tel:{loc["tel"]}">Call</a>'
        dirs = f'<a href="{loc["maps"]}" target="_blank" rel="noopener">Directions</a>'
        order = f'<a class="is-primary" href="{loc["order"]}" target="_blank" rel="noopener">Order {loc["short"]}</a>'
    else:
        call = '<a href="index.html#spots">Locations</a>'
        dirs = '<a href="catering.html">Catering</a>'
        order = '<button class="is-primary" type="button" data-order>Order Online</button>'
    return f'<nav class="actionbar" aria-label="Quick actions">{order}{call}{dirs}</nav>\n'

def tail():
    return order_dialog() + footer() + '<script src="assets/main.js" defer></script>\n</body>\n</html>\n'

def dish_html(d, cls="dish"):
    name, f, desc, chip = d
    chip_html = f'<span class="chip{" chip--red" if chip in ("Share it", "Game day") else ""}">{chip}</span>' if chip else ""
    return f"""      <a class="{cls}" href="https://ponohawaiiangrill.com/pages/order-online" data-order>
        <div class="dish__img">{chip_html}<img src="{img(f, 900)}" alt="{name}" loading="lazy"></div>
        <div class="dish__meta"><h3>{name}</h3></div>
        <p>{desc}</p>
      </a>
"""

# ------------------------------------------------------------------ HOME
def home():
    d, c = LOCS["dtsc"], LOCS["cap"]

    def postcard(l):
        today_tbl = hours_rows(l, short=True)
        return f"""      <article class="postcard">
        <div class="postcard__photo">
          <img src="{l['card']}" alt="Pono Hawaiian Grill {l['name']} exterior" loading="lazy">
          <span class="postcard__tag">{l['tag']}</span>
          <div class="postcard__greet"><span class="script">Greetings from</span><span class="display">{l['short']}</span></div>
        </div>
        <div class="postcard__body">
          <dl class="postcard__facts">
            <div><dt>Address</dt><dd>{l['street']}<br>{l['city']}, CA {l['zip']}</dd></div>
            <div><dt>Today</dt><dd><span class="status" data-status="{l['key']}">See hours</span></dd></div>
            <div><dt>Call</dt><dd><a href="tel:{l['tel']}">{l['phone']}</a></dd></div>
            <div><dt>Follow</dt><dd><a href="{l['igurl']}">@{l['ig']}</a></dd></div>
          </dl>
          <p class="postcard__vibe">{l['vibe']}</p>
          <div class="postcard__actions">
            <a class="btn" href="{l['order']}" target="_blank" rel="noopener">Order from {l['short']}</a>
            <a class="btn btn--paper" href="{l['slug']}">Hours, menu &amp; photos</a>
            <a class="btn btn--ghost" href="{l['maps']}" target="_blank" rel="noopener">Directions</a>
          </div>
        </div>
      </article>
"""

    favs = [("Pono Poke Combo", "pokeCOMBO.jpg", "Kalua pork, ahi poke, two scoops rice, mac salad, lomi salmon. The plate that started it all.", "Pono favorite")] + \
           [("Shoyu Ahi Poke Bowl", "PokeBowl_SHOYU.jpg", "Fresh ahi, shoyu marinade, seaweed salad, edamame.", ""),
            ("Hawaiian BBQ Combo", "bbqcombo.jpg", "Kal-bi and teri chicken, two scoops rice, mac salad.", ""),
            ("Pupu Platter", "pupuplatter.jpg", "Coconut shrimp, cone sushi and sauces for the table.", "Share it"),
            ("Kalua Pork Sliders", "SLIDERS2.jpg", "Smoky kalua pork, island slaw, sweet rolls.", "Game day")]
    fav_html = dish_html(favs[0], "dish dish--lg") + "".join(dish_html(x) for x in favs[1:])

    merch_html = "".join(f"""      <a class="merch" href="https://ponohawaiiangrill.com/products/{h}">
        <div class="merch__img"><img src="{img(f, 600)}" alt="{n}" loading="lazy"></div>
        <b>{n}</b><span>${p}</span>
      </a>
""" for n, p, f, h in MERCH)

    words = ["Yessah!", "Aloha served daily", "Ono grindz from Maui", "Order direct & $ave", "Catering for 15 and up", "Two spots, one 'ohana"]
    band = "".join(f"<span>{w}</span>" for w in words * 2)

    ld = json.dumps({"@context": "https://schema.org", "@type": "Organization", "name": "Pono Hawaiian Grill",
                     "url": "https://ponohawaiiangrill.com", "logo": img("pono_mainlogo.png", 600),
                     "subOrganization": [{"@type": "Restaurant", "name": f"Pono Hawaiian Grill: {l['name']}", "url": f"https://ponohawaiiangrill.com/pages/{l['slug'].replace('.html','')}"} for l in (d, c)]}, indent=2)

    body = head("Pono Hawaiian Grill | Hawaiian Food in Santa Cruz &amp; Capitola",
                "Maui-style poke, plate lunches and craft beer at two Santa Cruz County spots: Downtown at 120 Union St and Capitola at 3744 Capitola Rd. Order pickup or delivery direct.",
                f'<script type="application/ld+json">\n{ld}\n</script>\n')
    body += utility() + header()
    body += f"""<main id="main">

<section class="hero">
  <div class="sunburst" aria-hidden="true"></div>
  <div class="wrap">
    <div>
      <p class="eyebrow">Hawaiian grill · Santa Cruz County</p>
      <h1>Maui-style<span class="script">grindz, made right here in</span><span class="hl">Santa Cruz</span></h1>
      <p class="lede">Fresh poke, plate lunches and island cocktails from recipes off Braddah Timmy's home island of Maui. Two spots: Downtown on Union Street and the Kitchen &amp; Tap in Capitola.</p>
      <div class="hero__ctas">
        <a class="btn" href="https://ponohawaiiangrill.com/pages/order-online" data-order>Order pickup or delivery</a>
        <a class="btn btn--paper" href="#spots">Find your Pono</a>
      </div>
      <div class="hero__proof">
        <div><strong>15 yrs</strong><span>feeding Santa Cruz<br>&amp; the Bay Area</span></div>
        <div><strong>2</strong><span>locations,<br>one 'ohana</span></div>
        <div><strong>31</strong><span>craft beers<br>on tap between us</span></div>
      </div>
    </div>
    <div style="position:relative">
      <figure class="poster">
        <img src="{img('avotomatoPOKE.jpg', 1100)}" alt="Ahi poke bowl with avocado, tomato and edamame" width="1100" height="1210">
        <figcaption class="poster__cap"><span>Ahi poke bowl</span><span>Made fresh daily</span></figcaption>
      </figure>
      <div class="stamp" aria-label="Voted best Hawaiian cuisine 15 years running"><div><big>15×</big>Voted best Hawaiian</div></div>
    </div>
  </div>
</section>

<div class="band" aria-hidden="true"><div class="band__track">{band}</div></div>

<section class="section" id="spots">
  <div class="wrap">
    <div class="section__head">
      <div>
        <p class="eyebrow">Two spots, one Pono</p>
        <h2>Pick your <span class="script">spot</span></h2>
      </div>
      <p>Same ono food, two different hangs. Downtown has the bar and the stage. Capitola has the patio and the taps. Each one has its own hours, phone and online ordering.</p>
    </div>
    <div class="spots">
{postcard(d)}{postcard(c)}    </div>
  </div>
</section>

<section class="section section--paper2" id="menu">
  <div class="wrap">
    <div class="section__head">
      <div>
        <p class="eyebrow">What everybody orders</p>
        <h2>Ono <span class="script">favorites</span></h2>
      </div>
      <a class="btn btn--ink" href="https://ponohawaiiangrill.com/pages/order-online" data-order>See the full menu &amp; order</a>
    </div>
    <div class="favs">
{fav_html}    </div>
  </div>
</section>

<section class="section section--ink on-dark" id="happening">
  <div class="wrap">
    <div class="section__head">
      <div>
        <p class="eyebrow" style="color:var(--lime)">Music, sports &amp; drinks</p>
        <h2>What's on <span class="script" style="color:var(--lime)">at Pono</span></h2>
      </div>
      <p>Live island music, game day on the big screens and tropical cocktails, all in one place. Check Instagram for this week's lineup and specials.</p>
    </div>
    <div class="board">
      <article class="flyer flyer--feature">
        <img src="{img('StageDTSC_097595c9-8eae-4dd4-8434-a91b2ea155b4.jpg', 1200)}" alt="The Pono stage downtown" loading="lazy">
        <div class="flyer__body">
          <span class="flyer__when">Aloha Fridays · Downtown</span>
          <h3>Live music &amp; island entertainment</h3>
          <p>Hawaiian and island musicians from near and far. Our stage has hosted Willie K, Maoli, John Cruz, Makana, Led Kaapana, George Kahumoku, Andy Bumatai and more.</p>
          <a class="link-arrow" href="https://instagram.com/ogponohawaiian">This week's lineup</a>
        </div>
      </article>
      <article class="flyer">
        <img src="{img('Cheers2.jpg', 800)}" alt="Friends cheering with beers on the Capitola patio" loading="lazy">
        <div class="flyer__body">
          <span class="flyer__when">Both locations</span>
          <h3>Game day HQ</h3>
          <p>Bay Area, college and pro teams with game-time food and drink specials.</p>
          <ul><li><b>Downtown</b><span>7 big screens</span></li><li><b>Capitola</b><span>4 big screens</span></li></ul>
        </div>
      </article>
      <article class="flyer">
        <img src="{img('cocktail.jpg', 800)}" alt="Tropical cocktail with an orchid" loading="lazy">
        <div class="flyer__body">
          <span class="flyer__when">Happy hour at both spots</span>
          <h3>Island cocktails &amp; craft beer</h3>
          <p>A full tropical bar downtown. Sake cocktails, local wine and kombucha in Capitola.</p>
          <ul><li><b>Downtown</b><span>15 taps</span></li><li><b>Capitola</b><span>16 taps</span></li></ul>
        </div>
      </article>
    </div>
  </div>
</section>

<section class="section section--ocean on-dark">
  <div class="wrap split">
    <div class="framed"><img src="{img('foodspread_site.png', 1200)}" alt="Pono catering spread with poke, kalua pork, rice and haupia" loading="lazy"></div>
    <div>
      <p class="eyebrow" style="color:var(--lime)">Catering · 15 guests and up</p>
      <h2>Feed the whole <span class="script" style="color:var(--lime)">team</span></h2>
      <p class="lede" style="margin:18px 0 24px">Office lunches, all-hands, holiday parties, offsites. We've catered across Santa Cruz County and the Bay Area for 15 years, and we deliver over the hill.</p>
      <div class="price-strip">
        <div><small>Ekahi</small><strong>$25</strong><small>per person</small></div>
        <div><small>Elua</small><strong>$32</strong><small>per person</small></div>
        <div><small>Ekolu</small><strong>$42</strong><small>per person</small></div>
      </div>
      <a class="btn" href="catering.html">Plan your catering</a>
      <a class="btn btn--paper" href="{CDN}Catering_Menu_2025_-_12-2025.pdf" style="margin-left:8px">Menu PDF</a>
    </div>
  </div>
</section>

<section class="section" id="shop">
  <div class="wrap">
    <div class="section__head">
      <div>
        <p class="eyebrow">Represent all things Pono</p>
        <h2>Pono <span class="script">gear</span></h2>
      </div>
      <a class="link-arrow" href="https://ponohawaiiangrill.com/collections/pono-hawaiian-grill">Shop all apparel</a>
    </div>
    <div class="shop">
{merch_html}    </div>
  </div>
</section>

</main>
"""
    body += actionbar() + tail()
    return body

# ------------------------------------------------------------------ LOCATION
def location(k):
    l = LOCS[k]
    other = LOCS["cap" if k == "dtsc" else "dtsc"]
    g = l["gallery"]
    stats = "".join(f"<div><strong>{a}</strong><span>{b}</span></div>" for a, b in l["stats"])
    feats = "".join(f"<li>{f}</li>" for f in l["features"])
    dishes = "".join(dish_html(x) for x in l["dishes"])
    body = head(f"Pono Hawaiian Grill {l['name']} | {l['street']}, {l['city']}",
                f"Pono Hawaiian Grill {l['name']} at {l['street']}, {l['city']}, CA. Hours, phone {l['phone']}, menu favorites and online ordering for pickup or delivery.",
                f'<script type="application/ld+json">\n{schema(l)}\n</script>\n')
    body += utility() + header()
    body += f"""<nav class="switcher" aria-label="Choose a location">
  <div class="wrap">
    <span>Location</span>
    <a href="santa-cruz.html"{' aria-current="page"' if k == 'dtsc' else ''}>Downtown Santa Cruz</a>
    <a href="capitola.html"{' aria-current="page"' if k == 'cap' else ''}>Capitola Kitchen &amp; Tap</a>
  </div>
</nav>
<main id="main">
<section class="loc-hero">
  <div class="loc-hero__img"><img src="{l['hero']}" alt="Inside Pono Hawaiian Grill {l['name']}"></div>
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / <a href="index.html#spots">Locations</a> / {l['short']}</p>
    <h1><span class="script">Pono Hawaiian Grill</span>{l['name']}</h1>
    <p class="lede">{l['lede']}</p>
    <div class="hero__ctas" style="margin:0">
      <a class="btn" href="{l['order']}" target="_blank" rel="noopener">Order from {l['short']}</a>
      <a class="btn btn--paper" href="{l['maps']}" target="_blank" rel="noopener">Get directions</a>
    </div>
  </div>
</section>

<section class="section--tight">
  <div class="wrap loc-main">
    <div>
      <p class="eyebrow">The {l['short']} vibe</p>
      <h2>{l['tag'].replace(' · ', ', ')}</h2>
      <div class="features">{stats}</div>
      <ul class="ticks" style="margin-top:30px">{feats}</ul>
      <div class="gallery">
        <figure><img src="{g[0]}" alt="" loading="lazy"></figure>
        <figure><img src="{g[1]}" alt="" loading="lazy"></figure>
        <figure><img src="{g[2]}" alt="" loading="lazy"></figure>
        <figure><img src="{g[3]}" alt="" loading="lazy"></figure>
        <figure><img src="{g[4]}" alt="" loading="lazy"></figure>
      </div>
    </div>
    <aside class="infocard" aria-label="{l['name']} details">
      <div class="infocard__top"><h2>Visit us</h2><span class="status" data-status="{k}">Hours</span></div>
      <div class="infocard__body">
        <div class="infocard__row"><small>Address</small><address>{l['street']}<br>{l['city']}, CA {l['zip']}</address><a href="{l['maps']}" target="_blank" rel="noopener">Directions</a></div>
        <div class="infocard__row"><small>Hours</small><table class="hours">{hours_rows(l)}</table></div>
        <div class="infocard__row"><small>Phone</small><a href="tel:{l['tel']}">{l['phone']}</a></div>
        <div class="infocard__row"><small>Email</small><a href="mailto:{l['email']}">{l['email']}</a></div>
        <a class="btn" href="{l['order']}" target="_blank" rel="noopener">Order pickup / delivery</a>
        <div class="infocard__btns">
          <a class="btn btn--paper btn--sm" href="{l['book']}">Book a party</a>
          <a class="btn btn--paper btn--sm" href="catering.html">Catering</a>
        </div>
      </div>
    </aside>
  </div>
</section>

<section class="section section--paper2">
  <div class="wrap">
    <div class="section__head">
      <div><p class="eyebrow">Menu highlights</p><h2>Order <span class="script">these</span></h2></div>
      <a class="btn btn--ink" href="{l['order']}" target="_blank" rel="noopener">Full {l['short']} menu</a>
    </div>
    <div class="favs">
{dishes}    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section__head"><div><p class="eyebrow">Find us</p><h2>{l['street']}</h2></div><p>{l['city']}, CA {l['zip']}. Call <a href="tel:{l['tel']}">{l['phone']}</a> for large groups and private parties.</p></div>
    <div class="map-frame"><iframe src="{l['embed']}" title="Map to Pono {l['name']}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
  </div>
</section>

<section class="section--tight" style="padding-top:0">
  <div class="wrap">
    <div class="other-spot">
      <img src="{other['card']}" alt="" loading="lazy">
      <div><p class="eyebrow" style="margin:0">Also in the 'ohana</p><h3>{other['name']}</h3><p>{other['street']} · <span class="status" data-status="{other['key']}">Hours</span></p></div>
      <a class="btn btn--paper" href="{other['slug']}">Visit {other['short']}</a>
    </div>
  </div>
</section>
</main>
"""
    body += actionbar(l) + tail()
    return body

# ------------------------------------------------------------------ CATERING
def project(lon, lat):
    x0, x1, y0, y1 = -122.56, -121.62, 37.82, 36.84
    W = 520
    k = W / (x1 - x0)
    return round((lon - x0) * k, 1), round((y0 - lat) * k * 1.25, 1)

def path(pts, close=True):
    p = [project(*q) for q in pts]
    return "M" + " L".join(f"{x},{y}" for x, y in p) + (" Z" if close else "")

def areamap():
    W = 520
    H = round((37.82 - 36.84) * (W / 0.94) * 1.25)
    coast = [(-122.515, 37.82), (-122.51, 37.71), (-122.50, 37.60), (-122.47, 37.50), (-122.43, 37.46), (-122.41, 37.33),
             (-122.33, 37.18), (-122.26, 37.10), (-122.17, 37.00), (-122.06, 36.955), (-122.01, 36.965), (-121.95, 36.97),
             (-121.88, 36.95), (-121.82, 36.90), (-121.79, 36.84)]
    land = coast + [(-121.62, 36.84), (-121.62, 37.82)]
    bay = [(-122.40, 37.82), (-122.38, 37.70), (-122.32, 37.60), (-122.20, 37.52), (-122.10, 37.47), (-121.99, 37.45),
           (-121.97, 37.47), (-122.06, 37.52), (-122.14, 37.60), (-122.22, 37.72), (-122.28, 37.82)]
    hwy17 = [(-122.02, 36.975), (-122.01, 37.05), (-121.98, 37.15), (-121.96, 37.23), (-121.94, 37.29), (-121.89, 37.335)]
    hwy1 = [(-122.04, 36.97), (-121.95, 36.98), (-121.88, 36.96), (-121.80, 36.91)]
    core = [(-122.22, 37.10), (-122.05, 37.17), (-121.86, 37.08), (-121.72, 36.95), (-121.72, 36.86), (-121.82, 36.86),
            (-121.95, 36.96), (-122.08, 36.95), (-122.20, 37.01)]
    tech = [(-122.30, 37.56), (-122.14, 37.52), (-121.92, 37.47), (-121.80, 37.38), (-121.80, 37.27), (-121.92, 37.20),
            (-122.06, 37.25), (-122.16, 37.36), (-122.26, 37.46)]
    towns = [("Santa Cruz", -122.03, 36.974, "r"), ("Capitola", -121.953, 36.975, "l"), ("Scotts Valley", -122.01, 37.05, "r"),
             ("Aptos", -121.90, 36.977, "l"), ("Watsonville", -121.757, 36.91, "l"), ("Los Gatos", -121.962, 37.227, "r"),
             ("San Jose", -121.886, 37.338, "l"), ("Cupertino", -122.032, 37.323, "r"), ("Sunnyvale", -122.036, 37.369, "r"),
             ("Santa Clara", -121.955, 37.354, "l"), ("Mountain View", -122.084, 37.39, "r"), ("Palo Alto", -122.143, 37.442, "r"),
             ("Redwood City", -122.236, 37.485, "r"), ("San Mateo", -122.326, 37.563, "r"), ("Fremont", -121.989, 37.548, "l"),
             ("Milpitas", -121.900, 37.428, "l")]
    labels = ""
    for name, lon, lat, side in towns:
        x, y = project(lon, lat)
        big = name in ("Santa Cruz", "Capitola")
        tx = x + (9 if side == "l" else -9)
        anchor = "start" if side == "l" else "end"
        if big:
            labels += f'<g><circle cx="{x}" cy="{y}" r="9" fill="#d64527" stroke="#16130f" stroke-width="2.5"/><circle cx="{x}" cy="{y}" r="3" fill="#fff"/></g>'
            ty = y + (22 if name == "Santa Cruz" else -14)
            tx = x + (-4 if name == "Santa Cruz" else 6)
            labels += f'<text x="{tx}" y="{ty}" text-anchor="{"end" if name == "Santa Cruz" else "start"}" font-family="Bowlby One, sans-serif" font-size="15" fill="#16130f">{name.upper()}</text>'
        else:
            labels += f'<circle cx="{x}" cy="{y}" r="4" fill="#16130f"/><text x="{tx}" y="{y + 4}" text-anchor="{anchor}" font-family="Archivo, sans-serif" font-weight="700" font-size="12" fill="#16130f">{name}</text>'
    hx, hy = project(-121.985, 37.13)
    ox, oy = project(-122.42, 37.05)
    sfx, sfy = project(-122.44, 37.78)
    return f"""<svg viewBox="0 0 {W} {H}" role="img" aria-labelledby="map-t map-d">
  <title id="map-t">Pono catering service area</title>
  <desc id="map-d">Map from San Mateo to Watsonville showing Santa Cruz County as the core delivery area and the Peninsula and South Bay tech corridor reachable via Highway 17.</desc>
  <defs>
    <pattern id="waves" width="22" height="12" patternUnits="userSpaceOnUse"><path d="M0 6 q5.5 -5 11 0 t11 0" fill="none" stroke="#86b7ab" stroke-width="1.5"/></pattern>
    <pattern id="hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="8" stroke="#18504e" stroke-width="2.5"/></pattern>
  </defs>
  <rect width="{W}" height="{H}" fill="#a9cfc6"/>
  <rect width="{W}" height="{H}" fill="url(#waves)"/>
  <path d="{path(land)}" fill="#f4ecdb" stroke="#16130f" stroke-width="2.5"/>
  <path d="{path(bay)}" fill="#a9cfc6" stroke="#16130f" stroke-width="2"/>
  <path d="{path(tech)}" fill="url(#hatch)" fill-opacity=".55" stroke="#18504e" stroke-width="2.5" stroke-dasharray="7 5"/>
  <path d="{path(core)}" fill="#b2d234" fill-opacity=".75" stroke="#16130f" stroke-width="2.5"/>
  <path d="{path(hwy17, False)}" fill="none" stroke="#d64527" stroke-width="4" stroke-linecap="round" stroke-dasharray="1 9"/>
  <path d="{path(hwy1, False)}" fill="none" stroke="#d64527" stroke-width="4" stroke-linecap="round" stroke-dasharray="1 9"/>
  <g transform="translate({hx},{hy})"><path d="M-13 -15 h26 v14 q0 12 -13 17 q-13 -5 -13 -17z" fill="#fff" stroke="#16130f" stroke-width="2"/><text y="2" text-anchor="middle" font-family="Archivo, sans-serif" font-weight="900" font-size="12">17</text></g>
  {labels}
  <text x="{ox}" y="{oy}" font-family="Instrument Serif, serif" font-style="italic" font-size="26" fill="#18504e" transform="rotate(-62 {ox} {oy})">Pacific Ocean</text>
  <text x="{sfx}" y="{sfy}" font-family="Archivo, sans-serif" font-weight="700" font-size="11" fill="#18504e">to San Francisco ↑</text>
</svg>"""

def catering():
    pkgs = [
        ("Ekahi", "one", "25", False, [("Pupu (pick 1)", "Cone sushi · Baked veggie spring rolls · Kalua pork sliders (DIY) · Mac n' cheese"),
                                      ("Entree (pick 1)", "Mamma Kathy's grilled teri chicken · Hawaiian kalua pork &amp; cabbage"),
                                      ("Rice", "Steamed white rice"),
                                      ("Salad (pick 1)", "Macaroni salad · Island coleslaw · Garden salad")]),
        ("Elua", "two", "32", True, [("Pupus (pick 2)", "Spam musubi · Cone sushi · Kalua pork sliders · Baked veggie spring rolls"),
                                    ("Entrees (pick 2)", "Any two from the full catering menu"),
                                    ("Rice (pick 1)", "Steamed white · Brown"),
                                    ("Salad (pick 1)", "Macaroni · Garden · Island coleslaw"),
                                    ("Dessert (pick 1)", "Haupia coconut pudding · Chocolate mac nut brownie bites")]),
        ("Ekolu", "three", "42", False, [("Pupus (pick 3)", "Cone sushi · Coconut shrimp · Kalua pork sliders · Wings · Musubis · Veggie spring rolls"),
                                        ("Entrees (pick 3)", "Any three from the full catering menu"),
                                        ("Rice (pick 1)", "Steamed white · Brown"),
                                        ("Salads (pick 2)", "Chinese chicken · Island coleslaw · Macaroni"),
                                        ("Dessert", "Haupia coconut pudding · Chocolate mac nut brownie bites")]),
    ]
    pk = ""
    for name, eng, price, pop, rows in pkgs:
        dl = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in rows)
        pk += f"""      <article class="pkg{' pkg--pop' if pop else ''}">
        <div class="pkg__head"><div><h3>{name}</h3><small>"{eng}"{' · Pono pick' if pop else ''}</small></div><div class="pkg__price">${price}<small>per person</small></div></div>
        <div class="pkg__body"><dl>{dl}</dl></div>
      </article>
"""
    V, GF = '<span class="tag-v">V</span>', '<span class="tag-gf">GF</span>'
    ala = [
        ("Pupus", [("Cone Sushi (Inari)" + V, "$80 / $155"), ("Spam or Teri Chicken Musubi", "$85 / $170"), ("Wings: Thai Chili, Pineapple BBQ or Pele's Fire", "$90 / $180"),
                   ("Coconut Shrimp", "$125 / $240"), ("Kalua Pork Sliders (DIY)", "$100 / $200"), ("Hawaiian Poke, by the lb", "$25/lb")]),
        ("Entrees", [("Mamma Kathy's Grilled Teri Chicken", "$90 / $180"), ("Grilled Beef Teriyaki", "$105 / $205"), ("Kalua Pork with Cabbage" + GF, "$95 / $175"),
                     ("Korean-Style Kal-Bi Ribs", "$125 / $270"), ("Mahi-Mahi, Lemon Butter &amp; Capers", "$115 / $235"), ("House-Baked Tofu Stir Fry" + V, "$75 / $150")]),
        ("Rice, sides &amp; sweets", [("Steamed White Rice" + V + GF, "$60 / $120"), ("Pineapple Fried Rice", "$75 / $155"), ("Spam Fried Rice", "$85 / $175"),
                                    ("Macaroni Salad", "$65 / $140"), ("Haupia Coconut Pudding", "$70 / $140"), ("Hawaiian Sun, assorted", "$75 / case")]),
    ]
    ala_html = ""
    for h, items in ala:
        lis = "".join(f"<li><span>{a}</span><span>{b}</span></li>" for a, b in items)
        ala_html += f'<div><h3>{h}<small>HALF / FULL PAN</small></h3><ul>{lis}</ul></div>'

    body = head("Hawaiian Catering for Bay Area Tech Teams &amp; Events | Pono Hawaiian Grill",
                "Hawaiian catering for corporate lunches, offsites and holiday parties across Santa Cruz County and the Bay Area. Packages from $25 per person, 15 guest minimum. Request a quote.")
    body += utility() + header("catering")
    body += f"""<main id="main">
<section class="cat-hero">
  <div class="wrap">
    <div class="cat-hero__copy">
      <p class="eyebrow">Pono catering · 15 guests and up</p>
      <h1>Island catering<span class="script" style="display:block;font-size:.55em;color:var(--hibiscus)">for teams that eat</span>well</h1>
      <p class="lede" style="margin:22px 0 28px">Fifteen years of feeding Santa Cruz County and the greater Bay Area, and voted Best Hawaiian every one of those years. Office lunches, all-hands, offsites and holiday parties, from 15 people to the whole campus.</p>
      <div class="hero__ctas" style="margin:0">
        <a class="btn" href="#quote">Get a quote</a>
        <a class="btn btn--paper" href="{CDN}Catering_Menu_2025_-_12-2025.pdf">Download menu PDF</a>
      </div>
    </div>
    <div class="cat-hero__img">
      <img src="{img('foodspread_site.png', 1200)}" alt="Overhead catering spread: kalua pork, poke, rice, purple poi and hibiscus">
      <div class="stamp"><div><big>15</big>Years voted best Hawaiian</div></div>
    </div>
  </div>
</section>

<div class="proof">
  <div><strong>15 years</strong><span>catering Santa Cruz &amp; the Bay Area</span></div>
  <div><strong>15× Best</strong><span>voted Best Hawaiian cuisine every year</span></div>
  <div><strong>15+ guests</strong><span>minimum. No maximum.</span></div>
  <div><strong>2 kitchens</strong><span>Downtown Santa Cruz &amp; Capitola</span></div>
</div>

<section class="section section--ink on-dark">
  <div class="wrap tech">
    <div>
      <p class="eyebrow" style="color:var(--lime)">For Bay Area tech teams</p>
      <h2>Your off-season <span class="script" style="color:var(--lime)">offsite,</span> fed.</h2>
      <p class="lede" style="margin:20px 0 26px">Fall and winter are when teams plan offsites, kickoffs and holiday parties, and when our kitchens have the most room on the calendar. Book over the hill from Hwy 17 and get a crew that's done this for 15 years.</p>
      <ul class="ticks">
        <li>Mix-and-match trays that cover vegetarian and gluten-free eaters without a separate order</li>
        <li>One invoice. We take ACH, card or cash for company billing.</li>
        <li>Same contact from quote to drop-off, plus setup if you need it</li>
        <li>Standing weekly lunches for in-office days</li>
      </ul>
      <a class="btn" href="#quote">Request a team quote</a>
    </div>
    <div class="usecases">
      <div class="usecase"><h3>All-hands &amp; kickoffs</h3><p>Ekolu package with three entrees and pupus for 50–300 people. Feeds a full floor without anybody waiting in line.</p></div>
      <div class="usecase"><h3>Offsites in Santa Cruz</h3><p>Bringing the team to the coast? We deliver to Scotts Valley, Aptos, Capitola and the beach venues.</p></div>
      <div class="usecase"><h3>Weekly team lunch</h3><p>A standing order on in-office days, with the menu rotated each week so nobody gets tired of it.</p></div>
      <div class="usecase"><h3>Holiday &amp; launch parties</h3><p>Pupus, kal-bi, poke by the pound and haupia. Add the downtown stage for a private event.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section__head">
      <div><p class="eyebrow">Packages · minimum 15 guests</p><h2>Pick a <span class="script">package</span></h2></div>
      <p>Choose a package, then choose your food. Or build your own menu from half and full pans below. Prices before tax.</p>
    </div>
    <div class="packages">
{pk}    </div>
  </div>
</section>

<section class="section section--paper2">
  <div class="wrap">
    <div class="section__head">
      <div><p class="eyebrow">Build your own</p><h2>By the <span class="script">pan</span></h2></div>
      <p>Half pans feed about 15–18 people. Full pans feed 35–40. <span class="tag-v">V</span> vegetarian, <span class="tag-gf">GF</span> gluten-free. <a href="{CDN}Catering_Menu_2025_-_12-2025.pdf">Full menu (PDF)</a></p>
    </div>
    <div class="alacarte">{ala_html}</div>
  </div>
</section>

<section class="section">
  <div class="wrap area">
    <div class="areamap">{areamap()}</div>
    <div>
      <p class="eyebrow">Service area</p>
      <h2>From the <span class="script">beach</span> to the Bay</h2>
      <p class="lede" style="margin:18px 0 0">Both kitchens deliver across Santa Cruz County and go over Hwy 17 to the Peninsula and South Bay. Out past the map? Ask us. Nothing's too big or too far.</p>
      <ul class="legend">
        <li><i style="background:#b2d234"></i><span><b>Santa Cruz County:</b> Santa Cruz, Capitola, Scotts Valley, Aptos, Watsonville</span></li>
        <li><i style="background:repeating-linear-gradient(45deg,#18504e 0 3px,#f4ecdb 3px 7px)"></i><span><b>Tech corridor:</b> Los Gatos, San Jose, Santa Clara, Sunnyvale, Mountain View, Palo Alto, Redwood City</span></li>
        <li><i style="background:#d64527"></i><span><b>Our kitchens:</b> Downtown Santa Cruz &amp; Capitola</span></li>
      </ul>
    </div>
  </div>
</section>

<section class="section section--paper2" style="padding-top:clamp(48px,6vw,80px);padding-bottom:clamp(48px,6vw,80px)">
  <div class="wrap">
    <p class="eyebrow">How it works</p>
    <ol class="steps">
      <li><b>Tell us about it</b><p>Send the form below with headcount, date and budget.</p></li>
      <li><b>Get a menu &amp; quote</b><p>Our catering lead replies within one business day.</p></li>
      <li><b>Lock your date</b><p>A 50% non-refundable deposit holds it.</p></li>
      <li><b>We cook &amp; deliver</b><p>Balance due 3 business days before your event.</p></li>
    </ol>
  </div>
</section>

<section class="section section--ocean on-dark" id="quote">
  <div class="wrap form-wrap">
    <div>
      <p class="eyebrow" style="color:var(--lime)">Request a quote</p>
      <h2>Let's plan your <span class="script" style="color:var(--lime)">spread</span></h2>
      <p class="lede" style="margin:18px 0 26px">Tell us the basics and we'll send back a menu and quote. Ordering a straight package for this week? Order directly from either kitchen:</p>
      <div class="hero__ctas" style="margin:0 0 30px">
        <a class="btn btn--paper" href="{LOCS['dtsc']['catering']}" target="_blank" rel="noopener">Order: Santa Cruz</a>
        <a class="btn btn--paper" href="{LOCS['cap']['catering']}" target="_blank" rel="noopener">Order: Capitola</a>
      </div>
      <p>Questions? <a href="mailto:catering@ponohawaiiangrill.com" style="color:var(--lime)">catering@ponohawaiiangrill.com</a></p>
    </div>
    <form class="form" id="catering-form" novalidate>
      <div class="field"><label for="f-company">Company name <i>*</i></label><input id="f-company" name="company" autocomplete="organization" required><span class="err">Add your company name</span></div>
      <div class="field"><label for="f-name">Your name <i>*</i></label><input id="f-name" name="name" autocomplete="name" required><span class="err">Add your name</span></div>
      <div class="field"><label for="f-email">Work email <i>*</i></label><input id="f-email" name="email" type="email" autocomplete="email" required><span class="err">Add a valid email</span></div>
      <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
      <div class="field"><label for="f-headcount">Headcount <i>*</i></label><input id="f-headcount" name="headcount" type="number" min="15" step="1" inputmode="numeric" required><span class="hint">Minimum 15 guests</span><span class="err">Minimum is 15 guests</span></div>
      <div class="field"><label for="f-date">Event date <i>*</i></label><input id="f-date" name="date" type="date" required><span class="err">Pick a date</span></div>
      <div class="field"><label for="f-budget">Budget <i>*</i></label>
        <select id="f-budget" name="budget" required>
          <option value="">Select a range</option><option>Under $1,000</option><option>$1,000 – $2,500</option><option>$2,500 – $5,000</option><option>$5,000 – $10,000</option><option>$10,000+</option><option>Per person: tell us in notes</option>
        </select><span class="err">Pick a budget range</span></div>
      <div class="field"><label for="f-city">Delivery city</label><input id="f-city" name="city" placeholder="e.g. Sunnyvale"></div>
      <fieldset class="field field--full"><legend>Event type</legend>
        <div class="pills">
          <label><input type="radio" name="type" value="Team lunch" checked><span>Team lunch</span></label>
          <label><input type="radio" name="type" value="All-hands / kickoff"><span>All-hands / kickoff</span></label>
          <label><input type="radio" name="type" value="Offsite"><span>Offsite</span></label>
          <label><input type="radio" name="type" value="Holiday party"><span>Holiday party</span></label>
          <label><input type="radio" name="type" value="Other"><span>Something else</span></label>
        </div>
      </fieldset>
      <fieldset class="field field--full"><legend>Package interest</legend>
        <div class="pills">
          <label><input type="radio" name="pkg" value="Ekahi"><span>Ekahi · $25</span></label>
          <label><input type="radio" name="pkg" value="Elua"><span>Elua · $32</span></label>
          <label><input type="radio" name="pkg" value="Ekolu"><span>Ekolu · $42</span></label>
          <label><input type="radio" name="pkg" value="Custom" checked><span>Not sure yet</span></label>
        </div>
      </fieldset>
      <div class="field field--full"><label for="f-notes">Anything else?</label><textarea id="f-notes" name="notes" placeholder="Dietary needs, delivery window, setup, recurring orders…"></textarea></div>
      <div class="form__foot">
        <p>We reply within one business day. 50% deposit holds your date. Gift cards cover up to 50% of catering.</p>
        <button class="btn btn--red" type="submit">Send request</button>
      </div>
      <div class="form-done" role="status">
        <h3 style="font-size:2rem;margin-bottom:10px">Mahalo!</h3>
        <p>Got it. Our catering lead will email you a menu and quote within one business day.</p>
      </div>
    </form>
  </div>
</section>

<section class="section--tight section--ink on-dark">
  <div class="wrap">
    <div class="terms">
      <div><b>Deposit</b>50% non-refundable deposit secures your date.</div>
      <div><b>Balance</b>Due with tax 3 business days before service. Late payments add 3%.</div>
      <div><b>Payment</b>Cash, credit card or ACH for company billing.</div>
      <div><b>Gift cards</b>Accepted for up to 50% of catering totals.</div>
    </div>
  </div>
</section>
</main>
"""
    body += actionbar() + tail()
    return body

OUT.mkdir(parents=True, exist_ok=True)
(OUT / "index.html").write_text(home())
(OUT / "santa-cruz.html").write_text(location("dtsc"))
(OUT / "capitola.html").write_text(location("cap"))
(OUT / "catering.html").write_text(catering())
print("ok")
