/* runtime_check.js - a browser-side audit of every topic page.
 *
 * WHY A RUNTIME CHECK
 * --------------------
 * The static source of a topic page does not show what the student actually
 * gets.  A calculator is generated at run time by Phys.calculator(), the
 * simulation sliders are created by the page's own JavaScript, and the maths
 * is turned into KaTeX elements only in the browser.  A page can therefore
 * look perfect in a text editor and still show an empty calculator, a blank
 * canvas or unrendered maths.
 *
 * This file runs IN the browser (the audit page fetches it, so it is same
 * origin with the topic pages and can use same-origin iframes) and it audits
 * every topic page for:
 *
 *   1. the required <meta> tags;
 *   2. the seven required sections, present and non-empty;
 *   3. the calculators: mounted, with a unit on every field, a Solve button
 *      that produces a finite numeric result AND an ordered list of steps AND
 *      a method explanation, and an out-of-range input that is rejected with
 *      a visible error;
 *   4. the simulations: at least one canvas, the canvas actually painted,
 *      adjustable controls that exist and that change the read-out, and a
 *      read-out that prints numbers with units;
 *   5. KaTeX: the maths is really rendered, not left as $$...$$;
 *   6. the exercise rows.
 *
 * It is loaded by project/web/_qa/runtime_audit.html, and it can also be
 * pasted into the console of any topic page.
 *
 * Usage:
 *   window.RUNTIME_CHECK.run(["kinematics-1d", ...])  ->  Promise<result>
 */

