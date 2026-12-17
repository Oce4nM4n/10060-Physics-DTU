# Hard questions — repair brief: work-and-energy

*Critic verdict:* PASS_WITH_MINOR &nbsp;&nbsp; *questions checked:* 5 &nbsp;&nbsp; *hardest question:* Pulling a crate up a rough ramp: least force is not least work

Every finding below survived an adversarial verification pass: a second agent tried to refute it and could not. Each entry states where the defect is, what is wrong, and the concrete repair.

A finding here may ALREADY have been applied by an earlier repair wave.  Open the question and check that the defect is still there before you change anything; if it is gone, say so instead of repairing it again.

The file under repair is `project/docs/hard-questions/work-and-energy.json`.

## F1 — MINOR

* **Category:** exam-link
* **Question:** `work-and-energy/HQ-2`
* **Where:** examLink field: "May 2020 Q13 — a block on a moving belt on an incline (asked there as an acceleration problem; the same set-up is asked here as a work-and-energy question)"

**Problem.** The description of the cited item is wrong on two counts. project/docs/exams/papers/202005.md Q13 (and the raw paper text project/extracted/text/Exams_202005_English_Exam_pdf.txt, "Question 13", lines 356-368) is about SAND on an INCLINED conveyor belt (θ = 20°, μs = 0.50): "A conveyer belt is used for loading sand into a truck ... what is the largest acceleration that the conveyer belt can perform without the sand sliding relatively to the conveyer belt?". It is not "a block", it uses static friction (not kinetic), and HQ-2's belt is HORIZONTAL, so the parenthetical claim that "the same set-up is asked here" is false. (The May 2020 paper also has no official key in the workspace: 202005.md marks every answer as derived, Q13 → A, 1.3 m/s².)

**Fix.** Replace the examLink value with: "May 2020 Q13 — sand on a conveyor belt inclined at 20°: the largest belt acceleration before the sand slips (the same belt-and-friction physics, here asked as a work-and-energy problem)". Delete the clause "the same set-up is asked here".

*Verified by:* REAL. The quoted examLink is verbatim at /Users/ayushman/02-Resources/Physics/project/docs/hard-questions/work-and-energy.json line 33: "May 2020 Q13 — a block on a moving belt on an incline (asked there as an acceleration problem; the same set-up is asked here as a work-and-energy question)". The cited item is not that: /Users/ayushman/02-Resources/Physics/project/extracted/text/Exams_202005_English_Exam_pdf.txt lines 356-368 read "Question 13. A conveyer belt is used for loading sand into a truck. The conveyer belt makes an angle relative to the horizontal of θ = 20°. ... Assuming that the static friction coefficient between sand and conveyer belt is 0.50, what is the largest acceleration that the conveyer belt can perform without the sand sliding relatively to the conveyer belt?" (options A) 1.3 m/s² ...). /Users/ayushman/02-Resources/Physics/project/docs/exams/papers/202005.md line 55 confirms "Largest acceleration of an inclined conveyor belt before the sand slips (μs = 0.50, θ = 20°) | MEDIUM | no key - derived → A (1.3 m/s²)", and line 16 confirms the paper has no answer key ("Answer key: None ... Every answer in this fragment is therefore *derived*"). So it is SAND (not "a block"), it uses STATIC friction (not kinetic), and the exam's belt is inclined at 20° while HQ-2's own problem statement (line 34) is "A horizontal conveyor belt ... a block of mass 3.00 kg ... μk = 0.300" — so "the same set-up is asked here as a work-and-energy question" is false. The sibling file forces.json line 15 already describes the same item correctly ("the friction budget on an inclined conveyor belt before the sand slips"). The fix is accurate and keeps the schema intact.

## F2 — MINOR

* **Category:** physics
* **Question:** `work-and-energy/HQ-5`
* **Where:** solution, Step 3: "the sum would equal $-\Delta U_{spring} = +\tfrac12 k x^2 \ne 0$"

**Problem.** The identity "sum of the two works = −ΔU_spring" is correct, but the value appended to it carries the sign of a CONTRACTING spring. In this question's scenario the crate falls away from the trolley, so a connecting spring would be STRETCHED: ΔU_spring = +½kx² and the sum of the spring's works on the two bodies is −½kx² (negative), not +½kx². Verified numerically (integrating a two-body spring system): for a stretching spring the sum of the works equals −½kx²; for a contracting spring it equals +½kx². The symbol x is also never defined in this solution.

