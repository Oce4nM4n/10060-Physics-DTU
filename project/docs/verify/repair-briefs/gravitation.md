# Repair brief — gravitation

Generated from the independent verifier's report (`verify:gravitation`, verdict FAIL).

**Work through every finding below.** For each one: decide REAL or REJECT, and say why in
your final report. If REAL, apply the fix (or a better one you can defend). If you reject one,
say so explicitly with the evidence — do not silently skip it.

Do NOT edit any file outside the ones named in the ownership section of your task prompt.
Do NOT open any PDF. Read only `project/extracted/text/*.txt`, `project/extracted/notebooks/*.txt`
and the files inside this repository.

## Finding 1 — MAJOR / physics

- **location:** project/web/topics/gravitation/index.html line 445 (Derivation 4.1, theory 2.1), contradicting lines 150, 427-428 and 1264
- **problem:** Derivation 4.1 step 3 reads "Combine: $\vec F_{1\to2} = F\hat r = \dfrac{Gm_1m_2}{r^2}\cdot\dfrac{\vec r_2-\vec r_1}{r} = \dfrac{Gm_1m_2(\vec r_2-\vec r_1)}{r^3}$", i.e. the force on body 1 (it points from 1 towards 2, as the "Start from" sentence says) is labelled F_{1\to2}. The boxed FUNDAMENTAL LAW immediately above it (line 427), the overview table (line 150), formulas F1 (line 1264) and CALC-1's equation string (line 4286) all use the opposite sign: $\vec F_{1\to2} = -G\frac{m_1m_2}{r^3}(\vec r_2-\vec r_1)$. Only one of the two can be right: +G m1 m2 (r2-r1)/r^3 is the force ON body 1, i.e. F_{2->1}. The boxed law is the correct one - it is the standard source-to-field-point convention and matches the course source (E26 deck slide 8: "Fg = -G (mM/r^2) r-hat, where r-hat is the direction vector from M to m") as well as the page's own Derivation 4.1 step 4 and the Lecture-6 deck slide 4 diagram ("Force on m2 by m1" / "Force on m1 by m2"). So a student who follows the derivation gets the opposite sign from the law the page tells them to quote.
- **fix:** Keep the boxed law and fix the derivation. In step 3 replace "$\vec F_{1\to2} = F\hat r = \dfrac{Gm_1m_2}{r^2}\cdot\dfrac{\vec r_2-\vec r_1}{r} = \dfrac{Gm_1m_2(\vec r_2-\vec r_1)}{r^3}$" with "$\vec F_{2\to1} = F\hat r = \dfrac{Gm_1m_2}{r^2}\cdot\dfrac{\vec r_2-\vec r_1}{r} = \dfrac{Gm_1m_2(\vec r_2-\vec r_1)}{r^3}$, hence by Newton's third law $\vec F_{1\to2} = -\dfrac{Gm_1m_2(\vec r_2-\vec r_1)}{r^3}$, which is the boxed law." (and in the "Start from" sentence replace "The force on body 1 must point towards body 2" with "The force on body 1 must point towards body 2 and the force on body 2 must point back towards body 1").

## Finding 2 — MAJOR / simulation

- **location:** project/web/topics/gravitation/index.html lines 4699-4719 (makePlot) called at 5140, 5426, 5682; plus project/web/assets/js/physics.js lines 488-495 and 588-589 (canvasStage resize) and index.html line 5560
- **problem:** Four of the six simulation canvases render permanently blank. Measured in the browser on a fresh load of http://127.0.0.1:8899/topics/gravitation/index.html (non-transparent pixel count via getImageData): sim1-graph = 0, sim2-graph = 0, sim3-canvas = 0, sim3-graph = 0, while sim1-canvas = 153 437 and sim2-canvas = 149 153. Mechanism: makePlot() (line 4699) assigns canvas.width/canvas.height inside resize(), which resets the bitmap, and it is called from INSIDE the rAF draw callback (lines 5140/5426/5682) and registers a NEW ResizeObserver on every call. Each observer's initial callback then fires after the frame and calls resize() again, wiping the panels that were just drawn: instrumenting HTMLCanvasElement.prototype.width recorded 252 width reassignments on sim1-graph and 252 on sim2-graph over 126 frames, with the graph canvases still 0 pixels. The observers also accumulate without bound (one new observer per frame per simulation). SIM-3 is worse: it has no rAF loop at all, its canvas is drawn once at init and its ResizeObserver wipes it (stack trace captured: "at resize (physics.js:492) at Object.canvasStage (physics.js:589) at draw (index.html:5560)"); after a slider input the canvas does paint (844 095 px) but is blank again one frame later. Consequence: both SIM-1/SIM-2 graphs and the whole of SIM-3 (the tide picture the page describes in detail) are never visible.
- **fix:** Do not resize a canvas that is being drawn every frame. In makePlot() (index.html 4699-4719) create the ResizeObserver once and hoist it out of the per-frame path, e.g. build the plot helper once per canvas at start-up instead of calling makePlot() inside the draw callback, and inside resize() only assign canvas.width/canvas.height when the computed size actually changed (if (canvas.width !== Math.round(W*dpr)) { canvas.width = ...; canvas.height = ...; }). Same guard in physics.js canvasStage resize() (lines 488-495): "if (canvas.width !== Math.round(W * dpr)) { canvas.width = Math.round(W*dpr); canvas.height = Math.round(H*dpr); } ctx.setTransform(dpr,0,0,dpr,0,0);". For SIM-3 (index.html 5560) create the canvasStage once outside draw() and reuse it, instead of calling Phys.canvasStage(canvas, ...) on every draw, so a new ResizeObserver is not registered per redraw; and repaint sim3-canvas in a rAF loop (or on the ResizeObserver callback) so it is not left blank.

