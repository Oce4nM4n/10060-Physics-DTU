# Repair brief — generators-motors

Generated from the independent verifier's report (`verify:generators-motors`, verdict FAIL).

**Work through every finding below.** For each one: decide REAL or REJECT, and say why in
your final report. If REAL, apply the fix (or a better one you can defend). If you reject one,
say so explicitly with the evidence — do not silently skip it.

Do NOT edit any file outside the ones named in the ownership section of your task prompt.
Do NOT open any PDF. Read only `project/extracted/text/*.txt`, `project/extracted/notebooks/*.txt`
and the files inside this repository.

## Finding 1 — MAJOR / physics

- **location:** project/web/topics/generators-motors/index.html lines 1895–1901 (P1 guide, "Worked examples — Hard.")
- **problem:** The stated geometry cannot give the stated answer. The text says: "The bar moves at 30° to the field while the field is at 60° to the bar's length. Only the component of v perpendicular to both B and the bar counts: ε = Bℓv sin30° = 0.50×0.40×3.0×0.5 = 0.30 V." The emf is ε = (v×B)·ℓ. With v at 30° to B and ℓ at 60° to B, a sweep over 400 000 randomly generated but consistent 3-D configurations gives |ε|/(vBℓ) ≤ sin30°·sin60° = 0.4330 (maximum, attained when the bar is perpendicular to the plane of v and B) and exactly 0 in the coplanar case; the value sin30° = 0.5 is unreachable (0 configurations reach it, and 0.5 exceeds the maximum 0.4330). The page's own exam-advice two paragraphs above (lines 1882–1885, "Only the perpendicular components of v and of the bar's length count") gives ε = B·(v sin30°)·(ℓ sin60°) = 0.50×(3.0×0.5)×(0.40×0.8660) = 0.2598 V ≈ 0.26 V, so the worked example contradicts the page's own stated method. 0.30 V is 15 % too high.
- **fix:** Replace the "Hard." paragraph with: "**Hard.** The bar moves at 30° to the field while the field is at 60° to the bar's length, so only the components of v and of the bar perpendicular to B count: ε = B·(v sin30°)·(ℓ sin60°) = 0.50×(3.0×0.5)×(0.40×0.8660) = 0.260 V. (If the bar, the velocity and the field are coplanar the emf is exactly zero, because v×B is then perpendicular to the bar — always write ε = (v×B)·ℓ first and then specialise.)"

## Finding 2 — MAJOR / physics

- **location:** project/web/topics/generators-motors/index.html lines 128, 758, 1411; repeated in project/notebooks/Electromagnetism/generators-motors_main.ipynb raw lines 548 and 1024 (cells 11 and 24)
- **problem:** "The emf is a sine 90° ahead of the flux" has the direction backwards: the emf LAGS the flux by 90°. With Φ(t) = BA cos(ωt) the flux peaks at t = 0, while ε(t) = NBAω sin(ωt) peaks at t = T/4, a quarter turn LATER (numpy/phasor convention: a sine has phase −90° against a cosine reference). The page contradicts itself in the same sentence — a signal 90° ahead of the flux would be maximal at the flux maximum, but the clause that follows says "it is zero at the flux maximum and maximal at the zero crossing". The course's own note (project/extracted/text/allSlides_noter_12_generatorer_og_elektromotorer_v10_html.txt:216) states that the voltage is zero at the flux maximum and largest "en kvart omgang senere" (a quarter turn later). The page's own simulation 2 plots Φ = BA cos θ (line 4300) and ε = ε₀ sin θ (line 4458), so the figure contradicts the prose. The main notebook prints "phase of the emf relative to the flux = -89.9 deg (a sine, i.e. +90 deg ahead of the cosine flux)" — the printed value and the interpretation disagree with each other as well.
- **fix:** At line 128 write "— a sine, $90^\circ$ **behind** the flux."; at line 758 write "**Interpretation.** The emf is a sine $90^\circ$ **behind** the flux: it is zero at the flux maximum and maximal a quarter turn later, at the downward zero crossing of the flux."; at line 1411 write "The emf is a **sine**, $90^\circ$ **behind** the flux: zero at the flux maximum, maximal at the flux zero crossing a quarter turn later."; in main notebook raw line 548 write "# the phase: the emf is a sine 90 degrees behind the flux" and at raw line 1024 write "the emf is a sine **90 degrees behind it**".

## Finding 3 — MAJOR / physics

