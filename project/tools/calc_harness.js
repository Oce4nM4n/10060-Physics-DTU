/* ==========================================================================
   Headless calculator harness.

   Loads a topic website's inline scripts in a minimal DOM stub, captures every
   Phys.calculator(...) specification, and evaluates its solve() function.

   Usage:
     node project/tools/calc_harness.js <path/to/topic/index.html>
     node project/tools/calc_harness.js <path/to/topic/index.html> --json
     node project/tools/calc_harness.js <path/to/topic/index.html> --fields

   Exit code 0 = all calculators produced a result with no error.
   Exit code 1 = at least one calculator threw, errored, or returned a
                 non-finite / empty result.
   ========================================================================== */
"use strict";

const fs = require("fs");
const path = require("path");
const vm = require("vm");

const ROOT = path.resolve(__dirname, "..", "..");

/* ---------------------------------------------------------------- DOM stub */

function makeElement(id) {
  const el = {
    id: id || "",
    tagName: "DIV",
    className: "",
    style: {},
    children: [],
    attrs: {},
    _html: "",
    textContent: "",
    value: "",
    dataset: {},
    classList: {
      _s: new Set(),
      add(c) { this._s.add(c); },
      remove(c) { this._s.delete(c); },
      toggle(c, on) { on ? this._s.add(c) : this._s.delete(c); },
      contains(c) { return this._s.has(c); },
    },
    appendChild(c) { this.children.push(c); return c; },
    removeChild(c) { return c; },
    setAttribute(k, v) { this.attrs[k] = v; },
    getAttribute(k) { return this.attrs[k] === undefined ? null : this.attrs[k]; },
    removeAttribute(k) { delete this.attrs[k]; },
    addEventListener() {},
    removeEventListener() {},
    querySelector() { return makeElement(); },
    querySelectorAll() { return []; },
    getBoundingClientRect() { return { width: 800, height: 400, top: 0, left: 0 }; },
    getContext() { return makeContext2D(); },
    focus() {},
    click() {},
    insertAdjacentHTML() {},
  };
  Object.defineProperty(el, "innerHTML", {
    get() { return el._html; },
    set(v) { el._html = String(v); },
  });
  return el;
}

function makeContext2D() {
  const noop = () => {};
  return {
    setTransform: noop, transform: noop, resetTransform: noop,
    save: noop, restore: noop, translate: noop, scale: noop, rotate: noop,
    beginPath: noop, closePath: noop, moveTo: noop, lineTo: noop, arc: noop,
    arcTo: noop, ellipse: noop, rect: noop, roundRect: noop,
    bezierCurveTo: noop, quadraticCurveTo: noop,
    stroke: noop, fill: noop, fillRect: noop, strokeRect: noop, clearRect: noop,
    clip: noop, fillText: noop, strokeText: noop, drawImage: noop,
    setLineDash: noop, getLineDash: () => [],
    putImageData: noop, getImageData: () => ({ data: [] }),
    createLinearGradient: () => ({ addColorStop: noop }),
    createRadialGradient: () => ({ addColorStop: noop }),
    createPattern: () => ({}),
    measureText: () => ({ width: 10, actualBoundingBoxAscent: 8,
                          actualBoundingBoxDescent: 2 }),
    fillText: noop,
    canvas: makeElement(),
  };
}

const registry = new Map();
function makeDocument() {
  const doc = {
    documentElement: makeElement("html"),
    body: makeElement("body"),
    head: makeElement("head"),
    createElement(tag) { return makeElement(""); },
    createTextNode(t) { return { textContent: String(t) }; },
    createDocumentFragment() { return makeElement(); },
    querySelector() { return makeElement(); },
    querySelectorAll() { return []; },
    getElementById(id) {
      if (!registry.has(id)) registry.set(id, makeElement(id));
      return registry.get(id);
    },
    getElementsByTagName() { return []; },
    getElementsByClassName() { return []; },
    addEventListener() {},
    dispatchEvent() {},
  };
  doc.body.appendChild = (c) => { doc.body.children.push(c); return c; };
  return doc;
}

/* ------------------------------------------------------------- sandbox set-up */

