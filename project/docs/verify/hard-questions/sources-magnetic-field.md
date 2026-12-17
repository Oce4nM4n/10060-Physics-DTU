# Hard questions — repair brief: sources-magnetic-field

*Critic verdict:* PASS_WITH_MINOR &nbsp;&nbsp; *questions checked:* 5 &nbsp;&nbsp; *hardest question:* Field beyond the end of a finite solenoid: integrate, don't idealise

Every finding below survived an adversarial verification pass: a second agent tried to refute it and could not. Each entry states where the defect is, what is wrong, and the concrete repair.

A finding here may ALREADY have been applied by an earlier repair wave.  Open the question and check that the defect is still there before you change anything; if it is gone, say so instead of repairing it again.

The file under repair is `project/docs/hard-questions/sources-magnetic-field.json`.

## F1 — MINOR

* **Category:** physics
* **Question:** `sources-magnetic-field/HQ-2`
* **Where:** solution, route paragraph: "Route: treat the solenoid as a stack of loops. A slice $dz'$ at position $z'$ contains $n\,dz'$ turns ($n = N/L$) and contributes" — and the formula it produces, $B = \frac{\mu_0 n I}{2}\left[\frac{u}{\sqrt{R^2+u^2}}\right]_{u=z_P-L}^{u=z_P}$

**Problem.** The solution introduces a finite-solenoid formula and never states its validity conditions, although the brief's non-negotiable ground rule 4 ("State the validity conditions of every formula you use") and CONVENTIONS.md §9.6 ("Never present a formula without its validity conditions") require it, and the other four questions in this same set each close with an explicit validity sentence (HQ-1's route paragraph lists them; HQ-3: "Validity: the wire is long compared with the distances involved..."; HQ-4: "Validity: tightly wound toroid, steady current..."; HQ-5: "Validity: one dominant carrier type, $\vec B \perp \vec I$..."). Part (b) does say when the IDEAL formula $B = \mu_0 n I$ may be used, but nothing constrains the stack-of-loops formula that actually produces the answer in (a) and (c): steady current (magnetostatics), a thin winding of uniform turn density treated as a continuum, and neglect of the finite thickness of the winding.

**Fix.** Append one sentence to the route paragraph of HQ-2's solution, immediately after the sentence "directed along the axis for every slice, so the magnitudes add.", reading: "Validity: a steady current, a thin winding of uniform turn density treated as a continuum (the turn spacing $1/N = 2.5\,\mathrm{mm}$ is far below $R = 60\,\mathrm{mm}$), and a field point on the axis; the finite thickness of the winding is neglected." (Alternatively insert the same sentence just before the closing "Validity" line that the other four questions carry.)

