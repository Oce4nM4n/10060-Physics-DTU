# Thermodynamics simulations - verification

## Summary

**Verdict: FAIL.** 22 findings — **2 CRITICAL, 5 MAJOR, 12 MINOR, 3 NIT**. The three simulations were verified by reading the code, by re-deriving every constant in Python, and by executing the page's *actual* inline script in Node against a stubbed DOM/canvas so that the printed read-out strings and the drawn pixel geometry could be inspected directly. Two panels show wrong physics: the Carnot panel's two adiabatic legs are drawn at ~1/500 of the correct pressure (they collapse onto the p = 0 axis, never touch the state markers, and the panel's own consistency check prints `rel. diff 3.1e-4 (required below 1e−6)`), and the p–V panel's free-expansion case holds the gas's own pressure constant at p_A while simultaneously plotting state B at p_A/r. Two further model mismatches exist between the page prose and the code (the reservoir temperature for the isobaric/isochoric paths, and two slider labels that promise the opposite of what they do), the MB parade is integrated without a fixed-timestep accumulator (so the reported crossing rate is frame-rate dependent), and the page cites two Summer 2025 exam questions that do not exist. Everything else checks out: the Maxwell–Boltzmann panel is numerically exact to 4×10⁻¹⁵ on the normalisation, the characteristic speeds and the strip ratio are right, the pressure identity p = NkT/V is reproduced from the sample, the p–V trapezoid agrees with its analytic work to ≤ 8×10⁻⁸, all six canvases have aria-labels, are cleared once per frame and are DPR-scaled, and no control combination I tried throws.

## Findings

### [CRITICAL] Carnot: the two adiabatic legs have no 1/V factor, so they are drawn on the p = 0 axis and the p–V area check fails
- **File:** `/tmp/physics-sim-review/sim_carnot.js` (lines 62 and 64) — the same code is in `project/web/topics/thermodynamics/index.html` line 4924 and 4926.
- **Problem:** The leg pressure functions are
  ```js
  { a: 1, b: 2, col: SIMC.adiabat, f: function (v) { return n * R_GAS * Th * Math.pow(V2 / v, gamma); } },
  { a: 3, b: 0, col: SIMC.adiabat, f: function (v) { return n * R_GAS * Tc * Math.pow(V4 / v, gamma); } }
  ```
  The correct adiabat through state 2 is p(v) = p₂ (V₂/v)^γ with p₂ = nRT_h/V₂, i.e. `n * R_GAS * Th / V2 * Math.pow(V2 / v, gamma)`. The code omits the `1 / V2` (and `1 / V4`), so the returned quantity has the dimension of J, not Pa, and the curve is a factor V₂ too small. Measured with the page's own code (defaults T_h = 500 K, T_c = 300 K, n = 1, V_min = 1 L, γ = 1.67): leg 1 returns 4157 at v = V₂, while the state pressure is 2.079×10⁶ Pa — ratio 0.002 = V₂ in m³. In the drawn p–V panel the adiabat is therefore stroked at **0.0416 bar at V₂ instead of 20.79 bar**, and at **0.0116 bar at V₃ instead of 5.82 bar**; the instrumented canvas shows the grey path running from (388.7, 1093.1) to (217.3, 1092.1) px, i.e. along the p = 0 axis, while the state labels 1–4 sit at y = 182.6, 634.3, 959.6 px. The two adiabats do not connect states 2→3 and 4→1 at all, the translucent "lens" fill is a self-intersecting polygon, and the per-leg direction arrows for the adiabats are drawn at the bottom of the chart. The consequence is also visible in the read-out: `W from the p–V enclosed area = 1152 J   rel. diff 3.1e-4  (required below 1e−6)` — the panel's own consistency check, and the requirement in `project/docs/topics/thermodynamics.md` §8.2 ("the relative difference must be below 10⁻⁶ and is printed"), is violated at the default settings; it is 2.1×10⁻³ at T_h = 200 K / T_c = 199 K and 1.2×10²⁶ at γ = 1.05, T_h = 1200 K, T_c = 50 K. Restoring the two factors in Python brings the relative difference to 8.0×10⁻⁸, i.e. the numeric quadrature itself is fine — only the leg functions are wrong.
- **Fix:** Restore the `1/V` factor on both adiabatic legs:
  ```js
  { a: 1, b: 2, col: SIMC.adiabat, f: function (v) { return n * R_GAS * Th / V2 * Math.pow(V2 / v, gamma); } },
  { a: 3, b: 0, col: SIMC.adiabat, f: function (v) { return n * R_GAS * Tc / V4 * Math.pow(V4 / v, gamma); } }
  ```
  With this the two legs pass exactly through states 2 and 3 (and 4 and 1), the p–V area equals the T–S area to 8×10⁻⁸, and the printed `rel. diff` satisfies the stated 10⁻⁶ tolerance.

### [CRITICAL] p–V free expansion: the gas's own pressure is held constant at p_A, which contradicts state B on the same diagram
- **File:** `/tmp/physics-sim-review/sim_pv.js` (line 92, and the read-out text at lines 308–310) — the same code is in `project/web/topics/thermodynamics/index.html` line 4584 and line 4801.
- **Problem:** The free-expansion branch is
  ```js
  } else if (proc === "free") {
    V = VA * Math.pow(r, u); T = TA; p = 0; pGas = pA;
  ```
  `pGas` — the pressure drawn as "the gas's own pressure — NOT the work path" (line 154–157) — is frozen at p_A for the whole expansion. In a free expansion the gas is still an ideal gas at the same temperature, so its own pressure must fall as p = nRT_A/V, i.e. from p_A at V_A down to p_A/r at V_B. The simulation itself computes that end state at line 76 (`pB = n*R_GAS*TB/VB`), so the panel contradicts itself: with the defaults (n = 1 mol, T = 300 K, V_A = 5 L, r = 2) the read-out prints `p_A = 4.989 bar` and `p_B = 2.494 bar` while also printing "the gas's own pressure stays at 4.989 bar", and the dashed grey line is drawn horizontally at 4.989 bar (instrumented canvas: the grey path runs from (388.4, 287.8) to (730.7, 287.8) px — constant y — while the state-B marker is at (730.7, 690.9) px). The drawn line therefore does not even pass through B. The rest of the free-expansion case is correct (W = 0, Q = 0, ΔE = 0, ΔS_sys = nR ln r = 5.763 J/K, ΔS_univ = +5.763 J/K, "irreversible"), and the blue path at p_ext = 0 is the conventional depiction, but the auxiliary "gas's own pressure" line and its sentence teach the wrong physics.
- **Fix:** Make the gas's own pressure follow the isotherm:
  ```js
  } else if (proc === "free") {
    V = VA * Math.pow(r, u); T = TA; p = 0; pGas = n * R_GAS * TA / V;
    S = n * R_GAS * Math.log(V / VA);
  }
  ```
  and change the read-out sentence (lines 308–310) from "while the gas's own pressure stays at …" to:
  ```js
  "numeric work is 0 J while the gas's own pressure falls from " +
  Phys.num(m.pA / BAR, "bar", 4) + " to " + Phys.num(m.pB / BAR, "bar", 4) +
  " along the isotherm pV = nRT_A — the area under the gas's own line is NOT the work."
  ```

### [MAJOR] The p–V panel's model-assumptions callout says the reservoir is at T₁; the code uses T_B (and the page's version violates the second law)
- **File:** `project/web/topics/thermodynamics/index.html` lines 3083–3086 (prose) vs `/tmp/physics-sim-review/sim_pv.js` line 120 (code) — the same code is in the page at line 4612.
- **Problem:** The callout states: "For the isobaric and isochoric paths the heat is supplied by a reservoir held at the *starting* temperature $T_1$, so those two paths are irreversible and give $\Delta S_{\text{univ}} \gt 0$". The code computes `dSsurr = -Q / TB` and names the reservoir "T_B" (the *final* temperature) — and the read-out says so explicitly: "ΔS_univ is measured against a reservoir at T_B (the leg is heated by a reservoir at the final temperature of the leg)". These are different models. The page's version is also the unphysical one: with a single reservoir at T₁ = T_A, ΔS_univ = nC_p[ln(T_B/T_A) − (T_B−T_A)/T_A] < 0 for every T_B ≠ T_A. Verified in Python for the defaults (n = 1 mol monatomic, T_A = 300 K, V_A = 5 L): isobaric expansion to r = 2 gives ΔS_univ = **−6.378 J/K** with the page's T₁ reservoir (a second-law violation, which the code would even print as "VIOLATION") against **+4.015 J/K** with the code's T_B reservoir; the same holds for r = 0.5 (−4.015 vs +6.378) and for the isochoric path (−3.827 vs +2.409). The verdict ("irreversible", ΔS_univ > 0) that the page claims is therefore only reached with the code's T_B reservoir.
- **Fix:** Change the page prose (lines 3083–3086) to match the implemented (and only physical) model:
  > For the isobaric and isochoric paths the heat is supplied by a reservoir held at the **final** temperature $T_B$, so those two paths are irreversible and give $\Delta S_{\text{univ}} \gt 0$; the isotherm, the adiabat and the free expansion carry their own idealisation and are labelled as such in the read-out.

### [MAJOR] The p–V "Start pressure (bar)" control does not set the start pressure
- **File:** `project/web/topics/thermodynamics/index.html` line 3121 (label) and line 4629 (`pMaxBar = Math.max(m.pA, m.pB, pRef * BAR) / BAR * 1.30`), with `/tmp/physics-sim-review/sim_pv.js` lines 26, 48, 137 — the same code is in the page at lines 4518, 4551, 4629.
- **Problem:** The slider is labelled "**Start pressure** (bar)" and the brief lists `p_start` (0.1–10 bar, default 1) as an adjustable parameter, but the code never uses it to set p_A: p_A = nRT_A/V_A always (line 66), and `pRef` only widens the vertical scale of the diagram. Executing the real code with the slider at 5 bar leaves the read-out at `State A: … p_A = 4.989 bar (p_A = nRT_A/V_A)` and prints "Reference pressure p_ref = 5 bar — it only sets the pressure scale of the diagram". So a student who drags the "Start pressure" slider sees the start pressure not move at all, while the read-out calls the same number something else ("Reference pressure").
- **Fix:** Either implement `p_start` (derive V_A from it: `VA = n * R_GAS * TA / (pRef * BAR)` when the control is used, and drop the separate V_0 slider), or — the smaller change — rename the control so that it says what it does:
  ```html
  <label for="sim-pv-p0">Diagram pressure reference <span class="unit">(bar)</span></label>
  ```
  and update `project/docs/topics/thermodynamics.md` §8.1 to replace `p_start` with "diagram pressure reference (0.1–10 bar, default 1; scales the pressure axis only)".

### [MAJOR] The p–V γ slider is labelled "(adiabatic path)" but the adiabatic path uses the gas's own γ
- **File:** `project/web/topics/thermodynamics/index.html` line 3142 (label) vs `/tmp/physics-sim-review/sim_pv.js` lines 43, 73, 88–90, 262–265 — the same code is in the page at lines 4536, 4565, 4580–4582, 4754–4757.
- **Problem:** The control is labelled "γ **(adiabatic path)**", but the adiabatic branch builds its path from the gas's own γ = C_p/C_V (monatomic 1.667, diatomic 1.4, triatomic 1.167), so `gammaRef` is used *only* for the grey reference adiabat on the T–V graph (and the isotherm/adiabat labels there). Executing the real code: setting γ = 1.8 leaves the adiabatic path untouched (State B: T_B = 189 K, p_B = 1.571 bar — identical to γ = 1.4), and the read-out has to admit it: "The reversible adiabat of the selected gas uses its own γ = C_p/C_V = 1.667; the slider γ = 1.8 draws the grey reference adiabat on the T–V graph." The slider is not dead — it does move the reference curve on the T–V canvas (the grey curve's top moves from y = 384.9 px to y = 556.6 px when γ goes 1.4 → 1.8) — but on the panel that the label points at, the p–V diagram, it has no effect at all.
- **Fix:** Either make the slider drive the adiabatic path (replace the gas-specific `gamma` with `gammaRef` in the adiabatic branch of `computeModel` and in the analytic work `(pA*VA − pB*VB)/(gamma − 1)`, and keep the gas γ only for C_V/C_p), or relabel the control to what it actually does:
  ```html
  <label for="sim-pv-gamma">&gamma; <span class="unit">(reference adiabat on the T–V graph)</span></label>
  ```

