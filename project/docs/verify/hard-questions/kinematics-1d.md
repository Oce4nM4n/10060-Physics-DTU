# Hard questions — repair brief: kinematics-1d

*Critic verdict:* PASS_WITH_MINOR &nbsp;&nbsp; *questions checked:* 5 &nbsp;&nbsp; *hardest question:* Through the Earth with a gravity that weakens to zero

Every finding below survived an adversarial verification pass: a second agent tried to refute it and could not. Each entry states where the defect is, what is wrong, and the concrete repair.

A finding here may ALREADY have been applied by an earlier repair wave.  Open the question and check that the defect is still there before you change anything; if it is gone, say so instead of repairing it again.

The file under repair is `project/docs/hard-questions/kinematics-1d.json`.

## F1 — MINOR

* **Category:** consistency
* **Question:** `kinematics-1d/HQ-1`
* **Where:** problem, part (b) ("Find the shortest corridor length for which the 12.0 m/s top speed actually binds, i.e. for which the robot must spend a non-zero time cruising at the top speed") and the answer field's "(b) $54.0\ \mathrm{m}$"

**Problem.** Part (b) glosses the critical length as the length "for which the robot must spend a non-zero time cruising", but 54.0 m is exactly the threshold at which the cruise phase has ZERO duration: the triangular peak speed equals v_max at a single instant (3/8 x 144 = 54.0 m). The solution's Step 4 says so explicitly ("For exactly 54.0 m the cruise phase has zero duration; above that length it is positive"), yet the answer field gives "(b) $54.0\ \mathrm{m}$" with no caveat, and no length satisfies the problem's own gloss exactly. A student who works from the answer field alone concludes that at 54.0 m the robot cruises for a non-zero time, which is false.

**Fix.** Reword (b) to "Find the critical corridor length at which the $12.0\ \mathrm{m/s}$ top speed first becomes reachable, i.e. the value above which the robot spends a non-zero time cruising at the top speed", and change the answer field to "(b) the critical length is $54.0\ \mathrm{m}$; the cruise phase has non-zero duration only for $L > 54.0\ \mathrm{m}$ (it is exactly zero at $L = 54.0\ \mathrm{m}$)".

*Verified by:* REAL — I could not refute it on any of the permitted grounds, and the file itself supplies the disproof.

1) The quoted text is present verbatim. In /Users/ayushman/02-Resources/Physics/project/docs/hard-questions/kinematics-1d.json, question kinematics-1d/HQ-1: the `problem` field part (b) reads "**(b)** Find the shortest corridor length for which the $12.0\ \mathrm{m/s}$ top speed actually binds, i.e. for which the robot must spend a non-zero time cruising at the top speed."; the `answer` field reads "...; (b) $54.0\ \mathrm{m}$; (c) ..."; the `solution` field Step 4 reads "The limit binds when the triangular peak reaches $12.0\ \mathrm{m/s}$, i.e. when $\tfrac38 v_{\max}^2 = \tfrac38 \times 144 = 54.0\ \mathrm{m}$. For exactly $54.0\ \mathrm{m}$ the cruise phase has zero duration; above that length it is positive." (The generated mirror project/docs/hard-questions/README.md lines 43/61/75 carries the identical text, so the published page has the same wording.)

2) The physics and arithmetic are correct and the reviewer did not misread them. I verified with .venv/bin/python -I: v_max^2/(2a) + v_max^2/(2b) = 144/4 + 144/8 = 36.0 + 18.0 = 54.0 = (3/8)*144; cruise time is exactly 0.0 s at L = 54.0, 0.00833 s at L = 54.1, 0.5 s at L = 60.0, and 0 for L = 53.9 (triangular, v_peak = 11.9889 m/s). Any motion with a non-zero cruise phase at 12.0 m/s needs strictly more than 54.0 m (36 m to accelerate to v_max plus 18 m to brake back to rest, plus positive cruise distance), so the set of lengths satisfying part (b)'s own "i.e." condition is the open interval (54.0, inf), which has no shortest member — 54.0 m is only its infimum. The answer field's 54.0 m therefore does not satisfy the condition the problem's "i.e." clause defines.

3) This is an internal inconsistency in the file, not an external rule the brief does not impose. The file's own Step 4 states the contradicting fact, so a grader applying part (b) literally cannot accept 54.0 m as an answer to the stated condition. The house convention agrees with the reviewer rather than contradicting them: project/docs/topics/kinematics-1d.md line 1241 says the cruise phase vanishes "when $L < \tfrac{v_{\max}^2}{2a} + \tfrac{v_{\max}^2}{2a_{\text{brake}}}$", i.e. at exactly L_c = 54.0 m the cruise phase still exists with zero duration and non-zero cruise occurs only for L > 54.0 m. The critique rubric in project/tools/wave9-critique-hard-questions.js covers exactly this class under "G. INTERNAL CONSISTENCY" (and A: the `answer` field must agree with the solution/question), with MINOR being the stated severity for something that weakens a question without breaking it — which matches: the number 54.0 m and the physics taught are correct; only the problem's parenthetical gloss and the uncaveated answer line are wrong.

4) The fix does not worsen the question or break the schema. It changes no number, keeps 54.0 m as the critical length, rewrites the gloss to "the critical corridor length at which the $12.0\ \mathrm{m/s}$ top speed first becomes reachable, i.e. the value above which the robot spends a non-zero time cruising" (exactly right: at 54.0 m the peak touches v_max, and non-zero cruise is for L > 54.0 m), and keeps the `answer` field a single line with units, so the JSON schema in HARD-QUESTIONS-BRIEF.md section 5 is preserved.