## Finding 3 — MAJOR / html

- **location:** project/web/topics/gravitation/index.html line 798 (theory Derivation 4.5), lines 3274-3275 (exercises E1), line 3319 (exercises E1 note), line 3691 (exercises E9)
- **problem:** Four inline KaTeX expressions use \sqrt{...} around a product that ends in "\times 10^n", so the radical covers the whole product and the rendered radicand is 10^6 times too large - contradicting the value printed on the same line. Rendered radicands (computed with the vendored KaTeX): line 798 \sqrt{2\times3.982\times10^{14}/6.37\times10^6} renders as sqrt(1.2504e20) = 1.118e10, not 1.118e4 m/s; line 3274 \sqrt{6.67\times10^{-11}\times 5.97\times10^{24}/6.78387\times10^6} renders as sqrt(5.8697e19) = 7.661e9, not 7661.46 m/s; line 3319 \sqrt{3.982\times10^{14}/6.79763\times10^6} renders as 7.654e9, not 7654 m/s; line 3691 \sqrt{6.67\times10^{-11}\times1.5\times10^{15}/6\times10^8} renders as 1.291e6, not 1.29e-2 m/s. KaTeX reports no error for these, so the corruption is silent.
- **fix:** Bracket the intended radicand explicitly. Line 798: \sqrt{2\times3.982\times10^{14}/(6.37\times10^6)} = \sqrt{1.2504\times10^{8}} = 1.118\times10^{4}\ \mathrm{m/s}. Line 3274: \sqrt{(6.67\times10^{-11}\times 5.97\times10^{24})/(6.78387\times10^6)} = \sqrt{5.8697\times10^{7}}. Line 3319: \sqrt{3.982\times10^{14}/(6.79763\times10^6)}. Line 3691: \sqrt{(6.67\times10^{-11}\times1.5\times10^{15})/(6\times10^8)}. (The same pattern is correct elsewhere on the page, e.g. lines 2172, 2550, 2582, 1890, 3992, where \frac or explicit parentheses are used.)

## Finding 4 — MAJOR / content

- **location:** project/web/topics/gravitation/index.html line 316 (overview, "Exam traps actually seen in the papers"), line 2391 (problems PC9 exam advice), line 2623 (exam-training 2025 Q10 box)
- **problem:** All three places state that omitting the 86400 (days-to-seconds) factor "changes the orbital radius by a factor of about 440". Since r = (GMT^2/4pi^2)^(1/3), a factor 86400 error in T gives a factor 86400^(2/3) = 1954.4 error in r, not 440 - the stated factor is wrong by 4.4x, so a student who uses it to sanity-check their answer would accept a wrong result.
- **fix:** Replace "a factor of about 440" with "a factor of about 1950 (86400^(2/3))" in all three places (lines 316, 2391, 2623).

## Finding 5 — MAJOR / physics

- **location:** project/web/topics/gravitation/index.html line 1929 (formulas F17, conic form, worked example)
- **problem:** The worked example states "$b = a\sqrt{1-e^2} = 2.216\times10^7$ m" for r_p = 2R_earth and r_a = 6R_earth, giving a = 4R_earth = 2.548e7 m and e = 0.5 on the same line. The stated substitution yields b = 2.548e7 x sqrt(1 - 0.25) = 2.20663e7 m, i.e. 2.207e7 m, not 2.216e7 m. The final number does not follow from the page's own substitution.
- **fix:** Change "$b = a\sqrt{1-e^2} = 2.216\times10^7$ m" to "$b = a\sqrt{1-e^2} = 2.548\times10^7\times\sqrt{0.75} = 2.207\times10^7$ m".

