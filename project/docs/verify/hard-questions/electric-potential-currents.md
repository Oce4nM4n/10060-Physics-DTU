# Hard questions — repair brief: electric-potential-currents

*Critic verdict:* PASS_WITH_MINOR &nbsp;&nbsp; *questions checked:* 4 &nbsp;&nbsp; *hardest question:* The tapered copper wire: drift, resistance and the signal-speed trap

Every finding below survived an adversarial verification pass: a second agent tried to refute it and could not. Each entry states where the defect is, what is wrong, and the concrete repair.

A finding here may ALREADY have been applied by an earlier repair wave.  Open the question and check that the defect is still there before you change anything; if it is gone, say so instead of repairing it again.

The file under repair is `project/docs/hard-questions/electric-potential-currents.json`.

## F1 — NIT

* **Category:** arithmetic
* **Question:** `electric-potential-currents/HQ-4`
* **Where:** solution, final line: "Check: driving 2.00 A through the wire needs $V = IR = 0.214\,\mathrm{V}$ and dissipates $P = I^2R = 0.427\,\mathrm{W}$, plausible for a good conductor."

**Problem.** The dissipated power is misprinted by one unit in the last digit. I re-derived the resistance the same way the solution does: R = 4(1.68e-8)(10.0)/(pi(1.00e-3)(2.00e-3)) = 0.106952 ohm, so P = I^2 R = (2.00)^2(0.106952) = 0.42781 W, which is 0.428 W to 3 significant figures. Using the solution's own rounded R = 0.107 ohm gives 4(0.107) = 0.428 W as well, so 0.427 W is not the 3-s.f. value under either reading. The brief (CONVENTIONS.md section 9, rule 1; brief section 2, rule 5) requires every published number to be computable to at least 3 s.f. No answer field depends on this line, so the defect is confined to the plausibility check.

**Fix.** Replace "$P = I^2R = 0.427\,\mathrm{W}$" with "$P = I^2R = 0.428\,\mathrm{W}$" in the last line of the solution (or write "0.4278 W" for four figures, matching R = 0.10695 ohm).

*Verified by:* REAL — confirmed by re-derivation, not a misreading. The quoted line exists verbatim in /Users/ayushman/02-Resources/Physics/project/docs/hard-questions/electric-potential-currents.json (HQ-4 solution, final line): "Check: driving 2.00 A through the wire needs $V = IR = 0.214\,\mathrm{V}$ and dissipates $P = I^2R = 0.427\,\mathrm{W}$, plausible for a good conductor." Using the solution's own formula and constants (rho = 1.68e-8, L = 10.0, d1 = 1.00e-3, d2 = 2.00e-3) I get R = 4*rho*L/(pi*d1*d2) = 0.10695212 ohm, so P = I^2*R = (2.00)^2 * 0.10695212 = 0.42780849 W, which is 0.428 W at 3 significant figures (.venv/bin/python -I). The published 0.427 W is not the rounded value under either reading: the solution's own printed R = 0.107 ohm gives exactly 4*0.107 = 0.428 W, and its own printed V = 0.214 V gives 0.214*2.00 = 0.428 W. So the published number contradicts the file's own published R and V (V = IR = 0.214 V is correctly rounded; only P is off in the last digit), which is what CONVENTIONS.md section 9 rule 1 ("Every number you publish must be computable") and HARD-QUESTIONS-BRIEF.md section 2 rule 5 ("Every number in a solution must be checkable") forbid. Nothing else in the file depends on it: the HQ-4 answer field quotes only R = 0.107 Ohm, the drift speeds and the transit time, and the one-character fix (0.427 -> 0.428) breaks neither the schema nor any other statement. Severity NIT is right.
