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