## Finding 6 — MAJOR / simulation

- **location:** project/web/topics/gravitation/index.html lines 5551-5558 (drawn, viewR, bound), 5582-5595 (rx/rxE ellipse) and the SIM-3 "Interpretation" bullet at ~line 579
- **problem:** The exaggerated tidal bulge is drawn far outside the visible area. With the defaults (Moon, d = 60.3 R_earth, l = 2 R_earth, exaggeration 40): stretch = dgExact/g0Earth = 2.245e-7, drawn = stretch x 40 x 1e6 = 8.98 R_earth of extra radius, so the ellipse is centred with semi-major axis |X(1 + 8.98) - X(0)| while the stage's x-range is only xMin = -bound, xMax = bound with bound = viewR x 1.15 = 3.2 x 1.15 = 3.68 R_earth. The elongation is therefore clipped by the canvas edge and the tidal deformation the page says you can see ("the bulge on the near side is slightly stronger than the bulge on the far side and it sits slightly ahead of the perturber") is not visible. In addition the body is drawn as ONE symmetric ellipse centred on the Earth (ctx.ellipse replaced by a sampled polyline with rxE = max(rx,3), ryE = max(ry,3)), so the near-side/far-side asymmetry the text describes is not drawn at all.
- **fix:** Either scale the drawing so the bulge fits, e.g. compute bound from the drawn size ("const bound = Math.max(viewR * 1.15, (s.ell / 2 + drawn) * 1.15);") or cap the exaggeration so that s.ell/2 + drawn stays inside the view (e.g. drawn = Math.min(drawn, viewR * 0.6)); and draw two separate offsets (near-side radius r + dU/g, far-side radius r - dU/g) instead of one symmetric ellipse, so that the claimed near/far bulge asymmetry is actually shown. The "Interpretation" text must then match what is drawn.

## Finding 7 — MAJOR / simulation

- **location:** project/web/topics/gravitation/index.html line 5652 (dgLen) and 5654-5655 (the arrow and its label)
- **problem:** The orange arrow labelled "dg (exaggerated)" has a constant length and does not respond to any of SIM-3's parameters: "const dgLen = Math.max(24, Math.min(70, 70 * Math.abs(dgExact / (dgExact || 1))));" evaluates to 70 whenever dgExact != 0 (the fraction dgExact/dgExact is identically 1), and to 24 only when dgExact is exactly 0. Changing the perturber (Moon/Sun), the distance d or the body diameter l leaves the arrow exactly 70 px long, so the one element that is supposed to show the size of the tide carries no information - directly contradicting the page's own statement in the SIM-3 model assumptions that "the visual exaggeration factor is printed on the canvas at all times, so the drawn bulge is never mistaken for the physics".
- **fix:** Make the arrow length proportional to the actual difference, e.g. "const dgLen = Math.max(24, Math.min(70, 700 * Math.abs(dgExact) / Math.abs(gNear.g)));" (at the defaults dgExact/g_near = 0.0645 -> 45 px), or, if a fixed-size schematic arrow is intended, label it as such and stop presenting it as a scaled dg.

## Finding 8 — MINOR / numerics

- **location:** project/web/topics/gravitation/index.html line 1381 (formulas F4, field strength worked example)
- **problem:** The worked example computes g = 9.81(6.37/6.77)^2 = 8.685 m/s^2 for Earth at 400 km and states "i.e. 88.6 % of the surface value". 8.685014/9.81 = 88.532 %, so the stated percentage is wrong in the third digit.
- **fix:** Change "i.e. 88.6 % of the surface value" to "i.e. 88.5 % of the surface value".

## Finding 9 — MINOR / numerics

- **location:** project/web/topics/gravitation/index.html line 1451 (formulas F5, apparent weight worked example)
- **problem:** The Venus lift example states "N = 130(8.87+1.5) = 1349\ \mathrm{N}". The arithmetic gives 130 x 10.37 = 1348.1 N, which to 3 significant figures is 1348 N, not 1349 N.
- **fix:** Change "$N = 130(8.87+1.5) = 1349\ \mathrm{N}$" to "$N = 130(8.87+1.5) = 1348\ \mathrm{N}$".

## Finding 10 — MINOR / numerics

