# Hard questions — repair brief: harmonic-motion

*Critic verdict:* PASS_WITH_MINOR &nbsp;&nbsp; *questions checked:* 5 &nbsp;&nbsp; *hardest question:* A driven oscillator: the resonance peak is not at the natural frequency

Every finding below survived an adversarial verification pass: a second agent tried to refute it and could not. Each entry states where the defect is, what is wrong, and the concrete repair.

A finding here may ALREADY have been applied by an earlier repair wave.  Open the question and check that the defect is still there before you change anything; if it is gone, say so instead of repairing it again.

The file under repair is `project/docs/hard-questions/harmonic-motion.json`.

## F1 — MINOR

* **Category:** format
* **Question:** `harmonic-motion/HQ-1`
* **Where:** solution (c): "\langle P\rangle = \tfrac12 b\omega^2A^2 is maximised at \omega = \omega_0 exactly, and there"

**Problem.** The maximisation that is the whole point of part (c) is asserted, not derived; (a) and (d) both show their algebra. The brief (section 5) requires the solution to "show the route, the algebra, and the numbers. Do not jump straight to the answer." A student has no way to see from the solution WHY the power peaks at omega_0 rather than at the displacement peak omega_r, which is exactly the discrimination the question sets out to test (and the point the commonTrap turns on). The claim itself is correct (re-derived: with u = w^2, <P> is proportional to u/[m^2(u-w0^2)^2 + b^2u] and d/du = 0 gives m^2(u-w0^2)(-(u+w0^2)) = 0, hence u = w0^2, a global maximum since <P> -> 0 as u -> 0 and u -> infinity).

**Fix.** In solution (c) replace the sentence "\langle P\rangle = \tfrac12 b\omega^2A^2 is maximised at \omega = \omega_0 exactly, and there" with "\langle P\rangle = \tfrac12 b F_0^2 u/\left[m^2(u-\omega_0^2)^2 + b^2u\right] with $u = \omega^2$. Setting $\mathrm{d}\langle P\rangle/\mathrm{d}u = 0$ gives $m^2(u-\omega_0^2)\left[-(u+\omega_0^2)\right] = 0$, so the maximum is at $u = \omega_0^2$, i.e. $\omega = \omega_0$ (and $\langle P\rangle \to 0$ as $u \to 0$ and as $u \to \infty$, so it is the global maximum). There"

*Verified by:* REAL (minor, format). The quoted sentence exists verbatim in HQ-1's solution in project/docs/hard-questions/harmonic-motion.json: "**(c)** $\langle P\rangle = \tfrac12 b\omega^2A^2$ is maximised at $\omega = \omega_0$ exactly, and there". Part (c)'s whole point - the maximisation that distinguishes w_0 from the displacement peak w_r - is asserted with no derivative, while (a) shows d(D^2)/dw = 2w[2m^2(w^2-w0^2)+b^2] = 0 and (d) shows the full quadratic in u = w^2. The brief (project/docs/HARD-QUESTIONS-BRIEF.md section 5) is explicit: "solution - the worked solution. Show the route (which model, which equations, in what order), the algebra, and the numbers. Do not jump straight to the answer." The claim itself is correct - I confirmed with sympy that d<P>/du has numerator proportional to -(u^2 - w0^4), so u = w0^2 = 40 (w = w0), with <P>(w0) = F0^2/(2b) = 0.250 W - so only the derivation is missing, not the physics. The reviewer's proposed derivation formula m^2(u-w0^2)[-(u+w0^2)] = 0 matches my derivative numerator up to a positive scalar, so the suggested fix is sound and cannot break the schema.

## F2 — MINOR

* **Category:** physics
* **Question:** `harmonic-motion/HQ-1`
* **Where:** solution, Route line: "$x(t) = A\cos(\omega t + \phi)$ ... \tan\phi = \frac{b\omega}{m(\omega_0^2-\omega^2)}"

**Problem.** The two statements on the same Route line cannot both hold. With the drive F0 sin(wt) the steady state is x = X sin(wt) + Y cos(wt) with X = F0(k-mw^2)/D^2 and Y = -F0 b w/D^2, so for the written form x = A cos(wt + phi) one gets tan(phi) = m(w0^2 - w^2)/(b w) (a 90-degree quadrant shift), NOT b w/[m(w0^2 - w^2)]. The tangent that the solution quotes is the phase LAG delta, which requires the form x = A cos(wt - delta). Numerically (re-derived in Python at w = 5.6569 rad/s) the true phase of A cos(wt + phi) is -160.53 deg with tan = 0.35355, not +70.53 deg with tan = 2.8284. Every number reported in (b) is correct (the lag is 70.53 deg at w_r and 90 deg at w_0), so no answer changes; but a student who takes the "+" form literally concludes that the displacement LEADS by 70.5 deg, and the brief (CONVENTIONS 9.5, brief rule 4) requires the sign convention to be stated wherever a sign matters. The course's own topic brief has the same typo (harmonic-motion.md:207 uses "A cos(wt + phi)" while :208 and :477 define phi as the lag), so this is a sign slip, not a different convention.

