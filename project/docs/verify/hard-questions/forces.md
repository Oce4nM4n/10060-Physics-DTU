# Hard questions — repair brief: forces

*Critic verdict:* PASS_WITH_MINOR &nbsp;&nbsp; *questions checked:* 5 &nbsp;&nbsp; *hardest question:* Crate on a belt that accelerates, matches and then brakes

Every finding below survived an adversarial verification pass: a second agent tried to refute it and could not. Each entry states where the defect is, what is wrong, and the concrete repair.

A finding here may ALREADY have been applied by an earlier repair wave.  Open the question and check that the defect is still there before you change anything; if it is gone, say so instead of repairing it again.

The file under repair is `project/docs/hard-questions/forces.json`.

## F1 — NIT

* **Category:** consistency
* **Question:** `forces/HQ-3`
* **Where:** solution, part (d), final check line "Check: m_c g = 31.51 N"

**Problem.** The symbol m_c is used in the closing check of part (d) but is never introduced anywhere in the question or the solution; it is meant to be the critical hanging mass found in (d). A reader has to guess the subscript.

**Fix.** Define it on first use: "Check: with the critical mass m_crit = 3.212 kg, m_crit g = 31.51 N, so the friction needed is 31.51 − 19.62 = 11.89 N = μ_s M g cosθ exactly." (or write "the critical mass from (d)" in words instead of a new symbol).

*Verified by:* REAL (MINOR). Evidence I checked myself in /Users/ayushman/02-Resources/Physics/project/docs/hard-questions/forces.json (forces/HQ-3): (1) The quoted text is verbatim in `solution` part (d) ("At the threshold the system is in static equilibrium with the friction at its maximum and directed down the slope: mg = Mg sin(theta) + mu_s Mg cos(theta) => m = M(sin(theta) + mu_s cos(theta)) = 3.212 kg"); `problem` part (d) reads "For which value of the hanging mass $m$ would the system be exactly on the threshold of slipping?"; `answer` ends "(d) $m = 3.21\,\mathrm{kg}$."; the strings "0.788"/"0.79" appear nowhere in the solution. (2) Arithmetic recomputed with .venv/bin/python -I: M(sin30+mu_s cos30)=3.21244 kg (upper), M(sin30-mu_s cos30)=0.78756 kg (lower), n=33.983 N, mu_s n=11.894 N, a=0.8292 m/s^2, T=31.43 N. Every number the file prints is correct, and the reviewer's numbers are correct too. (3) The second boundary is physically real, not a phantom: tan30=0.577 > mu_s=0.35, so the incline block slides down unaided once the rope is too light, and m=0.788 kg is a positive, admissible limiting-equilibrium mass with friction up the slope; the true static condition |mg - Mg sin(theta)| <= mu_s Mg cos(theta) is an interval with two edges. (4) The requirement is contract-imposed, not taste: HARD-QUESTIONS-BRIEF.md section 2 rule 4 ("If a formula has more than one algebraic root, show all of them and then say which one is physical and why") and CONVENTIONS.md section 9.7 require it; the threshold equation mg - Mg sin(theta) = +/- mu_s Mg cos(theta) has two roots in m, and the solution shows one and never states that the other is excluded or why 3.21 kg is the relevant one (because the actual m=3.5 kg exceeds it). (5) The same file already applies this standard twice: HQ-4(b) gives the full range -42.03 N <= F <= 20.61 N with both ends in (c)/(d), and HQ-5(b) gives both v_min=5.03 and v_max=13.93 m/s and says "the curve can be held anywhere in 5.03 <= v <= 13.93"; HQ-3(d) is the one two-sided static-friction condition where only one edge is stated. Caveats that keep this MINOR rather than MAJOR: the 3.212 kg value is correct, the solution does state its branch ("friction ... directed down the slope") and verifies it with its own "Check:" line, and the proposed fix preserves 3.21 kg as the answer for the given m=3.5 kg, adds the 0.788 kg lower edge and the 0.788-3.212 kg static window, and touches only the Markdown `solution`/`answer` strings, so the JSON schema is unaffected.