- **location:** project/web/topics/gravitation/index.html line 1856 (formulas, Kepler III worked example)
- **problem:** The Moon example says the inverted Kepler-III result r = 3.83e8 m "reproduces the lunar distance to within 0.3 %". The page's own substitution ((3.982e14)(2.3604e6)^2/(4pi^2))^(1/3) = 3.83034e8 m differs from the quoted 3.844e8 m by 0.355 %, which is not "within 0.3 %".
- **fix:** Change "reproduces the lunar distance to within 0.3 %" to "reproduces the lunar distance to within 0.36 %" (or state "to within 0.4 %").

## Finding 11 — MINOR / content

- **location:** project/web/topics/gravitation/index.html lines 551, 580 and 1454 vs line 3281 (exercise E1 guide)
- **problem:** The page quotes the ISS field as "89 % of its surface value" (line 551), "about 89 % of the surface value" (line 580) and "The ISS field is 89 % of the surface value" (line 1454), but its own E1 guide (line 3281) says "$88.2\%$ of the surface value $g_0 = 9.81$ m/s^2" for the same ISS altitude (h = 413.87 km gives g = 8.6526 m/s^2, 88.20 % of 9.81). The page therefore contradicts itself on the same number; note that 89 % is what the official note prints ("Det er 89 % af overfladevaerdien"), so the fix should keep the quoted source value but make the two statements consistent.
- **fix:** Use one value on the page: change lines 551, 580 and 1454 to "88 % of its surface value" (matching line 3281 and the exact 88.2 %), or keep "89 %" and add "(the course note's value; 88.2 % with the numbers above)".

## Finding 12 — MINOR / physics

- **location:** project/web/topics/gravitation/index.html lines 3555-3557 (exercise E6, step 5 "Verify")
- **problem:** E6 concludes "the impact speed equals the launch speed, as it must for a symmetric up-and-down trajectory that starts and ends at the same radius". This is false and contradicts the page's own steps 1 and 4: the launch speed is v = sqrt(GM/(2R)) = 5590.7 m/s, while the impact speed is sqrt(GM/R) = 7906.4 m/s (the launch is radial, so there is no tangential speed to be regained; energy, not speed, is what returns). The official answer quoted on the same page (h = R, v_impact = 7.91 km/s) is correct - only the verification sentence is wrong.
- **fix:** Replace "and the impact speed equals the launch speed, as it must for a symmetric up-and-down trajectory that starts and ends at the same radius" with "and the impact speed (7.91 km/s) is larger than the launch speed (5.59 km/s), because the body has fallen through a height R and gained kinetic energy on the way down".

## Finding 13 — MINOR / numerics

- **location:** project/web/topics/gravitation/index.html line 4199 (exercise E21, "Verify" step)
- **problem:** "47 km/s is about 0.16% of the speed of light" - 47e3/3.0e8 = 1.567e-4 = 0.0157 %, so the stated percentage is 10x too large.
- **fix:** Change "about 0.16% of the speed of light" to "about 0.016% of the speed of light".

## Finding 14 — MINOR / simulation

- **location:** project/web/topics/gravitation/index.html line 5671 (SIM-3 readout)
- **problem:** The readout builds the sentence as "the bulge is drawn " + Phys.fmt(s.exag * 1e6, 3) + "x10^6 times larger than reality". Since the value is already multiplied by 1e6, the 10^6 is applied twice, and the rendered text (captured live from the page) reads "the bulge is drawn 4.10e+07x10^6 times larger than reality", i.e. 4.1e13 - a number that is wrong by a factor 1e6 and is also meaningless in scientific-notation-with-x10^6 form.
- **fix:** Change the line to "the bulge is drawn " + Phys.fmt(s.exag, 3) + "x10^6 = " + Phys.fmt(s.exag * 1e6, 3) + " times larger than reality".

## Finding 15 — MINOR / html

- **location:** project/web/topics/gravitation/index.html line 3043 (slider label), 3045 (static hint), 5529 (JS hint writer)
- **problem:** The SIM-3 slider is labelled "Visual exaggeration (x)" and the hint next to it reads "40x (display only)", but the JS multiplies the bulge by s.exag x 1e6 (line 5552: "const drawn = stretch * s.exag * 1e6;") and overwrites the hint with "41x10^6 (display only)" (line 5529). The slider's own unit label therefore contradicts both its meaning and the hint shown beside it (the page was captured with the hint reading "41x10^6 (display only)" while the label still says "(x)").
- **fix:** Change the label at line 3043 to "Visual exaggeration (x10^6)" (or "Visual exaggeration (million-fold)"), change the static hint at line 3045 to "40x10^6 (display only)", and keep line 5529 as is.

## Finding 16 — MINOR / physics