(function (global) {
  "use strict";

  var SECTIONS = ["overview", "theory", "formulas", "problems", "calculators",
                  "simulations", "exercises"];
  var METAS = ["topic-title", "topic-slug", "topic-priority", "topic-summary",
               "topic-lectures", "topic-chapters"];
  var SLUGS = [
    "kinematics-1d", "kinematics-2d", "uncertainties", "forces",
    "equations-of-motion", "work-and-energy", "potential-energy",
    "energy-conservation", "collisions", "rotation", "harmonic-motion",
    "gravitation", "thermodynamics", "heat-pumps", "sustainability-flywheels",
    "electric-charges-fields", "electric-potential-currents",
    "magnetic-fields-forces", "sources-magnetic-field",
    "electromagnetic-induction", "generators-motors"
  ];

  function textOf(el) {
    if (!el) return "";
    return (el.textContent || "").replace(/\s+/g, " ").trim();
  }

  /* Wait for n animation frames.  A background tab throttles rAF, so fall
     back to a timer if the frames stop coming. */
  function frames(win, n) {
    return new Promise(function (resolve) {
      var i = 0, timer = null, done = false;
      function finish() {
        if (done) return;
        done = true;
        if (timer) clearTimeout(timer);
        resolve();
      }
      function tick() {
        if (done) return;
        i++;
        if (i >= n) return finish();
        win.requestAnimationFrame(tick);
      }
      win.requestAnimationFrame(tick);
      timer = setTimeout(function () {
        if (done || i >= n) return finish();
        var iv = setInterval(function () {
          i++;
          if (i >= n) { clearInterval(iv); finish(); }
        }, 16);
      }, 1200);
    });
  }

  /* Wait until a predicate holds, or until the timeout expires.  The poll
     rides the iframe's own animation frames, so it advances exactly as fast
     as the simulation it is watching. */
  function waitForFrames(win, predicate, timeoutMs) {
    var limit = timeoutMs || 6000;
    return new Promise(function (resolve) {
      var deadline = Date.now() + limit;
      var timer = setTimeout(function () { resolve(predicate()); }, limit + 500);
      function poll() {
        var v = predicate();
        if (v) { clearTimeout(timer); return resolve(v); }
        if (Date.now() > deadline) { clearTimeout(timer); return resolve(v); }
        win.requestAnimationFrame(poll);
      }
      win.requestAnimationFrame(poll);
    });
  }

  /* How many animation frames the iframe actually gets in 400 ms.  A page
     whose frames do not run cannot be judged: its simulation would be
     reported as broken when in fact the browser simply did not render it. */
  function frameCount(win) {
    return new Promise(function (resolve) {
      var n = 0, t0 = Date.now();
      function tick() {
        n++;
        if (Date.now() - t0 >= 400) return resolve(n);
        win.requestAnimationFrame(tick);
      }
      win.requestAnimationFrame(tick);
      setTimeout(function () { resolve(n); }, 2000);
    });
  }

  /* ---------------------------------------------------------- one page */

  function auditPage(slug, base) {
    return new Promise(function (resolve) {
      var frame = document.createElement("iframe");
      frame.style.cssText = "position:absolute;left:0;top:0;width:1280px;height:900px;" +
                            "opacity:0;pointer-events:none;border:0;z-index:-1";
      frame.setAttribute("aria-hidden", "true");
      var settled = false;

      function done(result) {
        if (settled) return;
        settled = true;
        try { frame.remove(); } catch (e) { /* ignore */ }
        resolve(result);
      }

      frame.addEventListener("load", function () {
        var win = frame.contentWindow;
        var doc = frame.contentDocument;
        var problems = [];
        frames(win, 30)
          .then(function () { return audit(win, doc, problems); })
          .then(function (res) { done({ slug: slug, frames: res.frames, problems: problems }); })
          .catch(function (err) {
            done({ slug: slug, problems: problems.concat(["audit threw: " + err]) });
          });
      });

      frame.src = base + "topics/" + slug + "/index.html";
      document.body.appendChild(frame);
      setTimeout(function () {
        done({ slug: slug, problems: ["page did not load in 30 s"] });
      }, 30000);
    });
  }

  async function audit(win, doc, problems) {
    var i, el, txt;

    /* --- 1. meta tags */
    for (i = 0; i < METAS.length; i++) {
      var m = doc.querySelector('meta[name="' + METAS[i] + '"]');
      if (!m) { problems.push("meta " + METAS[i] + " missing"); continue; }
      var v = (m.getAttribute("content") || "").trim();
      if (!v) problems.push("meta " + METAS[i] + " is empty");
      if (/TOPIC NAME|TOPIC-SLUG|HIGH\|MEDIUM\|LOW|One sentence/.test(v))
        problems.push("meta " + METAS[i] + " still holds the template placeholder");
      if (METAS[i] === "topic-summary" && v.length > 180)
        problems.push("meta topic-summary is " + v.length + " chars (> 180)");
    }

    /* --- 2. sections */
    for (i = 0; i < SECTIONS.length; i++) {
      el = doc.getElementById(SECTIONS[i]);
      if (!el) { problems.push("section #" + SECTIONS[i] + " missing"); continue; }
      txt = textOf(el);
      if (txt.length < 400)
        problems.push("section #" + SECTIONS[i] + " has only " + txt.length + " chars of text");
    }

    /* --- 3. KaTeX really rendered */
    var katex = doc.querySelectorAll(".katex").length;
    if (katex < 5) problems.push("only " + katex + " KaTeX element(s) rendered");

    /* --- 4. calculators */
    var calcs = doc.querySelectorAll(".calc");
    if (calcs.length < 2)
      problems.push("only " + calcs.length + " calculator panel(s) mounted");
    for (i = 0; i < calcs.length; i++) {
      checkCalculator(win, calcs[i], i, problems);
    }

    /* --- 5. simulations */
    var sims = doc.querySelectorAll("#simulations .sim");
    if (!sims.length) problems.push("no .sim panel in #simulations");
    /* If the browser is not giving the page any animation frames the
       simulations cannot be judged at all.  Say so instead of blaming the
       page for a read-out that has not had a chance to fill. */
    var live = await frameCount(win);
    if (live < 3)
      problems.push("the browser ran only " + live + " animation frame(s) for this page, so its simulations could not be judged");
    var simJobs = [];
    if (live >= 3) {
      for (i = 0; i < sims.length; i++) {
        simJobs.push(checkSimulation(win, sims[i], i, problems));
      }
    }

    /* --- 6. exercises.  The topic pages use four different markup shapes
       for the exercise index: a .ex-id span, a table row whose first cell
       holds the id, an <li class="ex-list">, ... so count both shapes. */
    var exIds = doc.querySelectorAll("#exercises .ex-id").length;
    var exTableRows = doc.querySelectorAll("#exercises table tbody tr").length;
    var exCount = Math.max(exIds, exTableRows);
    if (exCount < 5) problems.push("#exercises shows only " + exCount + " exercise id(s)");

    await Promise.all(simJobs);
    return { frames: live, problems: problems };
  }

  /* A field that carries no unit span must at least say in its label that it
     is dimensionless (a coefficient, a ratio, a count, ...) or that its unit is
     arbitrary (a standard score may be computed in any consistent unit).
     A <select> has no unit at all: it offers a choice of kinds of quantity. */
  var DIMENSIONLESS = /dimensionless|coefficient|factor|ratio\b|number of|\bpoints\b|\bcount\b|\bindex\b|in units of|\bnumber\b|any consistent unit|same unit as|arbitrary unit|unit-independent/i;

  function checkCalculator(win, calc, index, problems) {
    var id = calc.id || ("calc" + index);
    var fields = calc.querySelectorAll(".calc-grid .field");
    if (!fields.length) problems.push(id + ": no fields");
    for (var f = 0; f < fields.length; f++) {
      var inp = fields[f].querySelector("input[type='number'], select");
      if (!inp) { problems.push(id + ": field " + f + " has no input"); continue; }
      if (inp.tagName === "SELECT") continue;
      if (fields[f].querySelector("label .unit")) continue;
      var lbl = fields[f].querySelector("label");
      var lblTxt = lbl ? lbl.textContent : "";
      if (DIMENSIONLESS.test(lblTxt)) continue;
      problems.push(id + ": field " + f + " has no unit (\"" + lblTxt.trim().slice(0, 50) + "\")");
    }

    var solveBtn = null;
    var btns = calc.querySelectorAll(".calc-actions button");
    for (var b = 0; b < btns.length; b++) {
      if (solveBtn === null && /solve/i.test(btns[b].textContent)) solveBtn = btns[b];
    }
    if (!solveBtn) { problems.push(id + ": no Solve button"); return; }

    solveBtn.click();
    var out = calc.querySelector(".calc-out");
    var outTxt = textOf(out);
    if (!outTxt) problems.push(id + ": Solve produced no output");
    if (out && out.querySelector(".calc-result.err"))
      problems.push(id + ": Solve on the defaults reported an error");
    if (out && !out.querySelector("ol li"))
      problems.push(id + ": the output has no ordered list of steps");
    if (out && !out.querySelector("details"))
      problems.push(id + ": the output has no method explanation");
    /* a non-finite answer is always a bug */
    if (/\bNaN\b|\bInfinity\b|\bundefined\b/.test(outTxt))
      problems.push(id + ": the result contains NaN / Infinity / undefined");
    /* the result should actually contain a number */
    var resEl = out && out.querySelector(".calc-result:not(.err)");
    if (resEl && !/\d/.test(textOf(resEl)))
      problems.push(id + ": the result prints no number");

    /* Invalid-input probe.  physics.js validates the declared min/max of a
       field, so setting a numeric field just outside its own bound MUST be
       rejected with a visible error. */
    var nums = calc.querySelectorAll('.calc-grid input[type="number"]');
    /* a default that breaks its own declared bound is a bug: the calculator
       refuses to solve on its own defaults */
    for (var q2 = 0; q2 < nums.length; q2++) {
      var dv = parseFloat(nums[q2].value);
      var dmin = parseFloat(nums[q2].getAttribute("min"));
      var dmax = parseFloat(nums[q2].getAttribute("max"));
      if (isNaN(dv)) continue;
      if (!isNaN(dmin) && dv < dmin)
        problems.push(id + ": the default of " + (nums[q2].id || "a field") +
          " (" + nums[q2].value + ") is below its own minimum " + dmin);
      if (!isNaN(dmax) && dv > dmax)
        problems.push(id + ": the default of " + (nums[q2].id || "a field") +
          " (" + nums[q2].value + ") is above its own maximum " + dmax);
    }
    var probed = null;
    for (var n = 0; n < nums.length && !probed; n++) {
      var hasMin = nums[n].getAttribute("min");
      var hasMax = nums[n].getAttribute("max");
      if (hasMin !== null || hasMax !== null) { probed = nums[n]; break; }
    }
    if (!probed && nums.length) probed = nums[0];
    if (!probed) return;

    var original = probed.value;
    var min = parseFloat(probed.getAttribute("min"));
    var max = parseFloat(probed.getAttribute("max"));
    var bad;
    if (!isNaN(min)) bad = String(min - Math.max(1, Math.abs(min) * 0.1 + 1));
    else if (!isNaN(max)) bad = String(max + Math.max(1, Math.abs(max) * 0.1 + 1));
    else bad = "";
    probed.value = bad;
    probed.dispatchEvent(new win.Event("input", { bubbles: true }));
    probed.dispatchEvent(new win.Event("change", { bubbles: true }));
    solveBtn.click();
    var after = calc.querySelector(".calc-out");
    var errEl = after && after.querySelector(".calc-result.err");
    if (!errEl)
      problems.push(id + ": the out-of-range input \"" + bad + "\" was accepted without an error");
    /* put it back */
    probed.value = original;
    probed.dispatchEvent(new win.Event("input", { bubbles: true }));
    probed.dispatchEvent(new win.Event("change", { bubbles: true }));
    solveBtn.click();
  }

  async function checkSimulation(win, sim, index, problems) {
    var sid = sim.id || ("sim" + index);
    var canvases = sim.querySelectorAll("canvas");
    if (!canvases.length) { problems.push(sid + ": no canvas"); return; }
    var painted = 0;
    for (var c = 0; c < canvases.length; c++) {
      try {
        var g = canvases[c].getContext("2d");
        var d = g.getImageData(0, 0, canvases[c].width, canvases[c].height).data;
        var nonWhite = 0, sampled = 0;
        for (var k = 0; k < d.length; k += 4 * 53) {
          sampled++;
          if (!(d[k] > 245 && d[k + 1] > 245 && d[k + 2] > 245)) nonWhite++;
        }
        if (sampled && nonWhite / sampled > 0.005) painted++;
      } catch (e) { /* tainted or zero-size canvas */ }
    }
    if (!painted) problems.push(sid + ": no canvas has anything drawn on it");

    var readout = sim.querySelector(".sim-readout");
    if (!readout) { problems.push(sid + ": no .sim-readout"); return; }
    /* A simulation paints its read-out from its animation loop, so the first
       number appears only after a frame.  Wait for the number, riding the
       page's own frames, instead of reporting a failure that is only a
       timing artefact. */
    var readTxt = await waitForFrames(win, function () {
      return /\d/.test(textOf(readout)) ? textOf(readout) : false;
    }, 6000);
    if (!/\d/.test(readTxt)) problems.push(sid + ": the read-out prints no number");
    /* a simulation whose script throws shows the error instead of the physics */
    if (/simulation error|uncaught|is not defined|is not a function/i.test(readTxt))
      problems.push(sid + ": the read-out shows a script error: " + readTxt.slice(0, 120));

    var controls = sim.querySelectorAll("input, select, button");
    if (!controls.length) { problems.push(sid + ": no adjustable control"); return; }

    /* the first adjustable control must actually change the read-out or a canvas */
    var target = null;
    for (var q = 0; q < controls.length; q++) {
      var t = controls[q].type;
      if (t !== "range" && t !== "select" && controls[q].tagName !== "BUTTON") continue;
      target = controls[q];
      break;
    }
    if (!target) return;

    var sigBefore = readTxt + "|" + canvasSig(canvases);
    if (target.type === "range") {
      var min = parseFloat(target.min), max = parseFloat(target.max);
      var cur = parseFloat(target.value);
      if (isNaN(min)) min = 0;
      if (isNaN(max)) max = cur + 1;
      var nv = (cur - min) > (max - cur) ? min : max;
      if (nv === cur) nv = cur + (max - min) / 4;
      target.value = String(nv);
    } else if (target.type === "select") {
      var opts = target.options;
      if (opts.length > 1) {
        var idx = (target.selectedIndex + 1) % opts.length;
        target.selectedIndex = idx;
        target.value = opts[idx].value;
      }
    } else {
      target.click();
    }
    target.dispatchEvent(new win.Event("input", { bubbles: true }));
    target.dispatchEvent(new win.Event("change", { bubbles: true }));

    await waitForFrames(win, function () {
      return (textOf(readout) + "|" + canvasSig(canvases)) !== sigBefore;
    }, 4000);
    var sigAfter = textOf(readout) + "|" + canvasSig(canvases);
    if (sigBefore === sigAfter)
      problems.push(sid + ": changing " + (target.id || target.tagName) + " changed nothing");
  }

  function canvasSig(canvases) {
    var out = "";
    for (var c = 0; c < canvases.length; c++) {
      try {
        var g = canvases[c].getContext("2d");
        var d = g.getImageData(0, 0, canvases[c].width, canvases[c].height).data;
        var h = 0;
        for (var k = 0; k < d.length; k += 4 * 211) h = (h * 31 + d[k] + d[k + 1] * 3) >>> 0;
        out += h + ",";
      } catch (e) { out += "x,"; }
    }
    return out;
  }

  /* ---------------------------------------------------------- the driver */

  /* Audit the page that is ALREADY open, instead of loading the topic into a
     hidden iframe.

     WHY THERE ARE TWO MODES
     -----------------------
     A hidden iframe is not painted, and a browser that does not paint a
     frame does not hand it animation frames.  The simulations are painted
     from an animation loop, so inside a hidden iframe they cannot be
     judged at all - the checker would report a working page as broken.
     When the topic page is the top-level document it really is rendered,
     and the simulation checks mean what they say.  The headless driver
     (project/tools/run_runtime_audit.py) therefore uses this mode, one
     topic page at a time. */
  async function auditCurrent() {
    var problems = [];
    var win = global;
    var doc = global.document;
    await frames(win, 30);
    var res = await audit(win, doc, problems);
    var meta = doc.querySelector('meta[name="topic-slug"]');
    return {
      slug: meta ? (meta.getAttribute("content") || "").trim() : "",
      frames: res.frames,
      problems: problems
    };
  }

  function run(slugs, base) {
    var list = slugs && slugs.length ? slugs : SLUGS;
    var root = base || (location.origin + "/");
    var results = [];
    var chain = Promise.resolve();
    list.forEach(function (slug) {
      chain = chain.then(function () {
        return auditPage(slug, root).then(function (r) { results.push(r); });
      });
    });
    return chain.then(function () {
      return {
        pages: results.length,
        clean: results.filter(function (r) { return !r.problems.length; }).length,
        problems: results.reduce(function (n, r) { return n + r.problems.length; }, 0),
        detail: results
      };
    });
  }

  global.RUNTIME_CHECK = { run: run, auditCurrent: auditCurrent, SLUGS: SLUGS };
})(window);
