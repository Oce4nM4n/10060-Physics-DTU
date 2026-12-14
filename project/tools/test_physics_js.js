/* ==========================================================================
   Unit tests for the shared physics.js utilities.

   Usage:  node project/tools/test_physics_js.js
   Exit code 0 = all tests passed.
   ========================================================================== */
"use strict";

const fs = require("fs");
const path = require("path");
const vm = require("vm");

const ROOT = path.resolve(__dirname, "..", "..");
const SRC = path.join(ROOT, "project", "web", "assets", "js", "physics.js");

/* Minimal window stub - physics.js only touches the DOM inside initChrome
   and calculator(), neither of which the utility tests exercise. */
const sandbox = {
  console, Math, JSON, Number, String, Boolean, Array, Object,
  isFinite, isNaN, parseFloat, parseInt,
  document: {
    documentElement: { getAttribute: () => null, setAttribute: () => {} },
    body: {},
    querySelector: () => null,
    querySelectorAll: () => [],
    getElementById: () => null,
    addEventListener: () => {},
  },
  location: { pathname: "/" },
  localStorage: { getItem: () => null, setItem: () => {} },
  matchMedia: () => ({ matches: false, addListener: () => {}, removeListener: () => {} }),
};
sandbox.window = sandbox;
sandbox.global = sandbox;
sandbox.globalThis = sandbox;
vm.createContext(sandbox);
vm.runInContext(fs.readFileSync(SRC, "utf8"), sandbox, { filename: SRC });

const P = sandbox.Phys;

let pass = 0, fail = 0;
function eq(actual, expected, label, tol) {
  const ok = (tol == null)
    ? Object.is(actual, expected) || JSON.stringify(actual) === JSON.stringify(expected)
    : Math.abs(actual - expected) <= (tol == null ? 1e-12 : tol);
  if (ok) { pass++; }
  else { fail++; console.log(`  FAIL  ${label}\n        expected ${JSON.stringify(expected)}, got ${JSON.stringify(actual)}`); }
}
function near(actual, expected, label, tol) {
  eq(actual, expected, label, tol == null ? 1e-9 : tol);
}
function section(name) { console.log("\n" + name); }

/* ------------------------------------------------------------------ fmt */
section("formatting");
eq(P.fmt(0), "0", "fmt(0)");
eq(P.fmt(1234.5678, 4), "1235", "fmt rounds to significant digits");
near(P.fmt(0.001234, 3), 0.00123, "fmt small number", 1e-9);
eq(P.num(9.81, "m/s^2"), "9.81 m/s^2", "num with unit");
eq(P.parseNum("  3.5 "), 3.5, "parseNum trims");
eq(P.parseNum("1,234.5"), 1234.5, "parseNum strips commas");
ok: {
  const v = P.parseNum("abc");
  if (Number.isNaN(v)) pass++; else { fail++; console.log("  FAIL parseNum('abc') should be NaN"); }
}

/* ---------------------------------------------------------------- units */
section("unit conversion");
near(P.convert(1, "km", "m"), 1000, "km -> m");
near(P.convert(2500, "m", "km"), 2.5, "m -> km");
near(P.convert(1, "h", "s"), 3600, "h -> s");
near(P.convert(1, "kg", "g"), 1000, "kg -> g");
near(P.convert(36, "km/h", "m/s"), 10, "km/h -> m/s");
near(P.convert(1, "eV", "J"), 1.602176634e-19, "eV -> J");
near(P.convert(20, "°C", "K"), 293.15, "degC -> K");
near(P.convert(180, "deg", "rad"), Math.PI, "deg -> rad");
near(P.convert(1, "bar", "Pa"), 1e5, "bar -> Pa");
near(P.convert(1, "kg", "kg"), 1, "identity");

/* ------------------------------------------------------- uncertainty */
section("uncertainty propagation");
// t = sqrt(2h/g):  dT/dh = 1/(g*T),  dT/dg = -h/(g^2*T)
section("  linear propagation");
const T = Math.sqrt((2 * 1.6) / 9.81);
const r = P.propagate(
  (h, g) => Math.sqrt((2 * h) / g),
  [1.6, 9.81],
  [0.05, 0.01],
  [(h, g) => 1 / (g * Math.sqrt((2 * h) / g)), (h, g) => -h / (g * g * Math.sqrt((2 * h) / g))]
);
near(r.value, T, "propagate value", 1e-12);
near(r.sigma, Math.sqrt(Math.pow(0.05 / (9.81 * T), 2) +
                        Math.pow(0.01 * 1.6 / (9.81 * 9.81 * T), 2)), "propagate sigma", 1e-12);
near(r.rel, r.sigma / r.value, "propagate relative", 1e-12);

const rn = P.propagateNumeric((h, g) => Math.sqrt((2 * h) / g), [1.6, 9.81], [0.05, 0.01]);
near(rn.sigma, r.sigma, "propagateNumeric sigma", 1e-9);

section("  fit and stats");
const fit = P.linfit([0, 1, 2, 3], [1, 3, 5, 7]);
near(fit.a, 2, "linfit slope", 1e-12);
near(fit.b, 1, "linfit intercept", 1e-12);
near(P.stdev([2, 4, 4, 4, 5, 5, 7, 9]), 2.13808993, "stdev", 1e-6);
near(P.rms([3, 4]), 3.5355339, "rms", 1e-7);

/* ------------------------------------------------------------- vectors */
section("vector helpers");
near(P.vlen({ x: 3, y: 4 }), 5, "vlen");
near(P.vdot({ x: 1, y: 2 }, { x: 3, y: 4 }), 11, "vdot");
near(P.vang({ x: 1, y: 0 }), 0, "vang +x");
near(P.vang({ x: 0, y: 1 }), Math.PI / 2, "vang +y");
const rotv = P.rot({ x: 1, y: 0 }, Math.PI / 2);
near(rotv.x, 0, "rot x", 1e-12);
near(rotv.y, 1, "rot y", 1e-12);
near(P.vlen(P.vunit({ x: 0, y: 5 })), 1, "vunit length");

/* --------------------------------------------------------------- escape */
section("escaping");
eq(P.esc('<a href="x">&</a>'), "\u003ca href=\u0022x\u0022\u003e\u0026\u003c/a\u003e", "esc html");

/* ------------------------------------------------------------ constants */
section("constants");
near(P.CONST.g, 9.81, "g");
near(P.CONST.e, 1.602176634e-19, "e");
{
  const ke2 = P.CONST.k * P.CONST.e * P.CONST.e;
  const rel = Math.abs(ke2 - 2.307077552e-28) / 2.307077552e-28;
  if (rel < 1e-8) pass++; else { fail++; console.log("  FAIL k e^2 relative error " + rel); }
}
near(P.CONST.G * 5.972e24 / 6.371e6 / 6.371e6, 9.820, "surface gravity from G,M,R", 0.02);

console.log(`\n${pass} passed, ${fail} failed`);
process.exit(fail > 0 ? 1 : 0);
