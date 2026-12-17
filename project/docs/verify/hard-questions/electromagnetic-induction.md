# Hard questions — repair brief: electromagnetic-induction

*Critic verdict:* FAIL &nbsp;&nbsp; *questions checked:* 4 &nbsp;&nbsp; *hardest question:* Sliding rod through a field region: emf pulse, magnetic drag, and heat

Every finding below survived an adversarial verification pass: a second agent tried to refute it and could not. Each entry states where the defect is, what is wrong, and the concrete repair.

A finding here may ALREADY have been applied by an earlier repair wave.  Open the question and check that the defect is still there before you change anything; if it is gone, say so instead of repairing it again.

The file under repair is `project/docs/hard-questions/electromagnetic-induction.json`.

## F1 — MAJOR

* **Category:** physics
* **Question:** `electromagnetic-induction/HQ-3`
* **Where:** solution, part (c): "and the magnetic force again opposes the motion, so the agent must push right."

**Problem.** The agent's force direction in the push-in case is wrong, and the sentence contradicts its own premise. In HQ-3 the loop EXITS to the right (the solution puts the still-in-field trailing side on the left and the agent's pull during the exit is to the right, F = 0.115 N to the right), so "pushed into the field" means moving it to the LEFT (-x). On entry the into-the-page flux grows, the current is counterclockwise, the current in the entering (left) vertical side flows downward (-y), and F = I L x B = +0.1152 N x-hat, i.e. the magnetic drag points to the RIGHT (out of the field), opposing the leftward motion. To hold the speed constant the agent must therefore push LEFT (into the field) with 0.115 N. I verified this with an explicit cross product (numpy): entry case, L = -0.3 y-hat, B = -0.4 z-hat, I = 0.96 A -> F = (+0.1152, 0, 0) N. As written, a student is told that the agent pushes the loop further out of the field, which is the opposite of the drag argument the same clause makes.

**Fix.** Replace the clause "and the magnetic force again opposes the motion, so the agent must push right" with "and the current in the entering (left) vertical side flows downward (-y), so the magnetic drag on that side is $F = B h I = 0.115\,\mathrm{N}$ to the right (out of the field), opposing the motion; the agent must therefore push LEFT, into the field, with $0.115\,\mathrm{N}$". The $\varepsilon < 0$ / counterclockwise part of the sentence is already correct and stays.

*Verified by:* REAL. Verified in /Users/ayushman/02-Resources/Physics/project/docs/hard-questions/electromagnetic-induction.json (HQ-3, line 50): the clause "and the magnetic force again opposes the motion, so the agent must push right" appears verbatim. The solution's own frame fixes the geometry: during the exit the still-in-field trailing side is on the LEFT and the agent pulls to the RIGHT, so exit = +x and "pushed into the field" = motion to the LEFT (-x), entering side = left vertical side. Cross product checked in numpy (.venv/bin/python -I): I = 0.96 A, B = -0.4 z-hat; exit case L = +0.3 y-hat gives F = (-0.1152, 0, 0) N (drag left, matching the solution's exit paragraph); entry case L = -0.3 y-hat (counterclockwise current flows DOWN in the entering left side) gives F = (+0.1152, 0, 0) N, i.e. drag to the right, out of the field, opposing the leftward motion. Constant speed therefore requires F_agent = -F_mag = -0.1152 x-hat: the agent must push LEFT, into the field, with 0.115 N. "Push right" adds to the drag (it would decelerate the loop) and contradicts the clause's own premise "the magnetic force again opposes the motion". The file's answer field ("pushing in reverses the current (counterclockwise)") is correct, so the defect is confined to this one solution clause - but the physics is unambiguous and the reviewer's arithmetic reproduces exactly.

## F2 — MINOR

* **Category:** consistency
* **Question:** `electromagnetic-induction/HQ-2`
* **Where:** problem, part (b): "A copper ring of radius $r = 2\,\mathrm{cm}$ and resistance $R_{\text{ring}} = 0.5\,\Omega$ is mounted coaxially around the solenoid."

**Problem.** The stated geometry is impossible: the solenoid has radius R = 5 cm, so a ring of radius 2 cm cannot be mounted "around" it - at 2 cm the ring lies inside the solenoid's bore. The emf the solution computes, |ε| = πr²|dB/dt| = 1.26e-5 V, is the INSIDE branch (enclosed flux πr²B), which is only consistent with the ring being inside the solenoid, not around it. A student who draws the picture finds an inconsistency between the two radii, and the "mounted around" wording is what makes the setup look self-contradictory.

**Fix.** Change the wording to "is mounted coaxially inside the solenoid's bore (concentric with its axis)". The present numbers then match the emf the solution computes, since r = 2 cm < R = 5 cm. (The alternative, keeping "around" and enlarging the ring radius to > R, would require recomputing parts (b) and (c) and the answer field, so the wording change is the smaller edit.)

