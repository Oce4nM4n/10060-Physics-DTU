# Repair brief — magnetic-fields-forces

Generated from the independent verifier's report (`verify:magnetic-fields-forces`, verdict FAIL).

**Work through every finding below.** For each one: decide REAL or REJECT, and say why in
your final report. If REAL, apply the fix (or a better one you can defend). If you reject one,
say so explicitly with the evidence — do not silently skip it.

Do NOT edit any file outside the ones named in the ownership section of your task prompt.
Do NOT open any PDF. Read only `project/extracted/text/*.txt`, `project/extracted/notebooks/*.txt`
and the files inside this repository.

## Finding 1 — MAJOR / numerics

- **location:** project/web/topics/magnetic-fields-forces/index.html, simulation 3 "Wire in a magnet gap": model() lines 4129-4140 (const lBot / slantLen / slantIn / Fbot / Fslant / Fup), draw() lines 4194-4199 (arrow length uses m.Fup but the label prints m.Fbot) and the live read-out lines 4218-4230 (Fseg, Fchord, m.chord)
- **problem:** The vertical force on the bent bottom is double counted, so the simulation over-reports the lifting force by exactly 2*N*I*B*|bend|. With B into the page, F_y = I*B*dx, so only the HORIZONTAL extent of the in-gap path contributes. lBot is already that clipped horizontal extent (xL -> xR clipped to the gap edges), and it already contains the slants' horizontal projection |bend| each; Fslant then adds the slants a second time, and adds their FULL length (2*|bend|*sqrt(2), never clipped to the gap width). With the page's own defaults (N = 10, I = 1.00 A, B = 0.50 T, gapW = 0.08 m, coilW = 0.04 m) and bend = 0.030 m the page reports F_up = 0.700 N and plots that on the F_net curve, while an exact segment-by-segment integration of I dl x B over the geometry the page actually draws - the polyline (xL, yB-|bend|) -> (-coilW/2, yB) -> (+coilW/2, yB) -> (xR, yB-|bend|) clipped to the gap rectangle - gives 0.400 N. Reproduced table (sim F_up / exact F_up / error): bend 0.000 -> 0.2000 / 0.2000 / 0.0000; 0.005 -> 0.3000 / 0.2500 / 0.0500; 0.010 -> 0.4000 / 0.3000 / 0.1000; 0.020 -> 0.6000 / 0.4000 / 0.2000; 0.030 -> 0.7000 / 0.4000 / 0.3000 N. The error equals 2*N*I*B*|bend| exactly and grows without bound as bend grows. Consequences: the "net vertical force", the "does the coil lift the load?" yes/no, the scale reading and the whole F_net graph are wrong whenever bend != 0 (75 % too high at bend = 0.030 m). Two further defects in the same block: the green arrow's LENGTH is scaled with m.Fup while its LABEL prints m.Fbot (0.40 N), so the drawn arrow and its number disagree; and the read-out's "analytic segment force N I B l = ... numeric segment force = ... (they agree by construction)" compares one variable (Fseg) with itself, so the advertised analytic-vs-numeric check is vacuous. The "endpoint-theorem check" line is also meaningless: it uses m.chord = lBot + 2*|bend| (an in-gap wire LENGTH) as if it were |L_AB|, but L_AB is a displacement vector, so only its component perpendicular to B (the clipped horizontal extent lBot) enters, and the check can never fail.
- **fix:** Replace lines 4130-4135 with a single, non-double-counted force: var Fup = P.N * P.I * P.B * lBot; (drop slantLen, slantIn and Fslant; set Fbot = Fup so the arrow label at line 4198 matches its length). For full correctness when the slanted tips dip below the gap (possible for gapH <= 0.02 m), compute the lift segment-wise instead, e.g. var Fup = P.N * P.I * P.B * inGapHorizontalExtent(bottomPolyline, gapRect); where inGapHorizontalExtent clips each of the four pieces of the bottom polyline to the gap rectangle and sums |dx|. In the read-out, set var chord = m.lBot; and label it "in-gap horizontal extent dx (the component of L_AB perpendicular to B)", and print the two forces from genuinely different expressions instead of Fseg twice.

## Finding 2 — MINOR / content

- **location:** project/web/topics/magnetic-fields-forces/index.html, exercise index row DEX9-Q5, line 2948 (and the matching read-out label "in-gap length of the bottom = ..." at line 4225)
- **problem:** The stated reason is wrong. "Bending the bottom so that more of the wire sits inside the gap increases the lifting force, because only the in-gap length counts" - the lift is fixed by the in-gap HORIZONTAL EXTENT (the component of the in-gap path perpendicular to B, via the endpoint theorem F = I*L_AB x B), not by the in-gap path length. Bending adds wire length inside the gap while adding no horizontal extent beyond the gap edges, so the length argument gives the wrong mental model (and, combined with the finding above, the wrong numbers). The read-out label compounds this by calling the horizontal extent lBot an "in-gap length".
- **fix:** Replace the answer cell with: "Bending the bottom so that more of the wire sits inside the gap increases the lifting force, because only the horizontal extent of the wire inside the gap (the component of L_AB perpendicular to B) contributes - the extra wire length itself does not." Rename the read-out field to "in-gap horizontal extent = ...".

