# Pono Hawaiian Grill: design mockup (HTML/CSS)

A static preview of the planned Shopify rebuild, for client review. Open `index.html` in a browser.

| Page | File |
|---|---|
| Home (location chooser, favorites, music/sports, catering teaser, merch) | `index.html` |
| Downtown Santa Cruz location | `santa-cruz.html` |
| Capitola Kitchen & Tap location | `capitola.html` |
| Catering (tech-team pitch, packages, service-area map, intake form) | `catering.html` |

- **Data** comes from the live site: addresses, phones, hours, Toast ordering links, the Dec 2025 catering menu PDF, merch products and prices, and photos (loaded from the store's CDN).
- **Edits:** change `build.py` and run `python3 build.py` to regenerate all four pages, so the header, footer and hours stay in sync. Styles are in `assets/styles.css`; open-now status, the order chooser and form checks are in `assets/main.js`.
- **The catering form** is front-end only in this mockup. In Shopify it posts to the contact form and goes to `catering@ponohawaiiangrill.com`.

## To confirm with the client
1. **Downtown on Mondays:** the current site doesn't list Monday. The mockup shows it as closed.
2. **Capitola hours:** the current site says "Monday – Saturday 11:30–9" and also "Tuesday CLOSED". The mockup uses Mon and Wed–Sat 11:30am–9pm, closed Tuesday, Sun 11:30am–8pm.
3. **Capitola email:** the current site has a typo, `phkt@phonohawaiiangrill.com`. The mockup uses `phkt@ponohawaiiangrill.com`.
4. **TV count downtown:** the homepage says 7 screens and the location page says 6+. The mockup uses 7.
5. **"Voted Best Hawaiian 15 years":** we need the source (publication or poll) to cite on the page.
6. **Dish descriptions** are written from the photos. Real names, descriptions and prices should come from the Toast menu.
7. **Service-area zones** on the map are a proposal. Delivery cities and fees are still to be confirmed.
8. **New service promises** in the catering copy were written for the mockup and need the client's sign-off: "reply within one business day", weekly standing lunches, and setup service.

---

## v3 and v3-dark (Dec 2026)
- `v3/`: the v3 design (premium two-tone), kept as-is for reference.
- `v3-dark/`: the updated landing page. It uses the v3 design language on a fully dark page, rebuilt around the client's revenue strategy.
  - **Homepage order:** hero, six main actions (Order, Rewards, Menus, Catering, What's Happening, App), Menus tabs (Food / Drinks / Happy hour), Pono Rewards, weekly lineup, catering, locations, then Gift cards, Private events and Pono for a Purpose, then App download, FAQ and footer.
  - **Merch** is no longer on the homepage; it's a footer link.
  - **Editing:** `python3 v3-dark/build.py` rebuilds the page. Shared parts (head and schema, header, hero, location cards, catering teaser, FAQ, dialog, footer) are pulled from `v3/index.html`. Dark-theme overrides and the new sections are in `v3-dark/assets/dark.css`.

### Still needed from the client for v3-dark
- Toast Loyalty signup link and the real reward rules. The member card, "Free plate lunch", birthday treat and 680 pts are illustrations.
- Toast eGift card link
- App Store and Google Play links
- Happy hour days, times and specials for each location (marked "Sample specials")
- The weekly sports and music schedule, and who updates it (marked "Sample schedule")
- Pono for a Purpose details: how fundraiser nights work and the contact email

## v4: simplified, on-brand homepage (Dec 2026)

`v4/` follows the client's latest feedback: the site should focus on **ordering online, catering, checking rewards, and events & activities**, feel less corporate, and have less going on.

- **Brand:** section backgrounds alternate between `#222222` and `#212529` (lime `#b2d233` stays as the accent). Headings use **Luckiest Guy**; body text, buttons and small labels use **Lexend**. Overrides live in `v4/assets/brand.css`.
- **Page order (client review, round 2):** hero, Events & activities, four big tiles (Order Online, Catering, My Rewards, Events), Order online (both locations), Feed the whole team (catering), Eat. Earn. Repeat. (rewards), Take Pono home (Pono Hawaiian Foods products), Bring the heat (Adoboloco products), footer.
- **Round 2 also:** removed the small status bar above the header, tightened section spacing, and added a floating red "Live events" button (top right on desktop, above the bottom bar on phones) that jumps to Events.
- **Products:** 12 in-stock products from each store (prices as of Dec 2026). Each brand section has its logo, three perks and a slider with category tags on the cards, prev/next buttons, a progress bar, a "01 / 12" counter, a pause/play button, a "Shop all" link and auto-scroll every ~4 seconds. Auto-scroll pauses on hover, touch or keyboard focus and when the slider is off screen. Each card opens that product on adoboloco.com or ponohawaiianfoods.com in a new tab. On Shopify the Pono Hawaiian Foods cards can come from a collection; Adoboloco is WooCommerce, so its picks stay a short hand-picked list.
- **Removed from the homepage:** menu tabs, app section, gift cards / private events / Pono for a Purpose cards, the 15-years strip and the FAQ. Gift cards, private events and Pono for a Purpose are still linked from the footer.
- **Animations:** same calm reveals and order-button pulse as v3-dark.

### How staff will edit events in Shopify

- Each event card is one **Event** metaobject: title, date, start/end time, location (Downtown, Capitola or Both), short description and photo.
- Each "Every week" row is one **Weekly special** metaobject: day, title, one-line description and location.
- Staff add, edit or delete entries in the Shopify admin under Content → Metaobjects, with no code. The section can hide events whose date has passed.
- The events and weekly rows in the mockup are samples.

Rebuild with `python3 v4/build.py`.

### Hours update (Dec 2026)

Downtown closes at 9:30pm Sunday to Thursday (Sunday was 9pm). Fixed in `build.py` (location pages) and `v4/build.py`; Monday is still shown as closed. All Luckiest Guy text is set in capitals.