*Verified by:* REAL. Verified verbatim in /Users/ayushman/02-Resources/Physics/project/docs/hard-questions/electromagnetic-induction.json (HQ-2 problem, line 33): "A copper ring of radius $r = 2\,\mathrm{cm}$ ... is mounted coaxially around the solenoid", while the same problem states the solenoid radius "R = 5\,\mathrm{cm}". A 2 cm ring cannot encircle ("be around") a cylinder of radius 5 cm; it can only sit inside the bore, which is exactly the branch the solution uses (|eps| = pi r^2 |dB/dt|). The ambiguity is material, not cosmetic: numpy gives the inside-branch numbers pi(0.02)^2(0.010053) = 1.263e-5 V and I = 2.527e-5 A (the published 1.26e-5 V / 2.53e-5 A), whereas a genuinely encircling ring (r > R) would enclose pi R^2 B and give eps = 7.896e-5 V, I = 1.579e-4 A - 6.25x larger (ratio (0.05/0.02)^2). So a student who takes "around" literally gets a completely different answer from the one printed. All the arithmetic in HQ-2 itself checks out (E(2 cm) = 1.005e-4, E(10 cm) = 1.257e-4, E(R) = 2.513e-4 V/m, circulation = 1.26e-5 V), so the only defect is the contradictory geometry wording, and the proposed wording change is a pure string edit that keeps every number and the JSON schema intact.

## F3 — MINOR

* **Category:** physics
* **Question:** `electromagnetic-induction/HQ-2`
* **Where:** solution, part (a) and (b), and answer field: "counterclockwise as seen looking along $+\vec B$ (thumb along $+z$)" / "counterclockwise as seen looking along $+z$"

**Problem.** The viewing side of the circulation is ambiguous and the two readings give opposite directions. Read literally - the line of sight directed along +z, i.e. the observer on the -z side - "counterclockwise as seen looking along +z" is the -phi rotation, which is wrong: the right-hand rule with the thumb along +z gives a circulation that is counterclockwise as seen from the +z side. The problem statement also fixes no viewing convention at all, even though (a) asks for "magnitude and direction" and (b) for "with direction", so the student has no unambiguous statement to work from - HQ-1 and HQ-3 both state their convention explicitly, so this is also inconsistent with the rest of the set.

**Fix.** Replace the direction wording with "counterclockwise when viewed from the +z side of the solenoid looking towards the origin (i.e. the right-hand thumb points along +z and the fingers curl in the direction of $\vec E$)", and add to the problem statement a convention sentence such as "Take the solenoid axis as +z and state the circulation as seen looking from the +z end of the solenoid." Apply the same wording in the (b) sentence and in the `answer` field (which currently reads "tangential and counterclockwise as seen looking along $+z$").

*Verified by:* REAL, though the reviewer overstates one sub-claim. The three quoted strings exist verbatim in /Users/ayushman/02-Resources/Physics/project/docs/hard-questions/electromagnetic-induction.json: solution (a) line 34 "counterclockwise as seen looking along $+\vec B$ (thumb along $+z$)", solution (b) line 34 "counterclockwise as seen looking along $+z$", answer field line 35 "counterclockwise as seen looking along $+z$". The physics check confirms the two readings really do invert each other: the right-hand-rule circulation about +z (thumb along +z, fingers curling the induced E) is counterclockwise as seen FROM the +z side looking back along -z; an observer on the -z side looking along +z has +x on the left and therefore sees that same circulation as CLOCKWISE. The bare phrase "as seen looking along +z" is thus ambiguous in a way that flips the published label, and solution (b) and the student-facing answer field drop the "(thumb along +z)" anchor that solution (a) happens to carry. CONVENTIONS.md section 9.5 ("Sign conventions must be stated whenever a sign matters") applies, and the set's own style elsewhere is explicit: magnetic-fields-forces.json says "viewed from the side the field points out of". One part of the reviewer's framing is wrong and should not be adopted: the problem statement does fix the axis and field direction ("Its interior field is B(t) = mu_0 n I(t) along +z (the solenoid axis)"), so the physics IS determinate and the student is never blocked - the defect is the published direction wording, not the well-posedness of (a)/(b). The fix (state the circulation as seen from the +z end, i.e. looking towards the origin) is physically correct, keeps the RHR circulation the solution already describes, and is schema-safe.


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
* **Question:** `electromagnetic-induction/HQ-4`
* **Where:** the whole question.  Title "Generator under load: emf, average power, and braking torque"; parts (b), (c) and (d) ask for the load rms current, the average delivered power, the braking torque and the shaft energy balance; the `examLink` is `null`.

**Problem.** `generators-motors/HQ-2` ("The loaded hand generator: rms power, mean braking torque and work per turn") runs the identical chain on the identical device - a rigid coil rotating in a uniform field with a resistive load, self-inductance neglected - and asks for exactly the same four quantities: $\varepsilon(t)$ and $\varepsilon_0$, peak and rms current, average power, the braking torque as a function of time with its amplitude and its mean, and the energy balance.  Both carry the identical trap ("inserting the peak emf into $P = \varepsilon^2/R$ overestimates the average power by a factor of two").  A student's route through one question IS the route through the other; the only work left in the second is inserting different numbers into the same four formulas.  The critic's description of the framing was also wrong: both questions describe a hand generator, not a "laboratory generator versus rotating coil" pair.  The topic briefs already assign the split, and both questions straddle it: `project/docs/topics/electromagnetic-induction.md` sec. 1 says the rotating-coil generator "is the hand-over point to `generators-motors`; the generator itself is briefed there, but the emf law belongs here", while `project/docs/topics/generators-motors.md` sec. 1.3 claims the generator's "emf, frequency, phase, load current, reaction torque, torque ripple".

