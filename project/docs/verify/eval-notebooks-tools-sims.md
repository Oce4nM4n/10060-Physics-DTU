# Evaluation: notebooks, tools, calculators & simulations

All four interactive domains of the DTU 10060 Physics static site were evaluated read-only against their published contracts (CONVENTIONS.md §6 calculator, §7 simulation, §8 notebook; physics.js constants). No files were modified during this evaluation.

## Notebooks — project/web/notebooks/

48 `.ipynb` pages are present on disk, and every one was built to HTML (notebook-html-report.json: 48 results, all PASS).

**PASS/FAIL summary (from notebook-test-report.json):** 29 notebooks executed, 29 PASS, 0 failing, 0 errors. The executed set is the chapter notebooks (the 29 `project/notebooks/<Topic>/<slug>_main.ipynb` plus companion worked-exercise notebooks). Every executed notebook ran headlessly with no uncaught error, which is the harness's confirmation that the self-check section prints a clean PASS/FAIL summary.

**Structure (from notebook-structure-report.json):** 29 notebooks checked, 0 errors, 0 warnings. Each has all nine sections in order (title/introduction → theory → imports/config → USER INPUTS → calculations/solution → visualisations → interpretation → additional experiments → exercise applications), a USER INPUTS block near the top, and `matplotlib.use("Agg")` before `pyplot`.

- [clean] Notebooks in scope: all nine sections, USER INPUTS block, Agg backend, and self-check PASS/FAIL confirmed; no notebook fails the test report and no structural violations were recorded.
- [medium] Coverage gap: the 19 "Course Originals" notebooks under `project/web/notebooks/Course Originals/` (e.g. `mynotebook.ipynb`, `new.ipynb`, `exam.ipynb`, `Work-and-Energy.ipynb`) are built to HTML but are **not** covered by notebook-test-report.json or notebook-structure-report.json, so their nine-section contract, USER INPUTS placement, Agg backend, and self-check PASS/FAIL were not validated. They are legacy/original uploads outside the `<slug>_main.ipynb` chapter-notebook convention; either bring them into scope or explicitly exclude them from the contract.

## Tools — project/web/tools/index.html

- [clean] Exactly 81 `<tr class="fn-row">` records are present, and every record carries both `fn-name` and `fn-sig`. No row is missing either field.

## Calculators — topic pages (21 topics, 119 `calc-*` sections)

`node project/tools/calc_harness.js <topic>/index.html` was run for every topic. Exit code 0 = all captured calculators solved cleanly with finite, non-empty results and rejected the deliberate invalid-input probe (validation present in every `solve()`). Exit code 1 = failure.

Per-topic `calc_harness.js` exit codes (calculators exercised / failed):

| Topic | Exit | Calculators |
|---|---:|---:|
| collisions | 0 | 5 / 0 |
| electric-charges-fields | 0 | 6 / 0 |
| electric-potential-currents | **1** | 0 / 0 (capture broken — see below) |
| electromagnetic-induction | 0 | 5 / 0 |
| energy-conservation | 0 | 5 / 0 |
| equations-of-motion | 0 | 6 / 0 |
| forces | 0 | 6 / 0 |
| generators-motors | 0 | 5 / 0 |
| gravitation | 0 | 5 / 0 |
| harmonic-motion | 0 | 5 / 0 |
| heat-pumps | 0 | 6 / 0 |
| kinematics-1d | 0 | 6 / 0 |
| kinematics-2d | 0 | 6 / 0 |
| magnetic-fields-forces | 0 | 5 / 0 |
| potential-energy | 0 | 5 / 0 |
| rotation | 0 | 5 / 0 |
| sources-magnetic-field | 0 | 5 / 0 |
| sustainability-flywheels | 0 | 6 / 0 |
| thermodynamics | 0 | 6 / 0 |
| uncertainties | 0 | 5 / 0 |
| work-and-energy | 0 | 5 / 0 |

