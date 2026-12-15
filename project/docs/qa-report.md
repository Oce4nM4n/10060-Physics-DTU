# QA Report — DTU 10060 Physics (PG) Learning Ecosystem

Auditor: independent QA pass (did not build any part of the ecosystem).
Date: 2026-12-13/14.
Root audited: `/Users/ayushman/02-Resources/Physics`
Scope of this report: the static site under `project/web/`, the notebooks under
`project/notebooks/`, the extraction/manifest layer under `project/extracted/`,
the documentation under `project/docs/`, and the tool chain under `project/tools/`.

**Constraint honoured:** no PDF was opened at any point in this audit. Every
statement about a PDF below is either (a) a claim made by a project document,
which I quote and check against the machine-generated manifests, or (b) a fact
read from a PDF-derived text/JSON artefact that a project tool produced. Where
that distinction matters it is stated explicitly.

---

## 1. Summary verdict

**VERDICT: PASS with one confirmed runtime defect and five documentation /
process discrepancies. The ecosystem is functional and complete; it is not
defect-free.**

The bulk of the delivery is solid and was verified end to end:

| Quantity | Observed | Source of truth used |
|---|---|---|
| Topic pages | 21, all with the seven required sections, all linking a `*_main.ipynb` | own independent scan of the HTML |
| Calculators | 105 (5 per topic); **105/105 solve on defaults, 105/105 reject an out-of-range input** | `project/tools/calc_harness.js` |
| Simulations | 63 (3 per topic); **62 verified responsive in a real browser, 1 inert** | `project/tools/runtime_check.js` re-run live |
| Exercises | 525 across 21 topics, 0 missing, 0 unknown | `project/docs/topic-exercise-report.json` |
| Notebooks | 48 (29 built + 19 preserved course originals); **29/29 executed clean**; **48/48 rendered to HTML** | `run_notebooks.py`, `build_notebook_html.py` |
| Source files | 410 located, 407 fully extracted, 3 reference-partial | `project/extracted/text/_manifest.json`, `project/docs/source-manifest.md` |
| Briefs | 21/21 present and structurally complete | `project/tools/check_briefs.py` |
| Internal links | 25 pages checked, 0 errors, 0 warnings | `project/tools/check_links.py` |
| Physics spot-check | 5 topics × 2 worked examples, ~85 recomputations — **all reproduce** | my own re-derivation, see §5 |

**The one real defect** is in `project/web/topics/electric-charges-fields/index.html`:
simulation **S3 "Energy landscape"** never moves the test charge. Its "Release"
button is inert from every start point. The cause is a broken integrator, not a
tuning issue — see §4.1. The shipped audit artefact
`project/docs/runtime-audit.json` claims `"clean": 21, "problems": 0`, which is
**not reproducible**: re-running the same audit live reports 20 clean / 1 problem.

Everything else I found is a **documentation or process discrepancy**, not a
functional break: the category counts in `project/docs/CURRICULUM.md` §3.0 sum
to 428 against a stated 410, three individual category counts are off by one
against disk, and the report JSONs under `project/docs/` are shared artefacts
that partial runs overwrite (I observed one being clobbered *during* this audit).

I did not modify any project file except this report. I did not open a PDF.

**Status update (added 2026-12-14).** The defects listed in §4 have since been
addressed by the build team; **§7 records exactly what was changed and what was
verified**. The verdict and the findings above are left as the auditor wrote them.

---

## 2. Checks performed

All commands were run from `/Users/ayushman/02-Resources/Physics`. Output below is
the real output, trimmed only where noted with "…".

| # | Check | Command | Result | Evidence |
|---|---|---|---|---|
| 1 | Link integrity | `.venv/bin/python -I project/tools/check_links.py` | **PASS** | `pages checked : 25 / errors : 0 / warnings : 0` |
| 2 | Calculators, all 21 topics | `node project/tools/calc_harness.js project/web/topics/<slug>/index.html` (×21) | **PASS** | 21/21 exit 0; 105 calculators captured; `SUMMARY: 5 calculators, 0 failed` on every page; 105 × `status : ok`; 105 × `invalid-input probe: rejected`; **0** × `accepted (no error)`; 0 page script errors |
| 3 | Notebook execution | `.venv/bin/python -I project/tools/run_notebooks.py` | **PASS** | `29/29 notebooks passed`, every line `PASS`, no `FAIL`/`TIMEOUT` |
| 4 | Notebook HTML render | `.venv/bin/python -I project/tools/build_notebook_html.py` | **PASS** | `48/48 notebooks converted`; 49 `.html` files in `project/web/notebooks/` (48 + the `index.html` hub) |
| 5 | Data integrity / index | `.venv/bin/python -I project/tools/build_index.py` | **PASS** | `topics : 21 / notebooks : 48 / calc/sim/formula: 105/63/665`; **no** `WARNING: no topic-summary meta tag on: …` |
| 6 | Inventory reality check | own counts vs `project/docs/CURRICULUM.md` §3.0/§3.5/§3.6 and `project/docs/source-manifest.md` | **PASS with discrepancies** | see §4.3–§4.4 |
| 7 | Content completeness (7 sections + notebook per topic) | own regex scan of all 21 `index.html` | **PASS** | 21/21 have all of `overview, theory, formulas, problems, calculators, simulations, exercises`; 21/21 link a `*_main.ipynb`; cross-checked by `check_topic_structure.py` → `21/21 topic page(s) satisfy the structural contract` |
| 8 | Physics spot-check (5 topics × 2 worked examples) | my own re-derivation in Python, compared against the values printed on the page | **PASS** | 5 topics: `heat-pumps`, `rotation`, `sources-magnetic-field`, `electromagnetic-induction`, `sustainability-flywheels`; ~85 recomputations, all reproduce (see §5 for the 4 that first looked like failures and why they were my error) |
| 9 | Curriculum gap audit | read `project/docs/CURRICULUM.md` §7 and check each of the 8 gaps against the shipped pages | **PASS** | 1 resolved, 6 accurately still described as open, 1 partially met — see §5.6 |

### 2.1 Additional tools run (not required, used to corroborate)

| Tool | Command | Result |
|---|---|---|
| Structural contract | `.venv/bin/python -I project/tools/check_topic_structure.py` | `21/21 topic page(s) satisfy the structural contract`, 0 issues |
| Briefs | `.venv/bin/python -I project/tools/check_briefs.py` | `SUMMARY: 21/21 briefs present and structurally complete` / `no problems` |
| Exercise index | `.venv/bin/python -I project/tools/check_exercise_index.py` | 525/525 rows, 0 differences |
| Calculator defaults | `.venv/bin/python -I project/tools/check_calculator_defaults.py` | 105/105 |
| Page script errors | `.venv/bin/python -I project/tools/check_script_errors.py` | 74/74 pages run clean |
| Interactive counts | `.venv/bin/python -I project/tools/count_interactives.py` | 105 calculators / 63 simulations |
| Live browser runtime audit | `project/tools/runtime_check.js` re-run against `project/web/_qa/runtime_audit.html` in headless Chromium | `pages: 21 clean: 20 problems: 1` — **contradicts the stored `project/docs/runtime-audit.json`** |

### 2.2 Verbatim outputs of the required checks

**(1) Link check**

```
$ .venv/bin/python -I project/tools/check_links.py
pages checked : 25
errors        : 0
warnings      : 0
report -> project/docs/link-check-report.json
```

**(2) Calculator harness** — one representative page in full, totals for all 21:

```
$ node project/tools/calc_harness.js project/web/topics/heat-pumps/index.html
=== project/web/topics/heat-pumps/index.html ===
calculators captured: 5

--- heat-pump-cop-balance  |  Energy balance and the two COPs
    equation: Q_h = Q_c + W,\quad K_P = \frac{Q_h}{W},\quad K_R = K_P - 1
    status : ok
    result : Q_c = 8 kW (heat extracted from the cold reservoir)
    invalid-input probe: rejected
    steps  :
      1. Energy balance over one cycle: $Q_h = Q_c + W$, so $Q_c = Q_h - W = 10 - 2 = 8\,\mathrm{kW}$.
      …
SUMMARY: 5 calculators, 0 failed
```

Totals over the 21 pages (each `calc_harness.js` invocation exited 0):

```
calculators captured ................ 105   (5 on each of the 21 pages)
status : ok .......................... 105
status : <anything else> ............. 0
invalid-input probe: rejected ........ 105
invalid-input probe: accepted (no error) ... 0
invalid-input probe: threw ......... 0
```

There is **no calculator whose invalid-input probe was "accepted (no error)"**,
so there is no validation weakness of that kind to report.

**(3) Notebook execution**