## Finding 3 — MINOR / physics

- **location:** project/web/topics/magnetic-fields-forces/index.html, Derivation 4.8, step 2, lines 825-827
- **problem:** "The two sides of length a each feel a force of magnitude F = I a B, and by the right-hand rule these two forces are equal, opposite and parallel to vec B - they form a couple." The force on a segment is F = I l x B; for the sides of length a, l is perpendicular to B, so the force is PERPENDICULAR to B (and to the plane of the loop), not parallel to it. A force parallel to B would have zero moment about the loop's centre and could not produce the couple/torque tau = I a B b that the next step computes; it also contradicts step 3, which correctly notes that the sides of length b (parallel to B) feel no force at all because sin(theta) = 0.
- **fix:** Change step 2 to: "The two sides of length a each feel a force of magnitude F = I a B, and by the right-hand rule these two forces are equal, opposite and perpendicular to vec B (and to the plane of the loop) - they form a couple."

## Finding 4 — MINOR / physics

- **location:** project/web/topics/magnetic-fields-forces/index.html, Derivation 4.11, step 3, lines 995-998
- **problem:** "The mean over a half turn is <tau> = (2/pi) * integral from 0 to pi/2 of tau_max sin(phi) dphi = (2/pi) tau_max." The integral limits span a QUARTER turn while the text says half a turn, and the prefactor 2/pi is the reciprocal of the quarter-turn length (pi/2). As written this is the mean over [0, pi/2], which happens to equal the mean over [0, pi] only because sin(phi) is symmetric on that interval; the number (2/pi) tau_max is correct, but the displayed equation does not compute what the sentence claims.
- **fix:** Replace with: "The mean over a half turn is <tau> = (1/pi) * integral from 0 to pi of tau_max sin(phi) dphi = (2/pi) tau_max [-cos(phi)] from 0 to pi = (2/pi) tau_max."

## Finding 5 — MINOR / physics

- **location:** project/web/topics/magnetic-fields-forces/index.html, simulation 2 "A current loop in a magnetic field", model-assumption bullet at lines 2669-2670; implementation at lines 3946-3949 (loop corners) and 3975-3978 (dashed rotation axis drawn along z)
- **problem:** "Rotation is about the axis through the centre normal to the loop's plane" contradicts the implementation. The loop's four corners are placed at +/-h/2 along hHat and +/-w/2 along z, so the loop's plane is spanned by hHat and z and CONTAINS the z-axis; the dashed rotation axis is drawn along z (ax0 = proj(cx, cy, -S*0.9), ax1 = proj(cx, cy, +S*0.9)). The axis therefore lies IN the loop's plane - the coil tumbles about a diameter, like a bar magnet - not normal to it. (The rest of the model is consistent with a z-axis rotation: mu is drawn in the xy-plane, B along +x, so tau = mu x B points along +/-z.)
- **fix:** Replace the bullet with: "Rotation is about the axis through the centre that lies in the loop's plane, parallel to the side of length w (the z-axis in the drawing); the loop tumbles about a diameter and the dipole moment vec mu stays perpendicular to that axis."

## Finding 6 — MINOR / physics

