# Kishan — WordPress, Shopify & Wix Developer Portfolio

A hand-coded, scroll-animated portfolio built with **GSAP 3.15 + ScrollTrigger + SplitText** and **Lenis** smooth scrolling. It's plain HTML, CSS and JavaScript, with no build step.

## Sections

1. **Hero:** kinetic headline, aurora glow and floating platform logos.
2. **Featured projects:** an auto-slider (every 3.6 s) with a "blinds" transition, plus thumbnails, arrows, swipe and keyboard control.
3. **All websites:** a grid of every site, filterable by platform (WordPress, Shopify, Wix, OpenCart).
4. **One website. Every screen.:** one project shown on desktop, tablet and phone.
5. **Before / After:** a draggable comparison slider for redesigns.
6. **About, Services, Live build, Process, Code, Toolbox.**
7. **Contact:** the form emails each message to `CONTACT_EMAIL` through FormSubmit.

## Structure

```
index.html          page content
css/style.css       styles (colour tokens at the top: --accent, --bg, …)
js/main.js          project data + all animation code
js/vendor/          GSAP, ScrollTrigger, SplitText, Lenis (local copies, no CDN needed)
images/             project screenshots
```

## Customise (`js/main.js`)

- **`PROJECTS`:** the featured slider. Keep it to 4–5 projects.
- **`MORE_SITES`:** every other site. The grid shows `PROJECTS` followed by `MORE_SITES`.
  - Each entry takes `title`, `url`, `platform` (`wordpress`, `shopify`, `wix`, `opencart` or empty), `region`, `description`, `stack`, `image` and `colors`.
  - A site without `image` loads a live screenshot.
  - A site without `url` shows as a card with no link.
- **`SLIDE_MS`:** autoplay speed of the featured slider.
- **`SHOWCASE`:** the project in the "Every screen" section.
  - Set a screenshot per device in `SHOWCASE.screens`.
  - A device without one loads a capture of the live site at that size.
- **`REDESIGNS`:** before/after pairs. Set `before` and `after` to your screenshots.
- **`CONTACT_EMAIL`:** where form messages go.
  - The first submission sends a FormSubmit activation email to that inbox; click **Activate Form** once.

Other details (visible email, WhatsApp, LinkedIn and stats) are in `index.html`.

## Run / deploy

```bash
python3 -m http.server 8000   # then open http://localhost:8000
```

Hosted with GitHub Pages from the `main` branch (Settings → Pages → Deploy from a branch → `main` / root).