function buildSandbox(pageFile) {
  const document = makeDocument();

  /* Animation frames are queued rather than executed on the spot, so that
     the driver can flush a bounded number of them after the page has loaded.
     This matters: a simulation keeps ALL of its update code inside the rAF
     callback, so a stub whose requestAnimationFrame does nothing never runs
     the physics and never sees the errors in it.  (That is how the
     kinematics-1d `vPrev` ReferenceError survived the first version of this
     gate - the error was real and page-breaking, but invisible here.) */
  let rafId = 0;
  const rafMap = new Map();

  const sandbox = {
    console,
    Math, JSON, Number, String, Boolean, Array, Object, Date: undefined,
    isFinite, isNaN, parseFloat, parseInt,
    setTimeout, clearTimeout, setInterval, clearInterval,
    document,
    // The sandbox has no DOM event target, so window.addEventListener (used by
    // pages for scroll/resize handlers) has to be a harmless no-op.  Without
    // it the knowledge-graph page throws "window.addEventListener is not a
    // function" and the script-error gate reports a defect that does not
    // exist in a real browser.
    addEventListener() {},
    removeEventListener() {},
    dispatchEvent() { return true; },
    navigator: { userAgent: "node-harness" },
    location: { pathname: pageFile, href: "file://" + pageFile, search: "", hash: "" },
    // search.html and similar pages load a local JSON index with fetch(); the
    // harness has no network, so resolve relative URLs against the page file.
    fetch: (url) => {
      const target = path.resolve(path.dirname(pageFile), String(url).split("#")[0].split("?")[0]);
      try {
        const text = fs.readFileSync(target, "utf8");
        return Promise.resolve({
          ok: true, status: 200, url: String(url),
          text: () => Promise.resolve(text),
          json: () => Promise.resolve(JSON.parse(text)),
        });
      } catch (e) {
        return Promise.resolve({ ok: false, status: 404, url: String(url),
          text: () => Promise.resolve(""), json: () => Promise.reject(e) });
      }
    },
    devicePixelRatio: 1,
    innerWidth: 1200,
    innerHeight: 800,
    requestAnimationFrame: (cb) => { rafMap.set(++rafId, cb); return rafId; },
    cancelAnimationFrame: (id) => { rafMap.delete(id); },
    CustomEvent: class { constructor(t, o) { this.type = t; this.detail = o && o.detail; } },
    Event: class { constructor(t) { this.type = t; } },
    localStorage: {
      _d: {},
      getItem(k) { return Object.prototype.hasOwnProperty.call(this._d, k) ? this._d[k] : null; },
      setItem(k, v) { this._d[k] = String(v); },
      removeItem(k) { delete this._d[k]; },
    },
    matchMedia: () => ({ matches: false, addListener() {}, removeListener() {}, addEventListener() {}, removeEventListener() {} }),
    ResizeObserver: class { observe() {} disconnect() {} unobserve() {} },
    getComputedStyle: () => ({
      getPropertyValue: (n) => ({
        "--text": "#16202e", "--text-soft": "#4a5768", "--text-faint": "#77839a",
        "--accent": "#0b6bcb", "--panel": "#ffffff", "--border": "#d7dee8",
        "--border-strong": "#b9c4d4",
      }[n] || "#000"),
    }),
  };
  sandbox.window = sandbox;
  sandbox.global = sandbox;
  sandbox.globalThis = sandbox;

  /** Run up to `frames` animation frames, then stop.  Throws whatever the
      page's update code throws, so the driver can report it as a page error. */
  sandbox._flushRaf = function (frames) {
    let t = 0;
    for (let i = 0; i < (frames || 3); i++) {
      if (!rafMap.size) break;
      const batch = Array.from(rafMap.values());
      rafMap.clear();
      t += 16.7;
      for (const cb of batch) cb(t);
    }
  };
  return sandbox;
}

/* -------------------------------------------------------------- page parsing */