- **location:** project/web/topics/gravitation/index.html line 709 (theory Derivation 4.4, step 4)
- **problem:** The step reads "the mgh estimate is R/(R+h) = 6370/6770 = 0.941 times the exact value, i.e. about 6.3 % too large". The ratio R/(R+h) = 0.9409 multiplies the exact value to give the mgh estimate, so it is the EXACT value that is 0.941 x the mgh estimate; the mgh estimate is 1/0.9409 = 1.0627 x the exact value. As written, the sentence attaches the ratio to the wrong quantity and contradicts the page's own "Assumptions and validity" paragraph ("the exact gain is R/(R+h) times the mgh estimate ... the exact energy increase is about 94 % of m g0 h").
- **fix:** Rewrite step 4 as: "Error: at h = 400 km with R = 6370 km the exact value is R/(R+h) = 6370/6770 = 0.941 times the mgh estimate, i.e. the mgh estimate is about 6.3 % too large."

## Finding 17 — MINOR / content

- **location:** project/web/topics/gravitation/index.html line 256 (overview)
- **problem:** "The course exam is a 4-hour multiple-choice exam covering the whole course" contradicts project/docs/CONVENTIONS.md line 132: "Exam duration 2-4 hours (the two summer sittings were 2 h, every other graded sitting 4 h)". The page gives the reader the wrong duration for the Summer 2024 and Summer 2025 sittings.
- **fix:** Change to "The course exam is a 2-4 hour multiple-choice exam covering the whole course (the summer sittings were 2 h, every other graded sitting 4 h)".

## Finding 18 — MINOR / content

- **location:** project/web/topics/gravitation/index.html, overview section (around lines 250-300); project/docs/CONVENTIONS.md lines 135-138 and 144-147
- **problem:** The page never mentions that the marking rule changed regime in Summer 2025. CONVENTIONS.md states this explicitly ("The marking rule changed regime in Summer 2025... Summer 2025, December 2024 and December 2025 do not penalise wrong answers and carry no 'Do not know' option - but a partially correct combination of options can score positively, and several of their items are marked MULTIPLE ANSWER") and calls it "the single most important design constraint". A reader of this topic page therefore gets no indication that a wrong answer on the December-2025 paper costs nothing and that there is no escape option.
- **fix:** Add one sentence to the overview exam paragraph, e.g.: "Note the marking regime: the papers up to and including Summer 2024 penalise wrong answers and offer a neutral 'Do not know' option, while Summer 2025, December 2024 and December 2025 do NOT penalise wrong answers, have no 'Do not know' option, and include several MULTIPLE ANSWER items."

## Finding 19 — MINOR / calculator

- **location:** project/web/topics/gravitation/index.html lines 4549-4555 (CALC-4 gravitation-escape-velocity, radial-throw step) and its method string at ~line 4578
- **problem:** CALC-4 prints the radial-throw result 1/rmax = 1/r - v0^2/(2GM) and labels it "r_max" without stating the validity condition: the formula is the purely radial (L = 0) launch only. The field is labelled just "Launch speed v0" and the method text never mentions direction, so a user who enters v0 = 8 km/s at Earth's surface gets h = 6.68e6 m as if it were a general answer; a tangential launch at the same speed gives a very different ellipse (the page's theory section does state the condition at lines 789 and 1626/1638, but the calculator does not).
- **fix:** Append the condition to the step string, e.g. "... \Rightarrow r_{\\max} = ... ,\\ h = ... \\quad (\\text{purely radial launch, } L = 0)" and add to the method text: "The r_max step assumes a purely radial launch (zero angular momentum); a tangential launch at the same speed follows a different orbit."

## Finding 20 — NIT / content

- **location:** project/web/topics/gravitation/index.html line 276 (overview exam table)
- **problem:** The paper id "122025 (10060 PG)" is a transposition of the December-2025 sitting; every other row uses the YYYYMM form ("202412 (10060 PG)" = December 2024). The underlying count (24 questions) is correct per project/docs/exams/exam-analysis.md.
- **fix:** Change "<td>122025 (10060 PG)</td>" to "<td>202512 (10060 PG)</td>".

## Finding 21 — NIT / numerics

- **location:** project/web/topics/gravitation/index.html line 4679 (comment) and line 5149 (axis label "t (t0 = 805.8 s)")
- **problem:** The time unit is hard-coded as 805.8 s, but with the page's own constants (R = 6.37e6 m, G = 6.67e-11, M = 5.97e24) sqrt(R^3/(G M)) = 805.6735 s. The script's own T_UNIT constant is correct (805.6735 s); only the printed label/comment is off in the last digit.
- **fix:** Change both occurrences to "805.7 s".