**Fix.** In the Route line replace "$x(t) = A\cos(\omega t + \phi)$" with "$x(t) = A\cos(\omega t - \phi)$" and add "(phi is the phase lag of the displacement behind the drive)". The tangent line "\tan\phi = \frac{b\omega}{m(\omega_0^2-\omega^2)}" then needs no change, and (b)'s "the denominator of \tan\phi vanishes" and "\phi = 70.53^\circ" become correct as written. (Equivalent alternative: keep the "+" and change the tangent to "\tan\phi = \frac{m(\omega_0^2-\omega^2)}{b\omega}" with phi = -delta, but then (b) must quote the lag as -phi.)

*Verified by:* REAL. Verified in project/docs/hard-questions/harmonic-motion.json (HQ-1). The Route line reads exactly: "Work with the steady-state solution $x(t) = A\cos(\omega t + \phi)$ of $m\ddot x + b\dot x + kx = F_0\sin(\omega t)$, i.e. ... $\tan\phi = \frac{b\omega}{m(\omega_0^2-\omega^2)}$". The drive is a SINE (problem: "the block is driven by a force $F(t) = F_0\sin(\omega t)$"), and for that equation the steady state x = A cos(wt + phi) forces A cos phi = -F0 b w/D^2 and A sin phi = -F0 m(w0^2-w^2)/D^2, hence tan phi = m(w0^2-w^2)/(bw), NOT the reciprocal that is printed. I re-derived and computed in Python (.venv/bin/python -I): at w_r = 5.656854 rad/s, m(w0^2-w^2) = 4.000, b*w = 11.3137, so the printed tangent gives 2.8284 (70.53 deg) while the true tangent for the "+" form is 0.35355 with phi = atan2(-4, -11.3137) = -160.53 deg (199.47 deg), i.e. the displacement LAGS the drive by 70.53 deg. The two statements on that line cannot both hold; the solution then uses phi as the lag in (b) ("so $\phi = 70.53^\circ$", "The lag is exactly $90^\circ$ when the denominator of $\tan\phi$ vanishes"), which only works for x = A cos(wt - phi). No requested number changes; the primary fix (write "-" and define phi as the lag) makes the Route line consistent with (b) and leaves every figure intact. The course brief carries the same slip (project/docs/topics/harmonic-motion.md:207 x(t) = A cos(wt + phi), :208 tan phi = b w/[m(w0^2-w^2)] labelled "phase lag", :477 the same; its derivation at :469-478 mixes Im and Re conventions), which confirms a sign slip rather than a different convention, and it matters for the brief's rule 4 / CONVENTIONS 9.5 ("state the sign convention whenever a sign matters"). Minor caveat: the reviewer's "equivalent alternative" (keep "+", phi = -delta) is not in fact equivalent - with the "+" form phi = -(90 deg + delta) = -160.53 deg, not -70.53 deg - but that only affects the alternative option, not the finding.

## F3 — NIT

* **Category:** format
* **Question:** `harmonic-motion/HQ-3`
* **Where:** answer: "(b) $A' = 0.200\ \mathrm m$, $T' = 0.6283\ \mathrm s$, greatest speed $2.00\ \mathrm{m/s}$, energy dissipated $0$"

**Problem.** The brief (rule 4, and the schema note "answer - one line, the final result with units") requires every number in the answer to carry its unit; "energy dissipated $0$" is the only quantity in the whole file with no unit at all. (For reference, HQ-1's answer also writes the half-maximum frequency as "$2.828$" with the unit only on the second frequency, "$7.483\ \mathrm{rad/s}$" - worth adding for symmetry, though it is unambiguous there.)

**Fix.** In answer, replace "energy dissipated $0$" with "energy dissipated $0\ \mathrm J$".

*Verified by:* REAL (nit). The quoted text exists verbatim in HQ-3's answer in project/docs/hard-questions/harmonic-motion.json: "(b) $A' = 0.200\ \mathrm m$, $T' = 0.6283\ \mathrm s$, greatest speed $2.00\ \mathrm{m/s}$, energy dissipated $0$" - and the same answer field writes "(a) ... energy dissipated $1.00\ \mathrm J$", so the pair is internally inconsistent about units. The brief (project/docs/HARD-QUESTIONS-BRIEF.md) imposes the rule explicitly: section 2 rule 4 "Keep units on every number", and section 5's schema note "answer - one line, the final result with units". The quantity is an energy, so the unit is meaningful; the fix "energy dissipated $0\ \mathrm J$" is a one-token edit that cannot break the JSON schema. Caveat on the reviewer's rhetoric: it is not "the only quantity in the whole file with no unit at all" - HQ-1's answer also writes the first half-maximum frequency as "$2.828$" with the unit only on the second ("$7.483\ \mathrm{rad/s}$"), which the reviewer acknowledges parenthetically - but that overclaim does not affect the nit itself.
