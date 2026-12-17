# Hard questions — repair brief: generators-motors

*Critic verdict:* PASS_WITH_MINOR &nbsp;&nbsp; *questions checked:* 3 &nbsp;&nbsp; *hardest question:* The coasting bar: exponential magnetic braking, stopping distance and the heat bill

Every finding below survived an adversarial verification pass: a second agent tried to refute it and could not. Each entry states where the defect is, what is wrong, and the concrete repair.

A finding here may ALREADY have been applied by an earlier repair wave.  Open the question and check that the defect is still there before you change anything; if it is gone, say so instead of repairing it again.

The file under repair is `project/docs/hard-questions/generators-motors.json`.

## F1 — MINOR

* **Category:** consistency
* **Question:** `generators-motors/HQ-1`
* **Where:** answer field: "eta = 18.3% (P_mech = 21.5 W, P_loss = 96.2 W); m_max = 6.12 kg at v = 0."

**Problem.** Part (c) asks for "the input power from the battery", and the solution computes it (P_in = VI = 117.7 W), but the answer field omits it, so one of the four quantities the question asks for is missing from the answer line. The answer field also disagrees with the last line of the solution, which additionally states the no-load speed omega_0 = V/(NBA) = 120 rad/s.

**Fix.** Rewrite the answer field as: "I_stall = 12.0 A, tau_stall = 1.20 N m; with the 5.00 kg load: I = 9.81 A, eps_mod = 2.19 V, omega = 21.9 rad/s, v = 0.438 m/s, P_mech = 21.5 W, P_loss = 96.2 W, P_in = 117.7 W, eta = 18.3%; m_max = 6.12 kg at v = 0 m/s (no-load speed omega_0 = 120 rad/s)."

*Verified by:* REAL for its core claim, with one sub-claim wrong. Verbatim in /Users/ayushman/02-Resources/Physics/project/docs/hard-questions/generators-motors.json (HQ-1): the answer field is exactly "I_stall = 12.0 A, tau_stall = 1.20 N m; with the 5.00 kg load: I = 9.81 A, eps_mod = 2.19 V, omega = 21.9 rad/s, v = 0.438 m/s, eta = 18.3% (P_mech = 21.5 W, P_loss = 96.2 W); m_max = 6.12 kg at v = 0." and part (c) asks verbatim "Find the mechanical output power, the heating power in the winding, the input power from the battery, and the efficiency." The solution computes "$P_{\\mathrm{in}} = VI = (12.0)(9.81) = 117.7\\,\\mathrm{W}$" (verified in Python: 12.0*9.81 = 117.72 W), but that value never appears in the answer field, while the other three quantities of part (c) (P_mech = 21.5 W, P_loss = 96.2 W, eta = 18.3%) do. Every other requested quantity of parts (a), (b) and (d) is present, so the omission reads as an oversight rather than a deliberate summary style, and the page itself describes the box as the thing a student "can check your own answer against" (project/tools/build_hard_questions.py:710-711), so a student checking part (c)'s input power has nothing to check against. The finding's second sub-claim is incorrect: the answer field does NOT "disagree with the last line of the solution" - omega_0 = V/(NBA) = 120 rad/s is an optional parenthetical remark that no part asks for, and the answer field's silence about it is not a contradiction (the omission of omega_0 from the answer line is not itself a defect). That overreach does not affect the confirmed core defect, and the proposed repair (adding "P_in = 117.7 W") is a one-token edit that breaks nothing.

## F2 — MINOR

* **Category:** physics
* **Question:** `generators-motors/HQ-1`
* **Where:** problem (model paragraph) and solution, first line "Validity of the model: ..."; the phrases "A permanent-magnet DC motor has a coil of N = 200 turns" and "the commutator keeps the shaft torque in one sense, with magnitude tau = NBA I"

**Problem.** The constant-torque model tau = NBA I is applied to the single coil the problem describes, and neither the problem statement nor the solution's validity line states the condition under which it holds. The course's own material says the opposite for one coil: the week-12 exercise sheet (extracted/text/Exercises_and_Solutions_Exercises_EM_week6_pdf.txt:190) asks "consider if the torque on the solenoid is constant during the turning", the topic brief exercise index (project/docs/topics/generators-motors.md:1183, exercise GM-3c "Torque ripple in a single-coil DC motor") lists the single-coil motor torque as tau = NIA B sin theta and says "torque is largest at the start position and smallest (zero) at 90 degrees; fix with several coils at different angles and a split commutator", and brief section 5.7 P7 says the same. For the single coil stated here the revolution-average torque is (2/pi) NBA I_stall = 0.7639 N m, which is LESS than the 0.981 N m load torque, so the motor would NOT lift the 5.00 kg mass and the largest holdable mass would be 3.89 kg, not 6.12 kg. Parts (b) and (d) therefore rest entirely on an unstated multi-coil / effective-torque-constant idealisation, and CONVENTIONS.md section 9.6 plus HARD-QUESTIONS-BRIEF.md section 2 rule 4 require the validity conditions of every formula to be stated.