/** Extract inline <script> blocks that have no src attribute. */
function inlineScripts(html) {
  const out = [];
  const re = /<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)<\/script>/gi;
  let m;
  while ((m = re.exec(html)) !== null) {
    // Only treat executable JavaScript blocks as page scripts.  Non-JS
    // blocks such as <script type="application/json"> data islands are not
    // executable and would otherwise be eval'd as JS and throw (e.g.
    // "Unexpected token ':'" on JSON data).  Skip them.
    // m[0] is the whole block including content; inspect only the opening tag.
    const openingTag = m[0].split(">")[0] + ">";
    if (!isExecutableJs(openingTag)) continue;
    out.push(m[1]);
  }
  return out;
}

/** Return true if an inline <script> opening tag denotes executable JS. */
function isExecutableJs(tag) {
  const mType = tag.match(/\btype\s*=\s*["']([^"']*)["']/i);
  if (mType) {
    const t = mType[1].toLowerCase().trim();
    // Absent/empty type and the standard JS MIME types are executable;
    // anything else (e.g. application/json) is a data block, not JS.
    if (t && !/^(text\/|application\/)?(javascript|ecmascript|module)$/.test(t)) {
      return false;
    }
  }
  return true;
}

/** Extract <script src="..."> paths. */
function scriptSrcs(html) {
  const out = [];
  const re = /<script[^>]*\bsrc=["']([^"']+)["'][^>]*>/gi;
  let m;
  while ((m = re.exec(html)) !== null) out.push(m[1]);
  return out;
}

/* ------------------------------------------------------------------- driver */

