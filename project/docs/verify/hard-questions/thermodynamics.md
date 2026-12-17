# Hard questions — repair brief: thermodynamics

*Critic verdict:* FAIL &nbsp;&nbsp; *questions checked:* 5 &nbsp;&nbsp; *hardest question:* The Otto cycle: compression ratio, efficiency and the Carnot ceiling

Every finding below survived an adversarial verification pass: a second agent tried to refute it and could not. Each entry states where the defect is, what is wrong, and the concrete repair.

A finding here may ALREADY have been applied by an earlier repair wave.  Open the question and check that the defect is still there before you change anything; if it is gone, say so instead of repairing it again.

The file under repair is `project/docs/hard-questions/thermodynamics.json`.

## F1 — MAJOR

* **Category:** physics
* **Question:** `thermodynamics/HQ-5`
* **Where:** solution, part (d): "numerically $p_2V_2^\gamma/(p_1V_1^\gamma) = 2^{1-\gamma} = 0.794 \neq 1$"

**Problem.** The adiabatic-relation check in part (d) states both the wrong expression and the wrong number. With p2 = p1/2 and V2 = 2V1 the ratio is p2 V2^γ/(p1 V1^γ) = (1/2)·2^γ = 2^{γ-1}, not 2^{1-γ} (which is the reciprocal of the ratio actually written). For the monatomic gas (γ = 5/3) the ratio is 2^{2/3} = 1.587 ≈ 1.59; evaluating the expression as written, 2^{1-γ}, would give 0.630. The quoted 0.794 equals 2^{-1/3}, which would require γ = 4/3 — not a monatomic gas. The error is also internally inconsistent with this same question's commonTrap, which says that misapplying TV^{γ-1} = const would wrongly predict cooling to about 189 K; that value follows from γ = 5/3, under which the written expression gives 0.630, not 0.794. A student who reads this learns an inverted relation between the two adiabatic forms.

**Fix.** In the solution's part (d), replace the clause "— numerically $p_2V_2^\gamma/(p_1V_1^\gamma) = 2^{1-\gamma} = 0.794 \neq 1$ —" with "— numerically $p_2V_2^\gamma/(p_1V_1^\gamma) = 2^{\gamma-1} = 2^{2/3} \approx 1.59 \neq 1$ for a monatomic gas ($\gamma = 5/3$), so the two end states do not lie on a single reversible adiabat —". Keep the existing conclusion ("so pV^γ = const fails") unchanged; only the expression and the number are wrong, not the conclusion.

*Verified by:* REAL — confirmed by direct read of /Users/ayushman/02-Resources/Physics/project/docs/hard-questions/thermodynamics.json line 86 (HQ-5 solution, part (d)). The quoted text appears verbatim: 'so $pV^\\gamma = \\mathrm{const}$ fails — numerically $p_2V_2^\\gamma/(p_1V_1^\\gamma) = 2^{1-\\gamma} = 0.794 \\neq 1$'. Arithmetic re-checked with .venv/bin/python -I: the solution's own part (b) gives $p_2 = p_1/2$ and $V_2 = 2V_1$, so $p_2V_2^\\gamma/(p_1V_1^\\gamma) = \\tfrac12\\cdot 2^\\gamma = 2^{\\gamma-1}$, i.e. 2^{2/3} = 1.5874 ≈ 1.59 for a monatomic gas (γ = 5/3) — the written $2^{1-\\gamma}$ is the reciprocal (2^{-2/3} = 0.6300, not the printed 0.794). The printed 0.794 equals 2^{-1/3} exactly, which requires γ = 4/3 (triatomic), not monatomic. Internal inconsistency confirmed: HQ-5's commonTrap (line 88) says misapplying $TV^{\\gamma-1} = \\mathrm{const}$ 'would wrongly predict cooling to about 189 K', and 300·2^{-2/3} = 188.99 K, i.e. that trap is computed with γ = 5/3, under which the written expression gives 0.630 rather than 0.794. The conclusion ('pV^γ = const fails') remains correct (1.59 ≠ 1), and the reviewer's fix is a plain in-string edit that keeps the JSON schema intact (only \\gamma/\\approx/\\neq escapes, all already used elsewhere in the file).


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
* **Question:** `thermodynamics/HQ-3`
* **Where:** the whole question.  Title "Heating an apartment with a heat pump: COP, Carnot bound and lost work"; part (a) the COP duality $K_{\mathrm{HP}} = K_{\mathrm{ref}} + 1$; part (b) the Carnot COP bounds $K_{\mathrm{HP,C}} = T_h/(T_h-T_c)$ and $K_{\mathrm{ref,C}}$; part (c) the Carnot power and the check that the extra power equals $T_c S_{\mathrm{gen}}$; part (d) the Celsius trap; and the `examLink` "Dec 2024 Q17 - a heat pump used as a refrigerator..." (the checker files Q17 under `heat-pumps`).