- **location:** project/notebooks/Electromagnetism/generators-motors_exercises.ipynb raw line 307 (cell 8, the TRN-10 print)
- **problem:** Cell 8 prints: "the field into the screen must grow: dB/dt = -2.99 T/s, and the induced field is clockwise". An into-screen field that grows induces an OUT-of-screen field and an ANTICLOCKWISE current (right thumb out of the paper, curled fingers against the clock). The course's own note says exactly this: "For at modvirke stigningen skal strømmens felt derfor pege ud af papiret inde i ringen ... De krummede fingre peger så mod uret. Det er strømretningen." (project/extracted/text/allSlides_noter_12_generatorer_og_elektromotorer_v10_html.txt:50). The page itself gets the same case right: index.html line 2035 says clockwise only for a growing OUTWARD flux, and the induced-E calculator warning (line 3803) says "with dB/dt < 0 it is **anticlockwise**". The opposite case in the same notebook (cell 10, OPS-29.24, field into the page decreasing → clockwise) is correct.
- **fix:** Replace raw line 307 with: `      f"dB/dt = {-rate_trn10:.3f} T/s, so the induced field is out of the screen and the current is anticlockwise")`

## Finding 4 — MINOR / content

- **location:** project/web/topics/generators-motors/index.html line 1628 (#formulas, the DC-motor efficiency worked example)
- **problem:** The parenthetical claims "the $26.1\,\%$ is the course's own printed figure". No such figure exists in the course materials: grepping every file under project/extracted/text for "26,1" and "26.1" returns nothing relevant (only an unrelated thermodynamics file), the motor numbers (12 V, 1 Ω, N = 200, B = 0.25 T, A = 2.0×10⁻³ m²) appear nowhere in the corpus, and the page's own P7 solution says "worked example — weekly sheet Exercise 3; the official answers are qualitative". The provenance claim is false.
- **fix:** Replace "the $26.1\,\%$ is the course's own printed figure and the value you get from the three-digit numbers above" with "the $26.1\,\%$ is the value you get from the three-digit numbers above".

## Finding 5 — MINOR / numerics

- **location:** project/web/topics/generators-motors/index.html lines 1625–1626 and 2229 (P7 "Worked examples — Standard")
- **problem:** The prose states "η = 27.8/(12.0 × 8.86) = 26.1 %" and "27.8 + 78.5 = 106 W = 12.0 × 8.86". From the page's own numbers, 27.8/106.32 = 26.147 % and 27.8 + 78.5 = 106.3 W; the page's own dc-motor-back-emf calculator returns η = 26.17 % and "VI = 106.3 W" (harness output). So the 3-significant-figure efficiency is 26.2 % (or 26.17 % unrounded) and the power check reads 106.3 W, not 106 W. The prose and the calculator disagree at the third digit.
- **fix:** Write "η = 27.8/(12.0 × 8.86) = 26.2\,\%" (or keep 26.1 % only if the parenthetical at line 1628 is rewritten to say it is a 4-digit-rounding artefact of the three-digit numbers) and change "27.8 + 78.5 = 106 W = 12.0 × 8.86" to "27.8 + 78.5 = 106.3 W = 12.0 × 8.86".

## Finding 6 — MINOR / numerics

- **location:** project/web/topics/generators-motors/index.html lines 2110–2111 (P5 "Worked examples — Basic")
- **problem:** "ω = 12.6 rad/s and ε₀ = 100×0.20×0.010×12.6 = 2.51 V" — the substitution as printed gives 2.52 V, not 2.51 V. The correct 3-significant-figure value is ε₀ = 100×0.20×0.010×2π(2.0) = 2.5133 V = 2.51 V; the error is caused by rounding ω to 12.6 before multiplying.
- **fix:** Write "ω = 2π×2.0 = 12.57 rad/s and ε₀ = 100×0.20×0.010×12.57 = 2.51 V".

## Finding 7 — MINOR / numerics

- **location:** project/web/topics/generators-motors/index.html lines 2168–2169 (P6 "Worked examples — Standard")
- **problem:** "τ_mean ω = 7.85×10⁻³ × 31.4 = 0.2465 W against the lamp's mean power ε₀²/(2R₀) = 9.8696/40 = 0.2465 W" — 9.8696/40 = 0.24674 W, not 0.2465 W. The value 9.8696 is π²·10⁻¹·100 = (3.1416)², i.e. ε₀ computed with ω = 2π·5 = 31.416, while the torque route in the same sentence uses the rounded ω = 31.4 (ε₀ = 3.14, ε₀² = 9.8596, 9.8596/40 = 0.24649 ≈ 0.2465 W). The two routes are being mixed at the 4th digit.
- **fix:** Either write "ε₀²/(2R₀) = 3.14²/40 = 9.8596/40 = 0.2465 W" (consistent with ω = 31.4 used in the same sentence), or use unrounded ω = 31.416 throughout and give both routes as 0.2467 W.

## Finding 8 — MINOR / content

- **location:** project/notebooks/Electromagnetism/generators-motors_main.ipynb raw line 1054 (cell 24, "The bicycle light")
- **problem:** "the emf grows linearly with the speed, so riding at 9 km/h instead of 18 km/h halves the voltage (the sheet's 4.2 V against 8.7 V)". The sheet's 4.2 V is NOT the 9 km/h value: the source (project/extracted/text/fallContent_Exercises_EM_week6_w_solutions_pdf.txt:333) reads "If z = 5 mm, then ε ~ 4.2 V, which is less than half of the value achieved for z = 2.5 mm" — it is the larger magnet-to-coil gap, at 18 km/h. The notebook's own cell 11 computes 4.32 V for 9 km/h at z = 2.5 mm. The stated physics (halving the speed halves the emf) is right; the parenthetical mis-attributes the source number.
- **fix:** Replace the parenthetical with "(the sheet's 8.7 V at z = 2.5 mm; the single coil at 9 km/h gives 4.32 V, and the sheet's own 4.2 V belongs to z = 5 mm at 18 km/h)".

## Finding 9 — MINOR / physics

- **location:** project/notebooks/Electromagnetism/generators-motors_exercises.ipynb raw lines 522–524 (cell 17, section 8, item 4)
- **problem:** "Set N_light = 2000: the emf doubles and the winding becomes twice as long, so the resistance also doubles; the LED current through a fixed resistance stays the same." The current does not stay the same. With the notebook's own inputs (N = 1000 → 2000, d_coil = 0.010 m, B = 0.22 T, v = 5.0 m/s, d_magnet = 0.010 m, ρ = 1.68×10⁻⁸ Ω·m, two 2.5 V LEDs, I_LED = 0.020 A) and the same 60.8 µm wire: ε_MAX = 17.279 V, R = 363.9 Ω, I = (17.279 − 5.0)/363.9 = 0.0337 A = 33.7 mA, not 20.0 mA. The claim also contradicts the website's own correct P8 "Hard" example, where the doubled emf is matched by a thinner wire (33 µm) that restores exactly 20 mA.
- **fix:** Replace item 4 with: "4. **Change the number of turns of the light.** Set `N_light = 2000`: the emf doubles to 17.28 V and the winding becomes twice as long, so the resistance also doubles to 363.9 Ω; with the same wire the LED current therefore rises from 20.0 mA to 33.7 mA, and to keep 20 mA you must thin the wire to 46.8 µm."

## Finding 10 — MINOR / simulation

- **location:** project/web/topics/generators-motors/index.html lines 4828–4836 (simulation 3, the eddy-current tube)
- **problem:** The closed-form overlay uses the global clock instead of the time since the last landing: `const ana = (p.k > 0) ? vt * (1 - Math.exp(-(p.k / M) * t)) : G * t;` while the integration resets the magnet at `if (yCu >= p.h) { tFallCu = t - tFallCuStart; tFallCuStart = t; yCu = 0; vCu = 0; vsamp = []; }`. After the first landing the green dashed "closed form mg/k (1−e^{−kt/m})" curve restarts at a non-zero speed while the numerical copper curve restarts at 0, so the analytic comparison is wrong from the second fall onwards; the plastic-tube free fall has the same defect (G·t instead of G·(t − tFallPlStart)). Additionally `vsamp = []` on a copper landing wipes the plastic tube's sample history as well.
- **fix:** Use the elapsed time since the last landing: `const tCu = t - tFallCuStart; const tPl = t - tFallPlStart; const ana = (p.k > 0) ? vt * (1 - Math.exp(-(p.k / M) * tCu)) : G * tPl;` and keep the two tubes' sample buffers separate (or clear only the copper samples on a copper landing).

## Finding 11 — MINOR / content

- **location:** project/web/topics/generators-motors/index.html line 69 (page-head badge) vs lines 178–237 (the exam callout and the six-row table)
- **problem:** The badge a student reads first says "Exams: no question found in the 8 graded past papers", while 100 lines below the same page counts six induction questions in three of those eight papers and tabulates them. The badge is machine-generated by project/tools/apply_exam_badges.py from project/docs/exam-coverage.json, where generators-motors gradedTotal = 0 (the six questions are tagged electromagnetic-induction / magnetic-fields-forces), and the page explains the tagging difference in prose — but a reader sees "no question" and then a table of six questions.
- **fix:** Make the badge slug-explicit, e.g. "Exams: no question tagged 'generators-motors' — 6 induction questions in 3 of the 8 graded papers (see below)", or have apply_exam_badges.py count the related slugs for this topic.

## Finding 12 — NIT / notebook

- **location:** project/notebooks/Electromagnetism/generators-motors_main.ipynb raw line 549 (cell 11)
- **problem:** `phase_numeric = np.angle(np.fft.fft(emf_exact[:n_per_period // 2])[1], deg=True)` indexes bin 1 of a 2001-sample/2 s window (emf_exact is built on t_gen, so the slice takes the whole array), i.e. the 0.5 Hz leakage bin, not the 5 Hz fundamental, which sits at bin 10 (phase −89.10°). The printed "−89.9 deg" is therefore not the fundamental's phase (it happens to land near −90° by leakage), and n_per_period = 200001 is never used to build the array being transformed.
- **fix:** Build the segment explicitly and index the fundamental, e.g. `seg = emf_exact[:int(round(f_gen / dt)) + 1]; k0 = int(round(f_gen * len(seg) / (1.0 / dt))); phase_numeric = np.angle(np.fft.rfft(seg)[k0], deg=True)` (with dt = 0.001 and len(seg) = 2001 this gives k0 = 10, phase −89.10°), and pair it with the direction correction of the phase finding above.

## Finding 13 — NIT / content

- **location:** project/web/topics/generators-motors/index.html lines 2052 and 3392 (prose) and line 4758 (simulation readout); the only g on the page is line 3904
- **problem:** The free-fall comparison "free fall would take 0.59 s" (prose, twice) and the readout "analytic 0.5887 s (free fall √(2h/g))" never state which g is used; CONVENTIONS.md requires stating the value used. The only occurrence of g on the whole page is the JavaScript constant `const G = 9.81;   // m/s^2 — the course value` (line 3904), which is invisible to the reader. (The number itself is robust: √(2·1.7/9.81) = 0.5887 s and √(2·1.7/9.82) = 0.5885 s.)
- **fix:** Write "free fall would take 0.59 s (g = 9.81 m/s²)" at lines 2052 and 3392, and change the readout to "analytic 0.5887 s   (free fall √(2h/g), g = 9.81 m/s²)".


### Cards without a status label (1 of 25)

* card 15 — `$$\mu = NIA,\qquad \boldsymbol{\tau} = \boldsymbol{\mu}\times\mathbf{B}, \qquad |\tau| = NIAB\,|\sin\theta|$$`

## Status-label gaps (contract: `project/docs/CONVENTIONS.md` §5)

`project/tools/check_status_labels.py --slug <slug>` reports the equation
cards below as carrying **no** status classification. Every equation must be
identifiable as one of: a fundamental law, a derived formula under stated
assumptions, an approximation valid only in a regime, a mathematical identity
used in a derivation, or a definition.

For each card: read the topic brief `project/docs/topics/<slug>.md` (its
equation catalogue names the status of every equation), then insert
`<p><strong>Status:</strong> LABEL (reason).</p>` as the **FIRST child** of
the card's `<div class="f-meta">` block.

* Never re-label a card that already has a status.
* Use the label wording the brief uses for that equation. The dialects in use
  are, for example, `\textbf{FUNDAMENTAL LAW}`, `**FUNDAMENTAL LAW**`,
  `[\text{DEFINITION}]`, `[\text{DEFINITION / DERIVED FORMULA UNDER ASSUMPTIONS}]`,
  `\text{[FUNDAMENTAL LAW: ...]}` and a table column reading
  `— (fundamental law)` / `— (definition)` / `— (mathematical identity)` /
  `— (empirical law)`. Match the dialect of THIS brief, not another topic's.
* Verify with
  `cd /Users/ayushman/02-Resources/Physics && .venv/bin/python -I project/tools/check_status_labels.py --slug <slug>`
  and report the final `gaps` count (it must be 0).