5) Not a duplicate: nothing else in the repository references kinematics-1d/HQ-1 (only the JSON and its generated README), and no other finding was presented for this file.

The only fair counter-argument is that the primary clause ("the shortest corridor length for which the top speed actually binds") is itself correct and 54.0 m is the right critical length, so this is a wording imprecision in one parenthetical rather than a wrong number. That confirms the reviewer's framing (MINOR, consistency, wording + answer field) rather than refuting it.

## F2 — NIT

* **Category:** physics
* **Question:** `kinematics-1d/HQ-4`
* **Where:** solution Step 1 ("Integrate from the surface ($x = R$, $v = 0$) to the centre ($x = 0$, $v = v_c$)", "$\int_0^{v_c} v\,dv$") and its conclusion "So $v_c = \sqrt{gR} = 7.905\times 10^{3}\ \mathrm{m/s}$"

**Problem.** The same symbol v_c is used for two different things. One line before, the solution fixes the convention "The stone moves in the $-x$ direction, so $v < 0$", under which the velocity at the centre is $-7.905\times10^3$ m/s; the integral is nevertheless written with the upper limit $v_c$ (as if positive) and the conclusion then states "$v_c = \sqrt{gR} = 7.905\times 10^{3}$ m/s", i.e. as a positive velocity. Part (a) asks for the speed, so the reported answer (7.91 km/s) is right, but a student copying the algebra would report a positive velocity for a stone that the same solution says is moving in $-x$.

**Fix.** Use a separate symbol for the speed: write "let $v_s$ be the speed at the centre, so the velocity there is $-v_s$", write the integral as $\int_0^{-v_s} v\,dv = \tfrac12 v_s^2$ (equivalently $\int_0^{v_s}|v|\,|dv|$), and conclude "$v_s = \sqrt{gR} = 7.905\times 10^{3}\ \mathrm{m/s}$, i.e. a velocity of $-7.905\times 10^{3}\ \mathrm{m/s}$ in the $-x$ direction".

*Verified by:* REAL, but a notation/sign nit only — no number is wrong. Evidence I checked myself:

(1) The quoted text is present verbatim. In /Users/ayushman/02-Resources/Physics/project/docs/hard-questions/kinematics-1d.json the `solution` string of kinematics-1d/HQ-4 (raw line 65) contains, in order: "The stone moves in the $-x$ direction, so $v < 0$ and $a = -\frac{g}{R}x$"; "Integrate from the surface ($x = R$, $v = 0$) to the centre ($x = 0$, $v = v_c$)"; "$\int_R^0 -\frac{g}{R}x\,dx = \int_0^{v_c} v\,dv ... \frac{gR}{2} = \frac{v_c^2}{2}$"; and "So $v_c = \sqrt{gR} = ... 7.905 \times 10^{3}\ \mathrm{m/s}$".

(2) The inconsistency is objective, not taste: no reading makes all three sentences true. If v_c is the signed velocity (as "v = v_c" plus the standing "v < 0" requires), the conclusion "v_c = +sqrt(gR)" has the wrong sign — the physical root is -sqrt(gR). If v_c is the speed, then the parenthetical "v = v_c" and the limit ∫_0^{v_c} v dv are wrong (should be v = -v_c, ∫_0^{-v_c}). The solution itself shows it knows the distinction: Step 2 writes "$v^2 = \frac{g}{R}(R^2-x^2), \qquad |v(x)| = \sqrt{...}$" and Step 3 integrates 1/|v(x)|, i.e. |v| is the author's own symbol for the speed in this very solution, yet Step 1 reuses v_c for the signed velocity and reports it positive.

(3) The relevant rule is in the contract, not invented: /Users/ayushman/02-Resources/Physics/project/docs/CONVENTIONS.md line 650 "Multiple roots: show all algebraic roots, then say which is physical" (the solution takes +sqrt(gR) from v_c^2 = gR silently, and it is the root that contradicts its own convention), and line 648 on stating sign conventions.

(4) The finding's own concession is correct, and I confirmed every number in Python: sqrt(9.81*6.37e6) = 7905.0 m/s, (pi/2)sqrt(R/g) = 1265.77 s, sqrt(R/g) = 805.81 s, sqrt(2gR) = 11179.4 m/s, sqrt(2R/g) = 1139.59 s, 2sqrt2/pi = 0.9003, mean speed 5032.5 m/s. Part (a) asks for the speed, so the reported 7.91 km/s is right; the defect is confined to the sign carried by the symbol v_c in the worked line.

(5) The proposed fix is algebraically correct (int_0^{-v_s} v dv = v_s^2/2 = gR/2, checked numerically) and only rewrites prose inside the existing `solution` string, so it cannot break the JSON schema.

One mitigating fact that tempers severity but does not refute: the notation is copied from the course's own official solution to the very problem the solution cites — /Users/ayushman/02-Resources/Physics/project/extracted/text/Exercises_and_Solutions_Problems_in_chapter_3_solutions_Physics_pdf.txt lines 424-436 write "integrate a(x) = -(g/R)x from x = R to x = 0 ... ∫_0^v v dv ... v = sqrt(gR)" with the same setup — but that course solution never declares "v < 0" and asks for the "speed", so the contradiction is created by the hard question's own added clause. Verdict: the finding is real and correctly located; it is a sign/notation nit worth a one-line repair, not a wrong-answer bug.
