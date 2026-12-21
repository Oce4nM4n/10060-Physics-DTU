/* ==========================================================================
   DTU 10060 Physics — exam mode behaviour
   Vanilla ES2019, no network access, works from file://.
   Global namespace: window.PhysExamMode
   ========================================================================== */
(function (global) {
  "use strict";

  var STORAGE_KEY = "phys-exam-checklist-v1";

  function $(sel, root) { return (root || global.document).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || global.document).querySelectorAll(sel)); }

  /* ------------------------------------------------------------ checklist */
  function initChecklist() {
    var list = $("#ec-checklist");
    if (!list) return;
    var boxes = $$("input[type='checkbox']", list);
    var saved = {};
    try {
      saved = JSON.parse(global.localStorage.getItem(STORAGE_KEY) || "{}") || {};
    } catch (e) { saved = {}; }

    boxes.forEach(function (box) {
      var key = box.getAttribute("data-ck");
      if (key && saved[key]) box.checked = true;
      box.addEventListener("change", function () {
        saved[key] = box.checked;
        try { global.localStorage.setItem(STORAGE_KEY, JSON.stringify(saved)); } catch (e) {}
      });
    });

    var reset = $("#ec-checklist-reset");
    if (reset) {
      reset.addEventListener("click", function () {
        boxes.forEach(function (box) { box.checked = false; });
        saved = {};
        try { global.localStorage.removeItem(STORAGE_KEY); } catch (e) {}
      });
    }
  }

  /* --------------------------------------------------------- timing tool */
  function initTiming() {
    var q = $("#tm-q");
    var m = $("#tm-m");
    var out = $("#tm-out");
    if (!q || !m || !out) return;

    function update() {
      var nq = parseFloat(q.value);
      var nm = parseFloat(m.value);
      if (!isFinite(nq) || !isFinite(nm) || nq <= 0 || nm <= 0) {
        out.textContent = "Enter a positive number of questions and minutes.";
        return;
      }
      var per = nm / nq;
      var pass1 = Math.max(1, Math.round(nm * 0.35));
      var pass2 = Math.max(1, Math.round(nm * 0.40));
      out.textContent = per.toFixed(1) + " min/item · pass 1 ≈ " + pass1 +
        " min · pass 2 ≈ " + pass2 + " min · last 10 min check";
    }
    q.addEventListener("input", update);
    m.addEventListener("input", update);
    update();
  }

  /* ------------------------------------------------------- card filtering */
  function normalize(value) {
    return String(value || "").toLowerCase().replace(/\s+/g, " ").trim();
  }

  function initFilter() {
    var search = $("#ec-search");
    var cards = $$("#ec-cards .ecard");
    var buttons = $$(".ec-toolbar .seg button");
    var count = $("#ec-count");
    var empty = $("#ec-empty");
    if (!cards.length) return;

    var band = "all";

    function apply() {
      var query = normalize(search ? search.value : "");
      var tokens = query ? query.split(" ") : [];
      var shown = 0;
      cards.forEach(function (card) {
        var cardBand = card.getAttribute("data-band") || "";
        var haystack = card.getAttribute("data-search") || "";
        var bandOk = band === "all" || cardBand === band;
        var textOk = tokens.every(function (token) {
          return haystack.indexOf(token) !== -1;
        });
        var visible = bandOk && textOk;
        card.hidden = !visible;
        if (visible) shown++;
      });
      if (count) count.textContent = shown + " of " + cards.length + " card" + (cards.length === 1 ? "" : "s");
      if (empty) empty.hidden = shown !== 0;
    }

    buttons.forEach(function (btn) {
      btn.addEventListener("click", function () {
        band = btn.getAttribute("data-band") || "all";
        buttons.forEach(function (b) {
          var on = b === btn;
          b.classList.toggle("on", on);
          b.setAttribute("aria-pressed", on ? "true" : "false");
        });
        apply();
      });
      btn.setAttribute("aria-pressed", btn.classList.contains("on") ? "true" : "false");
    });

    if (search) {
      search.addEventListener("input", apply);
      search.addEventListener("keydown", function (e) {
        if (e.key === "Escape") {
          search.value = "";
          apply();
          search.blur();
        }
      });
    }

    // If a sidebar link jumps to a card hidden by the current filter, clear it.
    function revealHash() {
      var id = (global.location.hash || "").replace(/^#/, "");
      if (!id) return;
      var target = global.document.getElementById(id);
      if (target && target.classList.contains("ecard") && target.hidden) {
        band = "all";
        buttons.forEach(function (b) {
          var on = (b.getAttribute("data-band") || "") === "all";
          b.classList.toggle("on", on);
          b.setAttribute("aria-pressed", on ? "true" : "false");
        });
        if (search) search.value = "";
        apply();
        target.scrollIntoView();
      }
    }
    global.addEventListener("hashchange", revealHash);

    // "/" focuses the card filter when not typing in a field.
    global.addEventListener("keydown", function (e) {
      if (e.key !== "/" || e.metaKey || e.ctrlKey || e.altKey) return;
      var t = global.document.activeElement;
      if (t && (t.isContentEditable || /^(input|textarea|select)$/i.test(t.tagName))) return;
      if (!search) return;
      e.preventDefault();
      search.focus();
    });

    apply();
  }

  function initPrint() {
    var btn = $("#ec-print");
    if (btn) btn.addEventListener("click", function () { global.print(); });
  }

  function init() {
    if (global.document.documentElement.getAttribute("data-exam-mode-init")) return;
    global.document.documentElement.setAttribute("data-exam-mode-init", "1");
    initTiming();
    initChecklist();
    initFilter();
    initPrint();
  }

  global.PhysExamMode = { init: init };
})(window);