**Problem.** `heat-pumps/HQ-1` ("Heat pump on a cold day: COP duality, Carnot ceiling and lost work") asks for the same four things with the same equations in the same order and carries the same trap: $K_{\mathrm{HP}} = Q_h/W$, $K_{\mathrm{ref}} = K_{\mathrm{HP}} - 1$, the two Carnot COP bounds, the Carnot power for a given heat delivery, the Gouy-Stodola lost-work check "extra power above Carnot = $T_c S_{\mathrm{gen}}$", and the Celsius trap.  Measured on the token sets of the problem and the solution, this pair is the most similar cross-topic pair in the 92-question set (Jaccard 0.395; the next pair is 0.365).  The "different exam items" defence does not hold: both anchors - Dec 2024 Q13 and Dec 2024 Q17 - are filed under `heat-pumps` by `project/docs/exams/papers/dec2024.md` (lines 55 and 59), and each hard question is a superset of both items, so practising one prepares the student for the other.  The project's own split rule says the same thing: `project/docs/topics/thermodynamics.md` line 1109 keeps "the engine side (Carnot efficiency, e = W/Q_h, cycle work, D S_univ)" in `thermodynamics` and "the device side (COP, heating/cooling performance, heat-pump cycles)" in `heat-pumps`.  `thermodynamics/HQ-3` is a device-side COP question sitting in the engine topic.

**Fix.** Rewrite `thermodynamics/HQ-3` as an ENGINE-side question that `heat-pumps/HQ-1` does not touch, and re-anchor it on Dec 2024 Q16, the cascade of two coupled heat engines (`project/docs/exams/papers/dec2024.md` line 58 files Q16 under `thermodynamics`, so the link becomes a native match and the checker's "related item" note disappears).  The exam item gives $Q_h = 1000\ \mathrm{J}$ from the hot reservoir, $Q_c = 500\ \mathrm{J}$ rejected by engine 1, and $Q_{c2} = 300\ \mathrm{J}$ rejected by engine 2 (key D = 7/10; the printed trap is adding the individual efficiencies, 0.50 + 0.40, instead of dividing total work by total heat input).

The rewritten question must ask:

* **(a)** the two stage efficiencies and the composite efficiency, and the composition relation
  $e_{\mathrm{total}} = 1 - (1-e_1)(1-e_2)$, with the trap $e_1 + e_2$ named explicitly;
* **(b)** the entropy balance of each stage and of the composite, $S_{\mathrm{gen}} = \sum Q/T$, with the three reservoir temperatures stated in the problem;
* **(c)** the reversible limit of the composite between the extreme reservoirs, and the gap to the actual composite.

Recommended design (you may improve the wording, but keep every number and the physics):

* $T_h = 1000\ \mathrm{K}$, $T_m = 450\ \mathrm{K}$ (the intermediate reservoir), $T_c = 250\ \mathrm{K}$;
  $Q_h = 1000\ \mathrm{J}$ absorbed at $T_h$, $Q_{c1} = 500\ \mathrm{J}$ rejected at $T_m$, $Q_{c2} = 300\ \mathrm{J}$ rejected at $T_c$.
* Stage 1: $W_1 = 500\ \mathrm{J}$, $e_1 = 0.50$; stage 2: $W_2 = 200\ \mathrm{J}$, $e_2 = 0.40$; total work $700\ \mathrm{J}$, $e_{\mathrm{total}} = 0.700$ (not 0.90).
* Entropy: $S_{\mathrm{gen},1} = 500/450 - 1000/1000 = +0.1111\ \mathrm{J/K}$,
  $S_{\mathrm{gen},2} = 300/250 - 500/450 = +0.0889\ \mathrm{J/K}$, total $+0.2000\ \mathrm{J/K}$ (the sum, exactly).
* Carnot limit between the extremes: $e_C = 1 - 250/1000 = 0.75$, i.e. $W_{\mathrm{rev}} = 750\ \mathrm{J}$ against the actual $700\ \mathrm{J}$;
  the $50\ \mathrm{J}$ gap equals $T_c S_{\mathrm{gen}} = 250 \times 0.2 = 50\ \mathrm{J}$.
* Check the second law for each stage: $e_1 = 0.50 \le 1 - 450/1000 = 0.55$ and $e_2 = 0.40 \le 1 - 250/450 = 0.444$.

The rewritten question must NOT ask: the COP duality $K_{\mathrm{HP}} = K_{\mathrm{ref}} + 1$; the Carnot COP bounds $K_{\mathrm{P,C}}/K_{\mathrm{R,C}}$; the Carnot power for a given heat delivery; the "extra power above Carnot = $T_c S_{\mathrm{gen}}$" check ON A HEAT PUMP; or the "fraction of the Carnot bound reached" percentage framing, which belongs to `heat-pumps/HQ-1` and `heat-pumps/HQ-4(b)`.  The engine-side identity $e = 1/K_{\mathrm{HP}}$ may appear only as a bridge, never as the subject.

Keep: `difficulty` exactly "hard", the nine-key schema, the `id` prefix `thermodynamics/`, the answer line with units, a trap, and the file's count of five questions (rewrite in place; do not add a sixth).

*Verified by:* REAL.  An adversarial verifier read `project/docs/hard-questions/heat-pumps.json` (HQ-1) and `project/docs/hard-questions/thermodynamics.json` (HQ-3) in full, plus the contract, both topic briefs, the Dec-2024 fragment and the extracted paper text, and could not refute the duplication: the same five equations, the same four-part order, the same trap.  It measured the token similarity itself (0.395, the highest cross-topic pair in the set) and confirmed that `project/docs/exams/papers/dec2024.md` files BOTH exam anchors under `heat-pumps`, so the exam-item difference does not differentiate the pair.  It also showed the critic's own proposed repair is partly defective - "drop the Carnot parts from heat-pumps/HQ-1" would gut it and duplicate `heat-pumps/HQ-3`, and a district-heating replacement is out of scope (`project/docs/topics/heat-pumps.md` line 47) - so the direction is rewrite-in-B, keeping `heat-pumps/HQ-1` untouched.  Every number in the recommended design above was re-derived arithmetically for this brief; the agent must still re-derive them in Python.
