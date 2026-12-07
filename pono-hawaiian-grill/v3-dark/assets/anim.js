/* Pono v3-dark motion layer: scroll reveals, CTA pulses, count-ups. */
(function () {
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var root = document.documentElement;

  /* CTA pulses: header order button, hero primary, actionbar order, primary action tile */
  var pulse = [".header__cta", ".hero__ctas .btn--order", ".actionbar .is-primary", ".action--primary", ".footer__cta-btns .btn"];
  pulse.forEach(function (sel, i) {
    document.querySelectorAll(sel).forEach(function (el) {
      el.classList.add("pulse"); if (i > 2) el.classList.add("pulse--soft");
    });
  });
  document.querySelectorAll(".hero__ctas .btn--order, .header__cta").forEach(function (el) { el.classList.add("shine"); });

  /* header shadow after scroll */
  function onScroll() { root.classList.toggle("scrolled", window.scrollY > 40); }
  window.addEventListener("scroll", onScroll, { passive: true }); onScroll();

  if (reduce || !("IntersectionObserver" in window)) return;
  root.classList.add("anim");

  /* [selector, variant, stagger children?] */
  var groups = [
    [".shead, .spots-head, .lineup__head", "", false],
    [".actions__grid > *", "", true],
    [".spot", "", true],
    [".rsteps > *", "rv--left", true],
    [".rcard-wrap", "rv--right", false],
    [".tabs", "", false],
    ["[role=tabpanel]:not([hidden]) > *", "", true],
    [".cater-teaser__img", "rv--left", false],
    [".cater-teaser__copy", "rv--right", false],
    [".week", "rv--left", false],
    [".gig", "", true],
    [".flyer--feature", "rv--right", false],
    [".app__grid > div:first-child", "rv--left", false],
    [".app__phone", "rv--zoom", false],
    [".way", "", true],
    [".proof__grid > div", "", true],
    [".faq__item", "", true],
    [".footer__grid > *", "", true]
  ];

  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (e.isIntersecting) { e.target.classList.add("is-in"); io.unobserve(e.target); }
    });
  }, { rootMargin: "0px 0px -8% 0px", threshold: 0.12 });

  var seen = new Set();
  groups.forEach(function (g) {
    var els = document.querySelectorAll(g[0]), n = 0, last = null;
    els.forEach(function (el) {
      if (seen.has(el) || el.closest(".hero")) return;
      seen.add(el);
      if (g[2]) { if (el.parentNode !== last) { n = 0; last = el.parentNode; } el.style.setProperty("--d", (Math.min(n++, 6) * 0.08) + "s"); }
      el.classList.add("rv"); if (g[1]) el.classList.add(g[1]);
      io.observe(el);
    });
  });

  /* tab switches: reveal newly shown panel content immediately */
  document.querySelectorAll('[role="tab"]').forEach(function (t) {
    t.addEventListener("click", function () {
      var p = document.getElementById(t.getAttribute("aria-controls"));
      if (!p) return;
      Array.prototype.forEach.call(p.children, function (c, i) {
        c.classList.remove("is-in"); c.classList.add("rv"); c.style.setProperty("--d", (i * 0.07) + "s");
        requestAnimationFrame(function () { requestAnimationFrame(function () { c.classList.add("is-in"); }); });
      });
    });
  });

  /* count-up numbers in the proof strip */
  var cio = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (!e.isIntersecting) return;
      cio.unobserve(e.target);
      var el = e.target, m = el.textContent.match(/^(\D*)(\d+)(.*)$/);
      if (!m) return;
      var end = +m[2], t0 = null, dur = 1400;
      function step(t) {
        if (!t0) t0 = t;
        var p = Math.min((t - t0) / dur, 1), v = Math.round(end * (1 - Math.pow(1 - p, 3)));
        el.textContent = m[1] + v + m[3];
        if (p < 1) requestAnimationFrame(step);
      }
      el.textContent = m[1] + "0" + m[3];
      requestAnimationFrame(step);
    });
  }, { threshold: 0.6 });
  document.querySelectorAll(".proof__grid strong").forEach(function (s) { cio.observe(s); });
})();
