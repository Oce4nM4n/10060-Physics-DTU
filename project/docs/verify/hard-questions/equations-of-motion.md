# Hard questions — repair brief: equations-of-motion

*Critic verdict:* FAIL &nbsp;&nbsp; *questions checked:* 5 &nbsp;&nbsp; *hardest question:* Explicit Euler's secular energy drift, derived exactly

Every finding below survived an adversarial verification pass: a second agent tried to refute it and could not. Each entry states where the defect is, what is wrong, and the concrete repair.

A finding here may ALREADY have been applied by an earlier repair wave.  Open the question and check that the defect is still there before you change anything; if it is gone, say so instead of repairing it again.

The file under repair is `project/docs/hard-questions/equations-of-motion.json`.

## F1 — MAJOR

* **Category:** arithmetic
* **Question:** `equations-of-motion/HQ-1`
* **Where:** solution, part (d): "\omega_{\mathrm{num}} = \frac{\arctan(\omega_0\Delta t)}{\Delta t} = \frac{\arctan(0.1)}{0.01} = 3.161224\ \mathrm{rad/s}"

**Problem.** The substitution argument is wrong: omega_0*Delta_t = 3.16228*0.0100 = 0.0316228, not 0.1. arctan(0.1)/0.01 = 9.96687 rad/s, so the displayed equality is false and the value 3.161224 rad/s contradicts the expression printed beside it. Recomputed: arctan(0.0316228)/0.01 = 3.1612242 rad/s, so the quoted value is right and only the argument is wrong. (This is the one displayed number in the whole set that is self-contradictory.)

**Fix.** Replace "\frac{\arctan(0.1)}{0.01}" with "\frac{\arctan(0.0316228)}{0.01}", i.e. write: $$\omega_{\mathrm{num}} = \frac{\arctan(\omega_0\Delta t)}{\Delta t} = \frac{\arctan(0.0316228)}{0.01} = 3.161224\ \mathrm{rad/s}.$$ Leave the rest of (d) (0.033 % below omega_0, numerical period 1.987580 s) unchanged.

*Verified by:* REAL — I could not refute it.

1) The quoted text exists verbatim. In /Users/ayushman/02-Resources/Physics/project/docs/hard-questions/equations-of-motion.json (line 18), the `solution` string of question id `equations-of-motion/HQ-1` ("Explicit Euler's secular energy drift, derived exactly") contains, in part (d) "Numerical frequency": `$$\\omega_{\\mathrm{num}} = \\frac{\\arctan(\\omega_0\\Delta t)}{\\Delta t} = \\frac{\\arctan(0.1)}{0.01} = 3.161224\\ \\mathrm{rad/s},$$`. The string `arctan(0.1)` occurs exactly once in the file, so this is not a duplicate and not a mis-location.

2) The arithmetic is genuinely wrong. The problem statement of HQ-1 fixes `k = 10.0 N/m`, `m = 1.00 kg`, `Δt = 0.0100 s`, i.e. `ω0 = sqrt(10) = 3.16228 rad/s`. Hence `ω0·Δt = 3.1622776601683795 × 0.0100 = 0.0316227766…`, NOT 0.1. Recomputed with `.venv/bin/python -I`: `math.atan(0.1)/0.01 = 9.966865249116204` (not 3.161224), while `math.atan(math.sqrt(10)*0.01)/0.01 = 3.1612241996191197`. The displayed chain therefore asserts a false equality: the middle expression evaluates to 9.97 rad/s while the number printed beside it is 3.161224 rad/s.

3) The quoted value is the physically correct one, so only the argument is wrong. `arctan(ω0Δt)/Δt = 3.1612242 rad/s` is 0.03331 % below `ω0 = 3.162278` (matching the "0.033 % below" text) and gives period `2π/3.1612242 = 1.9875798 s` (matching the printed 1.987580 s against the exact 1.9869177 s = the printed 1.986918 s). So the surrounding prose in (d) and the `answer` field (`ω_num = 3.16122 rad/s`) are all consistent with the correct argument 0.0316228; only the literal `0.1` inside the arctan is wrong. This is exactly the "self-contradictory displayed number" the reviewer described.

