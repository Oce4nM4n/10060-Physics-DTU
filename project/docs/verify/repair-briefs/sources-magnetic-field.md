# Repair brief — sources-magnetic-field

Generated from the independent verifier's report (`verify:sources-magnetic-field`, verdict FAIL).

**Work through every finding below.** For each one: decide REAL or REJECT, and say why in
your final report. If REAL, apply the fix (or a better one you can defend). If you reject one,
say so explicitly with the evidence — do not silently skip it.

Do NOT edit any file outside the ones named in the ownership section of your task prompt.
Do NOT open any PDF. Read only `project/extracted/text/*.txt`, `project/extracted/notebooks/*.txt`
and the files inside this repository.

## Finding 1 — MAJOR / physics

- **location:** project/web/topics/sources-magnetic-field/index.html lines 621, 1235 and 1685 (theory section "Exam emphasis - the square loop near a wire"; the formula-cheatsheet block; the quick-reference table row "Loop near a wire", whose Units column reads "N")
- **problem:** All three display the square-loop-near-a-wire force as F = (\mu_0 i I)/(2\pi) (1/h - 1/(h+a)) - the loop side length a is missing. As written the right-hand side has dimension N/m, not N, so it contradicts the table's own unit column ("N") and the page's symbol table (F = M L T^{-2}). It also contradicts the page's own worked example, its "Rearrangements" line (F = i a(B_near - B_far)) and its explicit "Common mistakes: Omitting a" item, all of which use the correct factor a. The official answer for the underlying exam problem is F = 9.45e-6 N, which only follows from the expression WITH a.
- **fix:** Replace the expression in all three places with F = \frac{\mu_0 i I a}{2\pi}\left(\frac{1}{h}-\frac{1}{h+a}\right)  i.e. line 621: $$F = \frac{\mu_0 i I a}{2\pi}\left(\frac{1}{h}-\frac{1}{h+a}\right)$$; line 1235: <div class="f-eq">$$F = \frac{\mu_0 i I a}{2\pi}\left(\frac{1}{h}-\frac{1}{h+a}\right) ; line 1685: \(F = \dfrac{\mu_0 i I a}{2\pi}\left(\dfrac{1}{h}-\dfrac{1}{h+a}\right)\)

## Finding 2 — MAJOR / content

- **location:** project/web/topics/sources-magnetic-field/index.html line 2019 (theory, "Exam links": "December 2024 exam Q24 ... official answer B) I = 2Bl/mg") and line 4398 (exercise-index row DEC2024-Q24: "B) $I = 2Bl/mg$")
- **problem:** The official answer is quoted with the ratio inverted. In the paper (project/extracted/text/10060_..._202412_Exam_pdf.txt, Q24) option B is I = 2mg/(Bl), and the answer key file confirms "Question 24.   B". The page's expression 2Bl/(mg) has dimension 1/A (since [B]=MT^-2I^-1, [l]=L, [m]=M, [g]=LT^-2), i.e. it is not a current at all. A student who follows the page will write down a number with the wrong dimension and the wrong value (the true answer for the paper's numbers is 3.0 A, not 2Bl/(mg)).
- **fix:** Replace both occurrences with the paper's option B: I = 2mg/(Bl). Line 2019: official answer <strong>B) \(I = 2mg/(Bl)\)</strong>; line 4398: <strong>B)</strong> $I = 2mg/(Bl)$

## Finding 3 — MAJOR / physics