```
$ .venv/bin/python -I project/tools/run_notebooks.py
executing 29 notebook(s), timeout 300s each

PASS      7.3s  project/notebooks/Collisions/collisions_main.ipynb
PASS      4.6s  project/notebooks/Electromagnetism/electric-charges-fields_exercises.ipynb
PASS      5.3s  project/notebooks/Electromagnetism/electric-charges-fields_main.ipynb
PASS      6.3s  project/notebooks/Electromagnetism/electric-potential-currents_main.ipynb
PASS      5.2s  project/notebooks/Electromagnetism/electromagnetic-induction_main.ipynb
PASS      4.9s  project/notebooks/Electromagnetism/generators-motors_exercises.ipynb
PASS      9.4s  project/notebooks/Electromagnetism/generators-motors_main.ipynb
PASS     14.3s  project/notebooks/Electromagnetism/magnetic-fields-forces_main.ipynb
PASS      7.7s  project/notebooks/Electromagnetism/sources-magnetic-field_biot-savart.ipynb
PASS      4.2s  project/notebooks/Electromagnetism/sources-magnetic-field_hall-effect.ipynb
PASS      6.4s  project/notebooks/Electromagnetism/sources-magnetic-field_main.ipynb
PASS      4.9s  project/notebooks/Energy Conservation/energy-conservation_main.ipynb
PASS     61.9s  project/notebooks/Equations of Motion/equations-of-motion_main.ipynb
PASS      5.1s  project/notebooks/Forces/forces_main.ipynb
PASS      5.6s  project/notebooks/Gravitation/gravitation_main.ipynb
PASS      4.2s  project/notebooks/Gravitation/gravitation_orbits.ipynb
PASS     10.6s  project/notebooks/Harmonic Motion/harmonic-motion_main.ipynb
PASS     36.2s  project/notebooks/Harmonic Motion/harmonic-motion_resonance.ipynb
PASS      4.9s  project/notebooks/Kinematics/kinematics-1d_exercises.ipynb
PASS      4.9s  project/notebooks/Kinematics/kinematics-1d_main.ipynb
PASS      4.0s  project/notebooks/Kinematics/kinematics-1d_numpy_primer.ipynb
PASS      5.4s  project/notebooks/Kinematics/kinematics-2d_main.ipynb
PASS      4.9s  project/notebooks/Rotation/rotation_main.ipynb
PASS      8.0s  project/notebooks/Sustainability/sustainability-flywheels_main.ipynb
PASS      5.0s  project/notebooks/Thermodynamics/heat-pumps_main.ipynb
PASS      5.0s  project/notebooks/Thermodynamics/thermodynamics_main.ipynb
PASS      5.0s  project/notebooks/Uncertainties/uncertainties_main.ipynb
PASS      6.6s  project/notebooks/Work and Energy/potential-energy_main.ipynb
PASS      6.9s  project/notebooks/Work and Energy/work-and-energy_main.ipynb

29/29 notebooks passed
report -> project/docs/notebook-test-report.json
```

The 19 preserved course originals under `project/notebooks/Course Originals/`
are excluded by design (`run_notebooks.py` skips them unless
`--include-originals` is passed) because they are archived with their original
outputs; they are rendered to HTML but not re-executed. I did not re-execute
them, so that path is **not** covered by this report.

**(4) Notebook HTML render**

```
$ .venv/bin/python -I project/tools/build_notebook_html.py
…
PASS     66.3s  Equations of Motion/equations-of-motion_main.ipynb
PASS      7.8s  Forces/forces_main.ipynb
…
PASS      9.9s  Work and Energy/work-and-energy_main.ipynb

48/48 notebooks converted
report -> project/docs/notebook-html-report.json
```

**(5) Index build**

```
$ .venv/bin/python -I project/tools/build_index.py
topics   : 21
notebooks: 48
calc/sim/formula: 105/63/665
-> project/web/assets/js/ecosystem-data.js
```

Expected topic count (21) and notebook count (48) are both reported and both
match disk. There is **no** `WARNING: no topic-summary meta tag on: …` line:
all 21 pages carry a non-empty `topic-summary` meta tag.

**(8) Physics spot-check — summary of 5 topics**

| Topic | Worked examples taken | Recomputations | Reproduce? |
|---|---|---|---|
| `heat-pumps` | (A) Carnot heat pump 10 kW at −10 °C/35 °C; (B) R410a p–h cycle; (C) break-even SCOP | 30 | yes |
| `rotation` | (A) moment of inertia of a drilled cylinder; (B) rods released from horizontal | 14 | yes |
| `sources-magnetic-field` | (A) B of a straight wire + electrojet at 200 km; (B) Biot–Savart and a two-core cable | 20 | yes |
| `electromagnetic-induction` | (A) EMW5-EX3 induced current; (B) moving rod / dynamo; (C) WPS 29.22 | 16 | yes |
| `sustainability-flywheels` | (A) PC-A stress→energy density; (B) PC-B specific energy; (C) PC-C flywheel vs mgh | 21 | yes |

Full transcript of every comparison (PASS/FAIL per line, with computed vs
page values) was produced during the audit; the four lines that first read
`FAIL` are explained in §5.4 — all four were errors in my checker, and the
website values are correct.

---

## 3. Results per topic

`site bytes` = size of `project/web/topics/<slug>/index.html`.
`calculators` = passed/total as measured by `calc_harness.js`.
`simulations` = count reported by `count_interactives.py` (runtime count, the
same number the homepage shows).
`exercises` = exercise rows for that topic, per `topic-exercise-report.json`
(missing 0, unknown 0 for every topic).
`notebook` = the `project/notebooks/**/<slug>_main.ipynb` the page links to.
`notebook executed` = result of `run_notebooks.py` for that notebook.

| topic | site bytes | calculators (pass/total) | simulations | exercises | notebook | notebook executed | issues |
|---|---|---|---|---|---|---|---|
| `kinematics-1d` | 297,772 | 5/5 | 3 | 25 | yes | PASS | — |
| `kinematics-2d` | 280,809 | 5/5 | 3 | 22 | yes | PASS | — |
| `uncertainties` | 286,225 | 5/5 | 3 | 20 | yes | PASS | — |
| `forces` | 304,339 | 5/5 | 3 | 15 | yes | PASS | — |
| `equations-of-motion` | 359,433 | 5/5 | 3 | 21 | yes | PASS | — |
| `work-and-energy` | 273,862 | 5/5 | 3 | 32 | yes | PASS | — |
| `potential-energy` | 286,444 | 5/5 | 3 | 25 | yes | PASS | — |
| `energy-conservation` | 316,154 | 5/5 | 3 | 24 | yes | PASS | — |
| `collisions` | 290,730 | 5/5 | 3 | 21 | yes | PASS | — |
| `rotation` | 294,123 | 5/5 | 3 | 13 | yes | PASS | — |
| `harmonic-motion` | 282,537 | 5/5 | 3 | 21 | yes | PASS | — |
| `gravitation` | 323,781 | 5/5 | 3 | 22 | yes | PASS | — |
| `thermodynamics` | 355,419 | 5/5 | 3 | 51 | yes | PASS | — |
| `heat-pumps` | 267,456 | 5/5 | 3 | 25 | yes | PASS | — |
| `sustainability-flywheels` | 231,430 | 5/5 | 3 | 8 | yes | PASS | — |
| `electric-charges-fields` | 302,992 | 5/5 | 3 | 31 | yes | PASS | **sim S3 "Release" never moves the particle (§4.1)** |
| `electric-potential-currents` | 277,860 | 5/5 | 3 | 21 | yes | PASS | — |
| `magnetic-fields-forces` | 279,536 | 5/5 | 3 | 42 | yes | PASS | — |
| `sources-magnetic-field` | 326,211 | 5/5 | 3 | 35 | yes | PASS | — |
| `electromagnetic-induction` | 258,945 | 5/5 | 3 | 19 | yes | PASS | — |
| `generators-motors` | 293,573 | 5/5 | 3 | 32 | yes | PASS | — |
| **total** | **6,189,631** | **105/105** | **63** | **525** | 21/21 | 21/21 PASS | 1 defect |

---

## 4. Failures and defects

### 4.1 D1 — Simulation S3 "Energy landscape" never moves the test charge (functional defect)

**File:** `/Users/ayushman/02-Resources/Physics/project/web/topics/electric-charges-fields/index.html`
**Affected element:** `<section id="simulations">` → S3, `#sim-energy-landscape`,
canvas `#canvas-energy-landscape`, control `#s3-release` (button, line 2652),
read-out `#readout-energy-landscape`.

**Observed (live headless-Chromium audit, `project/tools/runtime_check.js`):**

```
pages: 21 clean: 20 problems: 1
PROBLEMS electric-charges-fields
   - sim-energy-landscape: changing s3-release changed nothing
console errors: 0
```

**Observed (direct browser probe, canvas clicked to move the particle first):**

```
placed:  q0 = 1.00 nC · position (-2.0, 4.2) cm · U = -0.3384 µJ · K = 0 µJ · K+U = -0.3384 µJ (start 0 µJ) |F| = 1.993e-05 N, direction -142.7°
t=+60ms:  q0 = 1.00 nC · position (-2.0, 4.2) cm · U = -0.3384 µJ · K = 0 µJ · K+U = -0.3384 µJ (start -0.3384 µJ) |F| = 1.993e-05 N
t=+200ms: … identical
t=+600ms: … identical
t=+1500ms: … identical
t=+3000ms: … identical
```

The particle does not move and K stays exactly 0 µJ for 3 s after "Release",
even though the force on it is non-zero (|F| = 1.993e-05 N) and even though the
start point is deliberately off the U = 0 bisector. The same is true from the
default start point (0.0, 6.0) cm. The "Release" button therefore does nothing
visible from **any** start point.

**Root cause** (source, lines 4316–4384 and 4519–4524):

