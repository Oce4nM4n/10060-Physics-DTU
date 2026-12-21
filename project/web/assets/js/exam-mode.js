/* ==========================================================================
   DTU 10060 Physics — exam mode behaviour
   Vanilla ES2019, no network access, works from file://.
   Global namespace: window.PhysExamMode
   ========================================================================== */
(function (global) {
  "use strict";

  var CHECKLIST_KEY = "phys-exam-checklist-v1";
  var TIMING_KEY = "phys-exam-timing-v1";
  var TIMER_KEY = "phys-exam-timer-v1";

  function $(sel, root) { return (root || global.document).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || global.document).querySelectorAll(sel)); }

  function readJSON(key) {
    try {
      return JSON.parse(global.localStorage.getItem(key) || "null");
    } catch (e) { return null; }
  }
  function writeJSON(key, value) {
    try { global.localStorage.setItem(key, JSON.stringify(value)); } catch (e) {}
  }
  function removeKey(key) {
    try { global.localStorage.removeItem(key); } catch (e) {}
  }

  function pad2(n) { return (n < 10 ? "0" : "") + n; }
  function fmtClock(ms) {
    var total = Math.max(0, Math.ceil(ms / 1000));
    var h = Math.floor(total / 3600);
    var m = Math.floor((total % 3600) / 60);
    var s = total % 60;
    if (h > 0) return h + ":" + pad2(m) + ":" + pad2(s);
    return pad2(m) + ":" + pad2(s);
  }

  /* ------------------------------------------------------------ checklist */
  function initChecklist() {
    var list = $("#ec-checklist");
    if (!list) return;
    var boxes = $$("input[type='checkbox']", list);
    var status = $("#ec-checklist-status");
    var saved = readJSON(CHECKLIST_KEY) || {};
    if (typeof saved !== "object" || Array.isArray(saved)) saved = {};

    function updateStatus() {
      if (!status) return;
      var done = boxes.filter(function (box) { return box.checked; }).length;
      status.textContent = done + " of " + boxes.length + " done";
    }

    boxes.forEach(function (box) {
      var key = box.getAttribute("data-ck");
      if (key && saved[key]) box.checked = true;
      box.addEventListener("change", function () {
        if (key) saved[key] = box.checked;
        writeJSON(CHECKLIST_KEY, saved);
        updateStatus();
      });
    });
    updateStatus();

    var reset = $("#ec-checklist-reset");
    if (reset) {
      reset.addEventListener("click", function () {
        boxes.forEach(function (box) { box.checked = false; });
        saved = {};
        removeKey(CHECKLIST_KEY);
        updateStatus();
      });
    }
  }

  /* ------------------------------------------------- timing tool + clock */
  function initTiming() {
    var q = $("#tm-q");
    var m = $("#tm-m");
    var out = $("#tm-out");
    if (!q || !m || !out) return;

    var clock = $("#tm-clock");
    var startBtn = $("#tm-start");
    var pauseBtn = $("#tm-pause");
    var resetBtn = $("#tm-reset");
    var hint = $("#tm-clock-hint");
    var pill = null;
    var timerState = null; // { mode: "running", endAt, total } | { mode: "paused", remaining, total } | { mode: "done", total }

    if (clock && startBtn && pauseBtn && resetBtn) {
      pill = global.document.createElement("button");
      pill.type = "button";
      pill.className = "ec-timer-pill";
      pill.id = "ec-timer-pill";
      pill.hidden = true;
      pill.setAttribute("aria-label", "Exam countdown timer — open timing planner");
      pill.addEventListener("click", function () {
        var timing = $("#timing");
        if (timing) timing.scrollIntoView({ behavior: "smooth", block: "start" });
      });
      global.document.body.appendChild(pill);
    }

    function validMinutes(value) {
      var n = parseFloat(value);
      return isFinite(n) && n > 0 ? n : null;
    }
    function durationMs() {
      var mins = validMinutes(m.value);
      return (mins === null ? 240 : mins) * 60000;
    }

    function updateCalc() {
      var nq = parseFloat(q.value);
      var nm = parseFloat(m.value);
      if (!isFinite(nq) || !isFinite(nm) || nq <= 0 || nm <= 0) {
        out.textContent = "Enter a positive number of questions and minutes.";
        return;
      }
      var per = nm / nq;
      var pass1 = Math.round(nm * 0.35);
      var pass2 = Math.round(nm * 0.40);
      var check = Math.min(10, Math.max(1, Math.round(nm * 0.08)));
      var buffer = Math.max(0, Math.round(nm - pass1 - pass2 - check));
      out.textContent = per.toFixed(1) + " min/item · pass 1 ≤ " + pass1 +
        " min · pass 2 ≤ " + pass2 + " min · last " + check + " min check" +
        (buffer > 0 ? " · " + buffer + " min buffer" : "");
    }

    function saveTiming() {
      writeJSON(TIMING_KEY, { q: q.value, m: m.value });
    }

    function loadTimerState() {
      var saved = readJSON(TIMER_KEY);
      if (!saved || typeof saved !== "object") return null;
      var total = typeof saved.total === "number" && saved.total > 0 ? saved.total : durationMs();
      if (saved.mode === "running" && typeof saved.endAt === "number") {
        if (saved.endAt > Date.now()) {
          return { mode: "running", endAt: saved.endAt, total: total };
        }
        return null; // finished while the page was closed
      }
      if (saved.mode === "paused" && typeof saved.remaining === "number" && saved.remaining > 0) {
        return { mode: "paused", remaining: saved.remaining, total: total };
      }
      return null;
    }

    function persistTimer() {
      if (timerState && timerState.mode !== "done") writeJSON(TIMER_KEY, timerState);
      else removeKey(TIMER_KEY);
    }

    function setClockMode(classes) {
      clock.classList.remove("urgent", "done");
      (classes || []).forEach(function (c) { clock.classList.add(c); });
      if (pill) {
        pill.classList.remove("urgent", "done");
        (classes || []).forEach(function (c) { pill.classList.add(c); });
      }
    }

    function renderTimer() {
      if (!clock || !startBtn || !pauseBtn || !resetBtn) return;
      var left;
      var minutes = validMinutes(m.value) || 240;

      if (!timerState) {
        left = durationMs();
        clock.textContent = fmtClock(left);
        setClockMode([]);
        startBtn.hidden = false;
        startBtn.textContent = "Start " + Math.round(minutes) + " min timer";
        pauseBtn.hidden = true;
        resetBtn.hidden = true;
        if (hint) hint.textContent = "Start uses the minutes field above. The timer keeps running if you reload this page.";
        if (pill) pill.hidden = true;
        return;
      }

      if (timerState.mode === "running") {
        left = Math.max(0, timerState.endAt - Date.now());
        if (left <= 0) {
          timerState = { mode: "done", total: timerState.total || durationMs() };
          persistTimer();
          renderTimer();
          return;
        }
        clock.textContent = fmtClock(left);
        setClockMode(left <= 10 * 60000 ? ["urgent"] : []);
        startBtn.hidden = true;
        pauseBtn.hidden = false;
        pauseBtn.textContent = "Pause";
        resetBtn.hidden = false;
        if (hint) {
          var finish = new Date(timerState.endAt);
          var hh = finish.getHours();
          var mm = finish.getMinutes();
          hint.textContent = "Running — finishes at " + pad2(hh) + ":" + pad2(mm) +
            ". Last 10 minutes is the check pass.";
        }
        if (pill) {
          pill.hidden = false;
          pill.textContent = "⏱ " + fmtClock(left);
        }
        return;
      }

      if (timerState.mode === "paused") {
        left = Math.max(0, timerState.remaining || 0);
        clock.textContent = fmtClock(left);
        setClockMode(left <= 10 * 60000 ? ["urgent"] : []);
        startBtn.hidden = true;
        pauseBtn.hidden = false;
        pauseBtn.textContent = "Resume";
        resetBtn.hidden = false;
        if (hint) hint.textContent = "Paused — the timer stops until you resume.";
        if (pill) {
          pill.hidden = false;
          pill.textContent = "⏸ " + fmtClock(left);
        }
        return;
      }

      // done
      clock.textContent = fmtClock(0);
      setClockMode(["done"]);
      startBtn.hidden = true;
      pauseBtn.hidden = true;
      resetBtn.hidden = false;
      if (hint) hint.textContent = "Time is up — transfer every answer, then run the final 60-second check.";
      if (pill) {
        pill.hidden = false;
        pill.textContent = "Time's up";
      }
    }

    if (clock && startBtn && pauseBtn && resetBtn) {
      timerState = loadTimerState();
      if (!timerState) removeKey(TIMER_KEY);

      startBtn.addEventListener("click", function () {
        var total = durationMs();
        timerState = { mode: "running", endAt: Date.now() + total, total: total };
        persistTimer();
        renderTimer();
      });
      pauseBtn.addEventListener("click", function () {
        if (!timerState) return;
        if (timerState.mode === "running") {
          var remaining = Math.max(0, timerState.endAt - Date.now());
          timerState = { mode: "paused", remaining: remaining, total: timerState.total || durationMs() };
        } else if (timerState.mode === "paused") {
          timerState = {
            mode: "running",
            endAt: Date.now() + (timerState.remaining || 0),
            total: timerState.total || durationMs()
          };
        }
        persistTimer();
        renderTimer();
      });
      resetBtn.addEventListener("click", function () {
        timerState = null;
        removeKey(TIMER_KEY);
        renderTimer();
      });

      // One lightweight ticker; only paints while a countdown is running.
      global.setInterval(function () {
        if (timerState && timerState.mode === "running") renderTimer();
      }, 500);
    }

    // Restore the last sitting's numbers if they are still valid.
    var savedTiming = readJSON(TIMING_KEY);
    if (savedTiming && typeof savedTiming === "object") {
      if (validMinutes(savedTiming.q)) q.value = savedTiming.q;
      if (validMinutes(savedTiming.m)) m.value = savedTiming.m;
    }

    q.addEventListener("input", function () { updateCalc(); saveTiming(); });
    m.addEventListener("input", function () {
      updateCalc();
      saveTiming();
      if (!timerState) renderTimer();
    });
    updateCalc();
    renderTimer();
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
      if (count) {
        count.textContent = shown === cards.length
          ? cards.length + " cards"
          : shown + " of " + cards.length + " cards";
      }
      if (empty) empty.hidden = shown !== 0;
    }

    function resetFilter() {
      band = "all";
      buttons.forEach(function (b) {
        var on = (b.getAttribute("data-band") || "") === "all";
        b.classList.toggle("on", on);
        b.setAttribute("aria-pressed", on ? "true" : "false");
      });
      if (search) search.value = "";
      apply();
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

    // If a sidebar link (or a deep link from a topic page) targets a hidden
    // card, clear the filter so the card is visible before scrolling to it.
    function revealHash() {
      var id = (global.location.hash || "").replace(/^#/, "");
      if (!id) return;
      var target = null;
      try { target = global.document.getElementById(decodeURIComponent(id)); }
      catch (e) { target = global.document.getElementById(id); }
      if (!target) return;
      if (target.classList.contains("ecard") && target.hidden) resetFilter();
      target.scrollIntoView({ block: "start" });
    }
    global.addEventListener("hashchange", revealHash);

    // Deep links (#card-slug) are parsed before KaTeX replaces the math and
    // changes layout height. Re-align after rendering and after fonts settle.
    function scheduleHashAlignment() {
      if (!global.location.hash) return;
      var fix = function () { revealHash(); };
      var schedule = function () {
        global.requestAnimationFrame(function () {
          fix();
          global.setTimeout(fix, 60);
        });
      };
      schedule();
      global.addEventListener("load", schedule);
      if (global.document.fonts && global.document.fonts.ready) {
        global.document.fonts.ready.then(function () {
          global.setTimeout(fix, 0);
        }).catch(function () {});
      }
    }
    scheduleHashAlignment();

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
    var printAll = $("#ec-print");
    var printKit = $("#ec-print-kit");
    function run(mode) {
      global.document.body.classList.remove("printing-kit", "printing-cards");
      if (mode) global.document.body.classList.add("printing-" + mode);
      global.print();
    }
    if (printAll) printAll.addEventListener("click", function () { run("cards"); });
    if (printKit) printKit.addEventListener("click", function () { run("kit"); });
    function cleanup() {
      global.document.body.classList.remove("printing-kit", "printing-cards");
    }
    global.addEventListener("afterprint", cleanup);
    if (global.matchMedia) {
      var mq = global.matchMedia("print");
      if (mq.addEventListener) mq.addEventListener("change", function (e) { if (!e.matches) cleanup(); });
    }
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