4) It is not a matter of taste and the brief imposes the rule. HARD-QUESTIONS-BRIEF.md §2.5: "Every number in a solution must be checkable. Recompute it." and §6: "re-read your own solution and check every arithmetic step again. If a number is wrong, fix it before you finish." CONVENTIONS.md §9.1 (Physics-accuracy rules, non-negotiable): "Every number you publish must be computable. If you give a numerical answer, be able to show the working." A printed substitution that does not evaluate to the printed result violates all three.

5) The fix is safe and improves the file: substituting `0.0316228` into the arctan is a plain string edit inside the `solution` Markdown value; the file remains valid JSON (I re-parsed it: 5 questions, all schema keys present) and no schema, escaping, or LaTeX delimiter is affected. Rest of (d) stays as-is and is independently correct.

One refinement to the proposed fix (not a refutation): the reviewer's parenthetical "arctan(0.0316228)/0.01 = 3.1612242" is itself slightly off — `math.atan(0.0316228)/0.01 = 3.1612265371` (3.161227 at 7 s.f.), because the quoted 3.161224 comes from the unrounded argument 0.0316227766…. So the literal fix text `arctan(0.0316228)/0.01 = 3.161224` carries a 2.3e-6 last-digit mismatch. The cleanest edit is `\frac{\arctan(3.16228\times0.0100)}{0.01}` or `\frac{\arctan(0.03162278)}{0.01}`, or keep 0.0316228 and round the value to 3.161227. That nit does not undermine the finding: the substantive defect (argument 0.1 vs 0.0316228) is real and unambiguous.

## F2 — MAJOR

* **Category:** physics
* **Question:** `equations-of-motion/HQ-3`
* **Where:** solution, part (b): "matching the coefficients of cos(omega t - delta) and sin(omega t - delta) gives $$\hat A\cos\delta = \frac{F_0/m}{\omega_0^2-\omega^2},\qquad \hat A\sin\delta = \frac{F_0/m}{2\gamma\omega} = \frac{F_0/m}{(b/m)\omega},$$"

**Problem.** These two matching relations are the reciprocals of the correct ones. Writing F0*cos(omega t) = F0*[cos(omega t - delta)cos(delta) - sin(omega t - delta)sin(delta)] and equating the coefficients of cos(omega t - delta) and sin(omega t - delta) gives (F0/m)*cos(delta) = Ahat*(omega_0^2 - omega^2) and (F0/m)*sin(delta) = Ahat*2*gamma*omega - not the printed pair. The printed pair contradicts the (correct) Ahat(omega) and delta(omega) on the very next line, and at omega = 4.00 rad/s it gives cos(delta) = 0.083333/0.0790569 = 1.054 > 1 (impossible) and tan(delta) = 3 instead of the correct 1/3. Every final formula and every number in (b), (c) and (d) is correct; only the derivation step is wrong. The identical error sits in project/docs/topics/equations-of-motion.md section 4.10 step 4, together with an invalid "square and add" in its step 5 (1/a^2 + 1/b^2 is not 1/(a^2+b^2)), so the two files currently agree with each other and must be repaired together.

**Fix.** In the hard-questions file, replace the displayed pair with $$\frac{F_0}{m}\cos\delta = \hat A\,(\omega_0^2-\omega^2),\qquad \frac{F_0}{m}\sin\delta = \hat A\,2\gamma\omega,$$ and add the sentence "Squaring and adding gives Ahat = (F0/m)/sqrt((omega_0^2-omega^2)^2+(2*gamma*omega)^2), while dividing gives tan(delta) = 2*gamma*omega/(omega_0^2-omega^2)". Apply the mirrored fix to section 4.10 of project/docs/topics/equations-of-motion.md (there A replaces F0 and the sine convention is used, so it reads (A/m)*cos(delta) = Ahat*(omega_0^2-omega^2), (A/m)*sin(delta) = Ahat*2*gamma*omega). Leave the final Ahat(omega) and delta(omega) formulas in both files unchanged - they are already correct.

*Verified by:* REAL — confirmed by direct reading and independent recomputation.

(1) Quoted text exists verbatim. In /Users/ayushman/02-Resources/Physics/project/docs/hard-questions/equations-of-motion.json, HQ-3 `solution` part (b) contains exactly: $$\hat A\cos\delta = \frac{F_0/m}{\omega_0^2-\omega^2},\qquad \hat A\sin\delta = \frac{F_0/m}{2\gamma\omega} = \frac{F_0/m}{(b/m)\omega},$$ (exact-string match on the decoded JSON).