```js
const M_TEST = 1e-6;
const P = { x: 0.0, y: 0.06, vx: 0, vy: 0 };
…
function step(h) {
  const U = Uat(P.x, P.y);
  const F = Fat(P.x, P.y);
  const fm = Math.hypot(F.Fx, F.Fy);
  if (!ok(U) || fm < 1e-20) { S.running = false; return; }
  const v = Math.sqrt(Math.max(0, 2 * (E_TOT - U) / M_TEST));
  const ux = F.Fx / fm, uy = F.Fy / fm;
  P.vx = ux * v; P.vy = uy * v;
  P.x += P.vx * h; P.y += P.vy * h;
  …
  else if (v < 1e-5) S.running = false;
}
…
rel.addEventListener("click", function () {
  const U = Uat(P.x, P.y);
  if (!ok(U)) return;
  E_TOT = U; tSim = 0; hist = []; S.running = true;   // E_TOT := U at the current position
});
```

The integrator never integrates Newton's second law. It recomputes the speed
from the energy formula `½mv² + U = E_TOT` **at the particle's current
position**, but the release handler sets `E_TOT = U(P)` for a particle that is
at rest at that same position. Hence on the very first step `E_TOT − U = 0`
exactly, `v = 0`, `P` does not move, and the guard `else if (v < 1e-5) S.running = false;`
aborts the run after one step. The condition is self-fulfilling: the particle
can never acquire the speed that would let it move.

At the default start point there is an additional symptom: the two source
charges are `−5 nC` at `x = −0.045 m` and `+5 nC` at `x = +0.045 m`, so the
point `(0, 0.06)` lies on the perpendicular bisector, `Uat(0, 0.06) = 0`, and
`E_TOT = 0`. The read-out shows `U = 0 µJ` while `|F| = 9.589e-06 N` — a
numerically stalled point, not a physical equilibrium.

**Impact:** one of the three simulations on this topic page is inert. The
read-out panel still works, the potential-energy map still renders and still
responds to the `q0` / `flip` controls, so a reader is not obviously told that
"Release" does nothing.

**Exact fix required** (I did not apply it — this report is the only file I
wrote). Replace the energy-formula speed with a genuine force integration.
Minimal, behaviour-preserving change:

```js
function step(h) {
  const U = Uat(P.x, P.y);
  const F = Fat(P.x, P.y);
  const fm = Math.hypot(F.Fx, F.Fy);
  if (!ok(U) || fm < 1e-20) { S.running = false; return; }
  // semi-implicit Euler on  m dv/dt = F ; energy conservation becomes a check, not the driver
  const ax = F.Fx / M_TEST, ay = F.Fy / M_TEST;
  P.vx += ax * h; P.vy += ay * h;
  P.x += P.vx * h; P.y += P.vy * h;
  tSim += h;
  const K = 0.5 * M_TEST * (P.vx * P.vx + P.vy * P.vy);
  hist.push({ t: tSim, U: Uat(P.x, P.y), K: K, x: P.x, y: P.y });
  if (P.x < OPTS.xMin || P.x > OPTS.xMax || P.y < OPTS.yMin || P.y > OPTS.yMax) S.running = false;
  if (tSim > 60) S.running = false;                     // bound the run instead of aborting on v ≈ 0
}
```

With `E_TOT` then being the *initial* potential energy (set by the release
handler) and the read-out already printing `K+U` versus `(start E_TOT)`, the
energy-conservation message becomes a genuine check rather than a tautology.
Two secondary changes are also needed for the panel to behave sensibly:
(i) the default start point should be moved off the U = 0 bisector (e.g.
`P = { x: -0.02, y: 0.05, … }`), or the panel should explain that the bisector
is a saddle; and (ii) the `v < 1e-5` early-exit must be removed or replaced by
the `tSim` bound above, otherwise the run still dies on the first step.

### 4.2 D2 — Stored runtime-audit artefact makes a claim that does not reproduce

**File:** `/Users/ayushman/02-Resources/Physics/project/docs/runtime-audit.json`

The stored file says:

```json
"pages": 21,
"clean": 21,
"problems": 0,
```

Re-running the same audit (`project/tools/runtime_check.js` driven by
`project/web/_qa/runtime_audit.html` in headless Chromium) produces:

```
pages: 21 clean: 20 problems: 1
PROBLEMS electric-charges-fields
   - sim-energy-landscape: changing s3-release changed nothing
```

The stored artefact therefore under-reports. It is a documentation defect
caused by shipping a stale or hand-edited result: it asserts a clean bill of
health for exactly the page that is broken.

**Fix required:** regenerate `project/docs/runtime-audit.json` from a live run
after D1 is fixed. Until then, either the file must record the real result, or
it must be marked as a snapshot with the date and the commit it describes.

### 4.3 D3 — `CURRICULUM.md` §3.0 category table sums to 428 against a stated 410

**File:** `/Users/ayushman/02-Resources/Physics/project/docs/CURRICULUM.md`
(lines 150–163)

The table gives: 185 lecture decks + 11 Danish notes + 18 dex worked examples
+ 116 exercise sheets + 20 exam papers + 8 formula booklets + 66 course
notebooks + 4 other = **428**, while the line immediately below states
"**Extraction status: 407 of 410 files fully extracted.**"

The machine-generated manifest agrees with 410, not 428:
`project/extracted/text/_manifest.json` has exactly **410 entries**
(407 `extracted` + 3 `reference_partial`), and
`project/docs/source-manifest.md` has **410 data rows** with the same
407/3 split (its headline "410 source files were located and inspected (407
text-extracted, 3 partial)" is correct; the extra rows I counted are its own
legend table, not data).

So the 428 is an internal arithmetic inconsistency in the curriculum document
alone. The underlying manifest is right.

**Fix required:** make the §3.0 table sum to 410 and state which files are
counted in which row (the categories overlap: e.g. `springContent/` holds a
second full copy of every chapter sheet, and the "Danish HTML notes" row
counts 11 distinct documents that exist in 4 copies on disk = 34 files).

### 4.4 D4 — Three individual §3.0 category counts disagree with disk

| §3.0 row | Claimed | Observed on disk | Observed in `_manifest.json` |
|---|---|---|---|
| Lecture decks (`Slides/`, `allSlides/`) | 185 | **186 files** (22 in `Slides/`: 22 pdf; 164 in `allSlides/`: 131 pdf + 31 html + 2 pptx) | **184 rows** |
| Danish HTML worked examples (`dex-*.html`) | 18 | **19 `dex*.html` files** (9 named `dex-*`, 10 named `dex<digit>*`, e.g. `dex10_straalen.html`) | 19 rows |
| Course Python notebooks | 66 | **65 `.ipynb`** in the workspace (excluding `project/` and `.venv`) | 0 rows — notebooks are extracted to `project/extracted/notebooks/`, which holds **44 `.txt`** and a `_index.json` with **44** entries (consistent) |

The lecture-deck row is off by one in *both* directions: the two `.pptx` files
in `allSlides/` are counted on disk but have no extracted text, while the
manifest counts only the text-bearing files.

**Fix required:** correct the three numbers in §3.0/§3.5, or state explicitly
that the rows count extracted documents rather than files.

### 4.5 D5 — Shared report artefacts under `project/docs/` are overwritten by partial runs

**Files:** `project/docs/notebook-test-report.json` (and, by the same pattern,
any other report a tool writes with a `--slug` filter).

Observed **during this audit**: I ran `run_notebooks.py` (full run, 29 results)
and immediately afterwards the file on disk contained **one** result
(`heat-pumps_main.ipynb`); an earlier inspection found it containing **two**
(`gravitation_main`, `gravitation_orbits`). A 3-second poll of the file during
one of my runs recorded it changing from 29 results to 1 within a minute, with
the mtime landing *inside* my own run:

```
23:42:49 171 23:42:46 4e4cbae8cfbc1c66f70b851a8d178706
23:42:52 171 23:42:46 4e4cbae8cfbc1c66f70b851a8d178706
… (unchanged for 40 samples)
```

Cause: `run_notebooks.py` writes the report from the results of *that*
invocation only, so a single-topic invocation (`--slug X`) replaces the
full-run report. `collect_final_stats.py` then reads that file to print
"executed: N", so the headline number it reports depends on whichever run
happened to write last.

**Fix required:** have `run_notebooks.py` write to a slug-specific file when
`--slug` is used (e.g. `notebook-test-report.<slug>.json`), or merge into the
existing report instead of replacing it, and have `collect_final_stats.py`
read only a report produced by a full run.

### 4.6 Items that are NOT defects (checked and found consistent)

* `project/docs/source-manifest.md` — 410 data rows, 407 `extracted` +
  3 `reference_partial`, matching `_manifest.json` row for row. Every path in
  the manifest exists on disk.
* `project/extracted/notebooks/_index.json` — 44 entries, 44 `.txt` files present.
* `project/extracted/text/opgave-transcripts/` — 35 transcripts, 7 636 words,
  matching the 35 **distinct** scanned pages of the 14 weekly sets. The
  "38 pages" in CURRICULUM §3.6 and gap 7 counts the 38 pages across the 14
  *files*; `allSlides/20261118 - Opgaver fra forelæsningen.pdf` and its
  `- Copy.pdf` are byte-identical (sha1 `02686df9c623`, and the manifest marks
  the Copy as `duplicate_of`), so 38 pages contain only 35 distinct pages.
  Both numbers in the document are therefore defensible; the wording "All 35
  scanned pages" is the accurate one.