*Verified by:* Confirmed. The quoted route paragraph is verbatim (HQ-2 solution, line 31) and the finite-solenoid formula B = (mu0 n I/2)[u/sqrt(R^2+u^2)] produces the answers in (a) and (c) with no validity statement anywhere: a scan of HQ-2's solution for 'Validity'/'valid for' returns 0 hits, while HQ-1 ('valid for a thin circular loop, steady current, and a field point on the axis'), HQ-3 ('Validity: the wire is long compared with the distances involved...'), HQ-4 ('Validity: tightly wound toroid, steady current...') and HQ-5 ('Validity: one dominant carrier type, B perp I...') each carry one. The rule is not the reviewer's invention: HARD-QUESTIONS-BRIEF.md section 2 ground rule 4 ('State the validity conditions of every formula you use'), CONVENTIONS.md section 9.6 ('Never present a formula without its validity conditions'), and the checklist used to run this critique (project/tools/wave9-critique-hard-questions.js line 186, 'the validity conditions of any formula used are stated') all require it; part (b) covers only the ideal formula mu0 n I. Two caveats for the repair: the suggested parenthetical 'turn spacing 1/N = 2.5 mm' is dimensionally wrong (1/N is not a length; the axial turn spacing is L/N = 0.40/400 = 1.0 mm, n = N/L = 1000 m^-1), and the on-axis condition is already supplied by the problem ('Point P is on the solenoid's axis'), so the added sentence should carry only the remaining conditions (steady current, thin winding of uniform turn density treated as a continuum, negligible winding thickness).

## F2 — NIT

* **Category:** arithmetic
* **Question:** `sources-magnetic-field/HQ-1`
* **Where:** solution, part (c): "$$B_{\mathrm{dip}} = 10^{-7}\frac{2(0.226)}{(0.09197)^3} = 5.82\times10^{-5}\,\mathrm{T} = 58.2\,\mu\mathrm{T},$$" (preceded by "$\mu = I\pi R^2 = 0.226\,\mathrm{A\,m^2}$")

**Problem.** The printed substitution does not produce the printed result: $10^{-7}\cdot 2 \cdot 0.226 / 0.09197^3 = 5.8103\times10^{-5}\,\mathrm{T} = 58.1\,\mu\mathrm{T}$, not $5.82\times10^{-5}\,\mathrm{T} = 58.2\,\mu\mathrm{T}$. The stated 58.2 uT is the correctly rounded value of the UNROUNDED inputs ($\mu = I\pi R^2 = 0.2261947\,\mathrm{A\,m^2}$ gives 58.1523 uT), and the downstream figures are correct (exact value 58.152 uT, overshoot factor 58.1523/13.0900 = 4.4425 -> 4.44), so only the printed line is inconsistent; a student who plugs in the printed 0.226 gets 58.1 uT and concludes they have erred.

**Fix.** Print the dipole moment to four figures so the displayed substitution reproduces the displayed result: replace "$\mu = I\pi R^2 = 0.226\,\mathrm{A\,m^2}$" with "$\mu = I\pi R^2 = 0.2262\,\mathrm{A\,m^2}$" and keep the following line as "$$B_{\mathrm{dip}} = 10^{-7}\frac{2(0.2262)}{(0.09197)^3} = 5.82\times10^{-5}\,\mathrm{T} = 58.2\,\mu\mathrm{T},$$" ($10^{-7}\cdot2\cdot0.2262/0.09197^3 = 5.8155\times10^{-5}\,\mathrm{T} = 58.2\,\mu\mathrm{T}$). Equivalently, print the unrounded substitution: "$B_{\mathrm{dip}} = 10^{-7}\frac{2(0.226195)}{(0.0919705)^3} = 5.82\times10^{-5}\,\mathrm{T}$". The answer field's "58.2\,\mu\mathrm{T}" and the trap's "factor 4.44" stay unchanged.

*Verified by:* Confirmed by re-computation (.venv/bin/python -I): 10^-7 * 2 * 0.226 / 0.09197^3 = 5.8103e-5 T = 58.103 uT, so the printed chain '$B_{dip} = 10^{-7} 2(0.226)/(0.09197)^3 = 5.82e-5 T = 58.2 uT$' is false as printed (the quoted line is verbatim at HQ-1 solution, line 16). The printed 58.2 uT is nonetheless the correctly rounded value of the unrounded inputs (mu = I*pi*R^2 = 0.2261947 A m^2, y = R*sqrt(2^(2/3)-1) = 0.0919705 m gives 58.1523 uT), and the downstream figures are correct (exact field at the half-maximum point 18.510 uT vs B(0)/2 = 13.090 uT; overshoot 58.1523/13.0900 = 4.4425 -> 4.44; y = 0.09197 m = 0.766 R = 0.77 R), so only the printed substitution is inconsistent - a student plugging the printed 0.226 gets 58.1 uT and appears to have erred. Same class of last-digit misprint confirmed in earlier rounds of this set (project/docs/verify/hard-questions/findings.json).

## F3 — NIT

* **Category:** format
* **Question:** `sources-magnetic-field/HQ-2`
* **Where:** problem, part (c): "(c) As a check, compute the field at the end face ($d = 0$) and compare it with the field at the centre." (and solution, part (c): "End face ($d = 0$, so $z_P = L = 0.40\,\mathrm{m}$)")

**Problem.** The symbol d is used without ever being defined. It appears only in this parenthetical in the problem statement and then again in the solution, while every other quantity the question needs (N, L, R, I, the 10.0 cm offset, the axial direction) is introduced explicitly. The reader can guess that d is the distance from the near end face, but the brief's self-containment rule ("Give all the data they need", critique item E: "Is a symbol used without being defined?") is not met by a guess.

**Fix.** Define d in the problem statement's first paragraph and keep part (c) as it is: change "Point $P$ is on the solenoid's axis, $10.0\,\mathrm{cm}$ beyond one end." to "Point $P$ is on the solenoid's axis, $10.0\,\mathrm{cm}$ beyond one end (call that distance $d$ from the end face), so $d = 10.0\,\mathrm{cm}$ here." Alternatively remove the symbol from part (c): "(c) As a check, compute the field on the axis in the plane of the end face (i.e. at the end of the winding, $z_P = L$) and compare it with the field at the centre."

*Verified by:* Confirmed by scanning HQ-2's problem string: the only occurrence of the symbol is the parenthetical '($d = 0$)' in part (c) (quoted verbatim, line 30). The first paragraph defines N, L, R, I and says only 'Point P is on the solenoid's axis, 10.0 cm beyond one end' - no d; and the course's own notation list (project/docs/topics/sources-magnetic-field.md line 47) does not define d either, so nothing in the set fixes its meaning; it reappears in the solution ('End face ($d = 0$, so $z_P = L = 0.40 m)', line 31). This is the exact case the checklist for this set asks about (project/tools/wave9-critique-hard-questions.js, item E: 'Is a symbol used without being defined?'), and the brief's problem rule 'Give all the data they need'. Impact is cosmetic - a reader can infer d = distance beyond the end face - but the symbol is genuinely undefined and the proposed one-line fix is safe and does not touch the physics.

## F4 — NIT

* **Category:** arithmetic
* **Question:** `sources-magnetic-field/HQ-2`
* **Where:** solution, part (a): "$$\frac{0.50}{\sqrt{0.060^2+0.50^2}} - \frac{0.10}{\sqrt{0.060^2+0.10^2}} = 0.99288 - 0.85749 = 0.13538,$$"

**Problem.** The displayed subtraction is false: 0.99288 - 0.85749 = 0.13539, not 0.13538. The bracket really is 0.13538391 (from 0.99287684 - 0.85749293), which rounds to 0.13538, so the value used downstream ($B = 2.13\times10^{-4}\,\mathrm{T} = 213\,\mu\mathrm{T}$) is correct - but a student who subtracts the printed numbers gets a contradiction that looks like an error in the question.

**Fix.** Print one more digit on the two terms so the subtraction works as shown: "$$\frac{0.50}{\sqrt{0.060^2+0.50^2}} - \frac{0.10}{\sqrt{0.060^2+0.10^2}} = 0.992877 - 0.857493 = 0.135384,$$" (0.992877 - 0.857493 = 0.135384, and the bracket's true value is 0.1353839). The next line "$B = \frac{(4\pi\times10^{-7})(1000)(2.50)}{2}(0.13538) = 2.13\times10^{-4}\,\mathrm{T}$" and the answer field are unaffected and stay as they are.

*Verified by:* Confirmed by re-computation: 0.99288 - 0.85749 = 0.13539, not the printed 0.13538. The two printed terms are the correct 5-dp roundings of 0.99287684 and 0.85749293 and the bracket's true value is 0.13538391 (which does round to 0.13538), so the downstream B = (4*pi*1e-7)(1000)(2.50)/2 * 0.13538 = 2.1266e-4 T = 213 uT and the answer field are correct - but the displayed subtraction, quoted verbatim at HQ-2 solution line 31, is arithmetically false and a student checking it with a calculator gets 0.13539. The proposed fix (print 0.992877 - 0.857493 = 0.135384) reproduces the true bracket.

## F5 — NIT

* **Category:** arithmetic
* **Question:** `sources-magnetic-field/HQ-2`
* **Where:** solution, part (c): "bracket $= \dfrac{0.40}{\sqrt{0.060^2+0.40^2}} - 0 = 0.98893$, giving $B = 1.55\,\mathrm{mT}$"

**Problem.** $0.40/\sqrt{0.060^2 + 0.40^2} = 0.98893635\ldots$, which rounds to 0.98894 at five decimal places; the printed 0.98893 is a truncation, not a rounding. The downstream value is unaffected (0.98893 and 0.98894 both give $B = 1.5534\times10^{-3}\,\mathrm{T} = 1.55\,\mathrm{mT}$), so only the printed digit is wrong.

**Fix.** Replace "0.98893" with "0.98894" in that bracket. Nothing else in HQ-2 changes (the answer field's "end face $1.55\,\mathrm{mT}$" is already correct).

*Verified by:* Confirmed by re-computation: 0.40/sqrt(0.060^2 + 0.40^2) = 0.98893635..., whose correct 5-dp rounding is 0.98894; the file prints 0.98893 (a truncation, not a rounding). Quoted verbatim at HQ-2 solution line 31. Impact is nil - 0.98893 and 0.98894 both give B = 1.5534e-3 T = 1.55 mT, and the answer field's 'end face 1.55 mT' is unaffected - but every comparable intermediate in the same solution is rounded rather than truncated (0.99288, 0.85749, 0.13538, 1.9157), so this is a real (if trivial) internal inconsistency in the last printed digit. It is the weakest of the four arithmetic nits here.

## F6 — NIT

* **Category:** arithmetic
* **Question:** `sources-magnetic-field/HQ-3`
* **Where:** solution, part (a): "$$F = 107\,\mu\mathrm{N} - 24.6\,\mu\mathrm{N} = 82.1\,\mu\mathrm{N}$$"

**Problem.** The displayed subtraction is false: 107 - 24.6 = 82.4, not 82.1. The true net force is 106.6667 - 24.6154 = 82.0513 uN, which rounds to 82.1 uN, so the answer is right; but the printed line is arithmetically wrong and a student checking it with a calculator finds 82.4 uN and is left thinking the question is inconsistent.

**Fix.** Write the subtraction with one more digit on the first term: "$$F = 106.7\,\mu\mathrm{N} - 24.6\,\mu\mathrm{N} = 82.1\,\mu\mathrm{N}$$" (106.7 - 24.6 = 82.1, and the exact net is 82.0513 uN). The answer field's "net $F = 82.1\,\mu\mathrm{N}$ toward the wire" and the trap text stay unchanged.

*Verified by:* Confirmed by re-computation: 107 - 24.6 = 82.4, not the printed 82.1. The exact values are F1 = i*l*B(h1) = (4.00)(0.40)(6.6667e-5) = 106.667 uN and F2 = (4.00)(0.40)(1.5385e-5) = 24.615 uN, net 82.051 uN, which rounds to 82.1 uN - so the answer field's 'net F = 82.1 uN toward the wire' is right and only the displayed subtraction, quoted verbatim at HQ-3 solution line 46, is false. The proposed fix (106.7 uN - 24.6 uN = 82.1 uN) is correct. This line is independent of the placement/current-sense issue in finding 0 and stands on its own.
