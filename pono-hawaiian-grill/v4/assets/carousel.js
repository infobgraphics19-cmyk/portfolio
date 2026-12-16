
/* Pono v4 product carousels: native scroll-snap track with prev/next buttons.
   Swipe and trackpad scrolling work on their own; buttons and arrow keys move by one card. */
(function () {
  document.querySelectorAll("[data-carousel]").forEach(function (c) {
    var track = c.querySelector(".prods");
    var prev = c.querySelector(".carousel__btn--prev");
    var next = c.querySelector(".carousel__btn--next");
    if (!track || !prev || !next) return;

    function step() {
      var card = track.querySelector(".prod");
      if (!card) return track.clientWidth;
      var gap = parseFloat(getComputedStyle(track).columnGap) || 0;
      return card.getBoundingClientRect().width + gap;
    }
    function move(dir) {
      var max = track.scrollWidth - track.clientWidth - 2;
      if (dir > 0 && track.scrollLeft >= max) track.scrollTo({ left: 0, behavior: "smooth" });
      else if (dir < 0 && track.scrollLeft <= 2) track.scrollTo({ left: max, behavior: "smooth" });
      else track.scrollBy({ left: dir * step(), behavior: "smooth" });
    }
    function sync() {
      var fits = track.scrollWidth <= track.clientWidth + 2;
      c.classList.toggle("carousel--static", fits);
    }
    prev.addEventListener("click", function () { move(-1); });
    next.addEventListener("click", function () { move(1); });
    track.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight") { e.preventDefault(); move(1); }
      if (e.key === "ArrowLeft") { e.preventDefault(); move(-1); }
    });
    window.addEventListener("resize", sync, { passive: true });
    sync();
  });
})();