- **location:** project/web/topics/sources-magnetic-field/index.html line 684 (theory, Derivation 4 "Interpretation")
- **problem:** The sentence "On the axis the field is parallel to $\vec\mu$ on one side and antiparallel on the other - a bar magnet's field." is wrong. The axial field of a current loop points along +$\vec\mu$ on BOTH sides of the loop (B = (\mu_0/4\pi)(2m/r^3)$\hat m$ on the axis at either end); it does not flip direction when the probe is moved to the other side. The page itself states the opposite twice: the "Common mistakes" list ("The field on the axis points one way for $x > 0$ and the other way for $x < 0$. Wrong: the direction is set by the current sense, not by the sign of $x$.") and the formula-block interpretation for the same loop. As written the paragraph is also internally inconsistent (a bar magnet's own axial field is parallel to its $\vec\mu$ on both sides, so the "bar magnet's field" analogy is broken by the very clause it is used to support).
- **fix:** Replace the sentence with: "On the axis the field points along $+\vec\mu$ on <em>both</em> sides of the loop - the same field pattern as a bar magnet on its axis. The direction is set by the current sense, not by which side of the loop the probe sits on."

## Finding 4 — MAJOR / notebook

- **location:** project/notebooks/Electromagnetism/sources-magnetic-field_main.ipynb line 253 (cell 3) and project/notebooks/Electromagnetism/sources-magnetic-field_biot-savart.ipynb line 120 (cell 2); downstream uses at main.ipynb lines 863, 876, 880, 1033 and biot-savart.ipynb lines 358, 423
- **problem:** MU0_SYMBOLIC = sp.pi / 1e7 is mu_0/4 (pi*1e-7), not mu_0 = 4*pi*1e-7, yet it is used as the permeability in the symbolic Biot-Savart integrations, which additionally divide by 4*sp.pi. Every symbolic field result is therefore 4x too small, and the cells print the wrong number next to the right annotation: the long-wire field prints B(wire) = 5.0e-8*I*L/(r*sqrt(L**2 + r**2)) instead of 2.0e-7*I*L/(r*sqrt(L**2 + r**2)); the L -> infinity limit prints I/(20000000*r) instead of I/(5000000*r), immediately beside the text "(expected mu0 I /(2 pi r))"; the loop field prints B(loop, axis) = 5.0e-8*pi*I*R**2/(R**2 + y**2)**(3/2) instead of 2.0e-7*pi*I*R**2/(R**2 + y**2)**(3/2), i.e. 2.37e-8 T instead of 9.48e-8 T for I = 1 A, R = 0.05 m, y = 0.25 m. The self-check assertions compare against the SAME wrong constant (main line 1033, biot-savart line 423), so they pass silently and the notebooks never catch the error.
- **fix:** In both notebooks change the constant to MU0_SYMBOLIC = 4 * sp.pi * 1e-7   # mu0 for the symbolic work      [T m / A]. The symbolic outputs then become B(wire) = 2.0e-7*I*L/(r*sqrt(L**2 + r**2)), limit L -> infinity : I/(5000000*r), and B(loop, axis) = 2.0e-7*pi*I*R**2/(R**2 + y**2)**(3/2) (9.48e-8 T for the values above); additionally make the self-checks compare against the numeric constant 4*sp.pi*1e-7 rather than MU0_SYMBOLIC so a future constant error cannot self-validate.

## Finding 5 — MINOR / calculator

- **location:** project/web/topics/sources-magnetic-field/index.html line 2674 (parallel-wires-force calculator, step 2)
- **problem:** Step 2 prints "$\dfrac{F}{\ell} = \dfrac{-5.03\times10^{-6}}{2\pi(0.004)} = 2.00\times10^{-4}\,\mathrm{N/m}$" for the default case (I1 = +2 A, I2 = -2 A, r = 0.004 m). A negative numerator over a positive denominator cannot give the positive result printed on the right; the displayed fraction equals -2.00e-4 N/m. The final answer (magnitude) is correct, but the shown step does not follow from the shown substitution.
- **fix:** Print the magnitude in the numerator (or mark the absolute value), e.g.: "$\\dfrac{F}{\\ell} = \\dfrac{|" + sci(MU0 * prod, 2) + "|}{2\\pi(" + fmt(v.separation, 4) + ")} = " + sci(mag, 2) + "\\ \\mathrm{N/m}$"  (i.e. wrap sci(MU0 * prod, 2) in Math.abs and add the absolute-value bars).

## Finding 6 — MINOR / calculator

- **location:** project/web/topics/sources-magnetic-field/index.html line 2673 (parallel-wires-force calculator, step 1)
- **problem:** Step 1 labels the product mu_0*I_1*I_2 with the unit "N m": "$\mu_0 I_1 I_2 = (1.2566\times10^{-6})(2)(-2) = -5.03\times10^{-6}\ \mathrm{N\,m}$". The SI dimension of mu_0*I_1*I_2 is (N/A^2)*A^2 = N, not N*m; the page's own overview states the correct dimension of mu_0*I_1*I_2/(2*pi*r) as N/m, which requires [mu_0 I_1 I_2] = N.
- **fix:** Change the trailing unit string on line 2673 from "\\ \\mathrm{N\\,m}$" to "\\ \\mathrm{N}$".

## Finding 7 — NIT / calculator

- **location:** project/web/topics/sources-magnetic-field/index.html line 2544 (biot-savart-element calculator, step 2)
- **problem:** Step 2 prints the signed current in the numerator: "$\mathrm dB = (1.00\times10^{-7})\frac{(12)(0.0015)(0.363)}{(0.08)^2}$". For a negative current (the calculator accepts negative I to model reversed current) the displayed fraction is negative while the next line states the positive magnitude (+2.80e-7 T), so the shown substitution does not reproduce the shown result. The same class of issue as the parallel-wires steps above.
- **fix:** Either print the magnitude and state the sign convention in the direction step, e.g. fmt(Math.abs(v.current)) in the numerator, or print the signed result and state dB = -2.80e-7 T together with the reversed direction.

## Finding 8 — NIT / html

- **location:** project/web/topics/sources-magnetic-field/index.html line 3051 (parallel-wires simulation legend)
- **problem:** The legend uses the symbol $\vec B_\oplus$ ("its needle points along $\vec B+\vec B_\oplus$ at the real distance $r$ from the wires") but $\vec B_\oplus$ is never defined anywhere on the page - the Earth's field is referred to only as "the Earth's field" in prose and as a numeric 17 uT / 50 uT. The notation is also inconsistent with the rest of the page, which uses $\vec B_1$, $\vec B_2$ for the two wires.
- **fix:** Define the symbol at first use, e.g. "its needle points along $\vec B+\vec B_\oplus$ (where $\vec B_\oplus$ is the Earth's field, 17 uT horizontal) at the real distance $r$ from the wires".


---

## Additional finding from the GLOBAL verifier (`verify:global`)

[MAJOR] physics @ /Users/ayushman/02-Resources/Physics/project/web/topics/sources-magnetic-field/index.html lines 2019 and 4398 (December 2024 exam item DEC2024-Q24)
PROBLEM: The official answer for Dec 2024 Q24 is printed as "I = 2Bl/mg" (line 2019: "official answer <strong>B) \(I = 2Bl/mg\)</strong>"; line 4398: "<strong>B)</strong> $I = 2Bl/mg$"). That is the INVERSE of the correct answer: 2Bl/mg has units of A^-1 (B[l]/[m][g] = T*m / (kg*m/s^2) = 1/A), not amperes. The correct value, from the balance B*I*l = 2mg (the lower pulley carries two strands, so the tension is 2mg), is I = 2mg/(Bl), which has units of A. The extracted paper text confirms option B is I = 2mg/(Bl): "/Users/ayushman/02-Resources/Physics/project/extracted/text/10060_Physics_Polytechnical_Foundation_Spring_2026_12102026_601_PM_202412_Exam_pdf.txt" (option B = 2mg/Bl; option C = 2Bl/mg, which is the distractor the page has mistakenly printed as the key). The same page therefore contradicts /Users/ayushman/02-Resources/Physics/project/web/topics/magnetic-fields-forces/index.html, which gives the same item correctly as 2mg/(Bl) (lines 174, 2025, 2955). A student who trusts sources-magnetic-field will compute a dimensionally meaningless current for the exam's most heavily analysed magnetic-force item.
FIX: Replace the expression at both locations with the official value. Line 2019: change "official answer <strong>B) \(I = 2Bl/mg\)</strong>" to "official answer <strong>B) \(I = 2mg/(Bl)\)</strong>". Line 4398: change "<strong>B)</strong> $I = 2Bl/mg$" to "<strong>B)</strong> $I = 2mg/(Bl)$". (Optionally add the one-line balance used: $F = BIl = 2mg \Rightarrow I = 2mg/(Bl)$.)


### Cards without a status label (1 of 18)

* card 17 — `$$v = \frac{E}{B}\qquad\text{(velocity selector, crossed fields — adjacent topic)}$$`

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
