"""Build v4/index.html: the simplified, on-brand homepage.

Client direction (Dec 2026): focus on ordering online, catering, checking
loyalty/rewards, and events & activities that staff can update easily. Feel
less corporate, with less going on. Brand: #222222 / #212529 backgrounds,
Luckiest Guy headings, Lexend body text.

Shared parts (head + schema, utility bar, header, hero, location cards,
catering teaser, order dialog, footer) come from ../v3/index.html.

Run:  python3 build.py
"""
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
V3 = (HERE.parent / "v3" / "index.html").read_text()
CDN = "https://ponohawaiiangrill.com/cdn/shop/files/"
LOGO = CDN + "CIRCLE_LOGO_NO_BACKGROUND_8d7ee2e7-dba5-4a19-90d0-bb8d91e96e1e.png?width=240"

# Links the client still has to supply (Toast loyalty sign-up / points lookup, eGift, app stores).
JOIN_URL = "#rewards"
POINTS_URL = "#rewards"
GIFT_URL = "#gift-cards"
APPSTORE_URL = "#rewards"
PLAY_URL = "#rewards"
CATERING_URL = "../catering.html"

FONTS_OLD_START = '<link href="https://fonts.googleapis.com/css2?family=Archivo'
FONTS_NEW = ('<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@300..700'
             '&family=Luckiest+Guy&display=swap" rel="stylesheet">')


def cut(start, end, src=V3):
    a = src.index(start)
    b = src.index(end, a + len(start))
    return src[a:b]


def ico(paths):
    return ('<svg class="i" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{paths}</svg>')


