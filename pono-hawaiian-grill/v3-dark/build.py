"""Build v3-dark/index.html.

Shared parts (head + schema, utility bar, header, hero, location cards, catering teaser,
FAQ, order dialog, footer) are taken from ../v3/index.html so both versions stay in sync.
New revenue sections from the client's strategy are written here.

Run:  python3 build.py
"""
import pathlib, re

HERE = pathlib.Path(__file__).resolve().parent
V3 = (HERE.parent / "v3" / "index.html").read_text()
CDN = "https://ponohawaiiangrill.com/cdn/shop/files/"
LOGO = CDN + "CIRCLE_LOGO_NO_BACKGROUND_8d7ee2e7-dba5-4a19-90d0-bb8d91e96e1e.png?width=240"
DT_ORDER = "https://order.toasttab.com/online/pono-hawaiian-grill-120-union-street"
CAP_ORDER = "https://order.toasttab.com/online/pono-hawaiian-kitchen-and-tap-capitola-3744-capitola-rd"

# Links the client still has to supply (Toast loyalty, eGift, app stores).
REWARDS_URL = "#rewards"
GIFT_URL = "#gift-cards"
APPSTORE_URL = "#app"
PLAY_URL = "#app"


def cut(start, end, src=V3):
    a = src.index(start)
    b = src.index(end, a + len(start))
    return src[a:b]


