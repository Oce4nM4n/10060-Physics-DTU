# Hard questions — repair brief: energy-conservation

*Critic verdict:* FAIL &nbsp;&nbsp; *questions checked:* 4 &nbsp;&nbsp; *hardest question:* A rough strip and a vertical loop

Every finding below survived an adversarial verification pass: a second agent tried to refute it and could not. Each entry states where the defect is, what is wrong, and the concrete repair.

A finding here may ALREADY have been applied by an earlier repair wave.  Open the question and check that the defect is still there before you change anything; if it is gone, say so instead of repairing it again.

The file under repair is `project/docs/hard-questions/energy-conservation.json`.

## F1 — MAJOR

* **Category:** physics
* **Question:** `energy-conservation/HQ-1`
* **Where:** problem part (e) "Find the tangential force on the bead when it is at $x = +0.500\ \mathrm{m}$ ..."; solution part (e) "$$F_x = -mg\,\mathrm{d}h/\mathrm{d}x = -0.500 \times 9.81 \times (-0.375) = +1.84\ \mathrm{N},$$"; solution part (a) first sentence "The only tangential force is the component of gravity along the wire, $F_x = -mg\,\mathrm{d}h/\mathrm{d}x$"; answer field "(e) $F = +1.84\ \mathrm{N}$ along $+x$, doing negative work."