### [MAJOR] The page cites two Summer 2025 exam questions that do not exist
- **File:** `/Users/ayushman/02-Resources/Physics/project/web/topics/thermodynamics/index.html` line 3172 (p–V panel: "2025-06 Q16–Q17") and line 3268 (Carnot panel: "2025-06 Q19").
- **Problem:** The Summer 2025 paper has 15 items in total — item 1 is the Danish/English language selector, so there are 14 physics questions, numbered Q1–Q15. `project/docs/exams/exams-2024-2025.md` line 153 heads the section "### 3.2 Summer 2025 paper (15 items; item 1 is administrative)" and line 57 states "15 multiple-choice questions, numbered 1–15". Q16, Q17 and Q19 therefore do not exist. The paper also contains **no thermodynamics at all**: `project/docs/exams/exam-analysis.md` line 241 lists the Summer 2025 topics as "uncertainties, kinematics-1d ×3, kinematics-2d, forces ×2, collisions ×2, rotation ×2, harmonic-motion ×2, work-and-energy"; line 334 gives the thermodynamics count per paper as 3, 3, 4, 4, 0, **0**, 6, 4, 5 (Summer 2025 = 0); and the full thermodynamics question list at line 653 is "May 2017 Q13–Q15; Aug 2017 Q12–Q14; May 2019 Q16–Q19; May 2020 Q15–Q18; Dec 2024 Q11, Q12, Q14–Q16, Q18; Dec 2025 Q11–Q13, Q15; Training Q13–Q17" — no 2025-06 entry. The same false citations are carried in `project/docs/topics/thermodynamics.md` §8.1 and §8.2, so the brief must be corrected too. (The other exam citations on the page check out: Aug 2017 Q12–Q15 = one p–V diagram of a monatomic gas, May 2020 Q15–Q18 = one p–V cycle, Dec 2025 Q13 = sign of ΔE on three expansions, Dec 2024 Q13/Q16/Q17 = freezer vs Carnot / coupled engines / COP duality, Aug 2017 Q15 = Carnot limit, Dec 2025 Q12 = kinetic theory of equal-volume containers.)
- **Fix:** Delete "2025-06 Q16–Q17" from line 3172 and "2025-06 Q19" from line 3268, and remove "exam 2025-06 Q16–Q17" from §8.1 and "exam 2025-06 Q19 (device with T_h, T_c, Q_h, W given)" from §8.2 of `project/docs/topics/thermodynamics.md`. If a replacement is wanted, use questions that exist in the corpus: for the p–V panel "exam 2017-08 Q12–Q15, 2020-05 Q15–Q18 and 2025-12 Q13" are already there; for the Carnot panel the heat-pump trio "2024-12 Q13, 2024-12 Q16, 2024-12 Q17 and 2017-08 Q15" is already there and is sufficient.