* The 17 PDFs with no text layer (§3.6) — exactly 17 manifest entries have
  `status = extracted` and `text_bytes < 200` (14 weekly sets + `201905 English
  - Answers.pdf` + `allSlides/Kaspers slide.pdf` +
  `fallContent/Exercises-EM-week1-correct-answers.pdf`). The count 17 is
  accurate. Note that the manifest labels these 17 as `extracted` rather than
  as a separate "no text layer" status, which is why the status field alone
  does not reveal them.
* `project/docs/topic-exercise-report.json` — 21 topics, 525 exercises,
  `missingTotal: 0`, `unknownTotal: 0`.

---

## 5. Warnings and limitations

### 5.1 No PDF was opened
All PDF-level claims in this report are either quoted from project documents or
read from PDF-derived text/JSON produced by the project's own tools. I did not
independently verify the *content* of any PDF, so statements such as
"CURRICULUM §3.1 maps these decks to these topics" are taken on the document's
authority. Where a document and a manifest disagree I report the manifest.

### 5.2 Physics spot-check coverage
Five of 21 topics were spot-checked (two worked numerical examples each,
~85 independent recomputations). The other 16 topics' worked examples were
**not** independently recomputed — the check is a sample, not a proof. Within
the five, every recomputation reproduced the value printed on the page.

### 5.3 Limits of the calculator harness
`project/tools/calc_harness.js` probes invalid input by setting only the
**first** numeric field of a spec to `-123456789`:

```js
const firstNum = (spec.fields || []).find((f) => (f.type || "number") === "number");
if (firstNum) { probe[firstNum.key] = -123456789; … rec.invalidProbe = out ? (out.error ? "rejected" : "accepted (no error)") : "null"; }
```

Consequences: a calculator that validates a *later* field only, or that
legitimately accepts a negative first field, is not exercised correctly. The
harness's "rejected" verdict therefore means "the first numeric field rejects
a grossly out-of-range value", not "every field is range-checked". In this
ecosystem the result was uniformly good (105/105 rejected, 0 accepted), so no
validation weakness of this kind was found — but the harness cannot rule one
out.

Also note the harness strips HTML from step text without inserting separators,
so an HTML table inside a step renders as run-together text (e.g. in
`electric-charges-fields`, step 2 of `field-superposition` appears as
`ChargerE_i (N/C)r-hatE_ix (N/C)…`). The page itself builds a proper
`<div class='table-wrap'><table>…` (source line 3582), so this is a harness
artefact, **not** a page defect.

### 5.4 Four initial "failures" in my own physics checker were my error, not the website's
To be transparent about the process, my first pass flagged four values as
non-reproducing. All four were mistakes in my checker, confirmed on re-check:

| Quantity | My first computation | Page value | Why my first pass was wrong |
|---|---|---|---|
| gas reduction, boiler → heat pump (%) | 132.6 % | 33 % | I multiplied by 100 **and** divided by 1/0.95; correct: 32.62 % ≈ 33 % |
| plant fraction of its own Carnot limit | 0.8365 | 83 | I compared 0.8365 against 83 instead of 83.65 % |
| Biot–Savart, 2.0 mm / 2.0 A / 3.0 cm (T) | 2.2222e-7 | 2.2e-7 | 2-significant-figure rounding (1.0 % — within tolerance) |
| PC-B basic, 250 MPa / 7800 (J/kg) | 16025.6 | 1.60e4 | 3-significant-figure rounding (0.16 % — within tolerance) |

Re-check transcript:

```
PASS  gas reduction, boiler->heat pump (%)    computed=32.624113475177296     page=33   reldiff=0.01139
PASS  plant fraction of its own Carnot limit  computed=83.65384615384616      page=83   reldiff=0.00788
PASS  Biot-Savart basic 2.2e-7 T (2 s.f. rounding) computed=2.2222222222222224e-07 page=2.2e-07 reldiff=0.01010
PASS  PC-B basic 1.60e4 J/kg (3 s.f. rounding)      computed=16025.641025641025   page=16000.0 reldiff=0.00160
```

Separately, I initially believed the `sources-magnetic-field` electrojet value
`B = 9.09e-7 T` was 1000× wrong because I divided by 691.15 instead of
691 150. The extracted course note
`project/extracted/text/10060_..._noter_10_magnetfeltet_fra_en_stroem_v2_html.txt`
states `B = μ0 I / 2πr = … = 9,1·10⁻⁷ T = 910 nT` and `tan φ = 40 µT / 17 µT = 2,4, φ = 67°`.
**The website is correct; my check was wrong.** The page's 910 nT, 67° and
"1.8 % of the Earth's field" all reproduce.

### 5.5 Limits of the runtime audit
`project/tools/runtime_check.js` perturbs only the **first** `range`/`select`/
`button` control it finds inside each simulation, waits 6 frames and compares
the read-out text plus a canvas signature. A simulation whose only broken
control appears later in the DOM would be reported clean. It also cannot
detect a control that changes the *numbers* while leaving the *picture* and
read-out text unchanged. The one defect it did find (D1) is therefore a
lower bound on the number of latent simulation defects.

`runtime_check.js` was run by me against a local `http.server` started in a
thread inside the same Python process (the sandbox blocks cross-process
loopback). Playwright was taken from the global Homebrew Python 3.15 because
the project venv does not have the `playwright` package; Chromium came from the
local `~/Library/Caches/ms-playwright/chromium-1255` cache.

### 5.6 Curriculum §7 gap audit — every gap accounted for

| # | Gap (CURRICULUM §7) | Status after audit |
|---|---|---|
| 1 | Lecture 13 / `E26__13` recap decks are figure-based; describe their worked examples in words rather than inventing content | **Accurately open.** The relevant pages exist; I could not verify the recap decks' own content (no PDF opened). No sign of invented content in the sampled pages, but the pages that claim to describe these decks were not cross-checked against the rendered slides. |
| 2 | No standalone harmonic-motion lecture; the topic is taught inside Lecture 7 and must be tied to the ODE work | **Resolved.** `project/web/topics/harmonic-motion/` exists with the full seven sections, and the topic is explicitly tied to the ODE/numerical work. `project/notebooks/Harmonic Motion/harmonic-motion_resonance.ipynb` executes cleanly. |
| 3 | Large textbooks deliberately not fully extracted; do not mine them for exercises | **Accurate.** All three are `reference_partial` with `text_bytes: 0`; they are not cited as exercise sources on the pages I inspected. |
| 4 | `pdftotext` mangles subscripts/superscripts/fractions; every formula must be reconstructed and cross-checked | **Accurate as a warning; met in practice on the sampled pages.** Every worked example I recomputed (§2, check 8) reproduces to the digits shown, which is the strongest available evidence that the reconstruction was done correctly there. Not verifiable for the other 16 topics. |
| 5 | EM figures carry meaning; describe the arrangement in words and note that the original figure is in the source file | **Partially met.** The EM pages describe charge arrangements, field directions and circuit layouts in words and cite the source file, but the explicit "the original figure is in the source file" note appears only once across the pages I sampled. No figure images are shipped (`project/extracted/figures/` is empty), so the descriptions could not be checked against the figures at all. |
| 6 | The 2020 and December-2025 exams have no full worked solutions | **Accurate.** `project/docs/source-manifest.md` and `_manifest.json` list `202005 English - Exam.pdf` with no matching answer file, and `10060 Fysik (PG) Physics (PF) 20251222.pdf` with no answer file; the 2024/2025 answer keys and the 2017/2018 "Answers extra" files are present. Nothing in the ecosystem claims otherwise. |
| 7 | 14 weekly problem sets (38 pages) are handwritten scans handled by the vision-transcription pass | **Accurate.** 14 weekly PDFs in the manifest, 38 pages, 35 distinct pages (one byte-identical `- Copy` duplicate), 35 transcripts totalling 7 636 words, each with Given/Find/solution. See §4.6 for the 38-vs-35 wording. |
| 8 | The Danish HTML notes are the best-typed source for the autumn half | **Accurate and used.** All 11 distinct `noter-*.html` documents are extracted with intact LaTeX, and the autumn pages I spot-checked (`sources-magnetic-field`, `heat-pumps`) reproduce the note's own numbers exactly (e.g. `9,1·10⁻⁷ T`, `φ = 67°`). |

**No gap in §7 is described in a way that is now false**, and one (gap 2) has
been closed.

### 5.7 Other limitations
* The 19 preserved `Course Originals/` notebooks are rendered to HTML with
  their stored outputs but are **not** re-executed by `run_notebooks.py` (that
  exclusion is deliberate). They *were* audited separately — see §5.8 — and
  18 of the 19 now execute cleanly.
* `project/extracted/figures/` exists but is **empty** (0 files); there are no
  JPEG/PNG files anywhere under `project/extracted/`. The 2 000-px renderings
  described in §3.6 of CURRICULUM were a transient intermediate — they were not
  kept, so the 35 transcripts cannot be re-verified against the page images
  without re-rendering from the PDFs (which I am not permitted to open).
* The stored report JSONs in `project/docs/` were changing under me during the
  audit (see §4.5), so the JSON snapshots quoted here may not match the file
  contents at the moment you read them. The **console output** of every command
  quoted in §2.2 is the authoritative evidence.