(2) The physics is genuinely wrong, not misread. Substituting x = Ahat*cos(wt - delta) into x'' + 2*gamma*x' + w0^2*x = (F0/m)cos(wt) and rewriting F0*cos(wt) = F0*[cos(wt-delta)cos(delta) - sin(wt-delta)sin(delta)], the coefficient matching gives (F0/m)cos(delta) = Ahat*(w0^2-w^2) and (F0/m)sin(delta) = Ahat*2*gamma*w. The printed pair swaps the sides: they are the reciprocals. Confirmed by an independent complex-algebra solve X = (F0/m)/(w0^2-w^2+2i*gamma*w) at w=4.00: |X| = 0.07905694150, -arg(X) = 0.32175055 rad.

(3) The printed pair is internally impossible and contradicts the file's own next line. At w = 4.00 rad/s the printed pair implies cos(delta) = 0.0833333/0.0790569 = 1.0541 > 1 and tan(delta) = 3 instead of 1/3; squared-and-added it yields Ahat = 0.26352 and delta = 71.565 deg, versus the 0.0790569 m and 18.435 deg printed in the very next displayed formulas. All computed with .venv/bin/python -I.

(4) The finding is correctly scoped: every final formula and number in (b), (c) and (d) is right. Re-verified omega_0 = 6.324555, gamma = 1.000, omega_d = 6.244998, Ahat(4) = 0.0790569 m, delta = 0.321751 rad = 18.435 deg, omega_res = 6.164414 rad/s, Amax = 0.160128 m, 2.53 % offset, resonance lag 1.409976 rad = 80.786 deg, grid peak 6.15 rad/s with Ahat = 0.160112 m, 0.01 % relative accuracy, e^-30 = 9.36e-14, beat period 0.44543 s. Only the derivation step is wrong.

(5) The mirrored topic-file defect is also real: /Users/ayushman/02-Resources/Physics/project/docs/topics/equations-of-motion.md line 833 (section 4.10 step 4) carries the identical pair, and step 5's "square and add" asserts 1/a^2 + 1/b^2 = 1/(a^2+b^2), which is invalid (numeric check: 0.0116 vs 0.00138 for a representative case). The topic file's own cheatsheet (line 322, tan delta = (b*w/m)/(w0^2-w^2)) contradicts its steps 4-5, confirming which side is wrong.