### [MAJOR] The Maxwell–Boltzmann parade is not integrated with a fixed timestep (no accumulator), so its speed and its reported crossing rate depend on the frame rate
- **File:** `/tmp/physics-sim-review/sim_mb.js` lines 319–323 — the same code is in `project/web/topics/thermodynamics/index.html` lines 5436–5441.
- **Problem:** The code is
  ```js
  Phys.animate(function (dt) {
    elapsed += Math.min(dt, 0.05);
  }, function () {
    drawDist(); drawParade(Math.min(0.05, 1 / 60)); updateReadout();
  });
  ```
  The molecules advance a fixed 1/60 s **per rendered frame**, with no accumulator, so the simulated time elapsed after one wall-clock second is (fps/60) s — the animation runs at half speed on a 30 Hz display and double speed at 120 Hz. `elapsed`, the time-like variable behind the read-out's "N edge crossings in X s", is integrated with the raw variable `dt` from `Phys.animate`, which `project/docs/CONVENTIONS.md` §7 explicitly forbids ("Use a fixed-timestep accumulator for stable numerical integration rather than a raw variable `dt`"). Measured with the real code, driving the animation for 10 s of wall clock: 60 fps → "254 edge crossings in 10.0 s", 30 fps → "124 edge crossings in 10.0 s", 120 fps → "523 edge crossings in 10.0 s". The reported crossings-per-second therefore changes by a factor of two between a 30 Hz and a 60 Hz display, and by a factor of four between 30 Hz and 120 Hz, while the clock in the same sentence says "10.0 s" in all three cases.
- **Fix:** Integrate the parade with an accumulator inside the `Phys.animate` step function, and accumulate `elapsed` from the same fixed step:
  ```js
  const STEP = 1 / 60;
  let acc = 0;
  Phys.animate(function (dt) {
    acc += Math.min(dt, 0.25);
    while (acc >= STEP) { stepParade(STEP); acc -= STEP; }
  }, function () {
    drawDist(); drawParade(); updateReadout();
  });
  ```
  where `stepParade(STEP)` does the `d.x += d.vx * scale * STEP` update and `elapsed += STEP` (and `drawParade()` no longer advances the molecules). The crossing count then scales with simulated time, not with the display refresh rate.

### [MINOR] The Carnot legend says the adiabatic legs are grey dashed; they are drawn solid
- **File:** `project/web/topics/thermodynamics/index.html` line 3252 (legend) vs `/tmp/physics-sim-review/sim_carnot.js` lines 128–129 and 172 — the same code is in the page at lines 4990 and 5034.
- **Problem:** The legend reads "grey dashed = the two adiabatic (isentropic) legs", but the T–S adiabats are stroked with `curve(stT, [[0, Tc], [0, Th]], SIMC.adiabat, 2.4)` (no dash array) and the p–V legs with `curve(stP, ..., s.leg.col, 2.4)` (no dash array). The instrumented canvas confirms the dash pattern is `null` for the `#8a8f98` strokes on both canvases.
- **Fix:** Pass a dash array to both adiabat strokes, e.g. `curve(stT, [[0, Tc], [0, Th]], SIMC.adiabat, 2.4, [6, 4])` and `curve(stP, ..., s.leg.col, s.leg.col === SIMC.adiabat ? 2.4 : 2.4, s.leg.col === SIMC.adiabat ? [6, 4] : null)`, or change the legend word "dashed" to "grey".