**Fix.** Replace the last clause with: "and the sum would equal $-\Delta U_{spring}\ne 0$: if the spring stretches by $x$ (the crate falling away from the trolley) then $\Delta U_{spring}=+\tfrac12 kx^2$ and the sum is $-\tfrac12 kx^2$; a spring that contracts instead gives $+\tfrac12 kx^2$." Define x as the spring's extension.

*Verified by:* REAL. The quoted clause is verbatim at line 86 (HQ-5 Step 3): "the sum would equal $-\Delta U_{spring} = +\tfrac12 k x^2 \ne 0$". The identity W_spring,1 + W_spring,2 = −ΔU_spring is correct, but the appended value carries the contracting-spring sign. In this scenario the crate falls AWAY from the trolley, so the connecting spring stretches. I verified this by RK4-integrating the spring-coupled two-body system (trolley m1 = 12 kg with μk = 0.25 floor friction, crate m2 = 5 kg, spring over the pulley, released from rest at its natural length): the extension x never goes negative (min 0, max 0.167 m for k = 500 N/m), and the summed spring works equal −ΔU = −½kx² (integration: W1 + W2 = −4.2744 J vs −ΔU = −4.2747 J). So for this stretching spring ΔU = +½kx² and the sum is −½kx²; the printed +½kx² is the contracting case. The finding is also right that x is never defined anywhere in the solution (it appears only in this clause), and the correct rewrite (define x as the extension and give both signs) is schema-safe. Note the rope-case numbers in the same solution are correct (a = 1.1541 m/s², v = 2.6315 m/s, T = 43.279 N, works ±129.84 J, −88.29 J, +147.15 J, total 58.86 J — all verified), so this is an isolated sign slip.

## F3 — NIT

* **Category:** physics
* **Question:** `work-and-energy/HQ-1`
* **Where:** solution, Step 4 (ii): "The spring and the weight act along the incline, so $N = 16.99\ \mathrm{N}$ and $f = \mu_k N = 3.40\ \mathrm{N}$ on the way down too"

**Problem.** The justification is physically inaccurate: the weight does not act along the incline, it acts vertically. The correct reason N is unchanged on the way down is that the SPRING force is parallel to the ramp and therefore has no component perpendicular to it, while the weight's perpendicular component mg cosθ is balanced by N. As written the sentence states a false fact as the reason for a true conclusion.

**Fix.** Rewrite as: "(ii) The spring force is parallel to the ramp, so it has no component perpendicular to it; the only perpendicular force is the weight's $mg\cos\theta$, balanced by $N$, so $N = 16.99\ \mathrm{N}$ and $f = \mu_k N = 3.40\ \mathrm{N}$ on the way down too."

*Verified by:* REAL (NIT-level justification error; the numbers are fine). The quoted text is verbatim at line 18 (HQ-1, Step 4 (ii)): "(ii) The spring and the weight act along the incline, so $N = 16.99\ \mathrm{N}$ and $f = \mu_k N = 3.40\ \mathrm{N}$ on the way down too". The spring force does act along the incline, but the weight acts vertically — only its mg sinθ component is along the incline (the same sentence even uses "the downslope drive mg sinθ" afterwards) — so as written the sentence states a false fact and it is offered as the reason for a true conclusion. The correct reason, as the reviewer gives it, is that the spring force is parallel to the ramp and therefore has no perpendicular component, while N balances the weight's mg cosθ component. The conclusion itself is correct and needs no numeric change: N = mg cos 30° = 16.9914 N and f = μk N = 3.3983 N (verified in Python), and N is indeed unchanged on the way down. No house style elsewhere in the set uses this phrasing, and the brief's §2.4/§9 physics-accuracy rules cover it, so this is a legitimate (if minor) wording fix rather than taste.

## F4 — NIT

* **Category:** arithmetic
* **Question:** `work-and-energy/HQ-2`
* **Where:** solution, Step 1: "The relative sliding distance is the difference, $s_{rel} = 2.1237 - 1.0618 = 1.0618\ \mathrm{m}$"

**Problem.** The displayed subtraction does not produce the printed value: 2.1237 − 1.0618 = 1.0619, not 1.0618 (the true s_rel = 1.061842 m). It also hides an exact result: because the block starts from rest and ends at the belt speed, s_rel = ½v_b²/a = ½at² is exactly the ground-frame distance, so a student who subtracts the printed numbers gets a contradiction that looks like an error in the question.

**Fix.** Print the relative distance without the broken subtraction, e.g. "The relative sliding distance is $s_{rel} = v_b t - \tfrac12 a t^2 = \tfrac12 v_b^2/a = 1.0618\ \mathrm{m}$ — exactly the same as the ground-frame distance, since the block starts from rest and ends at the belt speed."

