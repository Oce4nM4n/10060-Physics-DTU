/* ==========================================================================
   DTU 10060 Physics — shared browser utilities
   Vanilla ES2019. No build step, no external runtime dependencies.
   Global namespace: window.Phys
   ========================================================================== */
(function (global) {
  "use strict";

  /* ---------------------------------------------------------------- numbers */

  const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v));

  /** Format a number for display: fixed significant digits, graceful handling
   *  of non-finite values. */
  function fmt(x, sig = 4) {
    if (typeof x !== "number" || !isFinite(x)) return String(x);
    if (x === 0) return "0";
    const a = Math.abs(x);
    if (a >= 1e6 || a < 1e-4) return x.toExponential(Math.max(1, sig - 1)).replace(/e([+-])(\d)$/, "e$10$2");
    const digits = Math.max(0, sig - 1 - Math.floor(Math.log10(a)));
    return parseFloat(x.toFixed(Math.min(12, digits))).toString();
  }

  /** Format with an explicit unit, e.g. num(9.81, "m/s^2"). */
  const num = (x, unit, sig = 4) => (unit ? `${fmt(x, sig)} ${unit}` : fmt(x, sig));

  /** Parse a user-entered numeric string. Returns NaN when not a number. */
  function parseNum(s) {
    if (typeof s === "number") return s;
    if (s == null) return NaN;
    const t = String(s).trim().replace(/\s+/g, "").replace(/,/g, "");
    if (t === "" || t === "-" || t === ".") return NaN;
    const v = Number(t);
    return isFinite(v) ? v : NaN;
  }

  const isNum = (x) => typeof x === "number" && isFinite(x);

  /* ------------------------------------------------------------------ units */

  // Canonical SI-ish unit registry. Each entry: { label, toSI, fromSI }
  const UNITS = {
    "m":      { label: "m",      toSI: (v) => v,            fromSI: (v) => v },
    "km":     { label: "km",     toSI: (v) => v * 1e3,      fromSI: (v) => v / 1e3 },
    "cm":     { label: "cm",     toSI: (v) => v * 1e-2,     fromSI: (v) => v * 1e2 },
    "mm":     { label: "mm",     toSI: (v) => v * 1e-3,     fromSI: (v) => v * 1e3 },
    "s":      { label: "s",      toSI: (v) => v,            fromSI: (v) => v },
    "ms":     { label: "ms",     toSI: (v) => v * 1e-3,     fromSI: (v) => v * 1e3 },
    "min":    { label: "min",    toSI: (v) => v * 60,       fromSI: (v) => v / 60 },
    "h":      { label: "h",      toSI: (v) => v * 3600,     fromSI: (v) => v / 3600 },
    "kg":     { label: "kg",     toSI: (v) => v,            fromSI: (v) => v },
    "g":      { label: "g",      toSI: (v) => v * 1e-3,     fromSI: (v) => v * 1e3 },
    "N":      { label: "N",      toSI: (v) => v,            fromSI: (v) => v },
    "kN":     { label: "kN",     toSI: (v) => v * 1e3,      fromSI: (v) => v / 1e3 },
    "J":      { label: "J",      toSI: (v) => v,            fromSI: (v) => v },
    "kJ":     { label: "kJ",     toSI: (v) => v * 1e3,      fromSI: (v) => v / 1e3 },
    "eV":     { label: "eV",     toSI: (v) => v * 1.602176634e-19, fromSI: (v) => v / 1.602176634e-19 },
    "W":      { label: "W",      toSI: (v) => v,            fromSI: (v) => v },
    "kW":     { label: "kW",     toSI: (v) => v * 1e3,      fromSI: (v) => v / 1e3 },
    "Pa":     { label: "Pa",     toSI: (v) => v,            fromSI: (v) => v },
    "kPa":    { label: "kPa",    toSI: (v) => v * 1e3,      fromSI: (v) => v / 1e3 },
    "bar":    { label: "bar",    toSI: (v) => v * 1e5,      fromSI: (v) => v / 1e5 },
    "m/s":    { label: "m/s",    toSI: (v) => v,            fromSI: (v) => v },
    "km/h":   { label: "km/h",   toSI: (v) => v / 3.6,      fromSI: (v) => v * 3.6 },
    "m/s^2":  { label: "m/s²",   toSI: (v) => v,            fromSI: (v) => v },
    "N/kg":   { label: "N/kg",   toSI: (v) => v,            fromSI: (v) => v },
    "V":      { label: "V",      toSI: (v) => v,            fromSI: (v) => v },
    "mV":     { label: "mV",     toSI: (v) => v * 1e-3,     fromSI: (v) => v * 1e3 },
    "kV":     { label: "kV",     toSI: (v) => v * 1e3,      fromSI: (v) => v / 1e3 },
    "C":      { label: "C",      toSI: (v) => v,            fromSI: (v) => v },
    "nC":     { label: "nC",     toSI: (v) => v * 1e-9,     fromSI: (v) => v * 1e9 },
    "µC":     { label: "µC",     toSI: (v) => v * 1e-6,     fromSI: (v) => v * 1e6 },
    "mC":     { label: "mC",     toSI: (v) => v * 1e-3,     fromSI: (v) => v * 1e3 },
    "A":      { label: "A",      toSI: (v) => v,            fromSI: (v) => v },
    "mA":     { label: "mA",     toSI: (v) => v * 1e-3,     fromSI: (v) => v * 1e3 },
    "µA":     { label: "µA",     toSI: (v) => v * 1e-6,     fromSI: (v) => v * 1e6 },
    "Ω":      { label: "Ω",      toSI: (v) => v,            fromSI: (v) => v },
    "kΩ":     { label: "kΩ",     toSI: (v) => v * 1e3,      fromSI: (v) => v / 1e3 },
    "MΩ":     { label: "MΩ",     toSI: (v) => v * 1e6,      fromSI: (v) => v / 1e6 },
    "T":      { label: "T",      toSI: (v) => v,            fromSI: (v) => v },
    "mT":     { label: "mT",     toSI: (v) => v * 1e-3,     fromSI: (v) => v * 1e3 },
    "µT":     { label: "µT",     toSI: (v) => v * 1e-6,     fromSI: (v) => v * 1e6 },
    "G":      { label: "G",      toSI: (v) => v,            fromSI: (v) => v },
    "Wb":     { label: "Wb",     toSI: (v) => v,            fromSI: (v) => v },
    "rad/s":  { label: "rad/s",  toSI: (v) => v,            fromSI: (v) => v },
    "rad":    { label: "rad",    toSI: (v) => v,            fromSI: (v) => v },
    "deg":    { label: "°",      toSI: (v) => (v * Math.PI) / 180, fromSI: (v) => (v * 180) / Math.PI },
    "K":      { label: "K",      toSI: (v) => v,            fromSI: (v) => v },
    "°C":     { label: "°C",     toSI: (v) => v + 273.15,  fromSI: (v) => v - 273.15 },
    "L":      { label: "L",      toSI: (v) => v * 1e-3,     fromSI: (v) => v * 1e3 },
    "mol":    { label: "mol",    toSI: (v) => v,            fromSI: (v) => v },
    "Hz":     { label: "Hz",     toSI: (v) => v,            fromSI: (v) => v },
    "1":      { label: "",       toSI: (v) => v,            fromSI: (v) => v }
  };

  /** Convert a value from one unit key to another. Returns NaN if unknown. */
  function convert(value, fromKey, toKey) {
    const f = UNITS[fromKey], t = UNITS[toKey];
    if (!f || !t) return NaN;
    return t.fromSI(f.toSI(value));
  }

  /** Build a <select> of unit choices for a dimension. */
  function unitSelect(id, choices, selected) {
    const sel = document.createElement("select");
    sel.id = id;
    choices.forEach((c) => {
      const o = document.createElement("option");
      o.value = c; o.textContent = UNITS[c] ? UNITS[c].label : c;
      if (c === selected) o.selected = true;
      sel.appendChild(o);
    });
    return sel;
  }

  /* -------------------------------------------------------------- constants */

  const CONST = {
    g: 9.81,            // m/s^2 — DTU course standard value
    g_exact: 9.80665,  // m/s^2 — standard gravity
    G: 6.674e-11,       // m^3 kg^-1 s^-2
    e: 1.602176634e-19, // C
    k: 8.987551787e9,   // N m^2 C^-2
    eps0: 8.8541878128e-12, // F/m
    mu0: 4 * Math.PI * 1e-7, // N/A^2
    h: 6.62607015e-34,  // J s
    kB: 1.380649e-23,   // J/K
    NAv: 6.02214076e23, // 1/mol
    R: 8.314462618,     // J/(mol K)
    sigma: 5.670374419e-8, // W/(m^2 K^4)
    c: 2.99792458e8,    // m/s
    me: 9.1093837015e-31,  // kg
    mp: 1.67262192369e-27, // kg
    mEarth: 5.972e24,   // kg
    REarth: 6.371e6,    // m
    M_sun: 1.989e30,    // kg
    sigmaSB: 5.670374419e-8,
    atm: 101325,        // Pa
    // elementary conversions
    kmh_to_ms: 1 / 3.6,
    hp_to_W: 745.699872
  };

  /* --------------------------------------------------------- uncertainty lib */

  /**
   * First-order (linear) uncertainty propagation for f(x1..xn).
   *
   *   propagate(f, values, sigmas, dfs)
   *
   *   f      model function, called as f(...values)
   *   values array of input values
   *   sigmas array of standard uncertainties, same length as values
   *   dfs    array of partial derivatives df/dxi: either a number, or a
   *          function called as df(...values)
   *
   * Returns { value, sigma, rel } where sigma combines INDEPENDENT
   * (uncorrelated) input uncertainties in quadrature.
   */
  function propagate(f, values, sigmas, dfs) {
    const v = f.apply(null, values);
    let varSum = 0;
    for (let i = 0; i < values.length; i++) {
      const d = typeof dfs[i] === "function" ? dfs[i].apply(null, values) : dfs[i];
      const s = sigmas[i];
      if (!isFinite(d) || !isFinite(s)) continue;
      varSum += Math.pow(d * s, 2);
    }
    const sigma = Math.sqrt(varSum);
    return { value: v, sigma, rel: v !== 0 ? Math.abs(sigma / v) : NaN };
  }

  /**
   * Same as propagate(), but the partial derivatives are estimated by central
   * finite differences, so only the model function is needed.
   * propagateNumeric(f, values, sigmas, h)
   */
  function propagateNumeric(f, values, sigmas, h) {
    const step = h || 1e-6;
    const dfs = values.map((x, i) => {
      const up = values.slice(), dn = values.slice();
      const d = Math.max(Math.abs(x) * step, step);
      up[i] = x + d; dn[i] = x - d;
      return (f.apply(null, up) - f.apply(null, dn)) / (2 * d);
    });
    return propagate(f, values, sigmas, dfs);
  }

  /** Linear-interpolation uncertainty over a calibration dataset. */
  function linfit(xs, ys) {
    const n = xs.length;
    let sx = 0, sy = 0, sxx = 0, sxy = 0;
    for (let i = 0; i < n; i++) { sx += xs[i]; sy += ys[i]; sxx += xs[i] * xs[i]; sxy += xs[i] * ys[i]; }
    const a = (n * sxy - sx * sy) / (n * sxx - sx * sx);
    const b = (sy - a * sx) / n;
    return { a, b, predict: (x) => a * x + b };
  }

  /** Standard deviation of a sample (n-1). */
  function stdev(arr) {
    const n = arr.length;
    if (n < 2) return NaN;
    const m = arr.reduce((s, x) => s + x, 0) / n;
    return Math.sqrt(arr.reduce((s, x) => s + (x - m) ** 2, 0) / (n - 1));
  }

  /** Root-mean-square of an array. */
  const rms = (arr) => Math.sqrt(arr.reduce((s, x) => s + x * x, 0) / arr.length);

  /* ------------------------------------------------------------- geometry 2D */

  /** Rotate a 2D vector by angle (rad). */
  function rot(v, ang) {
    const c = Math.cos(ang), s = Math.sin(ang);
    return { x: v.x * c - v.y * s, y: v.x * s + v.y * c };
  }
  const vadd = (a, b) => ({ x: a.x + b.x, y: a.y + b.y });
  const vsub = (a, b) => ({ x: a.x - b.x, y: a.y - b.y });
  const vscale = (a, s) => ({ x: a.x * s, y: a.y * s });
  const vdot = (a, b) => a.x * b.x + a.y * b.y;
  const vlen = (a) => Math.hypot(a.x, a.y);
  function vunit(a) { const L = vlen(a); return L === 0 ? { x: 0, y: 0 } : { x: a.x / L, y: a.y / L }; }
  /** Angle of a vector in radians, atan2 form. */
  const vang = (a) => Math.atan2(a.y, a.x);

  /* ------------------------------------------------------------------- DOM  */

  const $  = (sel, root) => (root || document).querySelector(sel);
  const $$ = (sel, root) => Array.from((root || document).querySelectorAll(sel));

  function el(tag, attrs, children) {
    const n = document.createElement(tag);
    if (attrs) for (const k in attrs) {
      if (k === "class") n.className = attrs[k];
      else if (k === "html") n.innerHTML = attrs[k];
      else if (k === "text") n.textContent = attrs[k];
      else if (k.startsWith("on") && typeof attrs[k] === "function") n.addEventListener(k.slice(2), attrs[k]);
      else n.setAttribute(k, attrs[k]);
    }
    (children || []).forEach((c) => n.appendChild(typeof c === "string" ? document.createTextNode(c) : c));
    return n;
  }

  /** Escape text for safe insertion into innerHTML. */
  function esc(s) {
    var MAP = {
      "&": "\u0026", "<": "\u003c", ">": "\u003e",
      '"': "\u0022", "'": "\u0027"
    };
    return String(s).replace(/[&<>"']/g, function (c) { return MAP[c]; });
  }

  /* ------------------------------------------------------------ calculators */

  /* --------------------------------------------------------------- maths */

  // The delimiters that physics.js asks KaTeX's auto-render to look for.
  // They live here (not in each page) so that every page renders maths the
  // same way, and so that renderMath() can reuse them later.
  const KATEX_DELIMITERS = [
    { left: "$$", right: "$$", display: true },
    { left: "\\[", right: "\\]", display: true },
    { left: "$", right: "$", display: false },
    { left: "\\(", right: "\\)", display: false }
  ];

  /**
   * Render the LaTeX inside `root` with KaTeX.
   *
   * WHY this exists
   * ---------------
   * KaTeX's auto-render runs ONCE, when the page loads, over the whole
   * document.  Anything that is injected into the DOM later - the
   * "Intermediate steps" of a calculator, a warning callout, a method
   * explanation - arrives AFTER that pass, so its `$...$` would be shown to
   * the reader as literal source code ("$\sin\theta = ...$") instead of as
   * typeset maths.  Every call site that writes maths at runtime therefore
   * has to call renderMath() on the fragment it just built.
   *
   * Re-running it over an already-rendered region is harmless: the
   * delimiters are gone once KaTeX has replaced them, so there is nothing
   * left to find.
   */
  function renderMath(root) {
    if (!root || !global.renderMathInElement) return;
    try {
      global.renderMathInElement(root, {
        delimiters: KATEX_DELIMITERS,
        throwOnError: false,
        ignoredTags: ["script", "noscript", "style", "textarea", "pre", "code", "option"]
      });
    } catch (e) { /* leave the raw source visible rather than losing it */ }
  }

  /**
   * Build a calculator panel.
   *
   * spec = {
   *   id, title, equation, description,
   *   fields: [{ key, label, unit, type:'number'|'select', value, options,
   *              min, max, step, hint, required }],
   *   solve(values) -> { result: string, steps: [string], method?: string,
   *                      warning?: string }
   * }
   *
   * The panel renders: labelled inputs with units, a Solve button, an error
   * region for invalid input, the result, an ordered list of intermediate
   * steps, and a collapsible method explanation.
   */
  function calculator(spec) {
    const wrap = el("div", { class: "calc", id: spec.id });

    const head = el("div", { class: "calc-head" }, [
      el("h3", { text: spec.title })
    ]);
    if (spec.equation) head.appendChild(el("span", { class: "calc-eq", id: spec.id + "-eq" }));
    wrap.appendChild(head);

    if (spec.description) wrap.appendChild(el("p", { class: "small muted", html: spec.description }));

    const grid = el("div", { class: "calc-grid" });
    const inputs = {};

    (spec.fields || []).forEach((f) => {
      const fid = `${spec.id}-${f.key}`;
      const label = el("label", { for: fid });
      label.appendChild(document.createTextNode(f.label || f.key));
      if (f.unit) label.appendChild(el("span", { class: "unit", text: "(" + f.unit + ")" }));

      let input;
      if (f.type === "select") {
        input = el("select", { id: fid });
        (f.options || []).forEach((o) => {
          const opt = el("option", { value: o.value != null ? o.value : o, text: o.label || o });
          if ((o.value != null ? o.value : o) === f.value) opt.selected = true;
          input.appendChild(opt);
        });
      } else {
        input = el("input", {
          id: fid, type: "number", value: f.value != null ? f.value : "",
          step: f.step || "any"
        });
        if (f.min != null) input.min = f.min;
        if (f.max != null) input.max = f.max;
        if (f.placeholder) input.placeholder = f.placeholder;
      }
      if (f.required === false) input.removeAttribute("required");

      const err = el("div", { class: "err", id: fid + "-err" });
      const cell = el("div", { class: "field" }, [label, input]);
      if (f.hint) cell.appendChild(el("div", { class: "hint", text: f.hint }));
      cell.appendChild(err);
      grid.appendChild(cell);
      inputs[f.key] = input;
    });
    wrap.appendChild(grid);

    const actions = el("div", { class: "calc-actions" }, [
      el("button", { class: "btn btn-primary", type: "button", text: "Solve", onclick: () => run() }),
      el("button", { class: "btn", type: "button", text: "Reset", onclick: () => reset() })
    ]);
    wrap.appendChild(actions);

    const out = el("div", { class: "calc-out" });
    wrap.appendChild(out);

    function setErr(key, msg) {
      const fid = `${spec.id}-${key}`;
      const e = document.getElementById(fid + "-err");
      const i = document.getElementById(fid);
      if (e) e.textContent = msg || "";
      if (i) {
        if (msg) i.setAttribute("aria-invalid", "true");
        else i.removeAttribute("aria-invalid");
      }
    }

    function collect() {
      const vals = {}, problems = [];
      (spec.fields || []).forEach((f) => {
        const i = inputs[f.key];
        if (f.type === "select") { vals[f.key] = i.value; setErr(f.key, ""); return; }
        const raw = i.value.trim();
        if (raw === "") {
          if (f.required === false) { vals[f.key] = null; setErr(f.key, ""); }
          else { vals[f.key] = NaN; problems.push(`${f.label || f.key} is required`); setErr(f.key, "required"); }
          return;
        }
        const v = parseNum(raw);
        if (!isNum(v)) { vals[f.key] = NaN; problems.push(`${f.label || f.key}: "${raw}" is not a number`); setErr(f.key, "not a number"); return; }
        if (f.min != null && v < f.min) { problems.push(`${f.label || f.key} must be ≥ ${f.min}`); setErr(f.key, `min ${f.min}`); }
        if (f.max != null && v > f.max) { problems.push(`${f.label || f.key} must be ≤ ${f.max}`); setErr(f.key, `max ${f.max}`); }
        vals[f.key] = v;
      });
      return { vals, problems };
    }

    function run() {
      const { vals, problems } = collect();
      out.innerHTML = "";
      if (problems.length) {
        out.appendChild(el("div", { class: "calc-result err", text: problems.join(" · ") }));
        renderMath(out);
        return;
      }
      let r;
      try {
        r = spec.solve(vals);
      } catch (e) {
        out.appendChild(el("div", { class: "calc-result err", text: "Error: " + e.message }));
        renderMath(out);
        return;
      }
      if (!r) {
        out.appendChild(el("div", { class: "calc-result err", text: "Could not solve with the given inputs." }));
        renderMath(out);
        return;
      }
      if (r.error) {
        out.appendChild(el("div", { class: "calc-result err", html: r.error }));
        if (r.steps && r.steps.length) out.appendChild(stepsBlock(r.steps));
        renderMath(out);
        return;
      }
      const res = el("div", { class: "calc-result" });
      res.innerHTML = "<strong>Result:</strong> <span class='res-val'>" + esc(r.result) + "</span>";
      out.appendChild(res);
      if (r.warning) out.appendChild(el("div", { class: "callout warning", html: "<div class='co-title'>Physical check</div>" + r.warning }));
      if (r.steps && r.steps.length) out.appendChild(stepsBlock(r.steps));
      if (r.method) {
        const d = el("details", { class: "calc-method" }, [
          el("summary", { text: "Method and assumptions" }),
          el("div", { html: r.method })
        ]);
        out.appendChild(d);
      }
      // The steps, the warning and the method all carry LaTeX that was
      // written into the DOM just now, so it has to be typeset now.
      renderMath(out);
    }

    function stepsBlock(steps) {
      const box = el("div", { class: "calc-steps" });
      box.appendChild(el("div", { class: "small muted", text: "Intermediate steps:" }));
      const ol = el("ol");
      steps.forEach((s) => ol.appendChild(el("li", { html: s })));
      box.appendChild(ol);
      return box;
    }

    function reset() {
      (spec.fields || []).forEach((f) => {
        if (f.type === "select") inputs[f.key].value = f.value;
        else inputs[f.key].value = f.value != null ? f.value : "";
        setErr(f.key, "");
      });
      out.innerHTML = "";
    }

    // Equation rendering (KaTeX), if available.
    if (spec.equation && global.katex) {
      try {
        global.katex.render(spec.equation, document.getElementById(spec.id + "-eq"), {
          throwOnError: false, displayMode: false
        });
      } catch (e) { /* leave raw text */ }
    }

    return { node: wrap, solve: run, reset: reset, inputs: inputs };
  }

  /* ------------------------------------------------------------- simulation */

  /**
   * Canvas helper: handles device pixel ratio, resize, and provides a
   * world→screen transform so simulations can be written in physical units.
   */
  function canvasStage(canvas, opts) {
    const o = Object.assign({
      padding: 34, xMin: -1, xMax: 1, yMin: -1, yMax: 1,
      xLabel: "x", yLabel: "y", equalScale: false, grid: true
    }, opts || {});

    const ctx = canvas.getContext("2d");
    let W = 0, H = 0, sx = 1, sy = 1, ox = 0, oy = 0;

    function resize() {
      const dpr = global.devicePixelRatio || 1;
      const rect = canvas.getBoundingClientRect();
      W = Math.max(200, Math.round(rect.width));
      H = Math.max(150, Math.round(rect.height));
      // Assigning canvas.width/canvas.height ALWAYS clears the bitmap.  A
      // ResizeObserver callback can fire after a frame has already been
      // drawn, so resizing unconditionally would wipe that frame and leave
      // the canvas blank.  Only touch the bitmap when the size really
      // changed; otherwise just re-apply the transform and re-layout.
      const bw = Math.round(W * dpr), bh = Math.round(H * dpr);
      if (canvas.width !== bw || canvas.height !== bh) {
        canvas.width = bw;
        canvas.height = bh;
      }
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      layout();
    }

    function layout() {
      const pw = o.padding, ph = o.padding;
      const dw = W - 2 * pw, dh = H - 2 * ph;
      if (o.equalScale) {
        const s = Math.min(dw / (o.xMax - o.xMin), dh / (o.yMax - o.yMin));
        sx = s; sy = s;
      } else {
        sx = dw / (o.xMax - o.xMin);
        sy = dh / (o.yMax - o.yMin);
      }
      ox = pw - o.xMin * sx;
      oy = H - ph + o.yMin * sy;
    }

    const X = (x) => ox + x * sx;
    const Y = (y) => oy - y * sy;

    function drawGrid(css) {
      const c = css || getComputedStyle(document.body);
      const gridCol = c.getPropertyValue("--border").trim() || "#ccc";
      const axisCol = c.getPropertyValue("--border-strong").trim() || "#888";
      const textCol = c.getPropertyValue("--text-faint").trim() || "#888";
      ctx.save();
      ctx.lineWidth = 1;
      ctx.strokeStyle = gridCol;
      ctx.globalAlpha = 0.55;
      if (o.grid) {
        const nx = 10, ny = 6;
        ctx.beginPath();
        for (let i = 0; i <= nx; i++) {
          const gx = X(o.xMin + ((o.xMax - o.xMin) * i) / nx);
          ctx.moveTo(gx, Y(o.yMax)); ctx.lineTo(gx, Y(o.yMin));
        }
        for (let j = 0; j <= ny; j++) {
          const gy = Y(o.yMin + ((o.yMax - o.yMin) * j) / ny);
          ctx.moveTo(X(o.xMin), gy); ctx.lineTo(X(o.xMax), gy);
        }
        ctx.stroke();
      }
      ctx.globalAlpha = 1;
      ctx.strokeStyle = axisCol;
      ctx.lineWidth = 1.4;
      ctx.beginPath();
      if (o.yMin <= 0 && o.yMax >= 0) { ctx.moveTo(X(o.xMin), Y(0)); ctx.lineTo(X(o.xMax), Y(0)); }
      if (o.xMin <= 0 && o.xMax >= 0) { ctx.moveTo(X(0), Y(o.yMax)); ctx.lineTo(X(0), Y(o.yMin)); }
      ctx.stroke();
      ctx.fillStyle = textCol;
      ctx.font = "11px -apple-system, system-ui, sans-serif";
      ctx.textAlign = "right";
      ctx.fillText(o.yLabel, X(o.xMin) - 4, Y(o.yMax) + 10);
      ctx.textAlign = "left";
      ctx.fillText(o.xLabel, X(o.xMax) - 22, Y(o.yMin) - 8);
      ctx.restore();
    }

    /** Read CSS custom properties for theme-aware drawing. */
    function theme() {
      const c = getComputedStyle(document.body);
      const get = (n, d) => (c.getPropertyValue(n).trim() || d);
      return {
        text: get("--text", "#222"), soft: get("--text-soft", "#555"),
        faint: get("--text-faint", "#888"), accent: get("--accent", "#0b6bcb"),
        panel: get("--panel", "#fff"), border: get("--border", "#ddd")
      };
    }

    function arrow(x1, y1, x2, y2, color, width) {
      ctx.save();
      ctx.strokeStyle = color; ctx.fillStyle = color;
      ctx.lineWidth = width || 2;
      ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
      const a = Math.atan2(y2 - y1, x2 - x1), hl = 9;
      ctx.beginPath();
      ctx.moveTo(x2, y2);
      ctx.lineTo(x2 - hl * Math.cos(a - 0.4), y2 - hl * Math.sin(a - 0.4));
      ctx.lineTo(x2 - hl * Math.cos(a + 0.4), y2 - hl * Math.sin(a + 0.4));
      ctx.closePath(); ctx.fill();
      ctx.restore();
    }

    function label(text, x, y, color, align) {
      ctx.save();
      ctx.fillStyle = color || theme().text;
      ctx.font = "12px -apple-system, system-ui, sans-serif";
      ctx.textAlign = align || "left";
      ctx.fillText(text, x, y);
      ctx.restore();
    }

    if (global.ResizeObserver) new ResizeObserver(resize).observe(canvas);
    else global.addEventListener("resize", resize);
    resize();

    return { ctx, X, Y, resize, drawGrid, theme, arrow, label,
             get w() { return W; }, get h() { return H; } };
  }

  /** requestAnimationFrame loop with dt in seconds. */
  function animate(fn, draw) {
    let last = null, raf = null, running = true;
    function tick(t) {
      if (!running) return;
      const dt = last == null ? 0 : Math.min((t - last) / 1000, 0.05);
      last = t;
      fn(dt, t);
      if (draw) draw();
      raf = requestAnimationFrame(tick);
    }
    raf = requestAnimationFrame(tick);
    return { stop() { running = false; if (raf) cancelAnimationFrame(raf); } };
  }

  /* --------------------------------------------------------------- site search */

  /** Derive the web root from this script's own URL.
   *  physics.js lives at <root>/assets/js/physics.js, so the root is the URL
   *  with that trailing segment removed. Used to build the absolute search-page
   *  URL from any page depth (topic pages live two levels below web root). */
  function webRoot() {
    var script = document.currentScript;
    var src = script && script.src ? String(script.src) : "";
    if (src) {
      try {
        var u = new URL(src, global.location.href);
        u.pathname = u.pathname.replace(/\/assets\/js\/physics\.js$/i, "/");
        return u.href;
      } catch (e) { /* fall through */ }
    }
    return global.location.href;
  }

  // Resolved once when this module loads.
  var SEARCH_ROOT = webRoot();

  /** Inject a "Search" button into the page topbar (before the theme toggle).
   *  Navigates to the site-wide search page. Idempotent. */
  function injectSearchButton() {
    var topbar = $(".topbar");
    if (!topbar) return;
    if ($(".search-btn", topbar)) return; // already injected
    // Don't offer a self-link on the search page itself.
    var onSearchPage = /(^|\/)search\.html(?:[?#]|$)/.test(global.location.pathname);
    if (onSearchPage) return;
    var btn = el("button", {
      class: "btn btn-sm search-btn",
      type: "button",
      "aria-label": "Search this site",
      title: "Search the whole site (⌘K / Ctrl+K)",
      text: "Search"
    });
    btn.addEventListener("click", function () {
      global.location.href = SEARCH_ROOT + "search.html";
    });
    var toggle = $(".theme-toggle", topbar);
    if (toggle) topbar.insertBefore(btn, toggle);
    else topbar.appendChild(btn);
  }

  /** Inject an "Exam" button into the page topbar. Links to the offline
   *  in-exam companion (Exam Day Kit + all topic exam cards), one click away
   *  from any page. Idempotent. */
  function injectExamButton() {
    var topbar = $(".topbar");
    if (!topbar) return;
    if ($(".exam-btn", topbar)) return; // already injected
    var onExamMode = /(^|\/)exam-mode\/index\.html(?:[?#]|$)/.test(global.location.pathname);
    var onLegacy  = /(^|\/)(?:exams\/exam-pack\.html|exams\/exam-day-kit\.html|exams\/cards\/[^/]+\.html)(?:[?#]|$)/.test(global.location.pathname);
    if (onExamMode || onLegacy) return; // no self-link
    var btn = el("button", {
      class: "btn btn-sm exam-btn",
      type: "button",
      "aria-label": "Exam mode — in-exam companion",
      title: "Exam mode: Exam Day Kit, topic exam cards and printing",
      text: "Exam"
    });
    btn.addEventListener("click", function () {
      global.location.href = SEARCH_ROOT + "exam-mode/index.html";
    });
    var toggle = $(".theme-toggle", topbar);
    if (toggle) topbar.insertBefore(btn, toggle);
    else topbar.appendChild(btn);
  }

  /** Bind ⌘K / Ctrl+K to focus/open the site search. Ignored while the user is
   *  typing inside an input, textarea or select, and on search.html itself:
   *  the input already lives there and search.js focuses it on ⌘K, so
   *  navigating would only self-reload the page. */
  function bindSearchShortcut() {
    var onSearchPage = /(^|\/)search\.html(?:[?#]|$)/.test(global.location.pathname);
    if (onSearchPage) return;
    global.addEventListener("keydown", function (e) {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {
        var t = global.document.activeElement;
        if (t && (t.isContentEditable || /^(input|textarea|select)$/i.test(t.tagName))) return;
        e.preventDefault();
        global.location.href = SEARCH_ROOT + "search.html";
      }
    });
  }

  /* ------------------------------------------------------------ section index
   * Keeps the "On this page" index visible while scrolling long topic pages
   * and highlights the section currently in view. Runs on every page that
   * carries a .section-index.
   */
  function sectionIndexSpy() {
    var index = document.querySelector(".section-index");
    if (!index || index.dataset.sectionSpy) return;
    index.dataset.sectionSpy = "1";

    // Collapse toggle (keeps the index out of the way on small screens).
    var toggle = document.createElement("button");
    toggle.type = "button";
    toggle.className = "toc-toggle";
    toggle.setAttribute("aria-label", "Collapse section index");
    toggle.setAttribute("aria-expanded", "true");
    toggle.textContent = "▾";
    toggle.addEventListener("click", function () {
      var collapsed = index.classList.toggle("collapsed");
      toggle.textContent = collapsed ? "▸" : "▾";
      toggle.setAttribute("aria-expanded", String(!collapsed));
    });
    var h4 = index.querySelector("h4");
    if (h4 && h4.nextSibling) h4.parentNode.insertBefore(toggle, h4.nextSibling);

    var entries = [];
    index.querySelectorAll("ol a[href^='#']").forEach(function (a) {
      var target = document.getElementById(a.hash.slice(1));
      if (target) entries.push({ link: a, target: target });
    });
    if (!entries.length) return;

    // Stick the index just below the topbar when it is visible (mobile),
    // otherwise a short distance below the viewport top (desktop).
    var topbar = $(".topbar");
    function setStickyTop() {
      var showTB = topbar && getComputedStyle(topbar).display !== "none";
      index.style.top = (showTB ? topbar.offsetHeight : 16) + 8 + "px";
    }
    setStickyTop();
    global.addEventListener("resize", setStickyTop);

    var raf = null;
    function refresh() {
      raf = null;
      var top = (window.pageYOffset || document.documentElement.scrollTop)
        + parseFloat(index.style.top || "0") + 6;
      var active = null;
      for (var i = entries.length - 1; i >= 0; i--) {
        if (entries[i].target.offsetTop <= top) { active = entries[i]; break; }
      }
      if (!active && entries.length) active = entries[0];
      entries.forEach(function (e) {
        var on = active && e.target.id === active.target.id;
        e.link.classList.toggle("active", on);
      });
    }
    refresh();
    global.addEventListener("scroll", function () {
      if (raf) return;
      raf = global.requestAnimationFrame(refresh);
    }, { passive: true });
  }

  /* ------------------------------------------------------------ page chrome */

  /** Wire the mobile sidebar + theme toggle on every page. */
  function initChrome(opts) {
    const o = Object.assign({ themeKey: "phys-theme" }, opts || {});
    const sidebar = $(".sidebar");
    const scrim = $(".scrim");
    const btn = $(".menu-btn");
    if (btn && sidebar) {
      btn.addEventListener("click", () => {
        sidebar.classList.toggle("open");
        if (scrim) scrim.classList.toggle("show", sidebar.classList.contains("open"));
      });
    }
    if (scrim) scrim.addEventListener("click", () => {
      sidebar.classList.remove("open");
      scrim.classList.remove("show");
    });

    // Theme: stored preference wins, else follow the OS.
    const stored = (() => { try { return localStorage.getItem(o.themeKey); } catch (e) { return null; } })();
    if (stored === "dark") document.documentElement.setAttribute("data-theme", "dark");
    else if (stored === "light") document.documentElement.setAttribute("data-theme", "light");

    const toggle = $(".theme-toggle");
    if (toggle) {
      toggle.addEventListener("click", () => {
        const cur = document.documentElement.getAttribute("data-theme");
        const isDark = cur ? cur === "dark"
          : global.matchMedia && global.matchMedia("(prefers-color-scheme: dark)").matches;
        const next = isDark ? "light" : "dark";
        document.documentElement.setAttribute("data-theme", next);
        try { localStorage.setItem(o.themeKey, next); } catch (e) {}
        global.dispatchEvent(new CustomEvent("phys:themechange", { detail: next }));
      });
    }

    // Mark the active sidebar link.
    const path = location.pathname.split("/").slice(-2).join("/");
    $$(".sidebar a").forEach((a) => {
      const href = (a.getAttribute("href") || "").split("/").slice(-2).join("/");
      if (href && href === path) a.classList.add("active");
    });

    // Render inline math that KaTeX auto-render did not handle.
    renderMath(document.body);

    // Site-wide search: a button in the topbar plus ⌘K / Ctrl+K.
    injectSearchButton();
    injectExamButton();
    bindSearchShortcut();

    // Sticky "On this page" index with scroll spy (topic pages).
    sectionIndexSpy();
  }

  /* --------------------------------------------------------------- exports */

  global.Phys = {
    clamp, fmt, num, parseNum, isNum,
    UNITS, convert, unitSelect,
    CONST, propagate, propagateNumeric, linfit, stdev, rms,
    rot, vadd, vsub, vscale, vdot, vlen, vunit, vang,
    $, $$, el, esc,
    renderMath,
    calculator, canvasStage, animate, initChrome
  };
})(window);