### [MINOR] Two legends omit elements that are drawn, and one calls a stroked curve "filled"
- **File:** `project/web/topics/thermodynamics/index.html` lines 3150–3155 (p–V legend), 3343–3350 (MB legend), vs `/tmp/physics-sim-review/sim_pv.js` lines 153–157 and `/tmp/physics-sim-review/sim_mb.js` lines 184–209.
- **Problem:** (a) The p–V legend lists "blue = the process path; translucent blue fill = the work area; filled circles = states A and B; dashed line = the chord AB; grey dashed = the reference isotherm and adiabat on the T–V graph" but never mentions the free-expansion case's grey dashed line labelled "the gas's own pressure — NOT the work path", which is the only curve the legend's "grey dashed" does not describe on that canvas. (b) The MB legend says "the filled curve is the speed distribution f(v)", but the code strokes the curve (`ctx.strokeStyle = SIMC.path; ctx.lineWidth = 2.4; … ctx.stroke()`), and the legend never mentions the red 120-bin histogram step that is drawn on the same canvas (the canvas does carry its own in-canvas note "blue = analytic f(v); red step = the 120-bin histogram of the 2000 drawn molecules").
- **Fix:** Extend the p–V legend with "; on the free-expansion diagram the grey dashed line is the gas's own pressure, not the work path", and change the MB legend to "the blue curve is the speed distribution f(v); the red step is the 120-bin histogram of the drawn sample".

### [MINOR] The Maxwell–Boltzmann band label can be drawn far off-canvas
- **File:** `/tmp/physics-sim-review/sim_mb.js` lines 164–165 — the same code is in `project/web/topics/thermodynamics/index.html` line 5282.
- **Problem:** The band probability label is placed at `stD.X((m.bLo + m.bHi) / 2) - 34`, but the x-axis range is `[0, 5·1.04·v_rms]`, which for a heavy gas at low temperature is far below the 3000 m/s maximum of the band sliders. With CO₂ at T = 1 K (v_rms = 23.81 m/s, so the axis ends at 123.8 m/s) and the band set to 0–3000 m/s, the label is drawn at x = **9801 px on a 900 px canvas** — completely outside the viewport, so the "P = 100.00 %" annotation is invisible, while the read-out still prints the probability.
- **Fix:** Clamp the label inside the plot, e.g.
  ```js
  const lx = Math.max(stD.X(m.bLo) + 4, Math.min(stD.X(m.bHi) - 40, stD.X((m.bLo + m.bHi) / 2) - 34));
  stD.label("P = " + (100 * m.band).toFixed(2) + " %", lx, stD.Y(fMax * 0.25), SIMC.vmean, "left");
  ```
  and, when `m.bHi` exceeds the axis, extend the x range to `Math.max(vTop, m.bHi * 1.04)`.

### [MINOR] The three characteristic-speed labels on the distribution overlap and are illegible
- **File:** `/tmp/physics-sim-review/sim_mb.js` line 205 — the same code is in `project/web/topics/thermodynamics/index.html` line 5323.
- **Problem:** All three labels are drawn at the same height (`stD.Y(fMax * 1.05)`) and start 5 px to the right of their vertical marker. With the defaults (He at 300 K) the instrumented canvas gives "v_p = 1117" occupying x 177.9–239.9, "v_mean = 1260" x 194.2–274.8 and "v_rms = 1368" x 206.4–280.8, all at y = 192 — the three strings are printed on top of each other. The same collision occurs for every gas and temperature, because v_p : v_mean : v_rms is always 1 : 1.128 : 1.225.
- **Fix:** Stagger the three labels vertically, e.g. draw them at `stD.Y(fMax * (1.05 + 0.07 * i))` for i = 0, 1, 2, or place them at different heights along their own vertical lines (`stD.Y(fMax * (0.55 - 0.15 * i))`).

### [MINOR] The p–V T–V graph's "adiabat, γ = …" label is drawn off-canvas for a compression
- **File:** `/tmp/physics-sim-review/sim_pv.js` lines 272–274 — the same code is in `project/web/topics/thermodynamics/index.html` line 4764.
- **Problem:** The label is placed at `stT.Y(m.TA * Math.pow(Math.max(m.VB / m.VA, 1e-3), -0.5 * (gammaRef - 1)) * 0.92)`. For r < 1 the reference adiabat runs to temperatures above T_A, and the label falls outside the plotted range: with the default ratio slider dragged to 0.25 the label is drawn at y = **−41.9 px** (above the top edge of the canvas), so it disappears. The "isotherm at T_A" label is placed correctly in the same situation.
- **Fix:** Clamp the label's y into the plot, e.g.
  ```js
  const ay = Math.max(14, Math.min(stT.Y(0) - 6, stT.Y(m.TA * Math.pow(Math.max(m.VB / m.VA, 1e-3), -0.5 * (gammaRef - 1)) * 0.92)));
  stT.label("adiabat, γ = " + Phys.fmt(gammaRef, 3), stT.X(vMaxL * 0.45), ay, SIMC.adiabat, "left");
  ```

### [MINOR] The T–S inset's vertical axis is labelled "T" without a unit
- **File:** `/tmp/physics-sim-review/sim_pv.js` line 246 — the same code is in `project/web/topics/thermodynamics/index.html` line 4738.
- **Problem:** The inset draws its horizontal axis as "S (J/K)" (line 244) but its vertical axis as a bare "T" (line 246). Every other axis in the three panels carries its unit ("V (L)", "p (bar)", "T (K)", "S (J/K)", "v (m/s)", "f(v)  (1/(m/s))").
- **Fix:** Change line 246 to `ctx.fillText("T (K)", x0 + 6, y0 + 26);`.

