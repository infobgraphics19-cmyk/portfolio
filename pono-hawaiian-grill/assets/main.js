// Pono Hawaiian Grill: mockup interactions (no dependencies)
(function () {
  // Hours by location. Day index: 0 = Sun … 6 = Sat. null = closed.
  // In Shopify these come from the Location metaobject so the header,
  // location page, footer and schema all read one source.
  var HOURS = {
    dtsc: [["11:00", "21:00"], null, ["11:00", "21:30"], ["11:00", "21:30"], ["11:00", "21:30"], ["11:00", "22:00"], ["11:00", "22:00"]],
    cap:  [["11:30", "20:00"], ["11:30", "21:00"], null, ["11:30", "21:00"], ["11:30", "21:00"], ["11:30", "21:00"], ["11:30", "21:00"]]
  };

  function nowInSantaCruz() {
    var parts = new Intl.DateTimeFormat("en-US", {
      timeZone: "America/Los_Angeles", weekday: "short", hour: "2-digit", minute: "2-digit", hour12: false
    }).formatToParts(new Date());
    var map = {};
    parts.forEach(function (p) { map[p.type] = p.value; });
    var days = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
    return { day: days.indexOf(map.weekday), mins: (parseInt(map.hour, 10) % 24) * 60 + parseInt(map.minute, 10) };
  }
  function toMins(t) { var a = t.split(":"); return +a[0] * 60 + +a[1]; }
  function fmt(t) {
    var m = toMins(t), h = Math.floor(m / 60), mm = m % 60, ap = h >= 12 ? "pm" : "am";
    h = h % 12 || 12;
    return h + (mm ? ":" + String(mm).padStart(2, "0") : "") + ap;
  }

  function statusFor(loc) {
    var n = nowInSantaCruz(), today = HOURS[loc][n.day];
    if (today && n.mins >= toMins(today[0]) && n.mins < toMins(today[1])) {
      return { open: true, text: "Open now · till " + fmt(today[1]) };
    }
    if (today && n.mins < toMins(today[0])) {
      return { open: false, text: "Opens today " + fmt(today[0]) };
    }
    for (var i = 1; i <= 7; i++) {
      var d = (n.day + i) % 7, h = HOURS[loc][d];
      if (h) {
        var label = i === 1 ? "tomorrow" : ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"][d];
        return { open: false, text: "Closed · opens " + label + " " + fmt(h[0]) };
      }
    }
    return { open: false, text: "Closed" };
  }

  document.querySelectorAll("[data-status]").forEach(function (el) {
    var s = statusFor(el.getAttribute("data-status"));
    el.textContent = s.text;
    el.classList.add(s.open ? "is-open" : "is-closed");
  });

  // Highlight today's row in every hours table
  var today = nowInSantaCruz().day;
  document.querySelectorAll(".hours tr[data-day]").forEach(function (tr) {
    if (+tr.getAttribute("data-day") === today) tr.classList.add("today");
  });

  // Order dialog: one "Order Online" button everywhere, pick a kitchen, go to Toast
  var dialog = document.getElementById("order-dialog");
  document.querySelectorAll("[data-order]").forEach(function (btn) {
    btn.addEventListener("click", function (e) {
      if (!dialog || typeof dialog.showModal !== "function") return;
      e.preventDefault();
      dialog.showModal();
    });
  });
  if (dialog) {
    dialog.addEventListener("click", function (e) { if (e.target === dialog) dialog.close(); });
    var close = dialog.querySelector(".order-dialog__close");
    if (close) close.addEventListener("click", function () { dialog.close(); });
  }

  // Mobile nav
  var header = document.querySelector(".header");
  var toggle = document.querySelector(".menu-toggle");
  if (toggle && header) {
    toggle.addEventListener("click", function () {
      var open = header.classList.toggle("nav-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      toggle.textContent = open ? "Close" : "Menu";
    });
  }
  document.querySelectorAll(".nav__drop > button").forEach(function (b) {
    b.addEventListener("click", function () {
      var p = b.parentElement, open = p.classList.toggle("open");
      b.setAttribute("aria-expanded", open ? "true" : "false");
    });
  });

  // Catering intake form: client-side checks only in the mockup.
  // In Shopify this posts to the contact form endpoint (or a forms app) and emails catering@.
  var form = document.getElementById("catering-form");
  if (form) {
    var date = form.querySelector("#f-date");
    if (date) {
      var min = new Date(Date.now() + 4 * 864e5); // 3 business days + buffer
      date.min = min.toISOString().slice(0, 10);
    }
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var ok = true, first = null;
      form.querySelectorAll("[required]").forEach(function (input) {
        var field = input.closest(".field");
        var bad = !input.value.trim() || (input.type === "email" && !/^\S+@\S+\.\S+$/.test(input.value)) ||
                  (input.id === "f-headcount" && +input.value < 15);
        field.classList.toggle("has-error", bad);
        if (bad) { ok = false; first = first || input; }
      });
      if (!ok) { first.focus(); return; }
      form.classList.add("is-done");
      form.scrollIntoView({ behavior: "smooth", block: "center" });
    });
  }

  var y = document.getElementById("year");
  if (y) y.textContent = new Date().getFullYear();
})();