*Verified by:* REAL. The quoted text is verbatim at line 35 (HQ-2, Step 1): "The relative sliding distance is the difference, $s_{rel} = 2.1237 - 1.0618 = 1.0618\ \mathrm{m}$". Python confirms the displayed subtraction is false: 2.1237 − 1.0618 = 1.0619 ≠ 1.0618. Exact recomputation with a = μk g = 2.943 m/s², t = vb/a = 0.8494733 s gives belt travel 2.1236833 m and block travel 1.0618417 m, so s_rel = 1.0618417 m (correctly rounded 1.0618). The reviewer's exact identity is also right: because the block starts from rest and ends at the belt speed (vb = at), s_rel = vb t − ½at² = ½at² = ½vb²/a = 1.0618417 m, i.e. exactly the ground-frame distance, so a student who subtracts the printed numbers gets a contradiction. All downstream numbers are unaffected and correct (f = 8.829 N, W_block = +9.375 J, W_belt = −18.750 J, P_block = +11.036 W, P_belt = −22.072 W, heat = 9.375 J — all verified), so only the printed subtraction needs rewriting.

## F5 — NIT

* **Category:** arithmetic
* **Question:** `work-and-energy/HQ-3`
* **Where:** solution, Step 3: "the three friction losses add up to it: $52.61 + 73.58 + 17.59 = 143.77\ \mathrm{J}$ ✓"

**Problem.** The three rounded loss terms do not add to the printed total: 52.61 + 73.58 + 17.59 = 143.78 J, not 143.77 J. The total 143.77 J is the correctly rounded sum of the unrounded terms (143.7734 J), so the printed addition is off by 0.01 J even though the final value is right.

**Fix.** Write the check as "$52.61 + 73.58 + 17.59 = 143.78\ \mathrm{J} \approx 143.8\ \mathrm{J}$" (or quote the unrounded terms: 52.610 + 73.575 + 17.588 = 143.773 J), and keep the answer field's 143.8 J.

