// Pono Hawaiian Grill: mockup interactions (no dependencies).
// Location data (hours, order links) is read from #pono-locations, which the build
// writes from the same source as the visible hours. In Shopify, that JSON is rendered
// from the Location metaobjects, so this file never holds content.
(function () {
  "use strict";
  var dataEl = document.getElementById("pono-locations");
  var LOCS = dataEl ? JSON.parse(dataEl.textContent) : {};
  var DAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
  var KEY = "pono-location";

  // ---------- storage (never required) ----------
  function getPref() { try { var v = localStorage.getItem(KEY); return LOCS[v] ? v : null; } catch (e) { return null; } }
  function setPref(k) { try { if (LOCS[k]) localStorage.setItem(KEY, k); } catch (e) {} paintPref(); }

  // ---------- open / closed status in Santa Cruz time ----------
  function nowInSantaCruz() {
    var parts = new Intl.DateTimeFormat("en-US", {
      timeZone: "America/Los_Angeles", weekday: "short", hour: "2-digit", minute: "2-digit", hour12: false
    }).formatToParts(new Date());
    var map = {};
    parts.forEach(function (p) { map[p.type] = p.value; });
    return { day: DAYS.indexOf(map.weekday), mins: (parseInt(map.hour, 10) % 24) * 60 + parseInt(map.minute, 10) };
  }
  function toMins(t) { var a = t.split(":"); return +a[0] * 60 + +a[1]; }
  function fmt(t) {
    var m = toMins(t), h = Math.floor(m / 60), mm = m % 60, ap = h >= 12 ? "pm" : "am";
    h = h % 12 || 12;
    return h + (mm ? ":" + String(mm).padStart(2, "0") : "") + ap;
  }
  function statusFor(k) {
    var loc = LOCS[k];
    if (!loc) return { open: false, text: "See hours" };
    var n = nowInSantaCruz(), today = loc.hours[n.day];
    if (today && n.mins >= toMins(today[0]) && n.mins < toMins(today[1])) {
      var left = toMins(today[1]) - n.mins;
      return { open: true, text: left <= 45 ? "Closing soon · " + fmt(today[1]) : "Open now · till " + fmt(today[1]) };
    }
    if (today && n.mins < toMins(today[0])) return { open: false, text: "Opens today " + fmt(today[0]) };
    for (var i = 1; i <= 7; i++) {
      var d = (n.day + i) % 7, h = loc.hours[d];
      if (h) return { open: false, text: "Closed · opens " + (i === 1 ? "tomorrow" : DAYS[d]) + " " + fmt(h[0]) };
    }
    return { open: false, text: "Closed" };
  }
  function paintStatus() {
    document.querySelectorAll("[data-status]").forEach(function (el) {
      var s = statusFor(el.getAttribute("data-status"));
      el.textContent = s.text;
      el.classList.toggle("is-open", s.open);
      el.classList.toggle("is-closed", !s.open);
    });
    var today = nowInSantaCruz().day;
    document.querySelectorAll(".hours tr[data-day]").forEach(function (tr) {
      tr.classList.toggle("today", +tr.getAttribute("data-day") === today);
    });
  }
  paintStatus();
  setInterval(paintStatus, 60000);

  // ---------- preferred location ----------
  // Visiting a location page makes it "your" spot. Every Order button then goes straight
  // to that kitchen's Toast menu; the header pill switches spots.
  var pageLoc = document.querySelector("[data-page-loc]");
  if (pageLoc) setPref(pageLoc.getAttribute("data-page-loc"));

  function paintPref() {
    var k = getPref(), loc = k && LOCS[k];
    document.querySelectorAll("[data-pref-name]").forEach(function (el) { el.textContent = loc ? loc.short : "Pick a spot"; });
    document.querySelectorAll(".order-opt").forEach(function (o) { o.classList.toggle("is-pref", o.getAttribute("data-opt") === k); });
    var list = document.querySelector(".order-dialog__list"), pref = list && list.querySelector(".is-pref");
    if (pref && list.firstElementChild !== pref) list.insertBefore(pref, list.firstElementChild);
    document.querySelectorAll(".header__cta span").forEach(function (el) { el.textContent = loc ? "Order · " + loc.short : "Order Online"; });
  }
  paintPref();

  document.addEventListener("click", function (e) {
    var set = e.target.closest("[data-set-loc]");
    if (set) setPref(set.getAttribute("data-set-loc"));
  });

  // ---------- order / location dialog ----------
  var dialog = document.getElementById("order-dialog");
  function openDialog() {
    if (!dialog || typeof dialog.showModal !== "function") return false;
    paintPref();
    dialog.showModal();
    return true;
  }
  document.querySelectorAll("[data-order]").forEach(function (btn) {
    btn.addEventListener("click", function (e) {
      var k = getPref();
      if (k) {                       // known spot: go straight to its online ordering
        e.preventDefault();
        window.open(LOCS[k].order, "_blank", "noopener");
        return;
      }
      if (openDialog()) e.preventDefault();
    });
  });
  document.querySelectorAll("[data-picker]").forEach(function (btn) {
    btn.addEventListener("click", function () { openDialog(); });
  });
  if (dialog) {
    dialog.addEventListener("click", function (e) {
      if (e.target === dialog) dialog.close();
      if (e.target.closest("[data-set-loc]")) setTimeout(function () { dialog.close(); }, 0);
    });
    var close = dialog.querySelector(".order-dialog__close");
    if (close) close.addEventListener("click", function () { dialog.close(); });
  }

  // ---------- navigation ----------
  var header = document.querySelector("[data-header]");
  var toggle = document.querySelector(".menu-toggle");
  if (toggle && header) {
    toggle.addEventListener("click", function () {
      var open = header.classList.toggle("nav-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    header.querySelectorAll(".nav a").forEach(function (a) {
      a.addEventListener("click", function () { header.classList.remove("nav-open"); toggle.setAttribute("aria-expanded", "false"); });
    });
  }
  document.querySelectorAll(".nav__drop > button").forEach(function (b) {
    b.addEventListener("click", function () {
      var p = b.parentElement, open = p.classList.toggle("open");
      b.setAttribute("aria-expanded", open ? "true" : "false");
    });
  });
  document.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    document.querySelectorAll(".nav__drop.open").forEach(function (p) { p.classList.remove("open"); p.querySelector("button").setAttribute("aria-expanded", "false"); });
  });

  // ---------- catering intake form ----------
  // Mockup: client-side checks only. In Shopify it posts to /contact (form type "contact")
  // with contact[...] fields, so requests land in the store's notification inbox.
  var form = document.getElementById("catering-form");
  if (form) {
    var date = form.querySelector("#f-date");
    if (date) date.min = new Date(Date.now() + 4 * 864e5).toISOString().slice(0, 10);

    document.querySelectorAll("[data-pkg]").forEach(function (a) {
      a.addEventListener("click", function () {
        var r = form.querySelector('input[name="pkg"][value="' + a.getAttribute("data-pkg") + '"]');
        if (r) r.checked = true;
        setTimeout(function () { var f = form.querySelector("#f-company"); if (f) f.focus({ preventScroll: true }); }, 450);
      });
    });

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var ok = true, first = null;
      form.querySelectorAll("[required]").forEach(function (input) {
        var field = input.closest(".field");
        var bad = !input.value.trim() || (input.type === "email" && !/^\S+@\S+\.\S+$/.test(input.value)) ||
                  (input.name === "headcount" && +input.value < 15);
        field.classList.toggle("has-error", bad);
        input.setAttribute("aria-invalid", bad ? "true" : "false");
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