- **location:** project/web/topics/magnetic-fields-forces/index.html, simulation 2 model-assumption bullet at lines 2664-2668 and the code line Il = mass * (P.w * P.w + P.h * P.h) / 12 (init(), line 3946)
- **problem:** The stated moment of inertia I_loop = N rho 2(w+h) A_wire (w^2 + h^2)/12 is the SOLID-LAMINA (rectangular plate) formula, but the object is a thin wire frame (the bullet itself says it is computed from the rectangle, an assumed wire density and an assumed wire cross-section A_wire). For a wire frame the correct value about the axis normal to the plane is m(w+h)^2/12, and about the axis the simulation actually uses (the in-plane axis parallel to the w-side) it is m w^2 (w + 3h)/(12(w+h)). With the defaults (N = 80, w = 0.03 m, h = 0.02 m, rho = 8960 kg/m^3, A_wire = 1e-6 m^2, m = 0.07168 kg) the coded value is I = 7.765e-6 kg m^2, while the wire-frame value about the axis used is 9.677e-6 kg m^2 (and 1.493e-5 kg m^2 about the normal axis) - verified by numerically integrating the frame. The consequence is a wrong small-oscillation period: the coded value gives T = 0.179 s, the correct in-plane-axis value gives T = 0.199 s (omega_0 = 31.5 rad/s instead of 35.2 rad/s).
- **fix:** Use the wire-frame expression for the axis the loop rotates about: Il = mass * P.w * P.w * (P.w + 3 * P.h) / (12 * (P.w + P.h)); and restate the bullet as "I_loop = N rho 2(w+h) A_wire * w^2 (w + 3h)/(12(w+h)), the thin rectangular wire frame about the in-plane axis parallel to the side of length w". (If the axis normal to the loop's plane is wanted instead, redraw the loop so the axis is normal and use Il = mass * Math.pow(P.w + P.h, 2) / 12;.)

## Finding 7 — MINOR / content

- **location:** project/web/topics/magnetic-fields-forces/index.html, simulation 1 model-assumption bullet at lines 2558-2559
- **problem:** "Non-relativistic mechanics. The read-out flags v > 0.1c." is false: no such flag exists in the simulation's read-out code. The only relativistic warning on the page is inside calculator 2 (line 3364), and the sim-1 speed slider (line 2598) allows v up to 3e8 m/s - about c - with nothing in the canvas read-out to warn the student. The page therefore relies on an unfulfilled promise for a stated assumption.
- **fix:** Either implement the flag in the sim-1 read-out, e.g. var cLight = 2.998e8; if (v > 0.1 * cLight) rel += " | v = " + (v / cLight).toFixed(2) + " c: the non-relativistic formulas (r = m v/|q|B, T = 2 pi m/(|q|B)) no longer hold"; or delete the sentence "The read-out flags v > 0.1c." from the assumption bullet.

## Finding 8 — MINOR / content

- **location:** project/web/topics/magnetic-fields-forces/index.html, section #simulations intro paragraph, lines 2532-2537
- **problem:** "Three simulations. Each one integrates the equations of motion on a fixed timestep (an accumulator, never the raw frame interval) and compares the numerical result with the analytic solution, so you can see for yourself that the integrator is right. The dashed curve is always the analytic prediction; the solid curve is the numerical integration." This is false for simulation 3, which is a static model: it integrates nothing, uses no timestep and no accumulator, and its dashed red line is the weight threshold mg, not an analytic prediction; its only curve is F_net versus gap height, evaluated directly from model(). (Simulations 1 and 2 do satisfy the claim: both use a fixed-step accumulator and compare with the analytic solution.)
- **fix:** Rewrite as: "Two of the simulations integrate the equations of motion on a fixed timestep (an accumulator, never the raw frame interval) and compare the numerical result with the analytic solution, so you can see for yourself that the integrator is right; there the dashed curve is the analytic prediction and the solid curve the numerical integration. The third simulation is a static model: it evaluates the Lorentz force on a bent wire in the pole gap and plots the resulting lift against the gap height, with the dashed line marking the load's weight mg."

## Finding 9 — MINOR / content

- **location:** project/web/topics/magnetic-fields-forces/index.html, formula F14 (Hall effect), worked example (b), lines 1527-1531
- **problem:** "A thousand times the copper voltage - because graphene has a carrier density a thousand times smaller" misattributes the ratio. With the page's own numbers, V_H = IB/(n t q) for the copper strip and V_H = IB/(n_2D q) for graphene, so V_graphene/V_copper = (I_g/I_cu)(B_g/B_cu)(n_cu t_cu / n_2D) = (1e-6/10)(12/1.0)(8.3e28 * 1e-4 / 1e16) = 1e-7 * 12 * 8.3e8 = 996 ~ 1000. The density factor is 8.3e8, not 1e3, and the dominant factor is that the graphene device carries 10^7 times less current - exactly the point of the source (note 9: "en ti millioner gange mindre strøm giver en tusind gange større spænding"). The computed values 7.5 uV and 7.5 mV are correct; only the explanation is wrong.
- **fix:** Replace the sentence with: "A thousand times the copper voltage: the graphene device carries 10^7 times less current, but its sheet density n_2D = 1.0e16 m^-2 is 8.3e8 times smaller than the copper strip's n t = 8.3e24 m^-2, and the field is 12 T instead of 1 T - 1e-7 * 12 * 8.3e8 ~ 1e3."


---

## Additional finding from the GLOBAL verifier (`verify:global`)

[MINOR] content @ /Users/ayushman/02-Resources/Physics/project/web/topics/magnetic-fields-forces/index.html line 2035 (Category 5.4 worked-examples table, "Hard" row)
PROBLEM: The worked example prints the correct numeric expression but labels it with the wrong quantity: "<strong>B</strong> — $F = 2mg/(Bl)$; the lower pulley carries two strands". $2mg/(Bl)$ is a current (A), not a force (N); the force in the balance is $F = BIl = 2mg$. As written, a student reading the row learns that a force equals 2mg/(Bl). The surrounding rows in the same table (lines 2033-2034) correctly use "$F = ...$ N" for forces.
FIX: Change line 2035 to read: "<strong>B</strong> — $I = 2mg/(Bl)$, so the magnetic force $F = BIl = 2mg$; the lower pulley carries two strands".


### Cards without a status label (2 of 20)

* card 15 — `$$R_H = \frac{V_H}{I} \qquad |R_H| = \frac{h}{|\nu| e^2}\ \ (\nu\in\mathbb{Z})$$`
* card 19 — `$$B_{\text{wire}} = \frac{\mu_0 I}{2\pi r} \qquad \frac{F}{L} = \frac{\mu_0 I_1I_2}{2\pi r} \qquad \frac{m}{q} = B^2E_0R`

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