**Problem.** The published "tangential force" is computed as $-mg\,\mathrm{d}h/\mathrm{d}x$, which is the generalised force conjugate to the horizontal coordinate $x$ (the quantity that appears in the $x$-equation of motion), NOT the component of the weight along the wire. The problem states that $x$ is the *horizontal* coordinate, so the wire's tangent is inclined: with arc length $s$, $ds/dx=\sqrt{1+(h')^2}\neq 1$. At $x=+0.500$ m, $h'=-0.375$, so the wire is inclined by $\arctan 0.375=20.6^\circ$ to the horizontal and the true tangential force is $F_s=-mg\,\mathrm{d}h/\mathrm{d}s=-mg\,h'/\sqrt{1+(h')^2}=-(0.500)(9.81)(-0.375)/1.0680=+1.72$ N (verified in Python), not $+1.84$ N — the published value is 6.8 % too large. The solution even conflates the two directions, saying the force is "directed along $+x$, that is down the wire towards the right-hand valley"; at that point those are 20.6 deg apart. (The same formula error is repeated in part (a), where it does not affect the conclusions, since the equilibrium points and their stability depend only on where $h'=0$.) A student who takes the published route as the rule "tangential force = -mg dh/dx" will get every bead-on-inclined-wire force wrong by the factor $\sqrt{1+(h')^2}$.

**Fix.** In (a), replace "The only tangential force is the component of gravity along the wire, $F_x = -mg\,\mathrm{d}h/\mathrm{d}x$" with: "The only tangential force is the component of gravity along the wire, $F_s = -mg\,\mathrm{d}h/\mathrm{d}s$; it vanishes where $\mathrm{d}h/\mathrm{d}x = 0$, i.e. at $x=0$ and $x=\pm a$ (the $\mathrm{d}s/\mathrm{d}x$ factor does not change the zeros)." In (e), replace the force calculation with: "At $x=+0.500\ \mathrm{m}$, $\mathrm{d}h/\mathrm{d}x = x(x^2-a^2)/a^2 = 0.500(0.250-1.00) = -0.375$, so the wire is inclined by $\arctan 0.375 = 20.6^\circ$ to the horizontal and $\mathrm{d}s/\mathrm{d}x = \sqrt{1+0.375^2} = 1.0680$. The tangential force is $F_s = -mg\,\mathrm{d}h/\mathrm{d}s = -(0.500)(9.81)(-0.375)/1.0680 = +1.72\ \mathrm{N}$, i.e. $1.72\ \mathrm{N}$ down the wire towards the right-hand valley (its $x$-component is $+1.61\ \mathrm{N}$). The bead is moving along $-x$ at that instant, so the force is opposite the velocity and does negative work: the bead is slowing down." Then update the answer field to "(e) $F_s = +1.72\ \mathrm{N}$ along the wire down towards the right-hand valley, doing negative work."

*Verified by:* REAL. All four quotes exist verbatim in /Users/ayushman/02-Resources/Physics/project/docs/hard-questions/energy-conservation.json (question index 0, id energy-conservation/HQ-1): problem part (e) 'Find the tangential force on the bead when it is at $x = +0.500\ \mathrm{m}$ ...'; solution (a) 'The only tangential force is the component of gravity along the wire, $F_x = -mg\,\mathrm{d}h/\mathrm{d}x$'; solution (e) '$$F_x = -mg\,\mathrm{d}h/\mathrm{d}x = -0.500 \times 9.81 \times (-0.375) = +1.84\ \mathrm{N},$$'; answer field '(e) $F = +1.84\ \mathrm{N}$ along $+x$, doing negative work.' The problem explicitly defines x as the HORIZONTAL coordinate ('Let $x$ be the horizontal coordinate along the wire'), and the wire's tangent is inclined to the horizontal, so -mg dh/dx is the generalised force conjugate to x, not the tangential force. Because the wire is smooth, the constraint force is perpendicular to the wire, so the tangential force is exactly the gravity component along the tangent: F_s = -mg dh/ds = -mg h'/sqrt(1+h'^2). Verified in Python (.venv/bin/python -I): at x=0.500, h' = x(x^2-a^2)/a^2 = -0.375, ds/dx = sqrt(1+0.375^2) = 1.06800, inclination atan(0.375) = 20.556 deg, F_s = -(0.500)(9.81)(-0.375)/1.06800 = +1.7223 N (x-component +1.6126 N), versus the published -mg h' = +1.8394 N, i.e. 6.80 % too large (ratio exactly sqrt(1+h'^2)). I also confirmed this independently by integrating the correct Lagrange equation (1+h'^2)ẍ + h'h''ẋ^2 + gh' = 0 from the release point (energy conserved to 2e-11 J, speed 3.0295 m/s at x=0.5 matching the energy value) and projecting onto the tangent: F_t = 1.7223 N. The direction sentence is also wrong: the solution calls the force 'directed along $+x$, that is down the wire towards the right-hand valley', but the +x direction and the wire tangent are 20.6 deg apart at that point (the down-the-wire description is right for the true tangential force; the '+x' label is not). Part (a)'s conclusions are unaffected since the zeros of h' are unchanged, exactly as the reviewer states. The reviewer's proposed fix is arithmetically correct (1.72 N, x-component 1.61 N) and is a plain-string edit that breaks no schema rule.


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

## R2-F1 - MINOR

* **Category:** accuracy (exam link)
* **Question:** `energy-conservation/HQ-4`
* **Where:** the `examLink` field: "Summer 2024 Q12 - a falling box spinning a massive pulley, where the constraint splits energy between translation and rotation (key C, omega proportional to square root of y)".

**Problem.** The link text describes the exam item accurately, but it then claims a relation to this question that does not exist.  This question is "The system, the string and the cut": a light inextensible string ties a block $A$ on a rough table to a hanging block $B$ over a FRICTIONLESS, MASSLESS pulley at the table edge; the string is cut; $A$ slides to a stop and $B$ falls freely.  There is no massive pulley, no rotation and no $\omega$ anywhere in it.  The link therefore reads as if the question were about the rotation item it cites.

**Fix.** Re-anchor the link on an item that actually matches the question's physics.  The best match in the analysed papers is **Dec 2024 Q5** (`project/docs/exams/papers/dec2024.md` line 47): "Acceleration-time graph for a block on a rough table pulled over a pulley by a hanging mass, with the block reversing direction" - the same two-body constraint (a block on a rough table and a hanging mass over a pulley) and the same friction model, with the friction sign flip when the block reverses.  That item is filed under `forces`, so the link text must mark it as a related item, e.g.

  `Dec 2024 Q5 - a block on a rough table pulled over a pulley by a hanging mass, with the block reversing direction (the same two-body constraint and the same friction model; here the question is asked as an energy budget with a cut)`

  The checker accepts that wording (it recognises "the same" and "here" as related-item markers) and will report it as a note rather than a warning.  Do not change anything else in this question: the adversarial verifier refuted the overlap finding that also named it (against `work-and-energy/HQ-5`), and it recomputed every number of the question and found them all correct.

Keep: `difficulty` exactly "hard", the nine-key schema, the `id` prefix `energy-conservation/`, the answer line with units, and the file's question count (rewrite in place; do not add or drop a question).

*Verified by:* REAL as a minor accuracy defect, found as a side observation by the adversarial verifier that refuted the overlap finding.  The verifier quoted this question's own problem statement - "A light, inextensible string ties A to a hanging block B of mass $m_B = 4.00\ \mathrm{kg}$ over a frictionless, massless pulley at the table edge" - and noted that "the pulley is massless, there is no rotation, no $\omega$, no $\sqrt{y}$ anywhere in HQ-4", so the exam-link text mischaracterises its own problem in the same way the critic's description did.  The checker currently reports the link as a note (the item is filed under `rotation`); the repair removes the mismatch rather than the note.