function main() {
  const args = process.argv.slice(2);
  const pageFile = args.find((a) => !a.startsWith("--"));
  const wantJson = args.includes("--json");
  const wantFields = args.includes("--fields");
  if (!pageFile) {
    console.error("usage: node calc_harness.js <topic html> [--json] [--fields]");
    process.exit(2);
  }
  const abs = path.resolve(pageFile);
  if (!fs.existsSync(abs)) {
    console.error("no such file: " + abs);
    process.exit(2);
  }
  const html = fs.readFileSync(abs, "utf8");
  const sandbox = buildSandbox(abs);
  const ctx = vm.createContext(sandbox);

  // 1. Load the shared physics.js (resolve relative to the page).
  const physicsJs = path.join(ROOT, "project", "web", "assets", "js", "physics.js");
  vm.runInContext(fs.readFileSync(physicsJs, "utf8"), ctx, { filename: physicsJs });

  // 2. Capture calculator specs instead of building DOM.
  const captured = [];
  const realCalculator = sandbox.Phys.calculator;
  sandbox.Phys.calculator = function (spec) {
    captured.push(spec);
    return { node: makeElement(spec.id), solve() {}, reset() {}, inputs: {} };
  };

  // 3. Load any external scripts the page references (skip vendor libs we
  //    do not need; KaTeX is only used for rendering, not for the logic).
  //    The shared physics.js is already loaded in step 1 and MUST NOT be
  //    loaded again: re-running it would replace the Phys.calculator capture
  //    stub installed in step 2 with the real implementation, and then no
  //    calculator would ever be captured.
  for (const src of scriptSrcs(html)) {
    if (/katex/i.test(src)) continue;
    const p = path.resolve(path.dirname(abs), src);
    if (!fs.existsSync(p)) continue;
    if (fs.realpathSync(p) === fs.realpathSync(physicsJs)) continue;
    try {
      vm.runInContext(fs.readFileSync(p, "utf8"), ctx, { filename: p });
    } catch (e) { /* non-fatal */ }
  }

  // 4. Run the page's inline scripts. Simulation code may fail under the
  //    stub; that is reported separately and does not stop calculator capture.
  const pageErrors = [];
  for (const [i, code] of inlineScripts(html).entries()) {
    if (!code.trim()) continue;
    try {
      vm.runInContext(code, ctx, { filename: `${abs}#inline-${i}` });
    } catch (e) {
      pageErrors.push({ block: i, message: e.message });
    }
  }

  // 4b. Run a few animation frames.  A simulation's update code lives inside
  //     the rAF callback, so without this the harness would never execute it
  //     and would miss load-time ReferenceErrors inside the physics.
  try {
    sandbox._flushRaf(4);
  } catch (e) {
    pageErrors.push({ block: "animation-frame", message: e.message });
  }

  // 5. Restore the real calculator and report.
  sandbox.Phys.calculator = realCalculator;

  if (captured.length === 0) {
    console.error("NO CALCULATORS CAPTURED from " + abs);
    if (pageErrors.length) console.error("page errors:\n" + JSON.stringify(pageErrors, null, 2));
    // In JSON mode still print the machine-readable record, so a caller can
    // tell "this page has no calculators" apart from "the harness crashed".
    if (wantJson) {
      console.log(JSON.stringify({ file: abs, calculators: [], pageErrors }, null, 2));
    }
    process.exit(1);
  }

  const results = [];
  let failures = 0;

  for (const spec of captured) {
    const rec = {
      id: spec.id,
      title: spec.title,
      equation: spec.equation,
      fields: (spec.fields || []).map((f) => ({
        key: f.key, label: f.label, unit: f.unit, type: f.type || "number",
        value: f.value, min: f.min, max: f.max, required: f.required,
      })),
      status: "ok",
      error: null,
      result: null,
      steps: null,
      warning: null,
      stepsError: null,
    };

    // Build the default value set from the field defaults.
    const values = {};
    for (const f of spec.fields || []) {
      if (f.type === "select") values[f.key] = f.value;
      else values[f.key] = typeof f.value === "number" ? f.value : 0;
    }
    rec.defaults = values;

    try {
      const out = spec.solve(values);
      if (!out) {
        rec.status = "fail";
        rec.error = "solve() returned null/undefined";
        failures++;
      } else if (out.error) {
        rec.status = "error";
        rec.error = out.error;
        failures++;
      } else {
        rec.result = out.result;
        rec.steps = out.steps || [];
        rec.warning = out.warning || null;
        const r = String(out.result == null ? "" : out.result);
        if (!r.trim()) {
          rec.status = "fail";
          rec.error = "empty result string";
          failures++;
        } else if (/NaN|Infinity|undefined|null/.test(r)) {
          rec.status = "fail";
          rec.error = "non-finite result: " + r;
          failures++;
        }
      }
    } catch (e) {
      rec.status = "throw";
      rec.error = e.message;
      failures++;
    }

    // Also exercise an intentionally invalid input to prove validation works.
    const probe = Object.assign({}, values);
    const firstNum = (spec.fields || []).find((f) => (f.type || "number") === "number");
    if (firstNum) {
      probe[firstNum.key] = -123456789;
      try {
        const out = spec.solve(probe);
        rec.invalidProbe = out ? (out.error ? "rejected" : "accepted (no error)") : "null";
      } catch (e) {
        rec.invalidProbe = "threw: " + e.message;
      }
    }

    results.push(rec);
  }

  if (wantJson) {
    console.log(JSON.stringify({ file: abs, calculators: results, pageErrors }, null, 2));
  } else {
    console.log("=== " + path.relative(ROOT, abs) + " ===");
    console.log("calculators captured: " + results.length);
    if (pageErrors.length) {
      console.log("page script errors (may be simulation-only): " + pageErrors.length);
      pageErrors.forEach((e) => console.log("   block " + e.block + ": " + e.message));
    }
    for (const r of results) {
      console.log("\n--- " + r.id + "  |  " + r.title);
      console.log("    equation: " + (r.equation || "(none)"));
      if (wantFields) {
        r.fields.forEach((f) =>
          console.log("    field: " + f.key + "  label=" + f.label +
            "  unit=" + (f.unit || "-") + "  default=" + f.value +
            (f.min != null ? "  min=" + f.min : "") +
            (f.max != null ? "  max=" + f.max : "")));
      }
      console.log("    status : " + r.status + (r.error ? "  (" + r.error + ")" : ""));
      console.log("    result : " + (r.result == null ? "-" : r.result));
      console.log("    invalid-input probe: " + (r.invalidProbe || "-"));
      if (r.steps && r.steps.length) {
        console.log("    steps  :");
        r.steps.forEach((s, i) => console.log("      " + (i + 1) + ". " + s.replace(/<[^>]+>/g, "")));
      }
      if (r.warning) console.log("    warning: " + r.warning.replace(/<[^>]+>/g, ""));
    }
    console.log("\nSUMMARY: " + results.length + " calculators, " + failures + " failed");
  }

  process.exit(failures > 0 ? 1 : 0);
}

main();
