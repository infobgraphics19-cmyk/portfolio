/* Pono v3-dark motion layer: scroll reveals, CTA pulses, count-ups. */
(function () {
  var root = document.documentElement;

  /* CTA pulse on the two main order buttons only */
  document.querySelectorAll(".header__cta, .hero__ctas .btn--order").forEach(function (el) { el.classList.add("pulse"); });

  /* header shadow after scroll */
  function onScroll() { root.classList.toggle("scrolled", window.scrollY > 40); }
  window.addEventListener("scroll", onScroll, { passive: true }); onScroll();

  if (!("IntersectionObserver" in window)) return;
  root.classList.add("anim");

  /* [selector, variant, stagger children?] */
  var groups = [
    [".shead, .spots-head", "", false],
    [".actions__grid > *", "", true],
    [".spot", "", true],
    [".rcard-wrap", "", false],
    [".cater-teaser__img, .cater-teaser__copy", "", true],
    [".app__phone", "", false],
    [".ev", "", true],
    [".weekly", "", false],
    [".bs-slider", "", false]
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
      if (g[2]) { if (el.parentNode !== last) { n = 0; last = el.parentNode; } el.style.setProperty("--d", (Math.min(n++, 6) * 0.15) + "s"); }
      el.classList.add("rv"); if (g[1]) el.classList.add(g[1]);
      io.observe(el);
    });
  });

  /* count-up numbers in the proof strip */
  var cio = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (!e.isIntersecting) return;
      cio.unobserve(e.target);
      var el = e.target, m = el.textContent.match(/^(\D*)(\d+)(.*)$/);
      if (!m) return;
      var end = +m[2], t0 = null, dur = 2200;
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