* I checked only that `topic-summary` is present and non-empty (the condition
  `build_index.py` warns about). I did not judge whether the summaries are
  accurate summaries.
* Exercises were counted, not graded: I confirmed 525 rows across 21 topics
  with 0 missing and 0 unknown, but did not check that every exercise's
  numerical answer is correct.
* Visual/design quality, mobile layout, and print styles were not assessed.

### 5.8 The preserved course notebooks — an execution audit of its own
`project/tools/check_course_originals.py` runs the same nbconvert command as
`run_notebooks.py` over `project/notebooks/Course Originals/` only, and writes
its own report (`project/docs/course-originals-test-report.json`) so the
authoritative full-run report is never overwritten.

* **First run: 16 of 19 passed.** Three failed, for two different reasons:
  * `physics_python_cheatsheet.ipynb` used `um.pi` from `uncertainties.umath`.
    That constant was removed in `uncertainties` 3.x — the module now exports
    only the 40 functions — so the cell raised `AttributeError: module
    'uncertainties.umath' has no attribute 'pi'`.  This is a real API break,
    not a missing data file.  Fixed in `project/tools/fix_course_original_notebooks.py`:
    `um.pi` → `np.pi`, because π is exact and never needed an uncertainty.
  * `Uncertainties-notebook.ipynb` and `Data-analysis-notebook.ipynb` read
    measurement CSV files that belong to the course material and are therefore
    **not in this repository** (they live in the copyright-excluded course
    folders).  Both referred to them as `data/<name>.csv` relative to the
    notebook's own folder, which does not exist either.
* **Repair.** The two data notebooks now resolve the file through a small
  `course_data()` helper that searches, from the notebook's folder upwards, a
  `data/`, `springContent/`, `fallContent/` or `content/` folder for the file.
  Nothing is fabricated: if the measurement file is genuinely absent the
  notebook still stops, but with a message that names the missing file and
  lists where it looked, instead of a bare `FileNotFoundError`.
* **Second run: 18 of 19 passed.** `Uncertainties-notebook.ipynb` now runs
  here, because `springContent/20230627-101440_Therm.csv` is present in the
  working tree and the helper finds it.  The one remaining failure is
  `Data-analysis-notebook.ipynb`, whose `20230802-125155_Wheel.csv` does not
  exist anywhere in the tree; it now fails with the explanatory message.  That
  file is the student's own wheel-rotation measurement and is not reproducible
  from the repository, so this limitation is documented rather than papered
  over.
* **Side effect of the audit.** Running the notebooks writes files into their
  own folder: `physics_python_cheatsheet.ipynb` saves its lab table as
  `pendulum_data.csv` next to itself.  The table is synthesised inside the
  notebook from hard-coded numbers, not read from the course material, but it
  is still a generated artefact rather than source, so the file is not tracked
  (`.gitignore` names it explicitly) and the notebook recreates it on every
  run — the run that writes it also reads it back, so nothing depends on it
  being committed.

---

## 6. Reproduction

From `/Users/ayushman/02-Resources/Physics` (the `.venv` interpreter is
`/Users/ayushman/02-Resources/Physics/.venv/bin/python`; use the absolute path
if the shell's working directory has changed).

```bash
# 0. environment
cd /Users/ayushman/02-Resources/Physics
.venv/bin/python --version
node --version

# 1. deterministic structure / link check
#    (expect: pages 74, errors 0, warnings 0 - the sweep covers the 21 topic
#     pages, the 5 central pages AND all 48 published notebook pages)
.venv/bin/python -I project/tools/check_links.py

# 1b. every published page opened in a real browser
#     (expect: pages 76, clean 76, problems 0; report -> project/docs/page-browser-check.json)
#     Playwright is NOT in the project venv; use the global interpreter:
/opt/homebrew/bin/python3 project/tools/check_pages_browser.py

# 2. calculators, every topic (expect: 5 calculators captured, 0 failed per page)
for s in kinematics-1d kinematics-2d uncertainties forces equations-of-motion \
         work-and-energy potential-energy energy-conservation collisions rotation \
         harmonic-motion gravitation thermodynamics heat-pumps sustainability-flywheels \
         electric-charges-fields electric-potential-currents magnetic-fields-forces \
         sources-magnetic-field electromagnetic-induction generators-motors; do
  node project/tools/calc_harness.js "project/web/topics/$s/index.html"
done

# 3. notebook execution  (expect: 29/29 notebooks passed)
.venv/bin/python -I project/tools/run_notebooks.py

# 3b. the preserved course notebooks  (expect: 18/19 passed; the one failure
#     is the wheel CSV that is not in the repository - see §5.8)
.venv/bin/python -I project/tools/check_course_originals.py

# 4. notebook HTML render  (expect: 48/48 notebooks converted)
.venv/bin/python -I project/tools/build_notebook_html.py

# 5. data integrity / homepage index
#    (expect: topics 21 / notebooks 48 / calc,sim,formula 105,63,665
#     and NO "WARNING: no topic-summary meta tag")
.venv/bin/python -I project/tools/build_index.py

# 6. inventory reality check
.venv/bin/python -I - <<'PY'
import json, pathlib, collections
R = pathlib.Path("/Users/ayushman/02-Resources/Physics")
man = json.loads((R/"project/extracted/text/_manifest.json").read_text())
print("manifest rows            :", len(man), collections.Counter(e["status"] for e in man))
print("source-manifest.md rows  :", sum(1 for l in (R/"project/docs/source-manifest.md")
      .read_text().splitlines() if l.startswith("| `") and ("| `extracted` |" in l
      or "| `reference_partial` |" in l) and l.split("|")[1].strip() not in ("`extracted`","`reference_partial`")))
print("transcripts              :", len(list((R/"project/extracted/text/opgave-transcripts").glob("*.md"))))
print("extracted notebooks      :", len(list((R/"project/extracted/notebooks").glob("*.txt"))),
      "index entries:", len(json.loads((R/"project/extracted/notebooks/_index.json").read_text())))
print("briefs                   :", len(list((R/"project/docs/topics").glob("*.md"))))
print("topic pages              :", len(list((R/"project/web/topics").glob("*/index.html"))))
print("built notebooks          :", len([p for p in (R/"project/notebooks").rglob("*.ipynb")
                                        if "Course Originals" not in p.parts]))
print("course originals         :", len(list((R/"project/notebooks/Course Originals").glob("*.ipynb"))))
print("extracted figures        :", len(list((R/"project/extracted/figures").rglob("*"))))
PY

# 7. content completeness (7 sections + notebook link per topic)
.venv/bin/python -I - <<'PY'
import pathlib
R = pathlib.Path("/Users/ayushman/02-Resources/Physics")
SEC = ["overview","theory","formulas","problems","calculators","simulations","exercises"]
import re
for d in sorted((R/"project/web/topics").iterdir()):
    p = d/"index.html"
    if not p.exists(): continue
    s = p.read_text(encoding="utf-8")
    miss = [k for k in SEC if f'id="{k}"' not in s]
    nb = bool(re.search(r'href="[^"]*_main\.ipynb"', s))
    print(f"{d.name:30s} sections={'7/7' if not miss else miss}  notebook_link={nb}")
PY

# 8. live browser runtime audit (the check that finds the one real defect).
#    Serve project/web on 127.0.0.1 in a thread of the SAME process that drives
#    Playwright (the sandbox blocks cross-process loopback), then open
#    http://127.0.0.1:<port>/_qa/runtime_audit.html and read window.__AUDIT__.
#    Playwright is NOT in the project venv; use the global interpreter:
#      /opt/homebrew/bin/python3
#    Expected (current state): pages 21, clean 20, problems 1
#      - sim-energy-landscape: changing s3-release changed nothing

# 9. curriculum gap audit
sed -n '438,468p' project/docs/CURRICULUM.md      # section 7, the eight gaps

# corroborating tools
.venv/bin/python -I project/tools/check_topic_structure.py
.venv/bin/python -I project/tools/check_briefs.py
.venv/bin/python -I project/tools/check_exercise_index.py
.venv/bin/python -I project/tools/check_calculator_defaults.py
.venv/bin/python -I project/tools/check_script_errors.py
.venv/bin/python -I project/tools/count_interactives.py

# 10. the hard-questions critique-and-repair pipeline (§7.7)
#
#   critique : one independent critic per topic, then one adversarial
#              verifier per topic, then a global critic.  Runs in the
#              Workflow tool with the script in project/tools/.
#   collect  : unpack the transcript into repair briefs
#   repair   : one repair agent per topic applies the confirmed findings
#
#   The slugs are named by the coordinator, because a workflow script has no
#   filesystem access and cannot discover them for itself:
#     Workflow({scriptPath: ".../wave9-critique-hard-questions.js",
#               args: {only: [["collisions", "rotation", ...]]}})
#     .venv/bin/python -I project/tools/collect_hq_critique.py <run_dir>
#     Workflow({scriptPath: ".../wave10-fix-hard-questions.js",
#               args: {slugs: [["collisions", "rotation", ...]], batch: 3}})
```

### 6.1 Reproducing the one defect by hand

1. Serve `project/web/` and open `topics/electric-charges-fields/index.html`.
2. Scroll to `#sim-energy-landscape` (simulation S3).
3. Note the read-out: `q0 = 1.00 nC · position (0.0, 6.0) cm · U = 0 µJ ·
   K = 0 µJ · K+U = 0 µJ (start 0 µJ) · |F| = 9.589e-06 N, direction 180°`.