*Verified by:* REAL. The quoted text is verbatim at line 52 (HQ-3, Step 3): "the three friction losses add up to it: $52.61 + 73.58 + 17.59 = 143.77\ \mathrm{J}$ ✓". Python confirms the printed addition is false: 52.61 + 73.58 + 17.59 = 143.78, not 143.77. The final value is nevertheless right: recomputing from scratch (s1 = h/sin α = 9.334343 m, W_fric,1 = μmg cos α s1 = 52.609962 J, W_fric,shelf = 73.575 J, h' = 1.114732 m, W_fric,2nd = μmg cos β (h'/sin β) = 17.588475 J) gives a sum of 143.773437 J, which rounds to 143.77 J and equals E_th = mgh − mgh' = 143.773437 J. So the "✓" check line is off by 0.01 J as printed (rounding propagation only — v1 = 9.091 m/s, v2 = 5.796 m/s, h' = 1.115 m, frictionless-shelf h' = 2.742 m all verified correct). The reviewer's suggested alternative (52.610 + 73.575 + 17.588 = 143.773 J, keeping the answer field's 143.8 J) is arithmetically correct and preserves the schema.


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
* **Question:** `work-and-energy/HQ-3`
* **Where:** the whole question.  Title "The sled that cannot get back to where it started"; the four-part route (down a rough slope, across a rough shelf, up a second rough slope, then the heat budget and the "why gravity's work does not make it come back" conclusion); the `examLink` "Training set 2025 Q6 - an energy balance with a dissipation channel...".

**Problem.** `energy-conservation/HQ-3` ("A block that goes up a rough slope, comes back, and finally stops") runs the same ledger over the same kind of route - a rough slope, a rough horizontal shelf, a second rough slope - with the same two traps ("Using $N = mg$ on the incline instead of $N = mg\cos\theta$"; "using the vertical drop instead of the distance travelled along the slope") and the same four-part structure, and it asks the same three quantities: the speed at the foot of each incline, the point at which the motion stops, and the mechanical energy that became heat.  Both exam links point at the SAME item: the training-set ski jumper (Q6), which `project/docs/exams/papers/examstraening2024.md` files under `energy-conservation` and `project/docs/exams/papers/examtraining2025.md` files under `work-and-energy`; the canonically resolved assignment is `energy-conservation`'s (`project/docs/exams/exam-analysis.md` sec. 4.3), which is why the checker reports the link of this question as a "related item" and the other as a native match.  Practising one prepares the student for the other.

**Fix.** Rewrite this question so it stops being a multi-leg friction-dissipation ledger and becomes a work-and-energy question that `energy-conservation/HQ-3` does not touch.  It must NOT have a return leg, must NOT charge the floor friction twice, must NOT have a "does it stop before the next segment" branch, and must NOT end with the "$E_{\mathrm{thermal}} = mgH$" closure.  It should test the endpoint method of the topic brief's own sec. 5.2 - "The work of gravity over a height change, on a path of unknown shape ... No path length is given - deliberately. Method: $W_{\mathrm{fric}} = \Delta K - W_{\mathrm{grav}}$; use the height difference, not the path" - with a POSITIVE non-conservative work, so that "how far did it go and how much heat" cannot be reused.

Anchor: use **Course quiz 6** (`Exams/all quizzes.pdf`, 'Work and energy'), which `project/docs/exams/papers/quizzes-glossary.md` sec. 3.1 row 6 files under `work-and-energy` and which no other hard question cites.  Its stated content is "Work done by each force, the work-kinetic-energy theorem, power, and the choice between the energy and the Newton route" - the last clause is exactly the endpoint method's theme, and because quiz 6 is filed under this topic the link is a native match with no "related item" note.  The checker only recognises the Lecture-5 exercise set for course exercises, so a link of the form "Course exercise 5 (Lecture 5), Problem n" would be accepted by the tool but would be the wrong material - do not use it.  Do not cite Training set Q6 (owned by `energy-conservation/HQ-3`) and do not re-cut Dec 2025 Q8 (already re-cut as `potential-energy/HQ-4`).

Recommended design (you may improve the wording; keep the physics and re-derive every number):

* A skier of mass $m = 70.0\ \mathrm{kg}$ starts from rest at the top of a SMOOTH slope of unknown shape at height $h_1 = 12.0\ \mathrm{m}$ above the valley floor, crosses a horizontal rough stretch of unknown length $L$ with $\mu_k = 0.500$, and climbs a second SMOOTH slope of unknown shape, coming to rest at height $h_2 = 3.00\ \mathrm{m}$ above the floor.  A tailwind pushes him with a constant horizontal force $F_w = 100\ \mathrm{N}$ over the rough stretch only, so its work is $+F_w L$ over the same unknown length.  $g = 9.81\ \mathrm{m/s^2}$.
* (a) The energy route over the whole journey: $\Delta K = 0$ (rest to rest), so
  $m g (h_1 - h_2) + F_w L - \mu_k m g L = 0$, i.e. $L = 6180.3/243.35 = 25.39\ \mathrm{m}$.
* (b) The speeds: $v_A = \sqrt{2g h_1} = 15.34\ \mathrm{m/s}$ at the top of the rough stretch and $v_B = \sqrt{2g h_2} = 7.67\ \mathrm{m/s}$ at the foot of the second slope.
* (c) The heat generated ($Q = \mu_k m g L = 8718\ \mathrm{J}$), the wind's work ($+F_w L = +2539\ \mathrm{J}$) and the check that the net work equals $\Delta K = 0$.
* (d) The Newton-route cross-check - the same number from the acceleration on the rough stretch ($a = (F_w - \mu_k m g)/m = -3.476\ \mathrm{m/s^2}$ and $v_B^2 = v_A^2 + 2aL$) - and the explanation of when the two routes agree and when they do not.
* (e) The traps: treating the wind's work as zero or negative (without the wind the stretch would be only $6180.3/343.35 = 18.00\ \mathrm{m}$), using the vertical drop where the path length is needed, and needing the shape of the two slopes at all (gravity's work depends only on the height change).

Keep: `difficulty` exactly "hard", the nine-key schema, the `id` prefix `work-and-energy/`, the answer line with units, a trap, and the file's count of five questions (rewrite in place; do not add a sixth).

*Verified by:* REAL, with the action fixed to rewrite-in-B - the pair is real, and this question (not `energy-conservation/HQ-3`) is the one to rewrite.  The adversarial verifier read both questions in full, confirmed that both exam links point at the same training-set item (the two training-set fragments are byte-identical PDFs), and confirmed the canonical resolution in `project/docs/exams/exam-analysis.md` sec. 4.3.  It listed precisely what a student learns from `energy-conservation/HQ-3` and not from this one (the return leg with its flipped friction sign, the double-charged floor, the conditional route, the $mgH$ closure) and what this one can own instead.  It also showed the critic's proposed repair for `energy-conservation/HQ-3` is wrong physics ("a closed-cycle loop that returns to its start height so that the net energy change must be zero" - on a closed route with friction the net mechanical energy change is negative, not zero), so that branch must not be used.
