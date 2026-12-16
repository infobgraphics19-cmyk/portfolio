
/* Pono v4 product sliders.
   Native scroll-snap track (swipe/trackpad work on their own) plus:
   prev/next buttons, arrow keys, progress bar, "01 / 12" counter and auto-scroll.
   Auto-scroll pauses on hover, keyboard focus or touch, when the slider is off screen
   or the tab is hidden, and stays off once the visitor presses pause. */
(function () {
  document.querySelectorAll("[data-carousel]").forEach(function (c) {
    var track = c.querySelector(".prods");
    var cards = track ? track.querySelectorAll(".prod") : [];
    if (!track || !cards.length) return;
    var bar = c.querySelector(".bs-progress i");
    var count = c.querySelector(".bs-count b");
    var play = c.querySelector(".bs-play");
    var delay = +c.getAttribute("data-interval") || 3800;
    var timer = null, userPaused = false, hover = false, focus = false, visible = false, touchHold = null;

    function stepSize() {
      var gap = parseFloat(getComputedStyle(track).columnGap) || 0;
      return cards[0].getBoundingClientRect().width + gap;
    }
    function maxScroll() { return track.scrollWidth - track.clientWidth; }
    function move(dir) {
      var max = maxScroll();
      if (dir > 0 && track.scrollLeft >= max - 2) track.scrollTo({ left: 0, behavior: "smooth" });
      else if (dir < 0 && track.scrollLeft <= 2) track.scrollTo({ left: max, behavior: "smooth" });
      else track.scrollBy({ left: dir * stepSize(), behavior: "smooth" });
    }
    function update() {
      var max = maxScroll();
      var visibleCards = Math.max(1, Math.round(track.clientWidth / stepSize()));
      var first = Math.min(cards.length - 1, Math.round(track.scrollLeft / stepSize()));
      var p = max > 0 ? track.scrollLeft / max : 1;
      // bar shows the share of products seen so far
      var seen = Math.min(cards.length, first + visibleCards);
      if (bar) bar.style.width = Math.max(seen / cards.length, p) * 100 + "%";
      if (count) count.textContent = String(first + 1).padStart(2, "0");
      c.classList.toggle("is-static", max <= 2);
    }

    function running() { return !userPaused && !hover && !focus && visible && !document.hidden; }
    function schedule() {
      clearInterval(timer); timer = null;
      if (running() && maxScroll() > 2) timer = setInterval(function () { move(1); }, delay);
      c.classList.toggle("is-playing", !!timer);
    }

    c.querySelectorAll("[data-dir]").forEach(function (b) {
      b.addEventListener("click", function () { move(+b.getAttribute("data-dir")); schedule(); });
    });
    track.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight") { e.preventDefault(); move(1); }
      if (e.key === "ArrowLeft") { e.preventDefault(); move(-1); }
    });
    if (play) play.addEventListener("click", function () {
      userPaused = !userPaused;
      play.setAttribute("aria-pressed", String(userPaused));
      play.setAttribute("aria-label", userPaused ? "Play auto-scroll" : "Pause auto-scroll");
      c.classList.toggle("is-paused", userPaused);
      schedule();
    });
    c.addEventListener("mouseenter", function () { hover = true; schedule(); });
    c.addEventListener("mouseleave", function () { hover = false; schedule(); });
    c.addEventListener("focusin", function () { focus = true; schedule(); });
    c.addEventListener("focusout", function (e) { if (!c.contains(e.relatedTarget)) { focus = false; schedule(); } });
    track.addEventListener("touchstart", function () {
      hover = true; schedule(); clearTimeout(touchHold);
    }, { passive: true });
    track.addEventListener("touchend", function () {
      clearTimeout(touchHold); touchHold = setTimeout(function () { hover = false; schedule(); }, 5000);
    }, { passive: true });
    document.addEventListener("visibilitychange", schedule);
    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (es) { visible = es[0].isIntersecting; schedule(); }, { threshold: 0.35 }).observe(c);
    } else { visible = true; }

    var raf = null;
    track.addEventListener("scroll", function () {
      if (raf) return;
      raf = requestAnimationFrame(function () { raf = null; update(); });
    }, { passive: true });
    window.addEventListener("resize", function () { update(); schedule(); }, { passive: true });
    update(); schedule();
  });
})();