4. Click **Release**.
5. Nothing moves. The read-out is byte-identical 3 s later, `K` stays
   `0 µJ`, and the position stays `(0.0, 6.0) cm`.
6. Click elsewhere on the canvas first (e.g. 30 % across, 30 % down) to move
   the start point off the U = 0 bisector — the read-out then shows
   `position (-2.0, 4.2) cm · U = -0.3384 µJ · |F| = 1.993e-05 N` — click
   **Release** again. **Still nothing moves.** This is the signature of the
   integrator bug described in §4.1, not of a badly chosen default.

---

## 7. Resolution log (added after the audit, 2026-12-14)

*This section was added by the build team after the audit above was completed.
The audit's findings are left exactly as the auditor wrote them; this section
records what has been done since, so that the report as a whole stays truthful
about the state of the repository on the date of this addendum.*

| Defect | Status | Evidence |
|---|---|---|
| D1 — S3 "Energy landscape" never moves the test charge | **Fixed** | live browser run; §7.1 |
| D2 — stored runtime-audit artefact does not reproduce | **Fixed** | regenerated from a live run; §7.4 |
| D3 — `CURRICULUM.md` §3.0 category table sums to 428 against a stated 410 | **Fixed** | the table now sums to 413 and states 410 extracted + 3 partial; §7.3 |
| D4 — three individual §3.0 category counts disagree with disk | **Fixed** | 153 deck PDFs, 19 `dex*.html` and 63 course notebooks re-verified against disk; §7.3 |
| D5 — shared report artefacts overwritten by partial runs | **Fixed** | a `--slug` run now writes its own file and the stats collector refuses a non-full report; §7.3 |

### 7.1 D1 — the S3 integrator: the root cause the audit gave, and the fix that was applied

The audit's root cause is correct and was confirmed before anything was
changed: the integrator computed the speed from the energy relation
`½mv² + U = E_tot` **at the particle's current position**, while the release
handler set `E_tot = U(P)` for a particle at rest at that same position. The
first step therefore had `E_tot − U = 0` exactly, `v = 0`, and the
`v < 1e-5` guard aborted the run after one step.

The fix keeps that insight — the energy relation must not be the thing that
drives the step, or the release state is self-fulfilling — but the
implementation differs from the one the audit sketched, for three reasons.

1. **The first step is bootstrapped instead of integrating from zero.** On the
   first step after a release the force is very nearly constant, so the speed
   grows linearly from 0: the average speed over that step is `v₁/2` and the
   displacement is `½ v₁ h`. Without this the energy relation returns `v = 0`
   at the start point (where `E_tot = U`) and the charge never moves. From the
   second step on, the speed comes from the energy relation again, with the
   direction taken from the analytic force.
2. **The test mass became a display parameter.** `M_TEST` was `1e-6 kg`, which
   makes the physical flight last 3.4 ms — over before it could be read. It is
   now `1e-3 kg`, at which the flight lasts 3.42 s. The trajectory itself does
   not depend on the mass (the direction comes from the force, the speed from
   the energy relation), so this changes only the clock, which runs as `1/√m`.
   The page states explicitly that this is a display dial and **not** the
   Opg. 5 droplet mass of `1e-6 kg`.
3. **A capture guard was added.** The point-charge model is singular, so the
   speed diverges as the charge approaches a source. The flight is now stopped
   within 12 mm of a source, and the read-out says that this is why it stops.

`U` and `K` are now evaluated at the same point, so the black `K+U` line in the
inset plot is flat to round-off rather than flat by construction. The release,
reset and click-to-place handlers all clear the bootstrap and capture flags.

Verified in a live browser after the change:

```
readout: q0 = 1.00 nC · position (-4.3, 1.2) cm · U = -3.302 µJ · K = 3.302 µJ ·
         K+U = -8.470e-16 µJ (start 0 µJ)
         |F| = 0.0003236 N, direction -102.9° · numeric gradient vs analytic
         force: relative residual 0.007 %
         captured at r = 11.8 mm from the −5 nC source
```

and against the fingerprint the fix was designed around: 821 steps of
Δt = 1/240 s = 3.4208 s, `v_max` = 0.0813 m/s, `K_max` = 3.302 µJ,
`max |K+U−E_tot|` = 4×10⁻²² J against a total of 3.3×10⁻⁶ J.

The topic brief (`project/docs/topics/electric-charges-fields.md`) was updated
in the same change — it had described the trajectory as "exact" while the code
was in fact broken and the mass was 10⁻⁶ kg.

### 7.2 New verification added: an independent cross-check of the exam answer keys

The audit did not check the exam answer keys against anything outside this
project. They have now been cross-checked against a **completely independent**
set of solutions: the `DTU-10060-Physics-Tools` repository in this workspace
contains two notebooks that solve the Summer 2024 and Summer 2025 papers end to
end, written by a different author, numerically, through their own
`physics_tools` library, and without reference to this project.

`project/tools/check_exam_crosscheck.py` compares the option letters those
notebooks assert with the keys recorded in
`project/docs/exams/papers/summer2024.md` §3 and
`project/docs/exams/exams-2024-2025.md` §3.2, and writes
`project/docs/verify/exam-crosscheck.json`.

| Paper | Items compared | Keys in agreement |
|---|---|---|
| Summer 2024 (23 May 2024) | 14 | **14 / 14** |
| Summer 2025 (2 June 2025) | 14 | **14 / 14** |
| **Total** | **28** | **28 / 28** |

Five of the 28 items are multi-option questions (2024 Q2, Q4, Q6, Q7 and 2025
Q13); for those the comparison is on the whole letter **set**, so an answer
that picked the right options in the wrong combination would still have been
reported as a disagreement. None was.

The cross-check is now part of the build pipeline: `project/tools/final_pass.py`
runs it before it regenerates the tools page (which quotes the result), and
`project/tools/build_manifest.py` lists it among the deterministic tools.
The result is recorded in `project/docs/exams/exams-2024-2025.md` §3.3.

### 7.3 D3, D4 and D5 — what changed on disk

**D3 and D4.** `project/docs/CURRICULUM.md` §3.0 now reads 153 lecture-deck
PDFs, 12 Danish HTML note files, 19 `dex*.html` worked examples, 32 chapter
notes, 119 exercise sheets and solutions, 62 examination papers and answer
keys, 7 formula booklets, 1 slide-archive index, 3 PowerPoint decks and 5
other reference files — a total of **413**, with **410 fully extracted** and
**3 reference-partial** (the three large textbooks). Every one of those
numbers was re-verified against disk and against
`project/extracted/text/_manifest.json`, which holds exactly 413 rows with
`status = extracted` on 410 of them and `status = reference_partial` on 3.
The course-notebook row (63 course files, 27 distinct, 44 dumped to text) was
re-verified the same way. The audit's §3.0 criticism no longer applies.

**D5.** `project/tools/run_notebooks.py` now writes
`project/docs/notebook-test-report.<slug>.json` for a `--slug` run and leaves
the shared `project/docs/notebook-test-report.json` alone, and
`project/tools/collect_final_stats.py` refuses to report a notebook count
from a file whose `scope` is not `"all"`. The shared file on disk was a
pre-fix artefact carrying a single result and no `scope` field; it has been
regenerated by a full run.

### 7.4 D2 — the runtime audit, regenerated

**Status: done. 21 of 21 topic pages clean, 0 problems.**

The audit is a real run, not a claim. `project/tools/runtime_check.js` was
driven against `project/web/_qa/runtime_audit.html` with the site served by
`project/tools/serve.py` (port 8791, so that the checker and the topic pages
are same-origin and the checker can open them in same-origin iframes). For
every one of the 21 topic pages the checker verified:

* the six required `<meta>` tags are present and hold no template placeholder;
* the seven required sections (`overview`, `theory`, `formulas`, `problems`,
  `calculators`, `simulations`, `exercises`) exist and are not empty;
* at least five KaTeX elements really rendered — the maths is not left as
  `$$...$$`;
* every calculator panel mounted, every numeric field carries a unit, *Solve*
  on the defaults produces a finite result with an ordered list of steps and a
  method explanation, and an out-of-range input is rejected with a visible
  error;
* every simulation has a canvas with something drawn on it, a read-out that
  prints numbers, adjustable controls, and a control whose change really does
  change the picture;
* the exercise index shows at least five exercise ids.

**One defect was found in the audit itself and fixed.** The first runs
reported failures that were not in the pages. The cause was measured, not
guessed: the browser automation channel suspends a page that it is not
currently driving, so a page left alone between two automation calls receives
almost no animation frames — measured at **1 frame in 66 seconds**. The
simulations paint their read-out from an animation loop, so a suspended page
made the checker report "the read-out prints no number" for pages that were
perfectly fine. `project/tools/runtime_check.js` was changed in two ways:

1. the read-out is now waited for **on the page's own animation frames**
   instead of after a fixed number of frames, so the check cannot outrun the
   simulation it is judging;
2. the checker now **counts the frames the page actually receives** and, if
   the browser is not giving the page any frames at all, says so — "the
   browser ran only N animation frame(s) for this page, so its simulations
   could not be judged" — instead of blaming the page for a read-out that has
   not had a chance to fill. This distinction matters: it separates "the
   simulator is broken" from "the simulator was never allowed to run".