def ico(paths, fill=False):
    f = ' fill="currentColor"' if fill else ' fill="none"'
    return (f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true"{f} stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{paths}</svg>')


I = {
    "bag": ico('<path d="M6 7h12l-1 13H7L6 7z"/><path d="M9 7a3 3 0 0 1 6 0"/>'),
    "star": ico('<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>'),
    "menu": ico('<path d="M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3V4z"/><path d="M9 9h6M9 13h6M9 17h3"/>'),
    "people": ico('<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6M15 20c0-2.5 1.5-4.5 4-4.5s2 .5 2 .5"/>'),
    "music": ico('<path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/>'),
    "phone": ico('<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/>'),
    "arrow": ico('<path d="M5 12h14M13 6l6 6-6 6"/>'),
    "gift": ico('<rect x="3" y="8" width="18" height="13" rx="2"/><path d="M12 8v13M3 12h18M12 8s-1.5-5-4.5-5a2 2 0 0 0 0 4H12zm0 0s1.5-5 4.5-5a2 2 0 0 1 0 4H12z"/>'),
    "heart": ico('<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>'),
    "check": ico('<path d="M5 12l5 5 9-10"/>'),
    "clock": ico('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
}
APPLE = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M16.4 12.6c0-2.6 2.1-3.8 2.2-3.9-1.2-1.8-3.1-2-3.7-2-1.6-.2-3.1.9-3.9.9-.8 0-2-.9-3.4-.9-1.7 0-3.3 1-4.2 2.6-1.8 3.1-.5 7.7 1.3 10.2.9 1.2 1.9 2.6 3.2 2.6 1.3-.1 1.8-.8 3.3-.8 1.6 0 2 .8 3.4.8 1.4 0 2.3-1.3 3.1-2.5 1-1.4 1.4-2.8 1.4-2.9 0 0-2.7-1-2.7-4.1zM13.9 5c.7-.9 1.2-2 1-3.2-1 .1-2.2.7-2.9 1.5-.6.7-1.2 1.9-1.1 3.1 1.1.1 2.3-.6 3-1.4z"/></svg>'
PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#34A853" d="M3.6 2.3 13.4 12l-9.8 9.7c-.4-.2-.6-.7-.6-1.2V3.5c0-.5.2-1 .6-1.2z"/><path fill="#FBBC04" d="m16.8 15.4-3.4-3.4 3.4-3.4 3.8 2.2c1 .6 1 2.1 0 2.6z"/><path fill="#4285F4" d="M16.8 8.6 13.4 12 3.6 2.3c.3-.2.8-.2 1.2 0z"/><path fill="#EA4335" d="m16.8 15.4-12 6.9c-.4.2-.9.2-1.2 0l9.8-9.7z"/></svg>'


# ------------------------------------------------------------------ shared parts from v3
head = V3[:V3.index("</head>")]
head = head.replace('<link rel="stylesheet" href="assets/styles.css">',
                    '<link rel="stylesheet" href="assets/styles.css">\n<link rel="stylesheet" href="assets/dark.css">\n<style id="pono-anim">\n' + (HERE / "assets/anim.css").read_text() + '</style>')
head = head.replace('<meta name="description" content="Maui-style poke, plate lunches &amp; craft beer at two Santa Cruz County spots: Downtown (120 Union St) and Capitola (3744 Capitola Rd). Order direct.">',
                    '<meta name="description" content="Order Maui-style poke and plate lunches direct from Pono Hawaiian Grill in Downtown Santa Cruz and Capitola. Earn Pono Rewards, see happy hour, live music and sports, and book catering.">')

top = cut('<body>', '<main id="main">')
nav_old = cut('      <a href="index.html#menu">Menu</a>', '    </nav>', top)
nav_new = ('      <a href="#menus">Menus</a>\n'
           '      <a href="#rewards">Rewards</a>\n'
           '      <a href="../catering.html">Catering</a>\n'
           '      <a href="#happening">What\'s On</a>\n'
           '      <a href="#gift-cards">Gift Cards</a>\n')
top = top.replace(nav_old, nav_new)

hero = cut('<section class="hero">', '<section class="spots-wrap"')
hero = hero.replace('<a class="btn btn--glass btn--lg" href="#spots">Find your Pono</a>',
                    f'<a class="btn btn--glass btn--lg" href="#rewards">{I["star"]}<span>Join Pono Rewards</span></a>')

spots = cut('<section class="spots-wrap"', '<section class="proof"')
spots = spots.replace('<section class="spots-wrap" id="spots"', '<section class="spots-wrap bg-deep" id="order"')
spots = spots.replace('<p class="kicker">Two spots · One Pono</p>', '<p class="kicker">Order online · Pickup or delivery</p>')
spots = spots.replace('Pick your <span class="script">spot</span>', 'Order direct from <span class="script">your Pono</span>')
spots = spots.replace('Same ono food, two different hangs. Downtown has the bar and the stage. Capitola has the patio and the taps.', 'Pick your kitchen and order straight through Toast. Ordering direct costs less than the delivery apps, earns Pono Rewards and keeps the money local.')
proof_v3 = cut('<section class="proof"', '<section class="section section--sand" id="menu">')
proof = proof_v3.replace('<section class="proof"', '<section class="proof bg-soft"')
favs = cut('    <div class="favs">', '  </div>\n</section>\n\n<section class="story">')
feature = cut('      <article class="flyer flyer--feature">', '      <article class="flyer">')
cater = cut('<section class="cater-teaser">', '<section class="section" id="shop">').replace('<section class="cater-teaser">', '<section class="cater-teaser bg-soft" id="catering">')
faq = cut('<section class="section section--sand faq"', '</main>').replace('section section--sand faq', 'section faq bg-deep')
rest = V3[V3.index('<dialog class="order-dialog"'):]

rest = rest.replace('          <li><a href="../catering.html">Catering</a></li>\n',
                    '          <li><a href="#rewards">Pono Rewards</a></li>\n'
                    '          <li><a href="#gift-cards">Gift cards</a></li>\n'
                    '          <li><a href="#app">Get the app</a></li>\n'
                    '          <li><a href="../catering.html">Catering</a></li>\n')

actionbar = (f'<nav class="actionbar" aria-label="Quick actions">'
             f'<a class="is-primary" href="https://ponohawaiiangrill.com/pages/order-online" data-order>{I["bag"]}Order</a>'
             f'<a href="#rewards">{I["star"]}Rewards</a>'
             f'<a href="#menus">{I["menu"]}Menus</a></nav>\n')

# ------------------------------------------------------------------ new sections
def action(href, icon, title, sub, go, primary=False, extra=""):
    cls = "action action--primary" if primary else "action"
    return (f'      <a class="{cls}" href="{href}"{extra}>\n'
            f'        <span class="action__ico">{I[icon]}</span>\n'
            f'        <b>{title}</b><span>{sub}</span>\n'
            f'        <span class="action__go">{go} {I["arrow"]}</span>\n'
            f'      </a>\n')

actions = f"""<section class="actions bg-soft" aria-label="What would you like to do?">
  <div class="wrap">
    <h2 class="sr-only">What would you like to do?</h2>
    <div class="actions__grid">
{action("#order", "bag", "Order Online", "Pickup or delivery, direct through Toast", "Order now", True)}{action("#rewards", "star", "Earn Pono Rewards", "Earn points. Unlock rewards.", "Join free")}{action("#menus", "menu", "Explore Our Menus", "Food, cocktails &amp; happy hour", "See menus")}{action("#catering", "people", "Order Catering", "From office lunches to celebrations", "Plan catering")}{action("#happening", "music", "What's Happening", "Live sports, music &amp; events", "This week")}{action("#app", "phone", "Download Our App", "Order, earn &amp; redeem", "Get the app")}    </div>
  </div>
</section>
"""

rewards = f"""<section class="section bg-soft" id="rewards">
  <div class="wrap rewards">
    <div>
      <p class="kicker">Pono Rewards</p>
      <h2>Earn points. <span class="script">Unlock rewards.</span></h2>
      <p class="lede">Every plate lunch, poke bowl and island cocktail counts. Earn points every time you visit either Pono, order online or use the app, then trade them for ono rewards.</p>
      <ol class="rsteps">
        <li><div><b>Join free in a minute</b><span>Sign up with your phone number online, in the app or at the register.</span></div></li>
        <li><div><b>Earn on every order</b><span>Dine in at Downtown or Capitola, order online or use the app. It all goes to one account.</span></div></li>
        <li><div><b>Redeem for ono rewards</b><span>Free food, drinks and member-only offers, plus a treat on your birthday.</span></div></li>
      </ol>
      <div class="btn-row">
        <a class="btn btn--order btn--lg" href="{REWARDS_URL}">{I["star"]}<span>Join Pono Rewards</span></a>
        <a class="btn btn--line btn--lg" href="#app">Check my points</a>
      </div>
    </div>
    <div class="rcard-wrap">
      <div class="rcard" role="img" aria-label="Pono Rewards member card">
        <div class="rcard__top"><img src="{LOGO}" alt="" width="54" height="54"><span>Member</span></div>
        <h3>Pono <span class="script">Rewards</span></h3>
        <div class="rcard__bar"><div><span>Next reward</span><span>Free plate lunch</span></div><i></i></div>
      </div>
      <div class="rperk rperk--a">{I["gift"]}<span>Birthday treat</span></div>
      <div class="rperk rperk--b">{I["check"]}<span>Works at both locations</span></div>
    </div>
  </div>
</section>
"""

drinks = [
    ("cocktail.jpg", "Island cocktails", "Tropical drinks from the full bar downtown: rum, fresh fruit and plenty of aloha.", "Downtown · full bar"),
    ("drinks_home.jpg", "Sake cocktails, wine &amp; kombucha", "Light, bright sake cocktails, local wines and kombucha on tap in Capitola.", "Capitola Kitchen &amp; Tap"),
    ("CHEERS_dark1.jpg", "31 craft beers on tap", "15 taps downtown and 16 in Capitola, with local favorites and island brews.", "Both locations"),
]
drink_html = "".join(f"""        <article class="drink"><img src="{CDN}{f}?width=800" alt="" loading="lazy"><div class="drink__body"><h3>{t}</h3><p>{d}</p><small>{w}</small></div></article>
""" for f, t, d, w in drinks)

menus = f"""<section class="section bg-deep" id="menus">
  <div class="wrap">
    <div class="shead">
      <div><p class="kicker">Food · Drinks · Happy hour</p><h2>Explore our <span class="script">menus</span></h2></div>
      <div class="shead__aside"><p>Made fresh daily from Maui family recipes. Pick a kitchen to see its full menu and order direct.</p>
        <div class="btn-row"><a class="btn btn--ink btn--sm" href="{DT_ORDER}" target="_blank" rel="noopener" data-set-loc="dtsc">Downtown menu</a><a class="btn btn--line btn--sm" href="{CAP_ORDER}" target="_blank" rel="noopener" data-set-loc="cap">Capitola menu</a></div>
      </div>
    </div>
    <div class="tabs" role="tablist" aria-label="Menus">
      <button role="tab" id="tab-food" aria-controls="panel-food" aria-selected="true">Food</button>
      <button role="tab" id="tab-drinks" aria-controls="panel-drinks" aria-selected="false" tabindex="-1">Cocktails &amp; drinks</button>
      <button role="tab" id="tab-hh" aria-controls="panel-hh" aria-selected="false" tabindex="-1">Happy hour</button>
    </div>
    <div class="tabpanel" role="tabpanel" id="panel-food" aria-labelledby="tab-food">
{favs}    </div>
    <div class="tabpanel" role="tabpanel" id="panel-drinks" aria-labelledby="tab-drinks" hidden>
      <div class="drinks">
{drink_html}      </div>
    </div>
    <div class="tabpanel" role="tabpanel" id="panel-hh" aria-labelledby="tab-hh" hidden>
      <div class="hh">
        <div class="hh__hero">
          <img src="{CDN}Cheers2.jpg?width=1200" alt="Friends toasting on the Capitola patio" loading="lazy">
          <div><span class="sample">Sample specials</span><h3>Happy hour at both spots</h3><p>Food and drink deals in the afternoon lull. The perfect excuse to leave work a little early.</p></div>
        </div>
        <div class="hh__cols">
          <div class="hh__col"><h4>Downtown Santa Cruz</h4><span class="hh__when">Tue – Fri · times TBC</span>
            <ul><li><span>Island cocktail of the day</span><span>$ deal</span></li><li><span>Draft beers</span><span>$ off</span></li><li><span>Spam musubi &amp; pupus</span><span>$ deal</span></li></ul></div>
          <div class="hh__col"><h4>Capitola Kitchen &amp; Tap</h4><span class="hh__when">Mon, Wed – Fri · times TBC</span>
            <ul><li><span>Sake cocktails</span><span>$ deal</span></li><li><span>Craft drafts</span><span>$ off</span></li><li><span>Kalua pork sliders</span><span>$ deal</span></li></ul></div>
          <p class="hh__note">Gift cards can't be used during happy hour. Specials, days and times will come from Pono.</p>
        </div>
      </div>
    </div>
  </div>
</section>
"""

gigs = [
    ("Fri", "Aloha Friday live music", "Island musicians on the Downtown stage", "Downtown", True),
    ("Sat", "College football Saturday", "Game-time food &amp; drink specials", "Both spots", False),
    ("Sun", "NFL Sunday", "Every game on the big screens", "Both spots", False),
    ("Mon", "Monday Night Football", "Watch party on the patio", "Capitola", False),
    ("Wed", "Warriors &amp; Sharks nights", "Bay Area teams, happy hour pricing", "Both spots", False),
]
gig_html = "".join(f"""        <li class="gig"><span class="gig__day"><small>{d}</small><b>{I["music"] if m else I["clock"]}</b></span><span class="gig__what"><b>{t}</b><span>{s}</span></span><span class="gig__tag{' gig__tag--music' if m else ''}">{w}</span></li>
""" for d, t, s, w, m in gigs)
gig_html = gig_html.replace('<b><svg class="i"', '<b style="display:grid;place-items:center;font-size:1rem;margin-top:4px"><svg class="i"')

happening = f"""<section class="section section--ink bg-deep" id="happening">
  <div class="wrap">
    <div class="shead">
      <div><p class="kicker">Live sports · Music · Events</p><h2>What's happening <span class="script">this week</span></h2></div>
      <div class="shead__aside"><p>Updated every week: live music, the big games and what's on at each Pono. 7 big screens downtown and 4 in Capitola.</p></div>
    </div>
    <div class="week">
      <div class="lineup">
        <div class="lineup__head"><b>This week at Pono</b><span class="sample">Sample schedule</span></div>
        <ol>
{gig_html}        </ol>
      </div>
{feature}    </div>
  </div>
</section>
"""

ways = f"""<section class="section bg-deep" id="gift-cards">
  <div class="wrap">
    <div class="shead">
      <div><p class="kicker">More ways to Pono</p><h2>Give, gather <span class="script">&amp; give back</span></h2></div>
      <div class="shead__aside"><p>Gift cards for every occasion, a space for your next party, and community nights that support local causes.</p></div>
    </div>
    <div class="ways">
      <article class="way">
        <div class="way__media"><div class="giftcard"><div class="giftcard__card"><img src="{LOGO}" alt="" width="40" height="40"><b>Give the gift of <span class="script">aloha</span></b><span><span>Gift card</span><span>Both locations</span></span></div></div></div>
        <div class="way__body"><span class="way__when">Holidays · Birthdays · Thank-yous</span><h3>Pono gift cards</h3><p>Buy online and send by email in minutes, or pick one up at either location. Good for food and drinks at both Pono spots.</p><a class="btn btn--order" href="{GIFT_URL}">{I["gift"]}<span>Buy a gift card</span></a></div>
      </article>
      <article class="way">
        <div class="way__media"><img src="{CDN}dtsc_inside_1.jpg?width=900" alt="The Downtown Pono dining room and bar" loading="lazy"></div>
        <div class="way__body"><span class="way__when">Corporate · Birthdays · Team nights</span><h3>Private events</h3><p>Book the Downtown room with its full bar and stage, or the Capitola patio, for celebrations and group dining.</p><div class="btn-row"><a class="btn btn--lime btn--sm" href="https://ponohawaiiangrill.com/pages/event-form">Book Downtown</a><a class="btn btn--line btn--sm" href="https://www.toasttab.com/invoice/lead?rx=960efe21-6fd6-4855-ba87-0c0d1a6f7b98&amp;ot=21d122e8-526f-4ca4-9116-d223d686e3f2">Book Capitola</a></div></div>
      </article>
      <article class="way">
        <div class="way__media"><img src="{CDN}community.jpg?width=900" alt="Friends sharing plates at Pono" loading="lazy"></div>
        <div class="way__body"><span class="way__when">Pono for a Purpose</span><h3>Eat for a good cause</h3><p>Community fundraising nights for local schools, teams and nonprofits. Bring your people, and part of the night's sales goes back to your cause.</p><a class="btn btn--line" href="mailto:dtsc@ponohawaiiangrill.com?subject=Pono%20for%20a%20Purpose">{I["heart"]}<span>Host a fundraiser</span></a></div>
      </article>
    </div>
  </div>
</section>
"""

app = f"""<section class="app bg-soft" id="app">
  <div class="wrap app__grid">
    <div>
      <p class="kicker">The Pono app</p>
      <h2>Order, earn <span class="script">&amp; redeem</span></h2>
      <p class="lede">Skip the line, reorder your usual in two taps, and keep track of your Pono Rewards in one place.</p>
      <ul class="ticks ticks--light">
        <li>{I["check"]}Order ahead for pickup or delivery from either kitchen</li>
        <li>{I["check"]}See your points and redeem rewards at checkout</li>
        <li>{I["check"]}App-only offers and happy hour alerts</li>
      </ul>
      <div class="stores">
        <a class="store" href="{APPSTORE_URL}">{APPLE}<span><small>Download on the</small><b>App Store</b></span></a>
        <a class="store" href="{PLAY_URL}">{PLAY}<span><small>Get it on</small><b>Google Play</b></span></a>
      </div>
    </div>
    <div class="app__phone" aria-hidden="true">
      <div class="app__screen">
        <div class="app__bar"><img src="{LOGO}" alt=""><span>Downtown · Open</span></div>
        <div class="app__pts"><small>Pono Rewards</small><b>680 pts</b><i></i></div>
        <div class="app__item"><img src="{CDN}pokeCOMBO.jpg?width=200" alt=""><div><b>Pono Poke Combo</b><span>Your usual · reorder</span></div></div>
        <div class="app__item"><img src="{CDN}cocktail.jpg?width=200" alt=""><div><b>Happy hour is on</b><span>Island cocktail deal</span></div></div>
        <div class="app__cta">Order now</div>
      </div>
    </div>
  </div>
</section>
"""

tabs_js = """<script>
(function () {
  var tabs = document.querySelectorAll('[role="tab"]');
  function select(t) {
    tabs.forEach(function (x) {
      var on = x === t;
      x.setAttribute("aria-selected", on); x.tabIndex = on ? 0 : -1;
      document.getElementById(x.getAttribute("aria-controls")).hidden = !on;
    });
  }
  tabs.forEach(function (t, i) {
    t.addEventListener("click", function () { select(t); });
    t.addEventListener("keydown", function (e) {
      var d = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0;
      if (!d) return;
      var n = tabs[(i + d + tabs.length) % tabs.length]; select(n); n.focus();
    });
  });
})();
</script>
"""

main = ("<main id=\"main\">\n\n" + hero + actions + "\n"
        + spots            # 1 Order Online (location-specific ordering)
        + rewards + "\n"   # 2 Earn Pono Rewards
        + menus + "\n"     # 3 Explore our menus (food, cocktails, happy hour)
        + cater            # 4 Order catering
        + happening + "\n" # 5 What's happening
        + app + "\n"       # 6 Download our app
        + ways + "\n"      # gift cards, private events, Pono for a Purpose
        + proof            # 15 years / voted best (moved out of the first fold)
        + faq + "</main>\n")

html = head + "</head>\n" + top + main + actionbar + rest
html = html.replace("</body>", tabs_js + "<script>\n" + (HERE / "assets/anim.js").read_text() + "</script>\n" + "</body>")
(HERE / "index.html").write_text(html)
print("wrote", HERE / "index.html", len(html), "bytes")