I = {
    "bag": ico('<path d="M6 7h12l-1 13H7L6 7z"/><path d="M9 7a3 3 0 0 1 6 0"/>'),
    "star": ico('<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>'),
    "people": ico('<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6M15 20c0-2.5 1.5-4.5 4-4.5s2 .5 2 .5"/>'),
    "cal": ico('<rect x="3.5" y="5" width="17" height="15.5" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/>'),
    "arrow": ico('<path d="M5 12h14M13 6l6 6-6 6"/>'),
    "gift": ico('<rect x="3" y="8" width="18" height="13" rx="2"/><path d="M12 8v13M3 12h18M12 8s-1.5-5-4.5-5a2 2 0 0 0 0 4H12zm0 0s1.5-5 4.5-5a2 2 0 0 1 0 4H12z"/>'),
    "check": ico('<path d="M5 12l5 5 9-10"/>'),
    "clock": ico('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
    "pin": ico('<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>'),
    "tv": ico('<rect x="3" y="5" width="18" height="12" rx="2"/><path d="M8 21h8M12 17v4"/>'),
    "music": ico('<path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/>'),
}
APPLE = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M16.4 12.6c0-2.6 2.1-3.8 2.2-3.9-1.2-1.8-3.1-2-3.7-2-1.6-.2-3.1.9-3.9.9-.8 0-2-.9-3.4-.9-1.7 0-3.3 1-4.2 2.6-1.8 3.1-.5 7.7 1.3 10.2.9 1.2 1.9 2.6 3.2 2.6 1.3-.1 1.8-.8 3.3-.8 1.6 0 2 .8 3.4.8 1.4 0 2.3-1.3 3.1-2.5 1-1.4 1.4-2.8 1.4-2.9 0 0-2.7-1-2.7-4.1zM13.9 5c.7-.9 1.2-2 1-3.2-1 .1-2.2.7-2.9 1.5-.6.7-1.2 1.9-1.1 3.1 1.1.1 2.3-.6 3-1.4z"/></svg>'
PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#34A853" d="M3.6 2.3 13.4 12l-9.8 9.7c-.4-.2-.6-.7-.6-1.2V3.5c0-.5.2-1 .6-1.2z"/><path fill="#FBBC04" d="m16.8 15.4-3.4-3.4 3.4-3.4 3.8 2.2c1 .6 1 2.1 0 2.6z"/><path fill="#4285F4" d="M16.8 8.6 13.4 12 3.6 2.3c.3-.2.8-.2 1.2 0z"/><path fill="#EA4335" d="m16.8 15.4-12 6.9c-.4.2-.9.2-1.2 0l9.8-9.7z"/></svg>'


# ------------------------------------------------------------------ shared parts from v3
head = V3[:V3.index("</head>")]
fonts_old = cut(FONTS_OLD_START, ">\n", head) + ">"
head = head.replace(fonts_old, FONTS_NEW)
head = head.replace('<link rel="stylesheet" href="assets/styles.css">',
                    '<link rel="stylesheet" href="assets/styles.css">\n'
                    '<link rel="stylesheet" href="assets/dark.css">\n'
                    '<link rel="stylesheet" href="assets/brand.css">\n'
                    '<style id="pono-anim">\n' + (HERE / "assets/anim.css").read_text() + '</style>')
head = head.replace('<meta name="description" content="Maui-style poke, plate lunches &amp; craft beer at two Santa Cruz County spots: Downtown (120 Union St) and Capitola (3744 Capitola Rd). Order direct.">',
                    '<meta name="description" content="Order Maui-style poke and plate lunches online from Pono Hawaiian Grill in Downtown Santa Cruz and Capitola. Book catering, check your Pono Rewards and see what\'s on this week.">')

top = cut('<body>', '<main id="main">')
nav_old = cut('      <a href="index.html#menu">Menu</a>', '    </nav>', top)
top = top.replace(nav_old, ('      <a href="#order">Order Online</a>\n'
                            f'      <a href="{CATERING_URL}">Catering</a>\n'
                            '      <a href="#rewards">Rewards</a>\n'
                            '      <a href="#events">Events</a>\n'))

hero = cut('<section class="hero">', '<section class="spots-wrap"')
hero = hero.replace('<a class="btn btn--glass btn--lg" href="#spots">Find your Pono</a>',
                    f'<a class="btn btn--glass btn--lg" href="{CATERING_URL}">{I["people"]}<span>Order catering</span></a>')
hero = hero.replace('<span>Order pickup or delivery</span>', '<span>Order online</span>')

spots = cut('<section class="spots-wrap"', '<section class="proof"')
spots = spots.replace('<section class="spots-wrap" id="spots"', '<section class="spots-wrap bg-a" id="order"')
spots = spots.replace('<p class="kicker">Two spots · One Pono</p>', '<p class="kicker">Pickup or delivery</p>')
spots = spots.replace('Pick your <span class="script">spot</span>', 'Order <span class="script">online</span>')
spots = spots.replace('Same ono food, two different hangs. Downtown has the bar and the stage. Capitola has the patio and the taps.',
                      'Pick your Pono and order straight through Toast. It costs less than the delivery apps and every order earns Pono Rewards.')

cater = cut('<section class="cater-teaser">', '<section class="section" id="shop">')
cater = cater.replace('<section class="cater-teaser">', '<section class="cater-teaser bg-b" id="catering">')

rest = V3[V3.index('<dialog class="order-dialog"'):]
rest = rest.replace('          <li><a href="../catering.html">Catering</a></li>\n',
                    '          <li><a href="#rewards">Pono Rewards</a></li>\n'
                    '          <li><a href="#events">Events</a></li>\n'
                    f'          <li><a href="{GIFT_URL}">Gift cards</a></li>\n'
                    '          <li><a href="../catering.html">Catering</a></li>\n')

actionbar = (f'<nav class="actionbar" aria-label="Quick actions">'
             f'<a class="is-primary" href="https://ponohawaiiangrill.com/pages/order-online" data-order>{I["bag"]}Order</a>'
             f'<a href="{CATERING_URL}">{I["people"]}Catering</a>'
             f'<a href="#rewards">{I["star"]}Rewards</a>'
             f'<a href="#events">{I["cal"]}Events</a></nav>\n')


# ------------------------------------------------------------------ four big doors
def tile(href, icon, title, sub, go, primary=False):
    cls = "action action--primary" if primary else "action"
    return (f'      <a class="{cls}" href="{href}">\n'
            f'        <span class="action__ico">{I[icon]}</span>\n'
            f'        <b>{title}</b><span>{sub}</span>\n'
            f'        <span class="action__go">{go} {I["arrow"]}</span>\n'
            f'      </a>\n')


actions = f"""<section class="actions bg-b" aria-label="What would you like to do?">
  <div class="wrap">
    <h2 class="sr-only">What would you like to do?</h2>
    <div class="actions__grid">
{tile("#order", "bag", "Order Online", "Pickup or delivery from either Pono", "Order now", True)}{tile(CATERING_URL, "people", "Catering", "Feed the office, the team or the party", "Plan catering")}{tile("#rewards", "star", "My Rewards", "Join free or check your points", "Check points")}{tile("#events", "cal", "Events", "Live music, game days &amp; specials", "What's on")}    </div>
  </div>
</section>
"""


# ------------------------------------------------------------------ rewards
rewards = f"""<section class="section bg-a" id="rewards">
  <div class="wrap rewards">
    <div>
      <p class="kicker">Pono Rewards</p>
      <h2>Eat. Earn. <span class="script">Repeat.</span></h2>
      <p class="lede">Every plate lunch, poke bowl and cocktail earns points at both Pono spots, online and in the app.</p>
      <ol class="rsteps">
        <li><div><b>Join free</b><span>Sign up with your phone number online or at the register.</span></div></li>
        <li><div><b>Earn on every order</b><span>Dine in, order online or use the app. One account for both spots.</span></div></li>
        <li><div><b>Get free grindz</b><span>Redeem points for food and drinks, plus a birthday treat.</span></div></li>
      </ol>
      <div class="btn-row">
        <a class="btn btn--order btn--lg" href="{JOIN_URL}">{I["star"]}<span>Join free</span></a>
        <a class="btn btn--line btn--lg" href="{POINTS_URL}">Check my points</a>
      </div>
      <div class="stores stores--sm">
        <a class="store" href="{APPSTORE_URL}">{APPLE}<span><small>Download on the</small><b>App Store</b></span></a>
        <a class="store" href="{PLAY_URL}">{PLAY}<span><small>Get it on</small><b>Google Play</b></span></a>
      </div>
    </div>
    <div class="rcard-wrap">
      <div class="rcard" role="img" aria-label="Pono Rewards member card">
        <div class="rcard__top"><img src="{LOGO}" alt="" width="54" height="54"><span>Member</span></div>
        <h3>Pono <span class="script">Rewards</span></h3>
        <div class="rcard__bar"><div><span>Next reward</span><span>Free plate lunch</span></div><i></i></div>
      </div>
      <div class="rperk rperk--a">{I["gift"]}<span>Birthday treat</span></div>
      <div class="rperk rperk--b">{I["check"]}<span>Works at both spots</span></div>
    </div>
  </div>
</section>
"""


# ------------------------------------------------------------------ events (staff-editable list)
# In Shopify each card is one "Event" metaobject entry and each weekly row is a
# "Weekly special" entry, so staff add, edit or delete them in the admin with no code.
events_data = [
    ("Fri", "Dec", "19", "Aloha Friday live music", "Downtown", "7 – 10pm",
     "Island musicians on the Downtown stage. Come early for a table.", "StageDTSC_097595c9-8eae-4dd4-8434-a91b2ea155b4.jpg"),
    ("Sat", "Dec", "20", "Ugly sweater pau hana", "Capitola", "3 – 6pm",
     "Wear your worst holiday sweater and get a free pupu with any drink.", "Cheers2.jpg"),
    ("Wed", "Dec", "31", "New Year's Eve lu'au", "Downtown", "8pm – 1am",
     "Live band, island cocktails and a midnight toast. Book a table ahead.", "dtsc_inside_1.jpg"),
]
weekly_data = [
    ("Sun", "tv", "NFL Sunday", "Every game on the big screens", "Both spots"),
    ("Mon", "tv", "Monday Night Football", "Watch party on the patio", "Capitola"),
    ("Wed", "tv", "Warriors &amp; Sharks nights", "Bay Area teams, happy hour prices", "Both spots"),
    ("Fri", "music", "Aloha Friday", "Live island music from 7pm", "Downtown"),
]
event_cards = "".join(f"""      <article class="ev">
        <div class="ev__img"><img src="{CDN}{img}?width=900" alt="" loading="lazy"><span class="ev__date"><small>{dow}</small><b>{day}</b><small>{mon}</small></span></div>
        <div class="ev__body">
          <span class="ev__where">{I["pin"]}{where}</span>
          <h3>{title}</h3>
          <p class="ev__time">{I["clock"]}{dow}, {mon} {day} · {time}</p>
          <p>{desc}</p>
        </div>
      </article>
""" for dow, mon, day, title, where, time, desc, img in events_data)
weekly_rows = "".join(f"""        <li><span class="wk__day">{d}</span><span class="wk__ico">{I[ic]}</span><span class="wk__what"><b>{t}</b><span>{s}</span></span><span class="wk__where">{w}</span></li>
""" for d, ic, t, s, w in weekly_data)

events = f"""<section class="section bg-b" id="events">
  <div class="wrap">
    <div class="shead">
      <div><p class="kicker">Events &amp; activities</p><h2>What's on at <span class="script">Pono</span></h2></div>
      <div class="shead__aside"><p>Live music, game days and parties at both spots. <span class="sample">Sample events · staff update these in Shopify</span></p></div>
    </div>
    <div class="evs">
{event_cards}    </div>
    <div class="weekly">
      <h3>Every week</h3>
      <ol>
{weekly_rows}      </ol>
    </div>
  </div>
</section>
"""


main = ("<main id=\"main\">\n\n" + hero + actions + "\n"
        + spots            # 1 Order online
        + cater            # 2 Catering
        + rewards + "\n"   # 3 Rewards / check your points
        + events + "\n"    # 4 Events & activities (staff-editable)
        + "</main>\n")

html = head + "</head>\n" + top + main + actionbar + rest
html = html.replace("</body>", "<script>\n" + (HERE / "assets/anim.js").read_text() + "</script>\n</body>")
(HERE / "index.html").write_text(html)
print("wrote", HERE / "index.html", len(html), "bytes")