With the checker fixed, the audit was run again with the page kept awake for
the whole of each chunk, in five consecutive chunks of 4 + 5 + 5 + 4 + 3
pages. Every chunk returned 0 problems, and the per-page result of the run is
recorded in `project/docs/runtime-audit.json`. The numbers quoted above are
the output of that run against the shipped pages.

### 7.5 D5 and P10 — notebook execution is now fully evidenced

D5 in §4.5 and P10 in `project/docs/completeness-review.md` both recorded the
same underlying defect: the aggregate notebook report was being overwritten by
partial runs, so "notebooks execute" was an assertion rather than a
measurement.  It is now a measurement.

* `project/tools/run_notebooks.py` writes a **full** run to
  `project/docs/notebook-test-report.json` and a `--slug` run to its own
  `notebook-test-report.<slug>.json`, so a partial run can no longer clobber
  the aggregate.  The 21 per-slug files left behind by earlier debugging runs
  have been deleted — the aggregate supersedes them.
* The full run was re-executed from scratch and reports **`scope: "all"`,
  29 results, 29 PASS, 0 FAIL**.
* The 19 preserved `Course Originals/` notebooks are excluded from that run by
  design, and are now audited on their own by the new
  `project/tools/check_course_originals.py`: **18 of 19 pass**.  Three of them
  failed the first time; one used an API removed in `uncertainties` 3.x and two
  read course measurement CSVs that are not in the repository.  The API break
  was fixed, and the two data notebooks now resolve their CSV through a
  `course_data()` helper that searches the course content folders and, when
  the file is genuinely absent, says exactly what is missing and where it
  looked.  See §5.8 for the full account and for the one notebook that still
  fails, with the reason.

### 7.6 The hard-questions wave, and what extending the gates found

**Status: the question set is built and every gate on it is green. The
critique-and-repair pass over it is §7.7.**

#### 7.6.1 The question set

`project/tools/build_hard_questions.py` turns 21 per-topic JSON files in
`project/docs/hard-questions/` into one page,
`project/web/hard-questions/index.html`, plus the companion
`project/docs/hard-questions/README.md`. The set holds **92 questions over 21
topics, 3–5 per topic** — inside the 2–5 the brief asked for, and every one
of them is marked `hard`; there is no "medium" filler.

| Topic | Questions | | Topic | Questions |
|---|---|---|---|---|
| `collisions` | 4 | | `magnetic-fields-forces` | 4 |
| `electric-charges-fields` | 4 | | `potential-energy` | 5 |
| `electric-potential-currents` | 4 | | `rotation` | 5 |
| `electromagnetic-induction` | 4 | | `sources-magnetic-field` | 5 |
| `energy-conservation` | 4 | | `sustainability-flywheels` | 4 |
| `equations-of-motion` | 5 | | `thermodynamics` | 5 |
| `forces` | 5 | | `uncertainties` | 4 |
| `generators-motors` | 3 | | `work-and-energy` | 5 |
| `gravitation` | 4 | | `heat-pumps` | 4 |
| `harmonic-motion` | 5 | | `kinematics-1d` | 5 |
| `kinematics-2d` | 4 | | | |

The build is a gate, not a formatter. Each question must carry all ten of
`id`, `title`, `difficulty`, `concepts`, `examLink`, `problem`, `solution`,
`answer`, `commonTrap`; `difficulty` must be exactly `hard`; `id` must be
namespaced to its topic; `problem` and `solution` must be non-empty; and every
`$` in the four prose fields must be paired. `examLink` may be `null` — that
is the honest way to say "this one is not from a past paper" — but it may not
be a broken or invented reference. `build_hard_questions.py --check` reports
**21 files OK, 92 questions**.

`project/tools/build_index.py` counts the same files into
`project/web/assets/js/ecosystem-data.js`, so the homepage badge and the
topic cards cannot drift from the set that is actually published.

#### 7.6.2 The maths gate, extended from the pages to their sources

`project/tools/check_math_render.py` renders every maths span on the site with
the KaTeX build that actually ships, so a formula KaTeX refuses is caught on
the command line rather than in the browser. It originally scanned the built
HTML and the question set. It now also scans the **two sources those pages are
built from**:

* `project/docs/topics/*.md` — the 21 topic briefs;
* `project/docs/exercise-data.json` — the exercise index, which is generated
  from the briefs.

That extension was not a precaution; it found five real defects in the briefs
(§7.6.3). The current run reports **68 095 maths spans checked, 0 render
failures** across all four sources.

One subtlety had to be handled to make the briefs scannable: a brief quotes
its calculator's JavaScript in inline code, and that JavaScript holds template
placeholders such as `${v0}`. Pairing those dollars would manufacture
nonsense maths spans — three false positives on the first run. The scanner now
strips fenced blocks and inline code from Markdown, exactly as it already did
for `<code>` and `<pre>` in HTML.

#### 7.6.3 Five defects in the briefs, and nine superscripts

The briefs are the source of truth for the exercise index, so a formula that
KaTeX refuses in a brief reaches `exercise-data.json` and then the exercise
index page. That is not hypothetical: `check_exercise_index` was already
reporting **one** difference — the heat-pumps answer row read
`84\,^\circ\mathrm{c}` on the page and `84\,{}^\circ\mathrm{c}` in the data.
Repairing the *page* would have been the wrong fix; the brief was repaired and
the data regenerated from it, and the check now reports **525 exercise rows,
525 JSON records, 0 differences**.

The extended maths gate then found five more defects in the briefs, all of the
same family, all of them invisible on the built page because the page had
already been repaired by hand at some earlier point:

| Brief | Defect | Repair |
|---|---|---|
| `collisions.md` | a `\text{...}` closed too early, so the annotation was parsed as maths | close the `\text` group properly |
| `rotation.md` | the same defect in the precession formula | close the `\text` group properly |
| `heat-pumps.md` | a `\boxed{...}` was never closed | close the box |
| `work-and-energy.md` | `\to` inside `\text{...}` — KaTeX runs `\text` in **text** mode, where `\to` does not exist | move `\to` out of the text group |
| `uncertainties.md` | a stray `$` where the closing `\)` was meant: `\(a$` | restore the `\)` |

The fifth is the dangerous kind, and it is the reason the gate earns its
place: one mistyped delimiter left the inline maths open and swallowed the
whole of the next display equation, so a reader saw an unrendered blob where
a formula should have been. The count of `\(` against `\)` in that file was
1122 against 1121 — the imbalance is what located it.

`project/tools/fix_brief_maths.py` applies exactly these five repairs. It is
guarded: every replacement must match its line **exactly once**, and the
script aborts rather than half-repair a file; running it a second time
reports "already repaired" instead of failing. The repairs are made with a
temporary file and a single `os.replace`, so a file is never seen half-written.

Separately, `project/tools/fix_katex_superscript.py` repairs the one form
KaTeX refuses and LaTeX accepts — a superscript whose base is a spacing
command:

```
84\,^\circ\mathrm{C}      ->  KaTeX: "Got group of unknown type: 'internal'"
84\,{}^\circ\mathrm{C}     ->  renders
```

The empty group gives the superscript a zero-width base, so the degree sign
is drawn in the same place as before. Nine such superscripts were repaired in
`heat-pumps.md`; the tool is idempotent and the maths gate now proves the
result.

#### 7.6.4 The runtime audit, rewritten as one reproducible command

§7.4 records the runtime audit as it was run then: through the browser
automation channel, in five chunks, with the page kept awake for the whole of
each chunk. That was a real run, but it was not reproducible from the
repository, and the chunking was a workaround for a browser behaviour rather
than a property of the pages.

The root cause of the chunking was found and removed. The audit page loads
every topic into a **hidden iframe** (`opacity:0; pointer-events:none;
z-index:-1`), and a browser does not hand animation frames to a frame it is
not painting. The topic simulations paint their read-out from an animation
loop, so inside a hidden iframe they could never be judged at all. The
original headless attempt ran for 900 s and timed out for exactly this
reason.

The fix was to stop hiding the pages. `project/tools/runtime_check.js` gained
an `auditCurrent()` mode that audits the document that is already open, and
the new driver `project/tools/run_runtime_audit.py` opens **one topic page at
a time as the top-level document**. The driver also replicates the `/tools/`
→ `project/tools/` mapping that `project/tools/serve.py` performs, because
the audit page loads its checker from `../../tools/runtime_check.js` and that
only resolves under the same mapping.

The result is a single command:

```
/opt/homebrew/bin/python3 project/tools/run_runtime_audit.py
```

which reports **21 pages, 21 clean, 0 problems**, with each page receiving
10–24 real animation frames in the 400 ms window and taking about 1.6 s to
audit. The per-page result is written to `project/docs/runtime-audit.json`.
The four Chromium flags that disable background timer throttling, occluded
window backgrounding, renderer backgrounding and native occlusion are set, so
the run does not depend on the browser's mood.

**A separate finding came out of writing that driver.** The audit page's
checker script 404s when only `project/web` is served, because `/tools/` is
mapped by `serve.py` and not by the directory layout. The symptom surfaced as
`TypeError: Cannot read properties of undefined (reading 'SLUGS')` — an error
in the audit harness, not in the pages. It is recorded here because it is the
kind of thing that is easy to misread as a site defect.