**Fix.** Add one clause to the problem's model paragraph, immediately after "...with magnitude tau = NBA I", e.g.: "(The motor carries several identical coils spread around the revolution so that the total torque is effectively constant; K = NBA = 0.100 N m/A is the effective torque constant.)" And extend the solution's validity line to: "Validity of the model: steady state, negligible friction and iron losses, uniform field, no self-inductance; tau = NBA I is the effective (multi-coil, revolution-averaged) torque constant - for the single coil drawn in note 12 the instantaneous torque is NBA I |sin theta| and the revolution average is (2/pi) NBA I = 0.764 N m < 0.981 N m, so the multi-coil idealisation is essential for parts (b) and (d)."

*Verified by:* REAL (minor, but every citation and every number checks out). The quoted strings are verbatim in /Users/ayushman/02-Resources/Physics/project/docs/hard-questions/generators-motors.json (HQ-1): the problem opens "A permanent-magnet DC motor has a coil of $N = 200$ turns and area $A = 2.00\\times 10^{-3}\\,\\mathrm{m^2}$" (one coil), and the model paragraph says "the commutator keeps the shaft torque in one sense, with magnitude $\\tau = NBA\\,I$"; the solution's validity line reads exactly "Validity of the model: steady state, negligible friction and iron losses, uniform field, no self-inductance; $\\tau = NBA\\,I$ is the course's steady-state torque model for a commutator machine (the commutator keeps the torque in one sense)." No multi-coil / revolution-averaged effective-torque-constant condition appears in either place, although CONVENTIONS.md section 9 item 6 ("Never present a formula without its validity conditions") and HARD-QUESTIONS-BRIEF.md section 2 rule 4 ("State the validity conditions of every formula you use") require it. The course's own material for this topic contradicts the constant-magnitude model for one coil: project/extracted/text/10060_Physics_Polytechnical_Foundation_Spring_2026_1232026_624_PM_2_noter_09_magnetiske_kraefter_og_felter_html.txt:600 states "En lille jævnstrømsmotor har en spole med 100 vindinger ... Med kommutator er kraftmomentet $\\tau = N I A B | \\sin \\phi |$", note 9 line 357 gives "$\\tau = \\mu B \\sin \\theta$", note 12 (project/extracted/text/10060_Physics_Polytechnical_Foundation_Spring_2026_1232026_624_PM_2_noter_12_generatorer_og_elektromotorer_v10_html.txt:311) says the commutator reverses the current every half turn, refers to "stillingen med nul moment" (the zero-torque position) and says "Flere spoler anbragt i forskellige vinkler kan hjælpe motoren forbi den stilling"; project/docs/topics/generators-motors.md:1183 (GM-3c) lists "$\\tau = NIA B \\sin \\theta$" with "torque is largest at the start position and smallest (zero) at 90 degrees; fix with several coils at different angles and a split commutator", section 5.7 P7 repeats it, and project/extracted/text/Exercises_and_Solutions_Exercises_EM_week6_pdf.txt:190 is the course's own prompt "consider if the torque on the solenoid is constant during the turning". Arithmetic re-derived with .venv/bin/python -I: NBA = 0.100 N m/A, I_stall = 12.0 A, so the single-coil revolution-average stall torque is (2/pi)*0.100*12.0 = 0.76394 N m, which is LESS than the load torque tau_L = 5.00*9.81*0.0200 = 0.981 N m - the machine as described could not lift the 5.00 kg mass, and the largest holdable mass would be 0.76394/(9.81*0.0200) = 3.894 kg, not 6.12 kg. So the difference is material (it flips part (b) and changes part (d)), it is exactly what the course material warns about, and the missing multi-coil idealisation is the one validity condition that is not stated. Only caveat: the reviewer's citation label "week-12 exercise sheet" is loose (the file is EM_week6_pdf.txt, the note-12 module's sheet), but the file:line pointer and the quoted words are correct. The proposed fix is also safe: with the multi-coil idealisation K = NBA = 0.100 N m/A stays the same, so no published number changes and the JSON schema is unaffected.

## F3 — NIT

* **Category:** format
* **Question:** `generators-motors/HQ-1`
* **Where:** answer field, "m_max = 6.12 kg at v = 0"

**Problem.** The terminal lifting speed of part (d) is written as "v = 0" with no unit, while every other number in the answer field carries one; the brief requires the answer line to give results with units.

**Fix.** Change "at v = 0" to "at v = 0 m/s" in the answer field of generators-motors/HQ-1.