- [clean] 20 of 21 topics exit 0: 108 calculators exercised, 0 solve failures, 0 calculators that accepted the deliberately invalid input (every `solve()` validates first, per CONVENTIONS §6).
- [high] **electric-potential-currents: exit 1.** The page's inline script block 0 throws `Invalid or unexpected token`, so `Phys.calculator` is never called and **0 of its 6 `calc-*` sections are captured or exercised** (`calc-point-charge-potential`, `calc-ohm-resistance`, `calc-joule-power`, `calc-field-from-potential`, `calc-drift-velocity`, plus `calc-hvdc-line-loss`). Fix the inline-script syntax error so the calculator specs register and render; then re-run the harness.

**Physics-constant note (§9):** `physics.js` declares the course standard `g = 9.81` (plus `g_exact = 9.80665`). Of 38 calculator `g` fields, 27 default to 9.81 and 11 default to 9.82 (forces ×6, equations-of-motion ×1, rotation ×1, uncertainties ×1, work-and-energy ×2). Those 9.82 defaults appear on pages that analyse official exam problems stating 9.82, and `g` is always an editable input, but not every 9.82 default carries an inline statement of its source problem. [low] Recommend adding an explicit "this problem states g = 9.82" note beside each 9.82 default so the course standard is never ambiguous.

## Simulations — topic pages (21 topics)

63 `<div class="sim">` elements in total (exactly 3 per topic × 21 topics).

- [clean] Every simulation has an `id`, a `sim-head`, a `sim-readout`, and a `sim-legend`. 0 structural violations.
- Physics constants: simulations draw on `physics.js`, whose course standard is `g = 9.81 m/s²`; no simulation hard-codes a conflicting `g`.

## Anchor resolution — Check 5

`link-check-report.json`: 74 pages checked, 0 errors, 0 warnings (all links/anchors resolve).

An independent same-page fragment-anchor check (`href="#..."` must match an `id="..."` on the page) confirms all topics are clean **except** `electric-potential-currents`, whose 5 `calc-*` anchor references (`calc-point-charge-potential`, `calc-ohm-resistance`, `calc-joule-power`, `calc-field-from-potential`, `calc-drift-velocity`) never resolve because the page's throwing inline script never creates those calculator nodes. This is the same root defect as the calculator failure above and is fixed by fixing the inline-script syntax error. (On the other 20 topics, calculator/simulation ids are added at runtime by working scripts and resolve correctly.)

## Global defects

1. [high] `project/web/topics/electric-potential-currents/index.html` — inline script block 0 throws `Invalid or unexpected token`. Consequences: 6 calculators are untestable/unrendered, 5 `calc-*` anchors are broken, and `calc_harness.js` exits 1. Fix the syntax error, then re-run `calc_harness.js` for that topic.
2. [medium] `project/web/notebooks/Course Originals/` — 19 notebooks are HTML-built but outside the executed/structure-validated scope (no nine-section / USER INPUTS / Agg / self-check PASS-FAIL evidence). Bring into scope or explicitly exclude.
3. [low] 11 calculator `g` fields default to 9.82 instead of the 9.81 course standard without an inline source-problem statement; `g` remains an editable input in every case.

## Metrics

- Notebook pages: 48 present; 48 HTML-built (all PASS); 29 executed (29 PASS, 0 failing); 29 structure-checked (0 violations); 19 Course Originals out of test/structure scope.
- Tools records: 81 `.fn-row`, all with `fn-name` + `fn-sig` (0 missing).
- Calculators: 119 `calc-*` sections; 108 exercised by `calc_harness.js` across 20 topics (0 failures, 0 validation-gap probes accepted); 1 topic (`electric-potential-currents`) exit 1 with 0 captured.
- Simulations: 63, all with `id` + `sim-head` + `sim-readout` + `sim-legend` (0 violations).
- Anchor resolution: link-check-report 74 pages / 0 errors; independent check clean except 5 broken `calc-*` anchors on `electric-potential-currents`.
- Files modified: none.

No files were modified.