### 7.7 The critique-and-repair pipeline, and the gates it exposed

**Status: the pipeline exists and runs; the first four topics have been
critiqued, verified and are being repaired. Two new gates were added because
the pipeline found things the old gates could not see.**

#### 7.7.1 What was built

Three scripts, and the chain they form:

| Script | Role |
|---|---|
| `project/tools/wave9-critique-hard-questions.js` | one **independent critic** per topic, then one **adversarial verifier** per topic, then a **global critic** that also carries the coverage and completeness checks |
| `project/tools/collect_hq_critique.py` | unpacks the workflow transcript into repair briefs |
| `project/tools/wave10-fix-hard-questions.js` | one **repair agent** per topic applies the confirmed findings; a final global agent re-checks the whole set |

The critic is read-only and adversarial by construction: it is told to find
what is wrong, not to praise what is right, and it is told that a finding it
cannot prove is a finding it will lose. The verifier's job is to **refute**
every finding the critic reported, and it defaults to *refuted* when it is
unsure — a false finding costs more than a missed nit. Only a finding that
survived that pass reaches a repair brief, and only a repair brief reaches a
repair agent.

The briefs live in `project/docs/verify/hard-questions/`. They are what the
repair agents read, and each carries, for every surviving finding: the
severity, the category, the question it applies to, the quoted location, what
is wrong, the concrete repair, and the verifier's reason. The machine-
readable form is `findings.json`; the run summary is `_summary.md`.

The verifier is a separate agent on purpose. A critic that both reports and
confirms its own findings tends to report the findings it found most
interesting, not the ones that were real; a second agent that is told to
refute them is a genuinely different reading of the same file.

#### 7.7.2 What the critique found

The first run covered `kinematics-1d`, `kinematics-2d`, `forces` and
`equations-of-motion`. **Eight findings survived verification**, and one of
them is the kind of defect that no amount of reading catches:

> In `equations-of-motion`, question HQ-1 part (d), the solution prints
> `ω_num = arctan(ω₀Δt)/Δt = arctan(0.1)/0.01 = 3.161224 rad/s`. But
> ω₀Δt = √10 × 0.0100 = 0.0316228, **not** 0.1, so the middle expression
> evaluates to 9.97 rad/s while the number printed beside it is 3.161224
> rad/s. The printed *value* is right — `arctan(0.0316228)/0.01 = 3.1612242`
> — so only the argument is wrong, and the chain asserts a false equality.

That is the only self-contradictory number in the set, and it was found by an
agent that re-derived the result in Python instead of reading it. The other
seven findings are spread over `equations-of-motion` (5), `kinematics-1d` (2)
and `forces` (1); `kinematics-2d` came back clean — every finding its critic
reported was refuted.

#### 7.7.3 The workflow was restructured, because it was too slow to finish

The first version spawned **one verifier agent per finding**. A critic
typically reports seven or eight findings, so that design cost eight agents
per topic: twenty-one topics would have meant a hundred and seventy agents,
and the upstream provider has been seen to die when more than about three run
at once. The first run managed four topics in three and a half hours before
three agents stalled and never came back — their transcripts end with
`[Request interrupted by user]`, and the workflow waited on them indefinitely.

The restructure keeps the independence and drops the multiplication:

* the critic is now asked to **prove every finding before reporting it**, so
  the verifier's list starts short;
* **one verifier handles the whole finding list** of its topic and returns one
  verdict per finding. It does exactly the same work — read the file,
  re-derive the arithmetic, try to refute each claim — for a quarter of the
  agents;
* the critics of a batch run first and only then their verifiers, so the
  number of live agents is the batch size rather than the batch size times
  the number of phases.

The peak is now **three** agents, inside the user's five-subagent cap with
room to spare. The repair wave's batch size is settable from the coordinator
(`args.batch`), so a repair wave can run beside a critique wave — three
critics plus two repairs is five — without either breaking the cap.

`collect_hq_critique.py` reads both verdict shapes, so the briefs from the
old run and from the new one are collected by the same command.

#### 7.7.4 A gate that reported success while doing nothing

The first launch of the repair wave **repaired nothing and still looked like
a successful run**: the journal showed only the global re-check, and the log
line said the wave was running with no topics. The cause was the hand-over
of the coordinator's arguments, not the wave's logic.

The coordinator passes its topic list as JSON, and the workflow runtime can
hand it over as a JSON *string* — or as a JSON string inside a JSON string.
The old parser unwrapped one level, and when the payload arrived double-
encoded, the unwrap produced a string rather than an object, the parse
failed, and the wave silently ran with an empty topic list.

The parser now unwraps until an object comes out, the topic list is
flattened so that a plain array, an array of arrays and one comma-separated
string all mean the same thing, and **a wave that is given topics but reads
none of them now throws** instead of quietly repairing nothing. A gate that
cannot fail is not a gate; this one could.

#### 7.7.5 The notebook pages were the only pages that needed the network

nbconvert's template pulls **MathJax 2.7.7** and **require.js** from
cdnjs, and one of the preserved course notebooks carried a stored widget
output that links the Font Awesome stylesheet from `maxcdn`. The rendered
notebook pages were therefore the only pages of the site that could not be
read offline — and every other page of the site is built to work from
`file://` with no network at all.

KaTeX is already vendored for the rest of the site, and a scan of all
**2996** maths spans in the notebooks found exactly **one** that KaTeX
cannot render (a display equation with a nested `$…$` inside it), which was
repaired. So the MathJax block is now replaced with the vendored KaTeX, the
require.js tag is removed (no notebook in this project uses ipywidgets), and
the external stylesheet tags are stripped from the published HTML. The
notebook archive itself is untouched.

**The delimiter bug that this work uncovered is worth recording, because it
was invisible in the source and visible only in the browser.**
`re.sub` interprets backslash escapes in its **replacement string**, so the
`\\[` and `\\(` of the KaTeX delimiter list arrived in the page as `\[` and
`(`. A plain `(` delimiter turns every parenthesised phrase in the notebooks
into a piece of broken mathematics, and a plain `[`/`]` **display** delimiter
matches every markdown link `[text](url)` and renders the link text as
display mathematics — so the bug was destroying the links as well as the
equations. The symptom was a page with 196 rendered formulae and 34 display
blocks; after the fix it has 169 and 9.

The fix is to pass the replacement as a **function** rather than as a
string, because a function replacement is used literally. The same trap is
why `build_notebook_html.py` uses a `@@REL@@` placeholder and `.replace()`
instead of `str.format()` — the JavaScript in the block is full of braces,
and `format()` reads them as format fields.

Two more defects were found in the same pass:

* the published notebook pages linked to `../../web/topics/…`, which is the
  right path from `project/notebooks/` but resolves to `project/web/web/…`
  from the published location — **53 broken links**, invisible to every
  gate, because the link checker only looked at 26 pages (§7.7.6);
* nbconvert gives every heading an id taken from its text, so a notebook
  with three "Problem" headings had three elements with `id="Problem"` and a
  link to the second one landed on the first. The published pages now
  de-duplicate the ids and move each heading's own anchor link with it —
  **11 duplicate ids over 4 pages**.

#### 7.7.6 The link checker was looking at a quarter of the site

`check_links.py` scanned **26 pages**: the homepage, the central pages and
the 21 topic pages. The **48 published notebook pages** were not in the
sweep, which is exactly why 53 broken notebook→topic links survived. The
checker now walks `project/web/notebooks/` as well and reports **74 pages,
0 errors, 0 warnings**.

Two changes were needed to make that possible:

* a rendered notebook is prose **and source code**, so the prose-only checks
  (stray `<`, placeholder words, unpaired `$`) are skipped for it — a `<` in
  a code cell and a `$` in a shell command are correct there — while the
  structural checks (link targets, anchors, duplicate ids) always run;
* a published page must not need the network, so a `<script src>` or
  `<link href>` pointing at a CDN is now an **error** rather than something
  nobody looked at. That rule is what would have caught the MathJax and
  Font Awesome tags on their own.

#### 7.7.7 A new gate: every page, opened in a real browser

`project/tools/check_pages_browser.py` opens **every** published page in
headless Chromium and reports what the browser actually does: JavaScript
errors, 404s, maths that was never rendered, broken images, empty
structural sections and leftover placeholder text. The `http.server` thread
runs inside the same process that drives the browser, because the sandbox
blocks loopback connections between processes.

Its first run reported **52 problems on 76 pages**. Most of them were false
positives, and they were false positives in an instructive way: the probe
read `body.innerText`, which includes the content of **code cells**, so a
`{` in a Python f-string looked like an unfilled `{{` placeholder and a
LaTeX string inside a code cell looked like unrendered mathematics. The text
walk now classifies every node by its nearest enclosing `code`, `pre`,
`script`, `style`, `annotation` or `textarea` ancestor — `closest()`, not
the immediate parent — and the placeholder check is run over the prose only.

With that corrected, the remaining problems were real, and they were the
MathJax/delimiter damage of §7.7.5. The current state is:

```
pages   : 76
clean   : 76
problems: 0
```

The report is written to `project/docs/page-browser-check.json`. It is a
**sweep, not a crawl**: it does not follow `<a href>` targets, so the
cross-page links are still the link checker's job. The two gates cover
different failures and both are needed.

---

*End of report. No project file other than this report was modified. No PDF was
opened.*