**Fix.** Re-cut `electromagnetic-induction/HQ-4` onto the emf / Faraday-law half that its own brief assigns to it, and stop asking for the load rms current, the average delivered power, the braking torque and the shaft energy balance - those belong to `generators-motors/HQ-2`, which keeps them (see the round-2 note in `generators-motors.md`).

The rewritten question must ask:

* **(a)** $\Phi(t)$ and $\varepsilon(t) = -N\,\mathrm{d}\Phi/\mathrm{d}t$, and the PHASE: $\varepsilon = 0$ when the flux is extremal, $\varepsilon$ is maximal in magnitude where the flux crosses zero, and the emf leads the flux by a quarter of a period;
* **(b)** the scaling $\varepsilon_0 = NBA\omega$ - what changes when the rotation rate, the field, the number of turns or the area changes - and the emf frequency $f_{\mathrm{emf}} = f_{\mathrm{rot}}$;
* **(c)** why $\langle \varepsilon \rangle = 0$ over a cycle while $\langle \varepsilon^2 \rangle \ne 0$, with $\langle \varepsilon^2 \rangle = \varepsilon_0^2/2$ and the form-factor trap ($\langle |\varepsilon| \rangle = 2\varepsilon_0/\pi \ne \varepsilon_{\mathrm{rms}} = \varepsilon_0/\sqrt{2}$);
* **(d)** the motional-emf route as an independent check of the same emf, and the contrast with a transformer emf.

Recommended device and numbers (you may improve the wording; keep the physics and re-derive everything):

* $N = 100$ turns, $A = 5.00\times 10^{-3}\ \mathrm{m^2}$, $B = 0.400\ \mathrm{T}$, $f = 4.00\ \mathrm{rev/s}$, so $\omega = 8\pi = 25.1327\ \mathrm{rad/s}$, $\Phi(t) = BA\cos(\omega t) = 2.00\times 10^{-3}\ \mathrm{Wb}\,\cos(\omega t)$ and $\varepsilon(t) = \varepsilon_0\sin(\omega t)$ with $\varepsilon_0 = NBA\omega = 5.0265\ \mathrm{V}$.
* (c): $\langle \varepsilon^2 \rangle = 12.6328\ \mathrm{V^2}$, $\varepsilon_{\mathrm{rms}} = 3.5550\ \mathrm{V}$, $\langle |\varepsilon| \rangle = 3.2003\ \mathrm{V}$.
* (d): add the coil's geometry - a square coil of side $\ell = 0.100\ \mathrm{m}$ (so the radius $r = 0.0500\ \mathrm{m}$) rotating about its centre in the field.  At the position where the coil's plane is perpendicular to $\mathbf{B}$, one side moves at $v = \omega r = 1.25664\ \mathrm{m/s}$ and sees the motional emf $\varepsilon_{\text{side}} = B\ell v = 0.05027\ \mathrm{V}$; the $N$ sides in series give $N\varepsilon_{\text{side}} = 5.0265\ \mathrm{V} = \varepsilon_0$, the same emf the flux route gives.  The contrast: in the rotating coil the charges are moved by the magnetic force and the emf is a MOTIONAL emf, $\varepsilon = \int (\mathbf{v}\times\mathbf{B})\cdot\mathrm{d}\mathbf{l}$; in a transformer the coil does not move and the emf comes from the induced electric field, $\varepsilon = -\mathrm{d}\Phi/\mathrm{d}t$.

Two cautions, both binding: **self-inductance is out of scope** (the course's models neglect it - `project/docs/topics/electromagnetic-induction.md` sec. 1 "Out of scope" and trap 14), and "the effect of a slotted core" appears nowhere in the course material and must not be used.  Do not add an exam link: the topic has no exam-paper anchor for this material, and the `examLink` of this question stays `null`.

Keep: `difficulty` exactly "hard", the nine-key schema, the `id` prefix `electromagnetic-induction/`, the answer line with units, a trap, and the file's count of four questions (rewrite in place; do not add a fifth).

*Verified by:* REAL.  The adversarial verifier read both questions in full, recomputed every published number in both solutions (all correct - this is a duplication finding, not an accuracy one), and found that after `generators-motors/HQ-2` is accounted for, what remains of `electromagnetic-induction/HQ-4` is nothing: its part (c) is the other question's part (d) and its part (d) is the other question's part (a).  It also confirmed that the topic briefs' hand-over sentence is the ownership rule that adjudicates the pair, and that both questions carry `examLink: null`, so no exam link may be introduced or broken.