### [MINOR] Each "Reset" button restores only one control
- **File:** `/tmp/physics-sim-review/sim_pv.js` lines 330–335, `/tmp/physics-sim-review/sim_carnot.js` lines 242–247, `/tmp/physics-sim-review/sim_mb.js` lines 311–317 — the same code is in the page at lines 4822–4827, 5104–5109, 5429–5434.
- **Problem:** The p–V panel has eight controls but Reset restores only the volume ratio (2 of 8); the Carnot panel has six controls and restores only V_min (1 of 6); the MB panel has five controls and restores only N. Verified with the real code: after setting n = 4 mol and p_ref = 5 bar in the p–V panel and clicking Reset, the read-out still shows `n = 4 mol` and `Reference pressure p_ref = 5 bar` (only the ratio went back to 2). A button labelled "Reset" with no qualifier that silently leaves most of the panel as it was is misleading.
- **Fix:** Make Reset restore every control to its documented default, e.g. in the p–V panel:
  ```js
  const btn = document.getElementById("sim-pv-reset");
  if (btn) btn.addEventListener("click", function () {
    ["sim-pv-n", "sim-pv-T0", "sim-pv-V0", "sim-pv-p0", "sim-pv-ratio", "sim-pv-gamma"].forEach(function (id) {
      const el = document.getElementById(id); if (el) el.value = el.defaultValue;
    });
    const g = document.getElementById("sim-pv-gas"); if (g) g.value = g.defaultValue;
    const pr = document.getElementById("sim-pv-proc"); if (pr) pr.value = pr.defaultValue;
    refresh();
  });
  ```
  (and the analogous change for the Carnot and MB buttons), or rename the buttons "Reset ratio" / "Reset V_min" / "Reset N".

### [MINOR] The Carnot read-out says "(work BY the gas, forward)" even when the cycle is run backwards
- **File:** `/tmp/physics-sim-review/sim_carnot.js` line 216 — the same code is in `project/web/topics/thermodynamics/index.html` line 5078.
- **Problem:** The heat/work line is a fixed string: `"   W = Q_h − Q_c = " + Phys.num(m.W, "J") + "  (work BY the gas, forward)"`. With the device selector on "refrigerator" or "heat pump" the read-out still says "work BY the gas, forward", while the last line of the same read-out says "the cycle runs backwards: 1 → 4 → 3 → 2 → 1, so the work is done ON the gas and |W| = 1153 J is the work you must supply". The two statements contradict each other.
- **Fix:** Make the parenthetical depend on the direction, e.g.:
  ```js
  "   W = Q_h − Q_c = " + Phys.num(m.W, "J") +
    (m.rev ? "  (work ON the gas, backwards)" : "  (work BY the gas, forward)"),
  ```

### [MINOR] The canvases have no `width` attribute, so they render 1.0–1.27× taller than wide instead of at their intended height
- **File:** `/Users/ayushman/02-Resources/Physics/project/web/topics/thermodynamics/index.html` lines 3092, 3176, 3208, 3273, 3304, 3371 (the six `<canvas>` elements) with `/Users/ayushman/02-Resources/Physics/project/web/assets/css/physics.css` line 360 (`.sim-canvas-wrap canvas { display: block; width: 100%; height: auto; }`).
- **Problem:** Each canvas sets only a `height` attribute (380, 300, 340, 340, 340, 300) and no `width`, so the intrinsic size is the default 300 px wide by the stated height. With `width: 100%; height: auto` the browser scales the canvas to the container width and derives the height from that intrinsic ratio: the p–V diagram renders at width × 380/300 = 1.27 × as tall as it is wide (on the 1180 px content column, roughly 1100 × 1390 px instead of the intended 380 px tall), and the others at 1.0–1.13 ×. The stage then sets `canvas.width/height` to the measured CSS size × devicePixelRatio, so the backing store matches and there is no blur — the frame is simply far taller than the height attribute suggests, and the p–V diagram is an oversized portrait box.
- **Fix:** Give every canvas an explicit `width` matching the intended height ratio, e.g. `<canvas id="sim-pv-diagram" width="620" height="380" …>` (and 600×340, 600×300 for the others), or set a fixed CSS height (`height: 380px; width: 100%;`) instead of `height: auto`.

### [MINOR] The section intro promises an overlay of the analytic on the numerical result in every panel; only the Maxwell–Boltzmann panel draws one
- **File:** `/Users/ayushman/02-Resources/Physics/project/web/topics/thermodynamics/index.html` lines 3056–3062 — "overlays the *analytic* result on the *numerical* one and prints the relative difference".
- **Problem:** The MB panel does overlay the analytic f(v) on the numeric histogram and prints the deviations. The p–V panel draws only the analytic path (the plotted curve *is* the analytic model — the "numerical" work is the trapezoid over those same samples), so the two results appear only as numbers in the read-out; the Carnot panel puts the T–S rectangle (analytic) and the p–V area (numeric) on two different canvases. The read-outs do print the relative differences as promised, so only the word "overlays" overstates what two of the three panels do — and the brief (§8.1, §8.2) actually asks for the printed comparison, so the panels meet the brief and the intro is the loose statement.
- **Fix:** Reword the intro, e.g. "prints the analytic and the numerical result side by side and the relative difference between them (the Maxwell–Boltzmann panel also overlays the analytic curve on the sampled histogram), so the student sees that the closed form and the integral agree".