(6) Not a duplicate and the fix is safe: the erroneous pair occurs only in HQ-3 (2 occurrences in one question); nothing in /Users/ayushman/02-Resources/Physics/project/docs/verify/equations-of-motion.md or _open-defects.md flags it. The fix touches only a display-math string inside the existing `solution` field, so the JSON schema is unaffected (the brief's own assertion over the 8 required keys still passes), and the proposed replacement (F0/m)cos(delta) = Ahat*(w0^2-w^2), (F0/m)sin(delta) = Ahat*2*gamma*w reproduces exactly the already-correct Ahat(omega) and delta(omega) formulas, so those should stay unchanged.

Scope note only (not a refutation): per HARD-QUESTIONS-BRIEF.md section 1 the question-generation agent owns just the hard-questions JSON, so the topic-page half of the repair belongs to the coordinator; the topic file nevertheless genuinely carries the same defect, so the reviewer's pairing is correct.

## F3 — MINOR

* **Category:** physics
* **Question:** `equations-of-motion/HQ-2`
* **Where:** commonTrap: "the wrong version underestimates the drag (it lands at 22.69 m instead of 25.00 m)"

**Problem.** Self-contradictory: underestimating drag would lengthen the range, yet the parenthetical gives a shorter one, and the mechanism is the opposite of what is written. With d(v_y)/dt = -g - beta*v*v_x the ascent is OVER-dragged (on the way up v_x > v_y, so the vertical drag term is too large) and the descent loses its upward drag altogether (the term -beta*v*v_x always points downward, whereas the correct -beta*v*v_y points up when v_y < 0), so the flight is cut short. The numbers quoted in the same sentence (22.69 m instead of 25.00 m, v0 = 17.94 m/s, 7.2 % too fast) are correct - I reproduced them.

**Fix.** Replace the clause "and the wrong version underestimates the drag (it lands at 22.69 m instead of 25.00 m)" with "and the wrong version over-drags the ascent (on the way up v_x > v_y, so the vertical drag term is too large) while removing the upward drag on the descent (the term -beta*v*v_x always points downward), so the flight is cut short: it lands at 22.69 m instead of 25.00 m and needs v_0 = 17.94 m/s, 7.2 % too fast".

*Verified by:* REAL — confirmed by direct read plus independent numerics; every element of the reviewer's claim holds.

1. QUOTED TEXT EXISTS VERBATIM. `/Users/ayushman/02-Resources/Physics/project/docs/hard-questions/equations-of-motion.json` line 37, `commonTrap` of `equations-of-motion/HQ-2`, contains exactly: "...and the wrong version underestimates the drag (it lands at 22.69 m instead of 25.00 m)." Exact-substring test returns True. The word "underestimates" occurs exactly once in the whole file. (The same clause is mirrored into the generated `project/docs/hard-questions/README.md` and `project/web/hard-questions/index.html`, both produced from this field by `project/tools/build_hard_questions.py` lines 484 and 897 — so the JSON is the single source of truth.)

2. THE ARITHMETIC IS RIGHT AND I REPRODUCED IT. Re-integrating both systems with solve_ivp/RK45 at atol=rtol=1e-12 with a terminal y=0 event, using the file's own parameters (m=0.0400 kg, r=0.0200 m, rho=1.20, c=0.50, g=9.81, y0=2.00 m, theta=35.0 deg, beta=9.424777960769378e-3): correct model gives v0=16.737854 m/s for R=25.000000 m, t_flight=2.077804 s; the wrong model (dv_y/dt = -g - beta*v*v_x) at that same v0 gives R=22.692147 m and t_flight=1.863462 s; solving the wrong model for R=25.00 m gives v0=17.935125 m/s, i.e. 7.1531 % too fast. Rounded: 22.69 m, 17.94 m/s, 7.2 %. So the file's numbers are correct, exactly as the reviewer states.

3. THE MECHANISM IS CONFIRMED AND IS THE OPPOSITE OF "UNDERESTIMATES". Sampling the trajectory: on the ascent v_x > v_y at every instant (min(v_x-v_y)=4.11), so the wrong vertical term -beta*v*v_x (min -2.163, max -1.393 m/s^2) is strictly more negative than the correct -beta*v*v_y (min -1.514, max -0.0001) — the ascent is OVER-dragged, as the reviewer says. On the descent v_y<0, so the correct -beta*v*v_y is always upward (min +2.0e-5, max +1.490 m/s^2) while the wrong -beta*v*v_x is always downward (min -1.612, max -1.379) — the upward drag is gone entirely. Net effect: flight time cut from 2.0778 s to 1.8635 s and range from 25.00 m to 22.69 m. Corroborating: the spurious pseudo-force magnitude (mean 2.21 m/s^2) exceeds the true drag magnitude (mean 1.76 m/s^2), and the wrong model demands 17.19 % more launch speed than vacuum versus the correct 9.37 %. Every metric says OVER-drag.

4. THE DEFECT IS REAL, NOT TASTE. "Underestimates the drag" is contradicted by the parenthetical it directly governs: underestimating drag would lengthen the range, yet 22.69 m < 25.00 m is a shortened flight. There is no charitable reading under which both clauses hold. `project/docs/HARD-QUESTIONS-BRIEF.md` section 2 rule 4 makes physics accuracy non-negotiable, and `project/docs/CONVENTIONS.md` section 9 rule 1 requires every published number/claim to be checkable; the verb states the wrong sign of the error. The `solution` field's own trap note ("the same launch lands at 22.69 m and one would have to launch at 17.94 m/s, 7.2 % too fast") is consistent with the reviewer's reading, which confirms the commonTrap clause is the outlier.

5. NOT A DUPLICATE. No prior flag of this clause exists: `project/docs/qa-report.md` contains no hits for "underestimates" or "22.69", and within the JSON the `solution` field never uses the word "underestimates" (count = 0 there), so the defect is unique to `commonTrap`. The fix would not break the schema — `commonTrap` is a free-text string in the required key list, and the replacement keeps all three verified numbers. The only nit is cosmetic: the reviewer's proposed wording uses bare `v_x`/`v_y`/`v_0`/`beta` outside `$...$`, whereas this repo's convention (verified: 0 bare-underscore occurrences outside math delimiters across all hard-questions commonTrap fields) would want `$v_x > v_y$` and `$\beta$`; that should be tidied but does not undermine the finding.

The fix in the report is therefore valid and should be applied, with the LaTeX delimiters adjusted.

## F4 — MINOR

* **Category:** physics
* **Question:** `equations-of-motion/HQ-4`
* **Where:** solution, part (c): "Solving x(t) = 0, i.e. (v_0+V)/u(1-e^{-ut}) = Vt, has no elementary closed form (it is a Lambert-type equation); a Newton or bisection iteration on f(t) = ... gives t_return = 1.8269468 s"

**Problem.** The equation f(t) = (v_0+V)/u(1-e^{-ut}) - Vt = 0 has TWO roots and only one is quoted. f(0) = 0 is the trivial release root, and f'(t) = (v_0+V)e^{-ut} - V vanishes only at t = t_* = 0.7528 s, so f rises from 0, is still positive at t_* (f(t_*) = x(t_*) = 3.85 m > 0), then falls and crosses zero once more at t = 1.8269 s. A bisection started on [0, small] converges to the trivial root, and the brief requires that every root be shown with the physical one identified.

**Fix.** Add one sentence after the quoted root: "The equation has two roots: the trivial t = 0 (the release instant) and the physical t_return = 1.8269468 s. Since f'(0) = v_0 = 12.0 m/s > 0, f is positive just after t = 0 and vanishes again only at the return, so the physical root is the one bracketed on t in [1.5, 2.5] s (f changes sign there); t = 0 is discarded because the body has not moved yet."

*Verified by:* REAL — verified in /Users/ayushman/02-Resources/Physics/project/docs/hard-questions/equations-of-motion.json, question equations-of-motion/HQ-4, `solution` field, part (c). (1) Text matches verbatim: "Solving $x(t) = 0$, i.e. $\frac{v_0+V}{u}(1-e^{-ut}) = Vt$, has no elementary closed form (it is a Lambert-type equation); a Newton or bisection iteration on $f(t) = \frac{v_0+V}{u}(1-e^{-ut}) - Vt$ gives $$t_{\mathrm{return}} = 1.8269468\ \mathrm{s}$$" — only one root is quoted; t = 0 is never mentioned. (2) The reviewer's arithmetic is exactly right, recomputed in the project venv with v0=12.0, V=8.175, u=1.200: f(0)=0.0; f'(t)=(v0+V)e^{-ut}-V gives f'(0)=v0=12.0>0 and f'(t)=0 only at t=0.75280291 (=t_*); f(t_*)=3.84583617 m > 0; a sign-scan + bisection over [0,10] returns exactly two roots, 0.0 and 1.8269468274817484; f(1.5)=+1.7709 and f(2.5)=-4.4620 (sign change where the fix says). Independently confirmed via the Lambert W closed form the solution itself names: e^{-ut}=1-uVt/(v0+V) has z=-((v0+V)/V)e^{-(v0+V)/V}=-0.20919 in (-1/e,0), hence two real branches — W0 gives t=1.82694682748175 and W_{-1} gives t=0 (to 1e-25). (3) The rule is explicitly imposed, not inferred: HARD-QUESTIONS-BRIEF.md §2 ground rule 4 ("If a formula has more than one algebraic root, show all of them and then say which one is physical and why") and CONVENTIONS.md §9 rule 7 ("Multiple roots: show all algebraic roots, then say which is physical"), with the brief naming CONVENTIONS.md "the authority"; CONVENTIONS.md line 479 also shows the house style of printing the discarded root. (4) The proposed fix is factually correct (f'(0)=12.0 m/s, bracketing on [1.5,2.5] s verified), is a single appended sentence inside the existing `solution` string, and breaks no schema field. (5) Not a duplicate: project/docs/verify/equations-of-motion.md audits the topic page, not the hard-questions file, there is no project/docs/verify/repair-briefs/equations-of-motion.md, and no repo artifact lists other HQ-4 findings. Note the quoted number 1.8269468 s itself is correct — the defect is the undisclosed second root, which is exactly what the brief and CONVENTIONS require be shown and dispositioned.

## F5 — NIT

* **Category:** format
* **Question:** `equations-of-motion/HQ-5`
* **Where:** commonTrap: "a third trap is confusing the time-unit conversion 1/k_t = sqrt(24) = 4.899 with the dimensionless frequency omega_LJ = 1.54308"

**Problem.** Dimensionally incomplete: 1/k_t = sqrt(24*epsilon/(m*sigma^2)) = sqrt(24)*sqrt(epsilon/(m*sigma^2)), so the bare "= 4.899" holds only in units where sqrt(m*sigma^2/epsilon) = 1. The topic brief section 4.11 writes the same quantity correctly as "1/k_t = sqrt(24*epsilon/(m*sigma^2)) = sqrt(24)*sqrt(epsilon/(m*sigma^2))", so the hard-questions file contradicts the brief.

**Fix.** Write: "a third trap is confusing the time-unit conversion 1/k_t = sqrt(24)*sqrt(epsilon/(m*sigma^2)) (i.e. sqrt(24) = 4.899 in units where sqrt(m*sigma^2/epsilon) = 1) with the dimensionless frequency omega_LJ = 1.54308".

*Verified by:* CONFIRMED - real, NIT-level dimensional error. The quoted text `commonTrap: "a third trap is confusing the time-unit conversion 1/k_t = sqrt(24) = 4.899 with the dimensionless frequency omega_LJ = 1.54308"` does appear verbatim in HQ-5's commonTrap in /Users/ayushman/02-Resources/Physics/project/docs/hard-questions/equations-of-motion.json (raw line 88; exact-substring test on the decoded JSON returns True, and the string `\sqrt{24} = 4.899` occurs exactly once in the whole file). What the file actually says about it: HQ-5's own solution, part (a), states the same quantity correctly - "The time unit is $1/k_t = \sqrt{24\epsilon/(m\sigma^2)}$" (raw line 86) - and the topic brief section 4.11 (project/docs/topics/equations-of-motion.md line 927) writes it as "Since $1/k_t = \sqrt{24\epsilon/(m\sigma^2)} = \sqrt{24}\sqrt{\epsilon/(m\sigma^2)}$". Since epsilon/(m sigma^2) has units 1/s^2, sqrt(24*epsilon/(m sigma^2)) is a time while sqrt(24) = 4.8989795 is a pure number; the chain "1/k_t = sqrt(24) = 4.899" therefore equates a dimensionful time with a dimensionless number and holds only in units where sqrt(m sigma^2/epsilon) = 1, and it drops the factor sqrt(epsilon/(m sigma^2)) that both the file's own solution and the brief carry. That is a genuine dimensional incompleteness and an inconsistency with the file's own solution, and it breaches HARD-QUESTIONS-BRIEF.md section 2 rule 4 ("Keep units on every number") and CONVENTIONS.md section 9 rule 1 ("Every number you publish must be computable"). Note that the number 4.899 is itself correct as sqrt(24), and the trap's intent - do not mistake the time-unit conversion factor for the dimensionless frequency omega_LJ = 1.54308 - survives the fix (which only restores the missing factor and the unit condition).

## F6 — NIT

* **Category:** consistency
* **Question:** `equations-of-motion/HQ-5`
* **Where:** solution, part (c): "the period is the mean spacing of those event times over T in [0,4000] (162 turning points, i.e. about 160 cycles)"

**Problem.** With the stated window T in [0,4000] and inner turning points at T/2, 3T/2, ..., the event fires 163 times (the last at 162.5*T = 3999.5); 162 is the number of spacings, i.e. of measured periods, not of turning points. Recomputed with the same DOP853 run and the same direction=+1 inner-turning-point event over [0,4000]: 163 events, 162 spacings, mean period 24.6132059.

**Fix.** Change "(162 turning points, i.e. about 160 cycles)" to "(163 inner turning points, i.e. 162 measured periods over 4000 time units)".

*Verified by:* REAL — could not be refuted. (1) The quoted text is present verbatim in /Users/ayushman/02-Resources/Physics/project/docs/hard-questions/equations-of-motion.json at raw line 86, inside the `solution` string of equations-of-motion/HQ-5, part (c): "...the period is the mean spacing of those event times over $T\in[0,4000]$ (162 turning points, i.e. about 160 cycles)." The substring "162 turning points" occurs exactly once in the file. (2) Independent recomputation with the procedure the solution itself describes (scipy solve_ivp, DOP853, atol=rtol, non-terminal event on dot R = 0 with direction=+1, window [0,4000], initial state (R, Rdot) = (2.0, 0)) yields 163 events in ALL nine tolerance/max_step combinations, first at 12.3066029 (= P/2) and last at 3999.6459 (= 162.5*P); 163.5*P = 4024.26 lies outside the window, so no 164th event. 163 events give 162 spacings, mean spacing 24.6132058 (tol 1e-12, max_step 0.5) / 24.6132059 (tol 1e-13). So 162 is the number of measured periods, not of turning points — the claim is off by exactly one, and the reviewer's numbers (163 events, 162 spacings, mean period 24.6132059) are confirmed. (3) The rest of the solution is consistent, so this is an isolated count slip and not a misdescribed method: my run reproduces the printed convergence table (24.6131983 at 1e-10/1.0, 24.6132053 at 1e-10/0.1, 24.6132058 at 1e-12, 24.6132059 at 1e-13; the 1e-10/0.5 cell prints 24.6132085 vs my 24.6132083, a 2e-7 last-digit difference that is immaterial and not part of this finding), and 4000/P = 162.514 cycles. Other HQ-5 numbers independently check out (R_eq = 2^(1/6) = 1.122462, U_min = -1/24, omega = 1.5430818, T_LJ = 4.0718419, R_min = (64/63)^(1/6) = 1.0026282, 6.04x ratio, and the direction=-1 terminal-event trap at t=0). (4) The contract imposes the rule: HARD-QUESTIONS-BRIEF.md §2.5 "Every number in a solution must be checkable. Recompute it." A miscounted event total violates it; this is a countable factual claim, not a matter of taste. (5) The fix is safe and strictly improves the text: "(163 inner turning points, i.e. 162 measured periods over 4000 time units)" is accurate, leaves the `answer` field (24.6132) untouched, cannot break the JSON schema since it is plain text inside an existing string, and reinforces the solution's own point that the period is a spacing between turning points. Minor caveat that does not rescue the finding: "about 160 cycles" is a defensible rounding of 162.5, so only the "162 turning points" half is at fault — which is exactly what the finding targets.


---

# Round 2 - cross-topic overlap findings (global critic, adversarially verified)

The findings in this section come from a GLOBAL pass over the whole set: the critic looked for
questions in different topics that test the same physics, so that practising one prepares the
student for the other.  Each finding was then put to a SECOND agent whose job was to REFUTE it.
The verdicts below are the ones that survived, and they carry the verifier's own rewrite
instructions.  They are NOT the critic's proposal: where the critic's proposal is defective the
verifier says so, and the repair below follows the verifier instead.

A fifth pair (energy-conservation/HQ-4 against work-and-energy/HQ-5) was also checked and REFUTED
by the verifier, so nothing changes there.

Every finding in this section must be applied to the file named above, and every number in the
rewritten question must be re-derived in Python before it is written.  If a finding is already
gone, count it in `findingsRejected` and say why.

## R2-F1 - MAJOR

* **Category:** overlap (cross-topic duplication)
* **Question:** `equations-of-motion/HQ-3`
* **Where:** part (b) asks the student to SHOW that $x = A(\omega)\cos(\omega t - \delta)$ and to DERIVE $A(\omega)$ and $\delta(\omega)$; part (c) asks for the drive frequency of the largest steady-state amplitude, the largest amplitude, the frequency at which the phase lag is exactly $\pi/2$, and the comparison of the two frequencies - which is precisely what `harmonic-motion/HQ-1` parts (a) and (b) ask for.

**Problem.** `harmonic-motion/HQ-1` asks for exactly those four outputs (peak frequency and amplitude, the 90-degree-lag frequency, the phase lag at the peak) on the same algebra - $A(\omega) = F_0/\sqrt{m^2(\omega^2-\omega_0^2)^2 + b^2\omega^2}$, $\delta = \operatorname{atan2}(b\omega/m,\ \omega_0^2-\omega^2)$, $\omega_r = \sqrt{\omega_0^2 - b^2/(2m^2)} \ne \omega_0$, $A_{\max} = F_0/(b\omega_d)$ - and carries the same trap (putting the resonance at $\omega_0$).  Practising `harmonic-motion/HQ-1` prepares the student for this part.  The critic's description of the pair was materially wrong - the shared algebra is closed-form in BOTH questions; the simulation in this question is a CHECK of the closed form, not the route - so the fix must not be "move the question out of its topic" either: part (a) and part (d) ARE the equations-of-motion-specific content, and this question carries the only link the `equations-of-motion` topic has (Course quiz 9, "the only place in the whole ecosystem where it is tested").  The topic brief already states the ownership rule: `project/docs/topics/equations-of-motion.md` line 41 - "Not the analytic solution of the damped and driven oscillator, the resonance curve, Q-factor ... That is the harmonic-motion topic; this topic only *simulates* those systems and uses their closed forms as validation references."  This question breaches its own topic's scope by asking the student to re-derive and re-maximise the closed form.

**Fix.** Rewrite this question so the closed forms are GIVEN as the validation reference and the scored content is what only the simulation can give.  Keep the Course quiz 9 link, keep the simulation thesis, keep it hard.

* **(a)** the first-order state form of the system and what the integrator is asked to do; the transient time constant $1/\gamma = 2m/b$ and why the transient is dead after about $5/\gamma$;
* **(b)** the TRANSIENT versus the STEADY STATE: at a drive frequency below $\omega_d$, the beating between the transient at $\omega_d$ and the steady state at $\omega$, with the beat period $1/|\omega - \omega_d|$; and why the steady-state amplitude cannot be read off the first second of the run;
* **(c)** extracting the amplitude and the phase from a LATE WINDOW, against a TOO-SHORT run, and the $\operatorname{atan2}$ quadrant branch as it is actually seen in the integrated signal (the plain $\arctan$ cannot express a lag above $\pi/2$);
* **(d)** the error budget for the numerically located peak of $A(\omega)$: the grid resolution $0.025\ \mathrm{rad/s}$ on a $\Delta\omega = 0.05\ \mathrm{rad/s}$ grid against the integrator tolerance, and the refined value.

It must NOT ask the student to derive $A(\omega)$ or $\delta(\omega)$, and it must NOT ask the student to maximise them analytically.  It must also NOT absorb `harmonic-motion/HQ-1`'s mean-power maximum (its part (c), the third peak frequency at $\omega_0$) or its exact asymmetric half-power frequencies (its part (d)) - that energy-and-bandwidth content stays in `harmonic-motion`.

Recommended numbers (the existing system's, already re-derived; keep them):

* $m = 1.00\ \mathrm{kg}$, $k = 40.0\ \mathrm{N/m}$, $b = 2.00\ \mathrm{kg/s}$, so $\omega_0 = \sqrt{40} = 6.3246\ \mathrm{rad/s}$, $\gamma = b/(2m) = 1.000\ \mathrm{s^{-1}}$, $\omega_d = \sqrt{\omega_0^2-\gamma^2} = \sqrt{39} = 6.2450\ \mathrm{rad/s}$, $1/\gamma = 1.00\ \mathrm{s}$ (and $5/\gamma = 5.00\ \mathrm{s}$).
* At $\omega = 4.00\ \mathrm{rad/s}$ the beat period is $1/|4.00 - 6.2450| = 0.4454\ \mathrm{s}$.
* The numerically located peak of $A(\omega)$ is $6.1644\ \mathrm{rad/s}$ (the closed form gives $\sqrt{38} = 6.1644$), to be found on the grid with the stated $0.025\ \mathrm{rad/s}$ resolution and then refined.
* The closed forms are handed to the student as the validation reference:
  $A(\omega) = F_0/\sqrt{m^2(\omega_0^2-\omega^2)^2 + b^2\omega^2}$ and
  $\tan\delta = b\omega/[m(\omega_0^2-\omega^2)]$ with the lag taken in the correct quadrant.

Keep: `difficulty` exactly "hard", the nine-key schema, the `id` prefix `equations-of-motion/`, the `examLink` to Course quiz 9 (a rewrite must not drop it - it is the topic's only assessment), the answer line with units, a trap, and the file's count of five questions (rewrite in place; do not add a sixth).

*Verified by:* REAL, with the action fixed to rewrite-in-A.  The adversarial verifier read both questions in full, established that the shared algebra is closed-form in both (so the critic's "numerical versus analytic route" framing is false), established that `harmonic-motion/HQ-1`'s parts (c) and (d) are content this question does not have, and established that this question's parts (a) and (d) are content `harmonic-motion/HQ-1` does not have.  It confirmed that the critic's two proposed branches both fail (moving the question out of its topic breaks the Course quiz 9 link and leaves the topic with no assessment; making `harmonic-motion/HQ-1` ask for the half-power bandwidth repeats content that question already has) and that the topic brief's scope line is the ownership rule.  Its prescribed content - transient build-up, the beat, the late-window extraction, the atan2 branch and the grid error budget - is what this brief specifies.