*Verified by:* REAL (nit). The quoted string exists verbatim at the end of the HQ-1 answer field in /Users/ayushman/02-Resources/Physics/project/docs/hard-questions/generators-motors.json: "m_max = 6.12 kg at v = 0." The number 0 carries no unit while the same answer field writes the other speed as "v = 0.438 m/s", so the field is internally inconsistent about units. The rule is explicit, not taste: HARD-QUESTIONS-BRIEF.md section 2 rule 4 "Keep units on every number" and section 5's schema note "answer - one line, the final result with units". This is exactly the same defect already confirmed for another question in this project set (harmonic-motion/HQ-3, NIT, recorded in project/docs/verify/hard-questions/findings.json: "energy dissipated $0$" without a unit was judged REAL with the reason that the brief "imposes the rule explicitly: section 2 rule 4 'Keep units on every number'"), so the house standard treats a unitless number in an answer field as a reportable nit. The fix "at v = 0 m/s" is a single-token edit that cannot break the JSON schema.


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
* **Question:** `generators-motors/HQ-2`
* **Where:** part (a) asks the student to write $\Phi(t)$ and $\varepsilon(t)$, to give $\varepsilon_0$ and to say where the emf is zero and where it is maximal; parts (b)-(d) ask for the load current, the rms-versus-peak power, the braking torque and the work per turn.

**Problem.** `electromagnetic-induction/HQ-4` ("Generator under load: emf, average power, and braking torque") models the same rotating coil in the same uniform field with the same resistive load and asks for the same quantities in the same order, with the same trap.  After the emf law is removed from this question, the two become disjoint - but only if part (a) here also stops re-asking the student to derive $\varepsilon(t)$, give $\varepsilon_0$ and locate the emf maximum, because that sub-result is exactly what the induction question is being rewritten to own.

**Fix.** Keep the MACHINE half of this question and take the emf law as GIVEN (its preamble already hands the student $\Phi(t)$, $\varepsilon(t)$ and the $\sin^2$ torque formula):

* **(a)** the current in the load at time $t$, its mean over a cycle and its rms value - with $\varepsilon(t)$ and $\varepsilon_0$ supplied in the preamble, not derived by the student;
* **(b)** the average power delivered to the load, and the peak-versus-rms trap ("inserting the peak emf into $P = \varepsilon^2/R$ overestimates the average power by a factor of two");
* **(c)** the braking torque $\tau(t) = N I A B \sin(\omega t) \propto \sin^2(\omega t)$, its maximum, its mean ($\tau_{\mathrm{max}}/2$), and the fact that the torque ripples at twice the rotation frequency;
* **(d)** the energy balance: the work per revolution $\tau_{\mathrm{mean}}/f$ and the mechanical power the hand must supply, compared with the electrical power delivered.

Keep the existing numbers and the existing published results - $N = 100$ turns, $A = 5.00\times 10^{-3}\ \mathrm{m^2}$, $f = 4.00\ \mathrm{rev/s}$, $B = 0.400\ \mathrm{T}$, $R_0 = 8.00\ \Omega$; $\varepsilon_0 = 5.03\ \mathrm{V}$, $I_0 = 0.628\ \mathrm{A}$, $I_{\mathrm{rms}} = 0.444\ \mathrm{A}$, $P_{\mathrm{avg}} = 1.58\ \mathrm{W}$, $\tau_{\mathrm{max}} = 0.126\ \mathrm{N\,m}$, $\tau_{\mathrm{avg}} = 0.0628\ \mathrm{N\,m}$, the $8.00\ \mathrm{Hz}$ ripple, and $W = 0.395\ \mathrm{J}$ per turn.  Re-derive them in Python and correct them if any is wrong.

Do NOT introduce an exam link: `generators-motors` has no item in any analysed paper (`project/docs/exams/exam-analysis.md` line 347 lists the topic as "not found in the examined papers"), so the `examLink` of this question stays `null`.

NOTE FROM THE COORDINATOR: `generators-motors/HQ-4` (the induction-motor question) was added to this file AFTER this brief was written.  It is verified and in scope.  Leave it completely untouched; you own only `generators-motors/HQ-2`.

Keep: `difficulty` exactly "hard", the nine-key schema, the `id` prefix `generators-motors/`, the answer line with units, a trap, and the file's count of four questions (rewrite in place; do not add or drop a question).

*Verified by:* REAL, with the action fixed to rewrite-both.  The adversarial verifier read both questions, recomputed every published number (all correct), and found that "leaving the other question's part (a) as it stands would keep the duplication alive in the one sub-question the induction topic is being rewritten to own, so both questions must change".  It also recorded the two binding cautions - self-inductance is out of scope in both briefs, and "the effect of a slotted core" appears nowhere in the course material - and confirmed that both questions have `examLink: null`, so no exam link may be broken or introduced.