### [MINOR] The animated molecule parade has no pause or step control
- **File:** `project/web/topics/thermodynamics/index.html` line 3341 (the MB panel's only button) with `/tmp/physics-sim-review/sim_mb.js` lines 319–323 — the same code is in the page at lines 5436–5441.
- **Problem:** The MB panel is the only one of the three that animates (the molecules drift continuously), yet it offers only "Reset", which resets N and the counters but leaves the animation running. The p–V and Carnot panels are static, so a pause affordance is only needed here.
- **Fix:** Add a pause/step button next to Reset, e.g.
  ```html
  <button class="btn" id="sim-mb-pause" type="button">Pause</button>
  ```
  and in the script keep a `paused` flag that the `Phys.animate` step function checks (skipping `stepParade` while paused), with the button label toggling between "Pause" and "Resume".

### [MINOR] The p–V drag moves only the volume, although the brief specifies a draggable end state (p_end, V_end)
- **File:** `/tmp/physics-sim-review/sim_pv.js` lines 337–361 vs `project/docs/topics/thermodynamics.md` §8.1 ("a mouse-draggable end state `(p_end, V_end)` that is clamped to `p ∈ [0.05, 20] bar` and `V ∈ [0.2, 60] L`").
- **Problem:** The drag handler reads only the mouse x and converts it to a volume ratio; the pressure is never draggable (it is fixed by the process). The volume clamp is right (V_B is kept in [0.2, 60] L through `ratioBounds()`), but there is no p clamp and no independent p motion. On the isochoric path the behaviour is also confusing: V_B is fixed at V_A there, so dragging horizontally changes the *pressure* ratio p_B/p_A instead of the volume, while the slider label still reads "Volume ratio V_B/V_A".
- **Fix:** Either extend the drag to set both coordinates (clamping p to [0.05, 20] bar) or state the limitation in the panel text; and make the slider label follow the process, e.g. set the `<label>` text from `readParams()`:
  ```js
  document.querySelector('label[for="sim-pv-ratio"]').innerHTML =
    proc === "isochoric" ? "Pressure ratio p<sub>B</sub>/p<sub>A</sub>" : "Volume ratio V<sub>B</sub>/V<sub>A</sub>";
  ```

### [NIT] The Maxwell–Boltzmann histogram uses 120 bins, not the 2000 bins the brief specifies
- **File:** `/tmp/physics-sim-review/sim_mb.js` line 9 (`NBIN = 120`) vs `project/docs/topics/thermodynamics.md` §8.3 ("compared with the histogram of the Monte Carlo sample (2000 bins)") — the same code is in the page at line 5127.
- **Problem:** The brief asks for 2000 bins; the code uses 120 (and the read-out and the in-canvas note honestly say "120-bin histogram"). With N = 2000 drawn molecules, 2000 bins would put at most one molecule in each bin, so 120 is the sensible choice — but the brief and the implementation disagree.
- **Fix:** Update the brief: "the histogram of the Monte Carlo sample (120 bins over [0, 5 v_rms], so that the 2000 drawn molecules fill the bins)".

### [NIT] The p–V simulation's fallback start volume (25 L) contradicts the control's default (5 L)
- **File:** `/tmp/physics-sim-review/sim_pv.js` lines 12 and 26 (`let … VAL = 25` and `slider("sim-pv-V0", 0.5, 50, 25)`) vs `project/web/topics/thermodynamics/index.html` line 3117 (`value="5"`) — the same code is in the page at lines 4504 and 4518.
- **Problem:** The fallback is only used if the control is missing or unparsable, so in practice the page's 5 L default wins; but if the element ever goes missing the panel would silently start at 25 L (p_A = 0.998 bar instead of 4.989 bar) instead of the documented default.
- **Fix:** Change both 25s to 5: `let n = 1, gasKey = "mono", TA = 300, VAL = 5, …` and `const sV = slider("sim-pv-V0", 0.5, 50, 5);`.

### [NIT] The p–V read-out says "trapezoid, 2000 points" for a 2001-point sum, and the MB parade's speed labels carry no unit
- **File:** `/tmp/physics-sim-review/sim_pv.js` lines 9 and 291 (read-out string), and `/tmp/physics-sim-review/sim_mb.js` line 261 — the same code is in the page at lines 4501, 4783 and 5379.
- **Problem:** (a) The loop `for (let i = 0; i <= NSAMP; i++)` with `NSAMP = 2000` evaluates the path at 2001 points and sums 2000 trapezoid intervals, but the read-out prints "numeric (trapezoid, 2000 points)". (b) On the parade canvas the three speed strips are labelled "v_p = 1117", "v_mean = 1260", "v_rms = 1368" with no unit, on a canvas that has no axes at all — the only quantitative annotation on it lacks its unit.
- **Fix:** (a) print "trapezoid, 2000 intervals" (or set `NSAMP = 1999`); (b) append the unit: `stP.label(r[1] + " = " + Phys.fmt(r[0], 4) + " m/s", x0, y - 5, r[2], "left");`.

## Checks performed

- **Provenance.** Confirmed that the three scoped files are byte-equivalent (modulo comment-block boundaries) to the page's inline `<script>`: extracted the single 92,647-character inline script from `project/web/topics/thermodynamics/index.html`, split it at `(function simPv()`, `(function simCarnot()` and `(function simMb()`, stripped comments and whitespace, and compared with `/tmp/physics-sim-review/sim_pv.js`, `sim_carnot.js`, `sim_mb.js` — all three identical. Every finding below was therefore checked against the code that actually ships.
- **Executed the real code.** Built a Node harness (`/tmp/physics-sim-review/harness.js`) that loads the *real* `project/web/assets/js/physics.js` (so `canvasStage`, `fmt`, `num`, `CONST` are the shipped implementations) and the page's real sim code against a stubbed DOM/canvas that records every `fillText`, `moveTo/lineTo`, `stroke`, `arc`, `clearRect` and axis mapping. All numbers quoted in the findings are the panel's own printed read-out or the instrumented pixel geometry, not a re-implementation.
- **A — governing equations vs the page.** Extracted the implemented equations for all three panels and compared them with the `#theory`/`#formulas` blocks and the `.sim` prose (page lines 3072–3076, 3191–3195, 3287–3291) and with `project/docs/topics/thermodynamics.md` §8. The p–V panel's `pV = nRT`, `W = ∫p dV`, `ΔE_int = Q − W`, `ΔE_int = nC_VΔT`, `pV^γ = const`, `pV = const` and `ΔS_sys = nC_V ln(T₂/T₁) + nR ln(V₂/V₁)` are all implemented as stated, and the sign conventions (work BY the gas, Q into the gas) are stated in the panel (lines 3081–3083) and used consistently (`Q = dE + Wana`, `Wana` positive for an expansion). The Carnot panel's `e_C = 1 − T_c/T_h`, `W = (T_h − T_c)ΔS`, `Q_h = T_hΔS`, `Q_c = T_cΔS`, `K_ref = T_c/(T_h − T_c)`, `K_HP = T_h/(T_h − T_c) = K_ref + 1` are all implemented correctly and the printed values were checked against Python. The MB panel's `f(v)`, `∫f dv = 1`, `v_p`, `v_mean`, `v_rms` and `½m⟨v²⟩ = 3/2 k_B T` are all implemented correctly. The two model mismatches found are the reservoir temperature (MAJOR above) and the adiabatic legs (CRITICAL above). Note that the brief's "triatomic `4R/3`" (thermodynamics.md §8.1) is itself wrong — the page and the code use d = 6, i.e. `C_V = 3R` for a non-linear triatomic, which is correct; the implementation is right and the brief is the outlier.
- **B — numerics.** (i) The p–V work integral is a genuine trapezoid over 2000 intervals of the plotted path, and it reproduces the analytic value for every process: isothermal 2.0×10⁻⁸, isobaric 3.6×10⁻¹⁶, isochoric 0, adiabatic 4.4×10⁻⁸, free 0 (relative difference). The analytic formulas themselves are the right ones for the drawn path, and the first law uses the exact work while the trapezoid is the check — the stated design. (ii) The Carnot `Wnum` quadrature is a correct trapezoid over the four legs, but it integrates the wrong leg functions (CRITICAL above); with the `1/V` factors restored it agrees with `W = (T_h − T_c)ΔS` to 8.0×10⁻⁸, and the T–S shoelace area equals `W` exactly (1152.6292643075526 J vs 1152.6292643075524 J). (iii) The MB normalisation is computed by trapezoid over [0, 5 v_rms] with 4000 points and comes out as 1.000000 with a deviation of **4.1×10⁻¹⁵** (requirement: within 10⁻³) — checked with an independent Python integration of the same f(v). (iv) Every hard-coded constant was recomputed in Python against the shipped `Phys.CONST` (`kB = 1.380649×10⁻²³`, `NAv = 6.02214076×10²³`, `R = 8.314462618`): `v_p = √(2kT/m)` = 1116.8 m/s, `v_mean = √(8kT/πm)` = 1260.1 m/s, `v_rms = √(3kT/m)` = 1367.8 m/s for He at 300 K, ratios 1 : 1.128 : 1.225 = 1 : √(4/π) : √(3/2) ✓; the code's `f(v) = 4π(a/π)^{3/2} v² e^{−a v²}` with `a = m/(2kT)` is algebraically identical to the page's `4π(m/(2πkT))^{3/2} v² e^{−mv²/(2kT)}` ✓. (v) The pressure identity: the code computes `p = (nMol·M·⟨v²⟩)/(3V)` with V = nRT/p and gets 1.01232×10⁵ Pa against 1 atm = 101325 Pa (deviation −0.091 %, identical to the equipartition deviation −0.091 %) — i.e. p = NkT/V is reproduced from the sample ✓. (vi) The strip-width ratio on the parade is `w ∝ v/v_rms`, i.e. 1 : 1.128 : 1.225 ✓ matching the legend's 1 : 1.13 : 1.22 ✓. (vii) The MB exercise claims were recomputed: He at 5 K → v_rms = 176.6 m/s (official 177 ✓); O₂ at 250 K, P(100 < v < 150) = 0.03358 (official 0.034 ✓, and the sim's own 2000-point band trapezoid gives 0.03358 ✓); atomic H at 2.73 K → v_rms = 259.9 m/s (the weekly set's 260 ✓); the page's quoted official answers for T2-42 (3.28×10⁶ J) and T2-58 (249 J / 150 J) match the exercise entries on the page itself ✓. (viii) No control combination throws: p–V at V₀ = 0.5 L with ratio 4, ratio 0.25, n = 0.1 mol, T = 100 K, V = 50 L, triatomic isobaric at ratio 4, and the Carnot at γ = 1.05 with T_h = 1200 K / T_c = 50 K (r = 4.02×10²⁷ — finite, no NaN) and T_c pushed above T_h (clamped to 199 K with the warning printed) all run cleanly; the MB band with the lower edge above the upper edge is handled by swapping the two bounds.
- **B — fixed timestep.** The only time integration in the three panels is the MB parade, which uses a fixed 1/60 s step **per frame with no accumulator**; `elapsed` is integrated with the raw variable `dt` from `Phys.animate`. Measured frame-rate dependence and the required fix are in the MAJOR finding above. The p–V and Carnot panels integrate nothing in time — their "numeric" results are spatial quadratures over the path, so the fixed-timestep rule does not apply to them.
- **C — rendering.** `plotFrame` begins with `ctx.clearRect(0, 0, st.w, st.h)` (page line 4421) and `drawParade` clears explicitly; the instrumented run shows exactly **one clearRect per canvas per frame** (3 frames → 3 clears on each of the six canvases) ✓. All six canvases have an `aria-label` ✓ (lines 3092, 3176, 3208, 3273, 3304, 3371). Axes carry units: "V (L)", "p (bar)", "T (K)", "S (J/K)", "v (m/s)", "f(v)  (1/(m/s))" ✓ — the exceptions are the inset's bare "T" (MINOR above) and the parade's unit-less strip labels (NIT above). Each panel has a legend block ✓, with the mismatches listed as MINOR above. `Phys.canvasStage` handles devicePixelRatio (`canvas.width = Math.round(W*dpr)`, `ctx.setTransform(dpr,0,0,dpr,0,0)`) and re-lays out through a `ResizeObserver`, so there is no blur; the backing store matches the CSS box exactly. Text is drawn in 11–12 px sans-serif; the only legibility failure found is the overlapping speed labels (MINOR above).
- **D — interactivity.** Every control the panels present is read by the JS and reaches the model: p–V — n, gas, T₀, V₀, p_ref, process, ratio, γ (all eight wired at page line 4820); Carnot — T_h, T_c, n, V_min, γ, device (all six wired at 5102); MB — gas, T, N, band lo, band hi (all five wired at 5424). The process, gas and device `<select>` elements are read through `pick()` and updated through the "input" event, which `<select>` fires in current browsers. Behaviour was confirmed by executing the code: changing the process changes the path and every printed quantity; changing γ moves the grey reference adiabat (its top moves from y = 384.9 to 556.6 px) but not the adiabatic path (MAJOR above); changing p_ref rescales the y-axis but not p_A (MAJOR above); the mouse drag of state B works (dragging 200 px left took V_B from 10 L to 7.079 L) but only moves the volume (MINOR above); the MB N slider visibly changes the sample size and the convergence; the Carnot device selector flips the cycle to 1 → 4 → 3 → 2 → 1 and changes the reported coefficient ✓. No control is drawn but never read, and no read control is completely inert.
- **E — honesty of the prose.** Every read-out the panels promise is actually printed: the p–V panel prints n/gas/C_V/C_p/γ, states A and B, the path, the numeric and analytic work with the relative difference, ΔE_int, Q, ΔS_sys/ΔS_surr/ΔS_univ with a reversible/irreversible verdict, the reservoir temperature, and the p_ref sentence ✓; the Carnot panel prints T_h/T_c/n/γ/V_min, r, all four states, ΔS, Q_h/Q_c/W, e_C and 1 − Q_c/Q_h, the T–S and p–V areas with the relative difference, K_ref/K_HP/K_HP − K_ref and the device line ✓; the MB panel prints the gas constants, the three speeds and their ratios, the numeric normalisation and its deviation, the band probability, the sample mean and rms with their deviations, ½m⟨v²⟩ vs 3/2 kT, the 1 mol-at-1-atm volume and energy, the pressure from the sampled ⟨v²⟩, and the parade counters ✓. The false statements found are the free-expansion sentence (CRITICAL), the T₁/T_B prose (MAJOR), the two slider labels (MAJOR), the "(work BY the gas, forward)" string in reverse mode (MINOR), the Carnot's "grey dashed" legend (MINOR), the legends' omissions (MINOR), and the section intro's "overlays" (MINOR).
- **F — accessibility / robustness.** All six canvases carry aria-labels; the read-outs are plain text in `.sim-readout`. Guard against extreme inputs: the read-out's own clamps are in place (`slider()` clamps and writes the value back, the read-out prints a "warning: … clamped to …" line, and the Carnot T_c slider is clamped to T_h − 1). No unguarded division, `log`, `sqrt` or `asin` of a possibly negative argument was found: the only divisions are by `VAL`, `V2`, `V4`, `m.vmean` and `m.vrms`, all guarded with `Math.max(…, 1e-6/1e-9)`, and every logarithm has a positive argument (`T/TA`, `V/VA`, `2`, `Th/Tc`). The one unbounded quantity is the Carnot adiabatic ratio r = (T_h/T_c)^{1/(γ−1)}, which reaches 4.0×10²⁷ at the extreme corner (γ = 1.05, T_h = 1200 K, T_c = 50 K); it stays finite and the panel does not throw, but the p–V diagram degenerates (see the CRITICAL finding, which makes the printed relative difference 1.2×10²⁶ there).
- **Exam and exercise cross-checks.** `project/docs/exams/exam-analysis.md` and `project/docs/exams/exams-2024-2025.md` were used to check every exam citation on the three panels, and the paper fragments in `project/docs/exams/papers/` (201708.md, dec2024.md, dec2025.md) to confirm the content of the cited questions. Every exercise anchor cited by the panels exists on the page (T2-39, T2-42, T2-58, T2-70, T3-28, T3-42, T3-45, T3-57, T3-69, T3-77, T4-19, T4-22, T4-23, T4-30, T4-39, T4-61 — each present exactly once); the weekly-set references (20260916-1, 20260916-2, 20260930-2, 20260909-2) are plain text, not links, so there is no broken anchor.

## Uncertainties

- **No PDF was opened**, per the brief. Everything above comes from `.md`, `.js` and `.html` files only. The exercise and exam claims were checked against the excerpts quoted on the page itself, against `project/docs/exams/exam-analysis.md`, `project/docs/exams/exams-2024-2025.md` and the paper fragments in `project/docs/exams/papers/`, and against my own recomputation in Python — not against the original exam PDFs or the official solution PDFs, which I did not open.
- The Summer 2025 exam-citation finding rests on the two analysis documents and on the item count (15) stated in `exams-2024-2025.md` lines 57 and 153; I did not open the Summer 2025 paper fragment itself (`project/docs/exams/papers/summer2025.md` may not exist — I did not check for it), but a 15-item paper cannot contain Q16, Q17 or Q19, and both analysis documents independently record zero thermodynamics items for that sitting.
- The claim that the MB simulation reproduces the official answers (177 m/s, 0.034, 260 m/s) was verified numerically from the physical constants, and agrees with the official answers quoted in the page's own exercise entries; I did not open the official solution text (`project/extracted/text/…Thermodynamics…txt`) to confirm that the quoted official values are themselves transcribed correctly.
- The Carnot `γ` default of 1.67 is the diatomic value; the brief (§8.2) specifies 5/3, so that default is correct. The p–V panel's triatomic model (`d = 6`, `C_V = 3R`) is correct for a non-linear triatomic even though the brief says `4R/3` — I treated the brief as the error there, and did not raise a finding against the implementation.
- My harness models the browser's canvas sizing with a 900 px-wide container; the exact pixel positions quoted for off-canvas labels therefore depend on the real container width. The findings that depend on absolute pixels (the off-canvas band label, the off-canvas "adiabat, γ" label, the overlapping speed labels) were all reproduced at more than one plausible width, and the underlying cause (a coordinate computed from a world value outside the current axis range) is width-independent.
- I did not test the simulations in a real browser (no rendering/visual regression check), so purely visual aspects such as the exact overlap of the speed labels were inferred from the measured font metrics and label positions rather than from a screenshot.
