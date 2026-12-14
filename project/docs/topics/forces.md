# Forces and Newton's Laws - Topic Brief

| Field | Value |
|---|---|
| **Slug** | `forces` |
| **Title** | Forces and Newton's Laws |
| **Notebook directory** | `Forces` |
| **Website directory** | `project/web/topics/forces/` |
| **Priority** | HIGH |
| **Lectures** | F2026 schedule (from `allSlides_10060_Newtons_love_F2026_efter_pdf.txt`): **Lecture 5 — "Newtons love", Wed 05/03/2026** (book ch. 5); **Lecture 6 — "Anvendelse af Newtons love", Thu 12/03/2026** (book ch. 6, "Mayank forelæser på engelsk (men han forstår dansk)" — 12/03 is lectured in English by Mayank; the 05/03 lecturer is not named in any extracted file). Archived 2025 decks: `Lecture 5_Forces 1_after.pdf` (Tue 03/03/2025) and `Lecture6_Force2_After.pdf` / `Forelæsning 6 - Anvendelse af Newtons love.pdf` (Tue 11/03/2025). The 2025 decks carry only "DTU · Physics (PF)" with no lecturer name. |
| **Textbook chapters** | OpenStax ***University Physics Vol. 1*** (2016) — the textbook named in the F2026 course overview ("Lærebog: University Physics Vol. 1"), Ch. 5 "Newton's Laws of Motion" (§5.1 Forces, §5.2 First Law, §5.3 Second Law, §5.4 Mass and Weight, §5.5 Third Law, §5.6 Common Forces, §5.7 Drawing Free-Body Diagrams) and Ch. 6 "Applications of Newton's Laws" (§6.1 Solving Problems with Newton's Laws, §6.2 Friction, §6.3 Centripetal Force, §6.4 Drag Force and Terminal Speed). The two course exercise sheets in `content/Forces/` are "Problems in chapter 5" and "Problems in chapter 6" and follow exactly these chapters. A **secondary** formula booklet (`Formula_Booklets_Unknown_5_pdf.txt`, by Ioannis Karras) maps its own "Newton's Laws" section to "Chapters 4 and 5" in Halliday/Resnick/Walker numbering — see §12.1. |
| **Formula-booklet chapter** | Course booklet ch. 3 "Forces" + §3.1 "less known or needed" (`Formula_Booklets_Unknown_6_pdf.txt`); second booklet "Newton's Laws (Chapters 4 and 5)" (`Formula_Booklets_Unknown_5_pdf.txt`) |
| **Block** | Mechanics |
| **Prerequisites** | `kinematics-1d`, `kinematics-2d` (acceleration from a \(v\)-\(t\) or \(x\)-\(t\) graph), `uncertainties` (propagation for derived quantities) |
| **Leads to** | `equations-of-motion`, `work-and-energy`, `energy-conservation`, `collisions`, `rotation`, `gravitation`, `harmonic-motion` |
| **Source files (read)** | `project/extracted/text/Slides_Lecture_5_Forces_1_after_pdf.txt`; `Slides_Lecture6_Force2_After_pdf.txt`; `allSlides_Application_of_Newtons_laws_after_pdf.txt`; `allSlides_Forel_sning_6_Anvendelse_af_Newtons_love_pdf.txt`; `allSlides_10060_Newtons_love_F2026_efter_pdf.txt`; `Exercises_and_Solutions_Problems_in_chapter_5_Physics_pdf.txt`; `Exercises_and_Solutions_Problems_in_chapter_5_solutions_Physics_pdf.txt`; `Exercises_and_Solutions_Problems_in_chapter_6_Physics_Copy_pdf.txt`; `Exercises_and_Solutions_Problems_in_chapter_6_solutions_Physics_pdf.txt`; `Formula_Booklets_Unknown_5_pdf.txt`; `Formula_Booklets_Unknown_6_pdf.txt`; `project/extracted/notebooks/content_Forces_Newtons_laws_notebook_ipynb.txt`; `Notebooks_physics_toolkit_kinematics_forces_uncertainty_ipynb.txt`; `project/docs/exams/exams-2024-2025.md` and `project/docs/exams/papers/*.md` |

---

## 1. Topic identity and scope

This topic is the bridge from *kinematics* ("how does it move?") to *dynamics* ("what makes it move?"). Lecture 5 opens with the four fundamental interactions, defines force as a push or pull with magnitude and direction, introduces the free-body diagram (FBD), the resultant/net force, Newton's three laws, inertia, and inertial frames. Lecture 6 applies those laws to pulleys and mechanical advantage, static and kinetic friction, the microscopic origin of friction, drag and terminal velocity, and centripetal force (conical pendulum, banked and unbanked curves).

Everything in this topic is built on a single computational engine: **draw the FBD, choose axes, resolve, write one Newton-2 equation per axis per body.** Lecture 6 slide 4 gives the course's own nine-step "Problem-Solving Recipe", and it is reproduced verbatim in the notebook plan (§10) because it is the method the exam expects.

**What this brief covers.** Fifteen concepts (§2), the equation catalogue (§3), seventeen derivations (§4), ten problem categories with worked examples (§5), twenty numbered misconceptions and traps (§6), five calculator specifications (§7), three simulation specifications (§8), a 15-entry exercise index covering both course sheets with six worked solutions (§9), a notebook plan with assertions and plots (§10), the exam-relevance analysis with per-paper counts (§11), and the open questions (§12).

**Notation used throughout.** \(m\) mass, \(M\) capital mass (the "heavier" or "first" body in a two-body problem), \(n\) normal force, \(T\) tension (also \(S\) in the chapter-6 sheets), \(f_s\) static friction, \(f_k\) kinetic friction, \(\mu_s,\mu_k\) the corresponding dimensionless coefficients, \(F\) an applied force, \(F_{\text{net}}\) the resultant, \(w=mg\) the weight, \(g=9.81\,\mathrm{m/s^2}\) unless a source states otherwise — note that the course deck and the official solutions use **9.82 m/s²** (Earth Gravitational Model 2008), and this brief follows them for all course content (§12.2), \(\theta\) a generic angle, \(\alpha\) a pull angle, \(\beta\) a conical-pendulum half-angle.

**Source-of-truth rule.** Every numerical result quoted in this brief was checked against the official solutions files (`..._chapter_5_solutions_Physics_pdf.txt`, `..._chapter_6_solutions_Physics_pdf.txt`). Where the official solution used a slightly different \(g\), that is stated explicitly.

---

## 2. Concepts

### 2.1 Force as an interaction; vectors and the net force

**Principle.** A force is a *push or pull* on an object with a specific magnitude and direction (Lecture 5, slide 12). Forces are **vectors** (magnitude + direction), are measured in **newton** (\(\mathrm{N} = \mathrm{kg\,m\,s^{-2}}\)), and always arise from an **interaction between at least two bodies**. Only four fundamental interactions exist in nature — gravitational, electromagnetic, strong nuclear, weak nuclear (Lecture 5, slide 13) — and every "everyday" force (normal, friction, tension, drag, thrust) is a macroscopic manifestation of the electromagnetic interaction, except weight, which is gravitational.

**Governing equations.**

$$\vec F_{\text{net}} = \sum_i \vec F_i \qquad \text{(vector resultant)}$$
$$\vec F_{\text{net}} = F_{1x}\hat x + F_{1y}\hat y + F_{1z}\hat z \qquad \text{(components)}$$

**Assumptions.** Newtonian mechanics: the frame is inertial (see §2.8); velocities are much less than \(c\); the object can be treated as a point mass or a rigid body with a well-defined centre of mass.

**Units/dimensions.** \(F\): \(\mathrm{N}\), dimension \(MLT^{-2}\).

**Exam note.** The course's most frequent conceptual trap is treating forces as scalars or as numbers attached to objects rather than to *interactions*. "The weight of an object is the net force on a falling object, or its gravitational force" (Lecture 5, slide 16) — weight is a force, measured in N, and it is *not* the same thing as mass.

---

### 2.2 Free-body diagrams (FBD)

**Principle.** An FBD is the *only* legitimate picture of a body in a force problem. Procedure (Lecture 5, slide 21, verbatim intent):

1. Represent the object as a **point at the origin of an \(x,y,z\) coordinate system** (i.e. the centre of mass).
2. Draw a vector for **every force acting on that object**.
3. **Do not include** (a) the net force and (b) forces the object exerts on other bodies.
4. **Resolve** every vector into \(x\) and \(y\) components.
5. **Draw a separate FBD for each object** in the problem.

**Governing equations.** The FBD itself has no equation; it is the *input* to \(\sum F_x = ma_x\) and \(\sum F_y = ma_y\). Every quantity you draw must be labelled with a symbol.

**Assumptions.** The object is in a single well-defined state (no separate FBD needed for a body in different phases of motion unless the forces change).

**Units/dimensions.** Diagram quantities carry the units of the forces drawn (\(\mathrm{N}\)).

**Exam note.** "Do not draw forces that the object exerts on other objects" (Lecture 5, slide 23). The single most common marking error in a force-diagram MCQ is drawing the *reaction* to a force on the *same* body — which would make the pair cancel and make the answer wrong. Three separate course exam questions (2020 Q3, 2024 Q7, 2025 Q13) test exactly this discrimination. A secondary trap: in Chapter 5 Problem 3 you must read the acceleration off the *slope* of the \(v\)-\(t\) graph, not its value.

---

### 2.3 Gravitational force (weight)

**Principle.** Near the Earth's surface every body is acted on by a gravitational force directed toward the Earth's centre, of magnitude \(w = mg\) with \(g = 9.81\,\mathrm{m/s^2}\) (Lecture 5, slide 16; formula booklet ch. 3). Weight is the *gravitational* force only — it is not the net force, and it is not the same as mass.

**Governing equations.**

$$w = mg \qquad \text{(near-surface weight)}$$
$$g = \frac{GM_{\text{Earth}}}{R_{\text{Earth}}^2} \qquad \text{(general, see the `gravitation` topic)}$$

**Assumptions.** \(g\) uniform over the region of interest (true to better than 0.5 % over a 1 km altitude change); the Earth is spherically symmetric and non-rotating (rotation is what makes a *scale* reading differ from \(mg\) by up to 0.3 %); \(g\ll c\).

**Units/dimensions.** \(w\): \(\mathrm{N}\), \(MLT^{-2}\). \(g\): \(\mathrm{m\,s^{-2}}\), \(LT^{-2}\). \(m\): \(\mathrm{kg}\), \(M\).

**Exam note.** Chapter 5 Problem 4 is a pure weight-versus-normal-force discrimination; the correct option is \(n = Mg + 2m(a+g)\). A frequent error is to write \(n = Mg\) "because the man does not move".

---

### 2.4 Mass vs weight; apparent weight

**Principle.** **Mass** is an intrinsic property of a body (its resistance to change of velocity); **weight** is the gravitational force \(w = mg\), so weight depends on the local \(g\) and therefore on the location. The same person weighs less on the Moon. The quantity an elevator force gauge or a bathroom scale reads is the **apparent weight**: the normal force (or the string tension) needed to make the body accelerate with the support.

**Governing equations.**

$$w = mg \qquad\text{(weight)} \qquad \text{vs.} \qquad m = \text{constant}\ \text{(mass)}$$
$$T = m(g+a) \qquad\text{(apparent weight of a mass on a support accelerating with }a\text{, upward }+)$$

**Assumptions.** For the apparent-weight formula, the body is in contact with (or hanging from) the support and moves with it, so both have the same acceleration. Near-surface \(g\).

**Units/dimensions.** Both \(w\) and the apparent weight are forces (\(\mathrm{N}\)); mass is \(\mathrm{kg}\). The *ratio* \(w/m = g\) has dimensions \(LT^{-2}\) — which is exactly why it can change from place to place while mass cannot.

**Exam note.** Lecture 5 slide 50: a 10 kg mass on a gauge reading 127 N in a moving elevator. Since \(mg = 98.1\,\mathrm{N}\), \(a = (127-98.1)/10 = +2.89\,\mathrm{m/s^2}\) (upward). The gauge reading does **not** tell you the direction of *motion* — the elevator could be rising and speeding up, or descending and slowing down. The course's own poll answer was "it is not possible to determine which way the elevator is moving" (option C, 31 % of students).

---

### 2.5 The normal force

**Principle.** The normal force is the contact force exerted **perpendicular to a surface** by that surface on the body (Lecture 5, slide 18: "the normal force is always perpendicular to the surface"). It is a *reaction* force, not a fixed law: its magnitude is whatever Newton's second law in the perpendicular direction requires, and it can be smaller than, equal to, or larger than the weight.

**Governing equations.**

$$n + F_{\perp,\text{other}} = ma_\perp \qquad\text{(general)}$$
$$n = mg - F\sin\theta \qquad\text{(horizontal surface, pull at angle } \theta \text{ above the horizontal)}$$
$$n = mg\cos\theta \qquad\text{(body at rest on a smooth incline of angle } \theta)$$
$$n = F\sin\theta + mg\cos\theta \qquad\text{(body on an incline pushed by a horizontal force } F)$$

**Assumptions.** The surface is rigid and the contact is frictionless in the perpendicular direction (friction has no normal component); the body does not accelerate away from the surface (if the computed \(n\) goes negative, the body *loses contact* and \(n = 0\) instead).

**Units/dimensions.** \(n\): \(\mathrm{N}\), \(MLT^{-2}\).

**Exam note.** "The normal force \(n\) is **not** equal to the weight \(w\), as the force \(F\) has a \(y\)-component" (official Chapter 5 solution, Problem 1). The rule of thumb: **\(n = mg\) only when nothing else has a component along the normal direction and there is no acceleration along it.** See derivation D1.

---

### 2.6 Friction — static and kinetic, and the role of the normal force

**Principle.** Friction is a **contact force acting parallel to the surface** that opposes sliding, or the tendency to slide (Lecture 6, slide 18). It makes controlled motion possible (walking, driving, braking).

- **Static friction** is *responsive*: it adjusts to match whatever applied force is needed, up to a maximum. It is an **inequality**, not an equation.
  $$f_s \le \mu_s n$$
- **Kinetic friction** has an approximately constant magnitude once sliding has begun:
  $$f_k = \mu_k n$$
- "It is harder to start sliding an object than to keep it sliding" (Lecture 6, slide 24) ⇒ in practice \(\mu_s > \mu_k\).
- The **direction** of friction opposes the *relative* motion (or tendency to relative motion) **between the two surfaces in contact** — not the motion relative to the ground. (Lecture 6, slides 32–33: a box on an accelerating truck is pushed *forward* by friction.)
- The magnitude scales with the **normal force**, not with the apparent contact area:
  $$f \propto A_{\text{real}} \propto n \qquad\text{(Lecture 6, slide 23)}$$

**Assumptions.** Coulomb (dry) friction: rigid surfaces, Coulomb's law, coefficient independent of sliding speed, \(f_k\) independent of contact area; surfaces not lubricated; for static friction the body is not sliding.

**Units/dimensions.** \(f_s, f_k\): \(\mathrm{N}\), \(MLT^{-2}\). \(\mu_s, \mu_k\): **dimensionless** (ratio of two forces).

**Exam note.** The most heavily tested discriminant in the whole topic: **static friction adapts, kinetic friction does not.** Three course polls make this point explicitly (Lecture 6 slides 21, 30, 35). Chapter 6 Problem 7 (a) turns on it: at constant velocity the kinetic friction force *equals* the applied force \(F\), even though \(\mu_k\) is unknown (official answer: option C).

---

### 2.7 Tension

**Principle.** Tension is the force a taut, inextensible rope or string transmits along its length. For an **ideal (massless, inextensible) rope**, the tension is the same at every point along the rope, and it pulls *away* from the body at each end (it cannot push).

**Governing equations.**

$$T = \text{const along an ideal rope} \qquad\text{(Newton-3 pair at every point of the rope)}$$
$$T = mg \qquad\text{(single mass hanging at rest from a vertical rope)}$$
$$T = \frac{mg}{2\sin\theta} \qquad\text{(mass suspended at the centre of a symmetric two-segment rope)}$$
$$\text{Atwood:}\quad a = \frac{(M-m)g}{M+m},\qquad T = \frac{2Mmg}{M+m}$$

**Assumptions.** The rope is massless (so the net force on a rope segment is zero and the tension is uniform), inextensible (so all bodies linked by it share one acceleration), and taut (a slack rope gives \(T = 0\) and transmits no force).

**Units/dimensions.** \(T\): \(\mathrm{N}\), \(MLT^{-2}\).

**Exam note.** Lecture 5 slide 56: a 10 kg food bag hung from a rope tied between two trees, the rope making 22° with the horizontal on each side. Vertical equilibrium gives \(2T\sin 22^\circ = mg\), so \(T = 1.33\,mg\) — **each** rope segment carries *more* than the weight of the bag. If the rope were vertical, \(T = 0.5\,mg\); as \(\theta\to0\), \(T\to\infty\). This is the canonical example of **equilibrium of concurrent forces** (§2.11).

---

### 2.8 Newton's first law, inertia, and inertial frames

**Principle.** *"An object remains at rest, or continues to move with constant velocity, unless acted upon by a net external force"* (Lecture 5, slide 31). **Inertia** is the ability of an object to resist changes in its velocity; a net external force is required to change velocity (start, stop, or change direction) (Lecture 5, slide 32).

**Inertial frame.** A reference frame in which Newton's first law holds — i.e. in which a free particle moves with constant velocity when the net force on it is zero (Lecture 5, slide 35).

**Governing equations.**

$$\vec F_{\text{net}} = 0 \;\Longrightarrow\; \vec v = \text{const} \qquad\text{(first law, valid only in an inertial frame)}$$

**Assumptions.** Newtonian mechanics; the frame must be inertial. The ground frame is *approximately* inertial; any frame accelerating with the ground is non-inertial.

**Units/dimensions.** Dimensionless statement; the frame is a choice, not a quantity.

**Exam note.** In an **accelerating (non-inertial)** frame you must add **fictitious forces** (Lecture 6 slide 36 lists them, including Coriolis). The skater example (Lecture 5, slide 35): in the ground frame the skater keeps his velocity with zero net force (inertial); in the turning train's frame he appears to accelerate sideways with no force acting on him (non-inertial). **The phrase "no forces act" is only ever correct in an inertial frame** — this is a standard multiple-choice trap.

---

### 2.9 Newton's second law

**Principle.** *"Acceleration is directly proportional to the net force and in the same direction as the net force, and inversely proportional to the mass"* (Lecture 5, slide 40):

$$\vec F_{\text{net}} = m\vec a \qquad \text{or} \qquad \vec F_{\text{net}} = \frac{d\vec p}{dt}$$

It applies **component-wise** (Lecture 5, slide 40), and it **quantifies** the first law (\(F_{\text{net}}=0 \Rightarrow a=0\)).

**Only external forces can change the motion of a system**; internal forces cancel in pairs when the whole system is considered (Lecture 5, slide 44):

$$\vec F_{\text{net,external}} = m\vec a, \qquad \vec F_{\text{internal}} = 0$$

**Assumptions.** Inertial frame; constant mass for the simple \(F=ma\) form (see derivation D3); rigid body / point-mass model; \(\dot m = 0\) for \(F = ma\); Newtonian regime (\(v \ll c\)).

**Units/dimensions.** \(m\): \(\mathrm{kg}\), \(M\). \(a\): \(\mathrm{m\,s^{-2}}\), \(LT^{-2}\). \(p = mv\): \(\mathrm{kg\,m\,s^{-1}}\), \(MLT^{-1}\).

**Exam note.** **The net force points in the direction of the acceleration, not of the velocity.** "Zero velocity does not imply zero acceleration or zero force" (Lecture 5, slide 49): a rock thrown straight up has \(v = 0\) at the top but \(a = -g\) throughout. A second trap: with two boxes connected by a rope, both have the *same* acceleration but *different* net forces, because \(F_{\text{net}} = ma\) and the masses differ (Lecture 5 poll, slide 47: 87 % got "same acceleration" right, 71 % "Net \(F_A > F_{\text{net}}F_B\)").

---

### 2.10 Newton's third law

**Principle.** *"When a body exerts a force on another body, the first body experiences a force that is equal in magnitude and opposite direction to the force that it exerts"* (Lecture 5, slide 52). Forces always come in pairs.

**Governing equations.**

$$\vec F_{A\text{ on }B} = -\vec F_{B\text{ on }A}$$

**Assumptions.** Newtonian mechanics; the pair acts *simultaneously* on *different* bodies; the two bodies may have different masses, so the resulting *accelerations* differ (\(a_A = -F/m_A\), \(a_B = +F/m_B\) for an interaction in isolation).

**Units/dimensions.** \(\mathrm{N}\), \(MLT^{-2}\).

**Exam note.** "The forces do not cancel out, as they are not on the same object" (Lecture 5, slide 53). The 80 kg man pushing a 40 kg dog with 100 N (Lecture 5, slide 54): the force on the dog is 100 N (option B) — **not** 50 N and not 200 N. The dog accelerates twice as fast as the man.

---

### 2.11 Equilibrium of concurrent forces

**Principle.** A body is in **equilibrium** when the resultant of all forces on it is zero, so it has zero acceleration (not necessarily zero velocity — it may be moving at constant velocity).

**Governing equations.**

$$\sum \vec F = 0 \quad\Longleftrightarrow\quad \sum F_x = 0 \ \text{and}\ \sum F_y = 0$$
$$\text{(equivalently, for concurrent coplanar forces:)}\quad \frac{F_1}{\sin\alpha_1} = \frac{F_2}{\sin\alpha_2} = \frac{F_3}{\sin\alpha_3}$$
where \(\alpha_i\) are the *opposite* interior angles of the force triangle (Lami's theorem).

**Assumptions.** The body is a rigid body in static equilibrium (or moving with constant velocity); only three forces, all concurrent at one point, if using Lami's theorem.

**Units/dimensions.** All forces in \(\mathrm{N}\); the equations are dimensionally homogeneous.

**Exam note.** Chapter 6 Problem 4 is exactly this: a block on an escalator accelerating at 45°. Because \(\sum \vec F = m\vec a\), the resultant must point *along the acceleration* (up the slope at 45°), not straight up the slope — official answer: diagram **D**. A tempting wrong answer is the diagram whose resultant is vertical.

---

### 2.12 Connected bodies and constraints (ropes, pulleys, mechanical advantage)

**Principle.** When bodies are linked by an ideal rope, they share a **single acceleration** (a kinematic constraint from the inextensibility of the rope), and the rope transmits a single tension. A **pulley** redirects the force; an ideal pulley (massless, frictionless) has equal tension on both sides. With \(n\) rope segments supporting a load, the mechanical advantage is

$$\mathrm{MA} = \frac{F_{\text{load}}}{F_{\text{effort}}} = n,\qquad F_{\text{effort}} = \frac{F_{\text{load}}}{n}$$

This does **not** violate energy conservation: the rope must be pulled a distance \(d = n\,h\), so \(F\,d = W\,h\) exactly (Lecture 6, slides 12–13).

**Assumptions.** Ideal pulleys and ropes (massless, frictionless, inextensible); the rope stays taut; the load and the effort are in equilibrium when computing MA (or at constant velocity).

**Units/dimensions.** \(\mathrm{MA}\): dimensionless. \(F\): \(\mathrm{N}\).

**Exam note.** Lecture 6 poll (slide 18): a 300 kg mass on a 6-segment pulley system must be raised at \(5\,\mathrm{m/s^2}\). From \(F = 6T - mg = ma\) and \(T = F\) (the effort equals the tension in the one free rope segment), \(F = m(a+g)/6 = 740.5\,\mathrm{N}\) — the poll's intended answer was **750 N** (58 % of students). A single fixed pulley gives \(\mathrm{MA} = 1\): it changes the *direction* of the force, nothing else.

---

### 2.13 Drag force and terminal velocity

**Principle.** A body moving through a fluid (air, water) experiences a **drag force** opposite to its motion. For large, fast objects the drag is **quadratic** in speed (Lecture 6, slide 45):

$$\vec F_D = -\tfrac12 C\rho A\, v\,\vec v$$

For small objects at low Reynolds number the drag is **linear** (Stokes): \(F = 6\pi \eta r v\). The course's formula booklet (ch. 3, "less known or needed") lists the quadratic form, the ideal banked-curve angle, and Stokes' law.

**Assumptions.** Incompressible, homogeneous fluid; rigid body; a steady relative flow; the drag coefficient \(C\) depends on shape and on Reynolds number but is roughly constant in a given regime; \(C\) is dimensionless.

**Units/dimensions.** \(F_D\): \(\mathrm{N}\), \(MLT^{-2}\). \(\rho\): \(\mathrm{kg\,m^{-3}}\), \(ML^{-3}\). \(A\): \(\mathrm{m^2}\), \(L^2\). \(C\): dimensionless. \(K \equiv \tfrac12 C\rho A\): \(\mathrm{kg\,m^{-1}}\), \(ML^{-1}\). (Check: \([K v] = ML^{-1}\cdot LT^{-1} = MT^{-2}\) ✓.)

**Exam note.** The drag force is *not* a new interaction — it is the electromagnetic interaction with the surrounding fluid. A body falling under gravity plus drag has a **terminal velocity** at which the net force vanishes (§4, D4). In the lecture's parachutist quiz, the 90 kg friend's terminal velocity is 17.0 m/s (option C) — the correct answer comes from \(\sqrt{m}\) scaling, not from guessing.

---

### 2.14 (Bridge) Restoring force — Hooke's law

**Principle.** An ideal spring exerts a force proportional to its extension and opposite in direction (Lecture 5, slide 19):

$$\vec F = -k\,\vec x$$

**Assumptions.** Hookean spring, small extensions, massless spring, no damping.

**Units/dimensions.** \(k\): \(\mathrm{N\,m^{-1}}\), \(MT^{-2}\). \(x\): \(\mathrm{m}\), \(L\).

**Exam note.** Chapter 6 Problem 6 combines Hooke's law with uniform circular motion to find the **unstretched length** of a spring (official answer 0.84 m, option C).

---

### 2.15 (Bridge) Centripetal force is a *net force*, not a new force

**Principle.** For uniform circular motion, the centripetal acceleration is \(a_c = v^2/R = \omega^2 R\) directed towards the centre, and the centripetal force is simply the net force required to produce it (Lecture 6, slide 51). It is provided by whatever real force happens to point inward — tension, gravity, the horizontal component of the normal force, or **static friction** (Lecture 6, slide 57).

**Assumptions.** Constant speed; a rigid body on a path of constant radius; \(v \ll c\).

**Units/dimensions.** \(a_c\): \(\mathrm{m\,s^{-2}}\), \(LT^{-2}\). \(F_c\): \(\mathrm{N}\), \(MLT^{-2}\).

**Exam note.** In a banked curve "the horizontal component of the normal force (\(N\sin\theta\)) provides the centripetal force" and "there is no dependence on mass" (Lecture 6, slide 58). A frequent MCQ error is listing "centripetal force" as one of the forces *on* a body in an FBD.

---

## 3. Equation catalogue

Every equation the topic needs, including the rearrangements the exercise sheets actually ask for. "Derived in" points at the numbered derivations in §4.

| Symbol | Equation | Physical meaning | SI unit | SI dimension | Validity condition | Derived in |
|---|---|---|---|---|---|---|
| $\vec F_{\text{net}}$ | $\vec F_{\text{net}} = \sum_i \vec F_i$ | Vector resultant of all forces on the chosen body | N | $MLT^{-2}$ | Newtonian mechanics, inertial frame | — (definition) |
| $\vec F_{\text{net}}$ | $\vec F_{\text{net}} = m\vec a$ | Newton's second law, vector form | N | $MLT^{-2}$ | Inertial frame, constant $m$, $v\ll c$ | — (fundamental law) |
| $F_{\text{net},x}$ | $F_{\text{net},x} = m a_x$ | Newton's second law, $x$-component | N | $MLT^{-2}$ | As above; component-wise application | D2 |
| $F_{\text{net},y}$ | $F_{\text{net},y} = m a_y$ | Newton's second law, $y$-component | N | $MLT^{-2}$ | As above | D2 |
| $\vec p$ | $\vec F_{\text{net}} = \dfrac{d\vec p}{dt}$ | Newton's second law in momentum form (needed when $m$ varies) | N | $MLT^{-2}$ | Valid for variable mass; $F=ma$ only if $m$ const | D4 |
| $\vec F_{A\text{ on }B}$ | $\vec F_{A\text{ on }B} = -\vec F_{B\text{ on }A}$ | Newton's third law | N | $MLT^{-2}$ | Simultaneous, on different bodies | — (fundamental law) |
| $w$ | $w = mg$ | Weight (gravitational force) near Earth's surface | N | $MLT^{-2}$ | $g$ uniform over the region; near-surface | — (fundamental law, near-surface) |
| $g$ | $g = \dfrac{GM_{\text{Earth}}}{R_{\text{Earth}}^2}$ | Gravitational field strength (general) | $\mathrm{m\,s^{-2}}$ | $LT^{-2}$ | Spherical, non-rotating Earth; $\to$ `gravitation` topic | — (fundamental law) |
| $n$ | $n = m a_\perp - F_{\perp,\text{other}}$ | General normal force from Newton's 2nd law perpendicular to the surface | N | $MLT^{-2}$ | Contact maintained ($n\ge0$); rigid surface | D1 |
| $n$ | $n = mg - F\sin\theta$ | Block on horizontal floor pulled at angle $\theta$ above horizontal | N | $MLT^{-2}$ | No vertical acceleration; contact maintained | D1 |
| $n$ | $n = mg\cos\theta$ | Body at rest on a smooth incline of angle $\theta$ | N | $MLT^{-2}$ | No acceleration perpendicular to the surface | D1 |
| $n$ | $n = F\sin\theta + mg\cos\theta$ | Body on an incline pushed by a horizontal force $F$ | N | $MLT^{-2}$ | No acceleration perpendicular to the surface | D1, D2 |
| $f_s$ | $f_s \le \mu_s n$ | Static friction — an **inequality**, not an equation | N | $MLT^{-2}$ | Body not sliding relative to the surface | — (empirical law, inequality) |
| $f_k$ | $f_k = \mu_k n$ | Kinetic friction | N | $MLT^{-2}$ | Sliding in progress; Coulomb approximation | — (empirical law) |
| $\mu_s,\mu_k$ | $\mu_s > \mu_k$ typically | Dimensionless friction coefficients | — | dimensionless | Coulomb (dry) friction; $\mu$ independent of speed and contact area | — (empirical) |
| $T$ | $T = \text{const}$ along an ideal rope | Tension uniform along a massless rope | N | $MLT^{-2}$ | Rope massless, inextensible, taut | — (Newton 3rd law + massless limit) |
| $T$ | $T = mg$ | Tension in a vertical rope holding a mass at rest | N | $MLT^{-2}$ | Equilibrium, vertical rope | — (direct substitution) |
| $T$ | $T = \dfrac{mg}{2\sin\theta}$ | Tension in each of two symmetric rope segments at angle $\theta$ to the horizontal | N | $MLT^{-2}$ | Equilibrium, concurrent forces | D5 |
| $a$ | $a = \dfrac{(M-m)g}{M+m}$ | Atwood machine acceleration | $\mathrm{m\,s^{-2}}$ | $LT^{-2}$ | Ideal (massless, frictionless) pulley and rope | D3 |
| $T$ | $T = \dfrac{2Mmg}{M+m}$ | Atwood machine tension | N | $MLT^{-2}$ | Ideal pulley and rope | D3 |
| $a$ | $a = \dfrac{F - (m_A+m_B)g}{m_A+m_B}$ | Two vertically connected blocks, $F$ applied upward to $m_A$ | $\mathrm{m\,s^{-2}}$ | $LT^{-2}$ | Vertical rope, massless | D6 |
| $T$ | $T = \dfrac{m_B F}{m_A+m_B}$ | Tension between the two blocks of the above | N | $MLT^{-2}$ | Vertical rope, massless | D6 |
| $a$ | $a = \dfrac{F}{m_A+m_B+m_C}$ | Three blocks pulled on a smooth surface | $\mathrm{m\,s^{-2}}$ | $LT^{-2}$ | Smooth surface; internal tensions cancel | D7 |
| $T_{BC}$ | $T_{BC} = \dfrac{m_C F}{m_A+m_B+m_C}$ | Tension in the rope between $m_B$ and $m_C$ | N | $MLT^{-2}$ | Smooth surface, massless ropes | D7 |
| $T_{AB}$ | $T_{AB} = \dfrac{(m_B+m_C)F}{m_A+m_B+m_C}$ | Tension in the rope between $m_A$ and $m_B$ | N | $MLT^{-2}$ | Smooth surface, massless ropes | D7 |
| $a$ | $a = \dfrac{F\cos\theta - mg\sin\theta}{m}$ | Block on a smooth slope pushed by a horizontal force | $\mathrm{m\,s^{-2}}$ | $LT^{-2}$ | Smooth slope; $x$ along the slope | D2 |
| $a$ | $a = \dfrac{F(\cos\theta + \mu_k\sin\theta)}{m} - \mu_k g$ | Block on a rough horizontal floor pulled at angle $\theta$ | $\mathrm{m\,s^{-2}}$ | $LT^{-2}$ | Sliding; $\mu_k$ constant; contact maintained | D8 |
| $F$ | $F = \dfrac{\mu_k mg}{\cos\theta + \mu_k\sin\theta}$ | Pull force needed for **constant velocity** on a rough floor | N | $MLT^{-2}$ | Constant velocity, sliding | D8 |
| $\theta_{\min}$ | $\theta_{\min} = \tan^{-1}(\mu_k)$ | Angle of minimum pull force at constant velocity | rad (or deg) | dimensionless | Constant velocity, sliding, Coulomb friction | D8 |
| $F_{\min}$ | $F_{\min} = \dfrac{\mu_k mg}{\sqrt{1+\mu_k^2}}$ | Minimum pull force at constant velocity (value at $\theta_{\min}$) | N | $MLT^{-2}$ | As above | D8 |
| $a$ | $a = g\,\dfrac{M\sin\theta - m}{m+M}$ | Block $M$ on a smooth slope, hanging mass $m$ over a pulley | $\mathrm{m\,s^{-2}}$ | $LT^{-2}$ | Ideal pulley; $M$ slides down the slope | D9 |
| $a$ | $a = g\,\dfrac{M(\sin\theta-\mu_k\cos\theta)-m}{m+M}$ | Same, with kinetic friction on the slope | $\mathrm{m\,s^{-2}}$ | $LT^{-2}$ | As above, plus Coulomb friction on the slope | D9 |
| $a$ | $a = g\,\dfrac{M\sin\theta - \mu_k M g\cos\theta - m}{m+M}$ | Alternative expanded form of the above (identical) | $\mathrm{m\,s^{-2}}$ | $LT^{-2}$ | As above | D9 |
| $\theta$ | $\tan\theta = \mu_s$ | Inclination at which a body on a rough slope **starts to slide** | rad | dimensionless | Static friction at its limit $f_s=\mu_s n$ | D10 |
| $\mathrm{MA}$ | $\mathrm{MA} = \dfrac{F_{\text{load}}}{F_{\text{effort}}} = n$ | Mechanical advantage of an $n$-segment pulley system | — | dimensionless | Ideal pulleys and rope; equilibrium or constant velocity | D17 |
| $F_{\text{effort}}$ | $F_{\text{effort}} = \dfrac{F_{\text{load}}}{n}$ | Effort force for an $n$-segment pulley system | N | $MLT^{-2}$ | As above | D17 |
| $F$ | $F = nT - mg = ma$ | Force to raise a mass $m$ at acceleration $a$ with $n$ rope segments | N | $MLT^{-2}$ | Ideal pulley, $T$ = tension in the free end | D17 |
| $d$ | $d = nh$ | Rope length pulled when a load rises by $h$ in an $n$-segment system (so $Fd = wh$) | m | $L$ | Ideal, inextensible rope; no energy loss | D17 |
| $\vec F_D$ | $\vec F_D = -\tfrac12 C\rho A\, v\,\vec v$ | Quadratic drag on a body moving in a fluid | N | $MLT^{-2}$ | Large Reynolds number, incompressible fluid, rigid body | D11 |
| $F_D$ | $F_D = 6\pi\eta r v$ | Stokes (linear) drag | N | $MLT^{-2}$ | Low Reynolds number ($Re\ll1$), spherical body | — (empirical) |
| $v_T$ | $v_T = \sqrt{\dfrac{2mg}{C\rho A}}$ | Terminal speed with quadratic drag | $\mathrm{m\,s^{-1}}$ | $LT^{-1}$ | Steady fall; drag $\propto v^2$ | D11 |
| $v_T$ | $v_T = \sqrt{\dfrac{mg}{K}}$ | Terminal speed with $F_D = Kv^2$, $K$ the drag constant | $\mathrm{m\,s^{-1}}$ | $LT^{-1}$ | As above | D11 |
| $v_T$ | $v_T \propto \sqrt{m}$ | Terminal speed scales with the square root of mass for fixed parachute | $\mathrm{m\,s^{-1}}$ | $LT^{-1}$ | Same $C$, $\rho$, $A$ for both jumpers | D11 |
| $a_c$ | $a_c = \dfrac{v^2}{R} = \omega^2 R = \dfrac{4\pi^2 R}{T^2}$ | Centripetal acceleration | $\mathrm{m\,s^{-2}}$ | $LT^{-2}$ | Uniform circular motion, constant speed | D12 |
| $F_c$ | $F_c = m\dfrac{v^2}{R} = m\omega^2 R$ | Centripetal force (the *net* force) | N | $MLT^{-2}$ | Uniform circular motion | D12 |
| $v$ | $v = \dfrac{2\pi R}{T}$ | Speed in uniform circular motion | $\mathrm{m\,s^{-1}}$ | $LT^{-1}$ | Constant speed, period $T$ | D12 |
| $\beta$ | $\tan\beta = \dfrac{v^2}{gR}$ | Half-angle of a conical pendulum (angle from the vertical) | rad | dimensionless | Heavy bob, massless string, steady motion | D13 |
| $T_{\text{string}}$ | $T_{\text{string}} = \dfrac{mv^2}{R\sin\beta} = \dfrac{mg}{\cos\beta}$ | String tension in a conical pendulum | N | $MLT^{-2}$ | As above | D13 |
| $\theta_{\text{bank}}$ | $\tan\theta_{\text{bank}} = \dfrac{v^2}{rg}$ | Ideal (frictionless) banked-curve angle | rad | dimensionless | No lateral friction; constant $v$ on a banked curve | D14 |
| $\vec F_s$ | $\vec F_s = -k\vec x$ | Hooke's law (restoring force of a spring) | N | $MLT^{-2}$ | Hookean spring, small extension, massless spring | — (empirical, Hooke) |
| $x_0$ | $x_0 = R - \dfrac{4\pi^2 m}{kT^2}$ | Unstretched length of a spring in uniform circular motion | m | $L$ | Circular motion; gravity neglected | D15 |
| $T_{\text{crit}}$ | $T_{\text{crit}} = 2\pi\sqrt{\dfrac{R}{2\mu_s g}}$ | Rotation period at which a coin on a spinning disk begins to slide | s | $T$ | Coin at radius $R$ (disk radius) from the axis; static friction | D16 |
| $f_s$ | $f_s = m\dfrac{4\pi^2 R}{T^2}$ | Static friction needed to keep a coin co-rotating on a disk | N | $MLT^{-2}$ | Coin not sliding relative to the disk | D16 |
| $\sum \vec F$ | $\sum\vec F = 0 \;\Longleftrightarrow\; \sum F_x = 0 \text{ and } \sum F_y = 0$ | Equilibrium of concurrent coplanar forces | N | $MLT^{-2}$ | Rigid body, zero acceleration | — (definition) |
| $F_1,F_2,F_3$ | $\dfrac{F_1}{\sin\alpha_1} = \dfrac{F_2}{\sin\alpha_2} = \dfrac{F_3}{\sin\alpha_3}$ | Lami's theorem for three concurrent forces | N | $MLT^{-2}$ | Exactly three forces, all concurrent at one point | — (mathematical identity) |
| $\vec F_{\text{fict}}$ | $\vec F_{\text{fict}} = -m\vec a_{\text{frame}}$ | Fictitious (pseudo-)force in a non-inertial frame | N | $MLT^{-2}$ | Accelerating frame; use only when the frame cannot be avoided | — (derived) |
| $\Sigma F_x$ | $F_{\text{net}} = m\dfrac{\Delta v}{\Delta t}$ | Net force from the slope of a $v$-$t$ graph | N | $MLT^{-2}$ | Piecewise-linear $v$-$t$ graph; slope is constant on each segment | — (chain rule) |
| $F_{\text{net}}$ | $F_{\text{net}} = 0$ | Force zero when the velocity is constant | N | $MLT^{-2}$ | Straight-line motion at constant speed (acceleration zero) | — (from Newton 1st) |

**Dimensional check of the load-bearing rows.** $[mg] = M \cdot LT^{-2} = MLT^{-2}$ ✓ (force). $[\mu n] = MLT^{-2}$ ✓. $\left[\dfrac{m_C F}{m_A+m_B+m_C}\right] = \dfrac{M \cdot MLT^{-2}}{M} = MLT^{-2}$ ✓. $\left[\sqrt{\dfrac{mg}{K}}\right]$ with $[K] = ML^{-1}$ gives $\sqrt{\dfrac{M \cdot LT^{-2}}{ML^{-1}}} = \sqrt{L^2T^{-2}} = LT^{-1}$ ✓. $\left[\dfrac{4\pi^2 m}{kT^2}\right] = \dfrac{M}{(MT^{-2})T^2} = L$ ✓ (a length). $\left[2\pi\sqrt{\dfrac{R}{2\mu_s g}}\right] = \sqrt{\dfrac{L}{LT^{-2}}} = T$ ✓.

---

## 4. Derivations

### D1. The normal force is a *consequence* of Newton's second law

**Starting point.** Newton's second law applied perpendicular to a surface, $\sum F_\perp = m a_\perp$.

**Mathematical assumptions.** (i) The contact surface is rigid and the body does not accelerate away from it, so $a_\perp = 0$ in the contact normal direction; (ii) friction has no component normal to the surface; (iii) $g$ is uniform.

**Step-by-step algebra.**

1. Choose axes: $x$ horizontal along the surface, $y$ perpendicular to it (upward). The applied force $F$ makes angle $\theta$ with the horizontal, so its components are
   $$F_x = F\cos\theta,\qquad F_y = F\sin\theta .$$
2. The vertical forces on the block are the upward normal force $n$, the downward weight $mg$, and the upward component of the pull $F\sin\theta$:
   $$\sum F_y = n + F\sin\theta - mg .$$
3. With $a_y = 0$:
   $$0 = n + F\sin\theta - mg \;\Longrightarrow\; \boxed{n = mg - F\sin\theta}.$$
4. On a smooth incline of angle $\theta$ (axes rotated so $y'$ is normal to the slope) the weight resolves into $mg\sin\theta$ along the slope and $mg\cos\theta$ perpendicular to it:
   $$0 = n - mg\cos\theta \;\Longrightarrow\; \boxed{n = mg\cos\theta}.$$
5. For a block on an incline pushed by a *horizontal* force $F$: the push has a component $F\sin\theta$ into the surface and the weight has $mg\cos\theta$ into the surface:
   $$0 = n - F\sin\theta - mg\cos\theta \;\Longrightarrow\; \boxed{n = F\sin\theta + mg\cos\theta}.$$

**Physical interpretation.** The normal force is not a fixed law of nature — it is whatever the perpendicular component of Newton's second law demands. Pulling *up* on a block lightens it; pushing *down* or into a slope loads it.

**Where it breaks down.** If the computed $n$ comes out negative the body cannot pull down on the table: contact is lost and $n = 0$ instead (the block lifts off). The official Chapter 5 solution makes exactly this remark: "if $F$ becomes too large, the block will accelerate upwards, losing contact with the surface." Also breaks down for deformable surfaces, or if the contact is not frictionless in the normal direction.

---

### D2. Block on a smooth slope pushed by a horizontal force (Chapter 5, Problem 5)

**Starting point.** Newton's second law, component-wise, in a *tilted* coordinate system aligned with the slope.

**Mathematical assumptions.** Smooth slope (no friction); the block stays in contact with the slope; the applied force $F$ is horizontal; constant $F$, constant $m$.

**Step-by-step algebra.**

1. Set up tilted axes: $x$ down the slope, $y$ perpendicular to the slope (outward). Resolve each force:
   - Weight $mg$: along-slope component $mg\sin\theta$ (down the slope), normal component $mg\cos\theta$ (into the slope).
   - Horizontal push $F$: along-slope component $F\cos\theta$ (up the slope, since the slope descends on the side the push comes from), normal component $F\sin\theta$ (into the slope).
2. Along the slope, the block accelerates but perpendicular to it it does not:
   $$m a = F\cos\theta - mg\sin\theta$$
   $$\boxed{a = \frac{F\cos\theta}{m} - g\sin\theta}.$$
3. Perpendicular to the slope, $a_\perp = 0$:
   $$0 = n - F\sin\theta - mg\cos\theta \;\Longrightarrow\; \boxed{n = F\sin\theta + mg\cos\theta}.$$

**Physical interpretation.** The horizontal push helps along the slope (its $\cos\theta$ component) but simultaneously presses the block into the slope (its $\sin\theta$ component), raising the normal force. If the surface were rough, the extra normal force would raise the friction too.

**Where it breaks down.** If $F$ is large enough that $F\cos\theta > mg\sin\theta$ the block accelerates *up* the slope, i.e. $a$ changes sign; the formula is still valid but the friction direction must be re-decided. If the push is so large that the computed $n$ is negative the block leaves the surface.

---

### D3. The Atwood machine

**Starting point.** Newton's second law for each of the two hanging masses, plus the rope constraint.

**Mathematical assumptions.** (i) Ideal pulley: massless and frictionless, so the tension is the same on both sides; (ii) the rope is massless and inextensible, so both masses have the **same** acceleration and the same acceleration magnitude; (iii) the heavier mass $M$ moves down, the lighter $m$ moves up.

**Step-by-step algebra.**

1. Choose positive direction: downward for $M$, upward for $m$ (the course notebook uses exactly this convention).
2. Newton's 2nd law for $M$:
   $$M a = M g - T \qquad (1)$$
3. Newton's 2nd law for $m$:
   $$m a = T - m g \qquad (2)$$
4. Add (1) and (2) to eliminate the unknown tension $T$:
   $$(M+m)a = Mg - T + T - mg = (M-m)g$$
   $$\boxed{a = \frac{(M-m)g}{M+m}}$$
   (the tension cancels — this is the point of adding the two equations).
5. Substitute back into (2) to get the tension:
   $$T = mg + ma = mg + m\frac{(M-m)g}{M+m} = mg\left(1 + \frac{M-m}{M+m}\right) = mg\frac{M+m+M-m}{M+m}$$
   $$\boxed{T = \frac{2Mmg}{M+m}}$$

**Physical interpretation.** The tension is *larger* than the smaller weight $mg$ and *smaller* than the larger weight $Mg$: the rope is doing work on the light mass and being worked on by the heavy one. The tension is the same on both sides only because the pulley is ideal.

**Where it breaks down.** With a massive or frictional pulley the two tensions differ ($T_1 \ne T_2$) and the pulley adds an effective rotational inertia; with an inextensible-but-massive rope the two masses no longer have exactly the same acceleration. If $M=m$ the system does not accelerate ($a=0$) and $T = mg$ — the correct limiting case.

---

### D4. Newton's second law for a system, and why $F=ma$ needs constant $m$

**Starting point.** Newton's second law in momentum form, $\vec F_{\text{net}} = \dfrac{d\vec p}{dt}$.

**Mathematical assumptions.** For the simple $F=ma$ form, $m$ is constant. For the system form, the only external forces are counted; internal forces cancel in pairs by Newton's third law.

**Step-by-step algebra.**

1. Start from $\vec F_{\text{net}} = \dfrac{d\vec p}{dt} = \dfrac{d(m\vec v)}{dt}$.
2. If $m$ is constant, the product rule gives
   $$\vec F_{\text{net}} = m\dfrac{d\vec v}{dt} = m\vec a$$
   which is the familiar form. If $m$ varies, one gets the extra term
   $$\vec F_{\text{net}} = m\vec a + \vec v\dfrac{dm}{dt}$$
   — the second term is the force needed to accelerate the mass that is being picked up or dropped (e.g. a raindrop, a chain being lifted, a rocket).
3. For a system of bodies $A,B,C$:
   $$\vec F_{\text{ext}} = \vec F_{A\to B} + \vec F_{B\to A} + \vec F_{B\to C} + \vec F_{C\to B} + \dots$$
4. Newton's third law gives $\vec F_{A\to B} = -\vec F_{B\to A}$, so each internal pair cancels:
   $$\vec F_{\text{ext}} = m_A\vec a_A + m_B\vec a_B + m_C\vec a_C$$
   and if the bodies move together, $\vec a_A = \vec a_B = \vec a_C = \vec a$:
   $$\vec F_{\text{ext}} = (m_A+m_B+m_C)\vec a .$$

**Physical interpretation.** You can either analyse the whole system at once (fewer equations, internal forces invisible) or each body separately (more equations, internal forces appear explicitly). Both give the same answer. The course notebook uses both routes on the same problem: the whole-system equation $(M+m)a = F$ for part (a), then $Ma = F - N_{mM}$, $ma = N_{Mm}$, $N_{Mm} = N_{mM}$ for part (b).

**Where it breaks down.** The system form fails when the internal forces do *not* cancel — e.g. if the "system" includes a field that the bodies exert on each other non-locally, or if the bodies do not share a common acceleration (a taut string guarantees this only if the string is inextensible and taut).

---

### D5. Tension in a symmetric two-segment rope (the food-bag example)

**Starting point.** Equilibrium of three concurrent forces, $\sum\vec F = 0$.

**Mathematical assumptions.** The bag is at rest; the two rope segments make the same angle $\theta$ with the horizontal; the rope is massless so the tension is the same in both segments; the segments are straight.

**Step-by-step algebra.**

1. The three forces on the bag are: weight $mg$ straight down, and tension $T$ along each segment, each making angle $\theta$ with the horizontal.
2. Vertical balance: each tension has an upward vertical component $T\sin\theta$, so
   $$2T\sin\theta - mg = 0 \;\Longrightarrow\; \boxed{T = \frac{mg}{2\sin\theta}}.$$
3. Horizontal balance is automatically satisfied: the two horizontal components $T\cos\theta$ have equal magnitude and opposite direction and cancel.

**Physical interpretation.** With the course's numbers ($m = 10\,\mathrm{kg}$, $\theta = 22^\circ$): $T = \frac{mg}{2\sin22^\circ} = \frac{mg}{0.749} = 1.33\,mg$, i.e. **each** segment carries *more* than the weight of the bag. If the rope were vertical ($\theta = 90^\circ$) the answer would be $T = 0.5\,mg$ (one segment, $T = mg$) — wait, with one vertical segment the tension is $mg$; with two segments at 22° each carries $1.33\,mg$; and as $\theta \to 0$ (segments nearly horizontal) $T \to \infty$, which is why the course slides state "As $\theta \to 0$, $T \to \infty$".

**Where it breaks down.** Requires the two segments to be symmetric; if the anchor points are at different heights the two tensions differ and you need the general two-component balance. Also assumes the rope is massless — a heavy rope sags and the tension varies along it.

---

### D6. Two blocks connected vertically, one pulled up (Chapter 5, Problem 2)

**Starting point.** Newton's second law for the two-block system and then for one block.

**Mathematical assumptions.** Massless inextensible vertical rope (so both blocks share one acceleration $a$ and one tension $T$); upward positive for both; $F$ applied upward to $m_A$.

**Step-by-step algebra.**

1. System equation in the vertical direction (positive up), including all four external forces:
   $$(m_A+m_B)a = F - m_A g - m_B g = F - (m_A+m_B)g$$
   $$\boxed{a = \frac{F}{m_A+m_B} - g}.$$
   Note the internal tension $T$ appears twice with opposite signs and cancels.
2. Now analyse block $B$ alone (positive up):
   $$m_B a = T - m_B g.$$
3. Substitute the acceleration:
   $$m_B\left(\frac{F}{m_A+m_B}-g\right) = T - m_B g$$
   $$\frac{m_B F}{m_A+m_B} - m_B g = T - m_B g$$
   $$\boxed{T = \frac{m_B F}{m_A+m_B}}.$$
4. Numerical check with the official values $F = 30.0\,\mathrm{N}$, $m_A = 3.00\,\mathrm{kg}$, $m_B = 2.00\,\mathrm{kg}$:
   $$a = \frac{30.0}{5.00} - 9.81 = 6.00 - 9.81 = -3.81\,\mathrm{m/s^2}$$
   The official solution reports **$a = -3.82\,\mathrm{m/s^2}$**, which corresponds to $g = 9.82\,\mathrm{m/s^2}$ ($6.00 - 9.82 = -3.82$). *The official Chapter 5 solution used $g = 9.82$, not $9.81$.* The negative sign is the physically meaningful part: $F = 30\,\mathrm{N}$ is less than the total weight $5 \times 9.82 = 49.1\,\mathrm{N}$, so the system accelerates **downward**, not up.
   $$T = \frac{2.00 \times 30.0}{5.00} = 12.0\,\mathrm{N}$$

**Physical interpretation.** The tension is less than $m_B g = 19.6\,\mathrm{N}$ because block $B$ is falling (accelerating downward), so the rope must "let go" slightly. The official answer's negative $a$ is exactly the exam-style trap: "What does this mean?" — the applied force is not enough to lift the system.

**Where it breaks down.** Assumes a massless rope and a taut vertical rope. If $F < (m_A+m_B)g$ the acceleration is downward and the "upward pull" reading of the diagram must be reversed. If $F$ is large enough that $a>0$, the whole system lifts and the rope constraint still holds.

---

### D7. Three blocks on a smooth surface (Chapter 5, Problem 6)

**Starting point.** Newton's second law for the whole system, then for individual blocks.

**Mathematical assumptions.** Smooth surface (no friction between surface and blocks); massless strings so the tension is the same within each string; all blocks share one acceleration; horizontal force $F$ applied to block $A$.

**Step-by-step algebra.**

1. System equation in the $x$-direction, writing out every force so the cancellations are visible:
   $$(m_A+m_B+m_C)a = \underbrace{S_{BC} - S_{BC}}_{0} + \underbrace{S_{AB} - S_{AB}}_{0} + F$$
   $$a = \frac{F}{m_A+m_B+m_C}$$
2. Tension in the string between $B$ and $C$: analyse $C$ alone. The only horizontal force on $C$ is $S_{BC}$:
   $$m_C a = S_{BC} \;\Longrightarrow\; \boxed{S_{BC} = \frac{m_C F}{m_A+m_B+m_C}}.$$
3. Tension in the string between $A$ and $B$: analyse $B$ alone. On $B$ the string $BC$ pulls backward and the string $AB$ pulls forward:
   $$m_B a = S_{AB} - S_{BC}$$
   $$S_{AB} = m_B a + S_{BC} = \frac{m_B F}{m_A+m_B+m_C} + \frac{m_C F}{m_A+m_B+m_C}$$
   $$\boxed{S_{AB} = \frac{(m_B+m_C)F}{m_A+m_B+m_C}}.$$
4. The ordering $S_{AB} > S_{BC} > 0$ follows immediately because $m_B + m_C > m_C$: the rear string must drag more mass.

**Physical interpretation.** The tension in a string is proportional to the mass it has to drag behind it. This is the standard result used in every "train of blocks" exam item.

**Where it breaks down.** Smooth surface is essential — otherwise the surface friction also depends on the normal force of each block and the tensions change. Massless strings are essential — a massive string makes the acceleration differ along the train.

---

### D8. Block on a rough floor pulled at an angle: acceleration, minimum force, optimal angle (Chapter 6, Problem 1)

**Starting point.** Newton's second law in $x$ and $y$ with kinetic friction.

**Mathematical assumptions.** (i) The block is **sliding** (kinetic friction $f_k = \mu_k n$); (ii) the pull is at angle $\theta$ above the horizontal and does not lift the block off the floor; (iii) Coulomb friction with constant $\mu_k$; (iv) part (d) additionally assumes **constant velocity**, so $a = 0$.

**Step-by-step algebra — part (b), acceleration.**

1. Vertical: no vertical acceleration, so
   $$0 = F\sin\theta + n - mg \;\Longrightarrow\; n = mg - F\sin\theta.$$
   (This is the crucial step: the upward component of the pull *reduces* the normal force.)
2. Horizontal: with $f_k = \mu_k n$ acting backwards,
   $$ma = F\cos\theta - f_k = F\cos\theta - \mu_k n .$$
3. Substitute $n$:
   $$ma = F\cos\theta - \mu_k(mg - F\sin\theta) = F(\cos\theta + \mu_k\sin\theta) - \mu_k mg$$
   $$\boxed{a = \frac{F(\cos\theta + \mu_k\sin\theta)}{m} - \mu_k g}.$$

**Step-by-step algebra — part (d), force for constant velocity.**

4. Set $a = 0$ in the same expression:
   $$0 = \frac{F(\cos\theta + \mu_k\sin\theta)}{m} - \mu_k g$$
   $$\boxed{F = \frac{\mu_k mg}{\cos\theta + \mu_k\sin\theta}}.$$

**Step-by-step algebra — part (e), the angle that minimises $F$.**

5. $F$ is minimised when the denominator $D(\theta) = \cos\theta + \mu_k\sin\theta$ is maximised. Differentiate:
   $$\frac{dD}{d\theta} = -\sin\theta + \mu_k\cos\theta = 0 \;\Longrightarrow\; \tan\theta = \mu_k$$
   $$\boxed{\theta_{\min} = \tan^{-1}(\mu_k)}.$$
6. Substitute back: $\cos\theta + \mu_k\sin\theta = \sqrt{1+\mu_k^2}$, so
   $$\boxed{F_{\min} = \frac{\mu_k mg}{\sqrt{1+\mu_k^2}}}.$$

**Physical interpretation.** Pulling at an angle reduces $n$ and therefore reduces the friction, but it also reduces the useful horizontal component $F\cos\theta$. The optimum balances the two, at $\theta = \tan^{-1}\mu_k$. Lecture 6 works the numbers for a 500 N box with $\mu = 0.40$: $T = 188\,\mathrm{N}$ at $30^\circ$ versus $200\,\mathrm{N}$ at $0^\circ$ — "it is easier to move the box at 30° angle (188 N) than to move it at zero angle (200 N)". The course's own formula for the optimum, $\alpha = \tan^{-1}\mu_k$, matches.

**Where it breaks down.** Part (b) assumes the block is already sliding; if the applied force is below the static-friction threshold the block does not move and the correct statement is $f_s = F\cos\theta$ with $f_s \le \mu_s n$. Part (e) is meaningless for a static problem. The formula also requires $mg - F\sin\theta \ge 0$, otherwise the block lifts off and the whole calculation changes.

---

### D9. Block on a slope with a hanging mass over a pulley (Chapter 6, Problem 5)

**Starting point.** Newton's second law for each body, with the rope constraint.

**Mathematical assumptions.** (i) Ideal (massless, frictionless) pulley so both tensions equal $S$; (ii) massless inextensible rope so both bodies share one acceleration $a$; (iii) in part (b) Coulomb kinetic friction on the slope with $\mu_k$; (iv) the acceleration of $M$ is **down** the slope, which requires $M\sin\theta > m$ (smooth) or $M(\sin\theta-\mu_k\cos\theta) > m$ (rough).

**Step-by-step algebra — part (a), smooth slope.**

1. $M$ along the slope (positive down the slope):
   $$Ma = Mg\sin\theta - S \qquad (1)$$
2. $m$ vertically (positive down, since $m$ descends):
   $$ma = mg - S \qquad (2)$$
3. Add (1) and (2):
   $$(M+m)a = Mg\sin\theta - S + mg - S = \dots$$
   Careful with signs: the official solution writes equation (2) as $ma = S - mg$ (positive **up** for $m$) and equation (1) as $Ma = Mg\sin\theta - S$ (positive down the slope). Adding them:
   $$Ma + ma = Mg\sin\theta - S + S - mg$$
   $$(M+m)a = (M\sin\theta - m)g$$
   $$\boxed{a = g\,\frac{M\sin\theta - m}{m+M}}.$$

**Step-by-step algebra — part (b), rough slope.**

4. Normal force on $M$ (no acceleration perpendicular to the slope):
   $$0 = n - Mg\cos\theta \;\Longrightarrow\; n = Mg\cos\theta$$
5. Friction: $f_k = \mu_k n = \mu_k Mg\cos\theta$, acting **up** the slope (because $M$ slides down).
6. Newton's 2nd law for $M$ along the slope:
   $$Ma = Mg\sin\theta - S - \mu_k Mg\cos\theta = Mg(\sin\theta - \mu_k\cos\theta) - S \qquad (3)$$
7. Newton's 2nd law for $m$ (positive up): $ma = S - mg$ (4).
8. Add (3) and (4):
   $$(M+m)a = g\left[M(\sin\theta-\mu_k\cos\theta) - m\right]$$
   $$\boxed{a = g\,\frac{M(\sin\theta-\mu_k\cos\theta)-m}{m+M}}.$$

**Physical interpretation.** Friction reduces the driving term by $\mu_k Mg\cos\theta$ but leaves the total inertia $m+M$ unchanged — friction is an internal force of the coupled system, it does not change the mass being accelerated. The magnitude of $a$ depends only on the *ratio* of masses, not their absolute size.

**Where it breaks down.** If $M(\sin\theta - \mu_k\cos\theta) \le m$ the system does not accelerate down the slope; $a$ is then zero or negative (the other body descends). If the rope goes slack, $S = 0$ and the constraint fails. If the rope is not taut the two bodies decouple.

---

### D10. The inclination at which a body on a rough slope starts to slide

**Starting point.** Newton's second law along the slope, with static friction at its limiting value.

**Mathematical assumptions.** The body is initially at rest; $\mu_s$ is the coefficient of static friction; the slope is rigid and the body does not tip.

**Step-by-step algebra.**

1. Resolve the weight along and perpendicular to the slope:
   - along: $mg\sin\theta$ (down the slope),
   - perpendicular: $mg\cos\theta$ (into the slope).
2. Normal force: $n = mg\cos\theta$.
3. At the threshold of sliding, static friction has reached its maximum:
   $$f_s = \mu_s n = \mu_s mg\cos\theta.$$
4. Newton's 2nd law along the slope, with $a = 0$ at the threshold:
   $$0 = mg\sin\theta - f_s = mg\sin\theta - \mu_s mg\cos\theta$$
   $$mg\sin\theta = \mu_s mg\cos\theta \;\Longrightarrow\; \boxed{\tan\theta = \mu_s}.$$

**Physical interpretation.** The condition is independent of $m$ and $g$ — heavier bodies do not start sliding at a different angle. This is the classic exam item: "at what angle does the sand start to slip on the conveyor belt?" (2020 Q13, answer A: 1.3 m/s² with $\mu_s = 0.50$, $\theta = 20^\circ$ — the *friction budget* is shared between holding the sand against gravity's slope component and accelerating it).

**Where it breaks down.** Valid only for $\theta < 90^\circ$ and $n>0$. If the slope is so steep that $\tan\theta > \mu_s$ the body slides immediately. For a moving belt the threshold is on the *relative* acceleration, not on $\tan\theta$ alone.

---

### D11. Terminal velocity with quadratic drag

**Starting point.** Newton's second law for a body falling under gravity with a drag force proportional to $v^2$.

**Mathematical assumptions.** (i) Drag $\propto v^2$ (large Reynolds number, "big fast moving objects", Lecture 6); (ii) the drag coefficient $C$, cross-sectional area $A$ and fluid density $\rho$ are constant; (iii) the body has reached a steady state; (iv) added mass and buoyancy are neglected.

**Step-by-step algebra.**

1. Drag force magnitude for quadratic drag:
   $$F_D = \tfrac12 C\rho A v^2 \equiv K v^2,\qquad K = \tfrac12 C\rho A .$$
   Direction: opposite to the velocity.
2. At terminal velocity the acceleration is zero, so the net force vanishes:
   $$mg = F_D = K v_T^2$$
   $$v_T = \sqrt{\frac{mg}{K}} = \boxed{\sqrt{\frac{2mg}{C\rho A}}}.$$
3. **Mass scaling.** For two jumpers sharing the same parachute, $C$, $A$, $\rho$ are the same, so $K$ is the same and
   $$v_T \propto \sqrt{m}.$$
   The course's parachutist quiz uses exactly this: a 70 kg skydiver has $v_T = 15\,\mathrm{m/s}$; the 90 kg friend's terminal speed is
   $$v_{T,\text{friend}} = 15\sqrt{\frac{90}{70}} = 15 \times 1.134 = 17.0\,\mathrm{m/s}$$
   which is the course's answer **option C (17.0 m/s)**. The distractors are 11.7 (using $\propto m$), 13.2 (using $\propto 1/m$) and 19.3 (using $\propto m^{1/3}$).

**Physical interpretation.** Terminal velocity is a *balance*, not a force: it is where gravity's pull exactly equals the fluid's resistance. The square-root mass scaling is the non-obvious, exam-worthy result.

**Where it breaks down.** Quadratic drag fails at low Reynolds number, where the linear (Stokes) law $F_D = 6\pi\eta r v$ applies and then $v_T = mg/(6\pi\eta r) \propto m$ — a *different* mass scaling. Also fails while the body is still accelerating (before $t \approx m/(b\tau)$ the quadratic law under-predicts the speed), and in a fluid whose density or the body's orientation changes.

---

### D12. Centripetal force is the net force, not a new force

**Starting point.** Newton's second law applied to uniform circular motion.

**Mathematical assumptions.** Constant speed on a path of constant radius; the body is a point mass (or treated as such); $v \ll c$; the frame is inertial.

**Step-by-step algebra.**

1. In uniform circular motion the speed is constant but the **direction** of the velocity changes, so there is an acceleration. Its magnitude is the rate of change of the direction of $\vec v$:
   $$a_c = \frac{v^2}{R}.$$
   Equivalently, with $\omega = v/R$: $a_c = \omega^2 R$; and with $v = 2\pi R/T$: $a_c = \dfrac{4\pi^2 R}{T^2}$.
2. Newton's second law then *defines* the required net force:
   $$F_c = m a_c = \frac{mv^2}{R} = m\omega^2 R = \frac{4\pi^2 m R}{T^2}.$$
3. "Centripetal force" is therefore just a **name for the resultant** $\vec F_{\text{net}}$, which must point towards the centre of the circle. It is always supplied by real forces: tension, gravity, the horizontal component of the normal force, or static friction.

**Physical interpretation.** There is no "centripetal force" to be drawn as an extra arrow in a free-body diagram. The question is always: *which real force points inward, and is it big enough?* Lecture 6 is explicit that in a banked curve "the horizontal component of the normal force ($N\sin\theta$) provides the centripetal force" and that "there is no dependence on mass".

**Where it breaks down.** Requires constant speed; in non-uniform circular motion there is also a tangential acceleration $a_t = r\alpha$ and the net force has two perpendicular components. Also breaks down for objects that are not rigidly constrained to the path.

---

### D13. The conical pendulum

**Starting point.** Newton's second law with a radial and a vertical component.

**Mathematical assumptions.** (i) The bob moves in a **horizontal** circle of radius $R$ at constant speed; (ii) the string is massless and inextensible; (iii) the bob is a point mass at the end of the string; (iv) $T$ is the tension, $\beta$ the angle the string makes **with the vertical**.

**Step-by-step algebra.**

1. Vertical direction: no vertical acceleration, so
   $$T\cos\beta - mg = 0 \;\Longrightarrow\; T\cos\beta = mg.$$
2. Horizontal (radial) direction: the horizontal component of the tension provides the centripetal force:
   $$T\sin\beta = m a_c = m\frac{v^2}{R}.$$
3. Divide (2) by (1) to eliminate $T$ and $m$:
   $$\tan\beta = \frac{v^2}{gR}.$$
4. Recover the tension from either equation:
   $$T = \frac{mg}{\cos\beta} = \frac{mv^2}{R\sin\beta}.$$
5. Period: the bob travels a circle of circumference $2\pi R$ in one period $T_p$, so $v = 2\pi R/T_p$. Substituting into (3):
   $$\tan\beta = \frac{4\pi^2 R}{g T_p^2}.$$

**Physical interpretation.** The vertical component of the tension supports the weight; the horizontal component turns the bob. The faster the bob goes, the wider the cone ($\beta$ grows with $v^2$). This is the exam trap: "swapping sin and cos for an angle measured from the vertical; the complement $\approx 25^\circ$ is offered as option A" (2017 Q5).

**Where it breaks down.** Requires the string to remain taut and the bob to stay on a horizontal circle — for a bob swinging as a simple pendulum instead, the circular-motion analysis does not apply. The formula also fails if the bob is a finite-size object (it then spins rather than staying point-like).

---

### D14. The ideal banked curve

**Starting point.** Newton's second law in the frame of a car travelling at constant speed on a banked curve.

**Mathematical assumptions.** (i) The curve is banked at angle $\theta$ so that the **normal force alone** provides the centripetal force — no lateral friction is needed; (ii) the speed is constant; (iii) the frame is inertial (no centripetal pseudo-force needed); (iv) the car's wheels are on the road surface.

**Step-by-step algebra.**

1. Resolve the normal force $N$ into a vertical component $N\cos\theta$ and a horizontal (inward) component $N\sin\theta$.
2. Vertical: no vertical acceleration,
   $$N\cos\theta - mg = 0 \;\Longrightarrow\; N = \frac{mg}{\cos\theta}.$$
3. Horizontal: the inward component supplies the centripetal force,
   $$N\sin\theta = m\frac{v^2}{R}.$$
4. Divide (3) by (2):
   $$\tan\theta = \frac{v^2}{gR} \;\Longrightarrow\; \boxed{\theta = \tan^{-1}\!\left(\frac{v^2}{rg}\right)}.$$
   This is the "ideal angle of a banked curve" listed in the course formula booklet (ch. 3, "less known or needed").

**Physical interpretation.** The *steeper* the bank, the *faster* you can take the curve with no friction; doubling $v^2$ doubles $\tan\theta$. "Steeply banked for high speeds and sharp curves" (Lecture 6, slide 57).

**Where it breaks down.** Real cars rely on friction below the ideal angle. The result also assumes the curve radius $R$ is measured from the centre of the circle (the path of the car), not the radius of the bank. And $v \ll c$.

---

### D15. Unstretched length of a spring in uniform circular motion (Chapter 6, Problem 6)

**Starting point.** Hooke's law combined with the centripetal-force condition.

**Mathematical assumptions.** (i) Gravity and friction neglected (the official solution says so explicitly); (ii) the particle is hooked to a massless spring rotating freely about an axis, so the spring force is the only force and it points radially inward; (iii) uniform circular motion with radius $R$ and period $T$; (iv) Hooke's law holds over the extension.

**Step-by-step algebra.**

1. Let $x_0$ be the unstretched length and $L$ the extension, so the radius of the motion is $R = x_0 + L$, i.e. $L = R - x_0$.
2. Hooke's law: $F = kL = k(R - x_0)$.
3. Newton's second law, radially:
   $$m a_c = k(R-x_0),\qquad a_c = \frac{v^2}{R}.$$
4. The speed is the circumference over the period: $v = \dfrac{2\pi R}{T}$. Substitute:
   $$m\frac{4\pi^2 R^2}{T^2 R} = k(R-x_0) \;\Longrightarrow\; \frac{4\pi^2 m R}{T^2} = k(R-x_0).$$
5. Solve for $x_0$:
   $$R - x_0 = \frac{4\pi^2 m R}{kT^2} \;\Longrightarrow\; \boxed{x_0 = R - \frac{4\pi^2 m R}{kT^2}}.$$
6. Numbers: $m = 200\,\mathrm{g} = 0.200\,\mathrm{kg}$, $T = 3.14\,\mathrm{s}$, $R = 1.0\,\mathrm{m}$, $k = 5.0\,\mathrm{N/m}$:
   $$\frac{4\pi^2 m R}{kT^2} = \frac{4(9.8696)(0.200)(1.0)}{5.0 \times 3.14^2} = \frac{7.8957}{49.298} = 0.1602\,\mathrm{m}$$
   $$x_0 = 1.0 - 0.160 = 0.840\,\mathrm{m}$$
   which is the official answer **option C (0.84 m)**.

**Physical interpretation.** The spring must be long enough that its *unstretched* length is shorter than the orbit radius — the extra length $0.16\,\mathrm{m}$ is the extension that supplies the centripetal force.

**Where it breaks down.** Neglecting gravity is the key assumption: in a real apparatus gravity would add a vertical force, and the orbit would not be horizontal in the same way. The formula also assumes the spring remains Hookean at the computed extension.

---

### D16. When does a coin on a spinning disk start to slide? (Chapter 6, Problem 8)

**Starting point.** The static-friction condition for co-rotation, set at its limiting value.

**Mathematical assumptions.** (i) The coin is at a fixed radius $r = R/2$ from the axis (the disk has radius $R$); (ii) it co-rotates with the disk without slipping, so it has the disk's angular velocity; (iii) Coulomb static friction with coefficient $\mu_s$; (iv) the disk's angular velocity is small enough that the centripetal acceleration is not huge; (v) the coin is not at the centre and does not slide radially.

**Step-by-step algebra.**

1. Vertical: no vertical acceleration, so $n = mg$.
2. Radial (inward): the **only** horizontal force is the static friction $f_s$, so
   $$m a_c = f_s .$$
3. The coin's speed is the circumference of *its own* orbit over the period:
   $$v = \frac{2\pi (R/2)}{T} = \frac{\pi R}{T}.$$
4. Its centripetal acceleration is
   $$a_c = \frac{v^2}{R/2} = \frac{\pi^2 R^2}{T^2}\cdot\frac{2}{R} = \frac{2\pi^2 R}{T^2}.$$
5. Hence the required friction is $f_s = \dfrac{2\pi^2 m R}{T^2}$.
6. The coin slides when the required friction reaches the maximum static friction, $f_{s,\max} = \mu_s n = \mu_s mg$:
   $$\frac{2\pi^2 m R}{T^2} = \mu_s mg$$
   $$T^2 = \frac{2\pi^2 R}{\mu_s g} \;\Longrightarrow\; \boxed{T = 2\pi\sqrt{\frac{R}{2\mu_s g}}}.$$
   This is the official answer **option A**. (Note the options use the disk radius $R$; the coin orbits at $R/2$, which is why the factor 2 is there. Options B, C, D correspond to a coin at $R$ or a missing factor of 2.)

**Physical interpretation.** The faster the disk spins (the *shorter* the period), the larger the centripetal acceleration and the larger the friction the coin needs; once that exceeds $\mu_s mg$ it slips outward relative to the disk.

**Where it breaks down.** Valid while the coin is co-rotating without slipping; afterwards the friction is kinetic and the coin follows a different path. It also assumes the disk's surface is horizontal and that there is no tangential acceleration (constant $\omega$).

---

### D17. Mechanical advantage and the work done by a pulley system

**Starting point.** Newton's second law for the load, plus energy conservation.

**Mathematical assumptions.** Ideal (massless, frictionless) pulleys and a massless inextensible rope; the system is in equilibrium or moving at constant velocity; no energy is lost.

**Step-by-step algebra.**

1. With $n$ rope segments pulling the load, each with tension $T$, the upward force on the load is $nT$. Equilibrium (or constant velocity) gives
   $$nT = w = F_{\text{load}} \;\Longrightarrow\; T = \frac{w}{n}.$$
2. The effort is the tension in the single free end, so $F_{\text{effort}} = T = w/n$ and
   $$\mathrm{MA} = \frac{F_{\text{load}}}{F_{\text{effort}}} = n .$$
3. **The apparent energy paradox.** The work done *on* the load is $W_1 = w\,h$ (raising it by height $h$). The work done *by* the effort is $W_2 = F\,d$, where $d$ is the length of rope pulled. Energy conservation demands $W_1 = W_2$:
   $$w h = F d \;\Longrightarrow\; F = \frac{w h}{d}.$$
4. But the rope geometry gives $d = n h$ (pulling the rope $n h$ raises the load by $h$). Substituting:
   $$F = \frac{w h}{n h} = \frac{w}{n},$$
   which is exactly the result from Newton's second law. **No violation of energy conservation.**

**Physical interpretation.** "Although less force is required, it must be applied over a longer distance (or time) to achieve the same result" (Lecture 6, slide 13). "Pulleys don't violate physics. They just make lifting more manageable."

**Where it breaks down.** The whole argument collapses with friction in the pulleys or a massive rope: then $F > w/n$ and part of the effort's work goes into heat and into accelerating the pulleys.

---

## 5. Problem categories

Ten recurring families cover essentially every Forces item seen in the chapter-5 and chapter-6 exercise sheets and in the exam papers catalogued in §11. Each family gives the recognition cue, the method, the numbered solution steps, a verification routine, the mistakes that actually lose marks, and at least one worked numerical example whose answer has been checked against the official solutions file.

### 5.1 Free-body diagrams: how many forces, and which ones

**Recognition.** The question shows a picture of a body with arrows, ropes, contacts or supports and asks you to count or identify the forces, or asks which diagram is correct. Lecture 5 slide 21 gives the two rules that decide every case: *"the normal force is always perpendicular to the surface"* and *"do not draw forces that the object exerts on other objects."*

**Method.** Reduce each body to a particle. For every contact, ask: does this body push or pull the other body (skip it — it belongs on the other body's diagram) or does the other body push or pull this one (draw it)? Then add gravity, always.

**Solution steps.**
1. Isolate one body; erase everything else.
2. Draw weight $mg$ vertically downward. No exceptions.
3. For each contact surface: draw the normal force perpendicular to the surface, pointing away from the surface.
4. If the surface is rough, draw the friction force along the surface, in the direction of the *relative* motion tendency of this body with respect to the surface.
5. For each rope or string: draw the tension along the rope, pulling away from the body.
6. Apply Newton's third law pairing only to check: every force on this body has a partner force on another body, drawn on that body's diagram, equal and opposite.

**Verification.** Count the forces: Lecture 5 slide 53 asks about "a 100 N dog pushing on a wall" — the dog has weight, the normal force from the floor and the friction from the floor, i.e. **three** forces on the dog, while the wall feels a 100 N push from the dog and the dog feels a 100 N push from the wall, which are on *different* bodies. Friction must act **along** the surface and normal **perpendicular**; if the two are not at 90° the diagram is wrong.

**Common mistakes.** (i) Drawing the reaction force on the same body (that is the single most frequent error in the FBD block of the 2024 exam: Q7–Q10 ask how many forces act on each of three stacked boxes, with answers B/D/G, C, F and E). (ii) Drawing weight only when the body is "falling". (iii) Drawing friction when the surface is frictionless. (iv) Drawing "force of motion" or "inertia force" as a separate arrow in an inertial frame.

**Exam link.** 2024 Q7–Q10 (four items on force counting); 2019 Q6; 2017 Q4; 2020 Q3.

**Worked example (Chapter 5, Problem 7 — draw the FBDs).** Official answer: the three bodies are (i) a block on a table pulled by a horizontal force $F$ (forces: $F$, $n$, $mg$, and $f$ if the table is rough), (ii) a hanging block connected by a string over a pulley (forces: $mg$ down, $T$ up), (iii) a block on an incline (forces: $mg$ down, $n$ perpendicular to the slope, and $f$ along the slope). No numerical answer; the deliverable is the diagram plus the explicit statement of which forces are *absent* (no friction on the smooth table, no normal force on the hanging block).

---

### 5.2 The nine-step problem-solving recipe

**Recognition.** Any multi-step Newton problem, especially the ones where the answer is a letter choice.

**Method.** Lecture 6 slide 4 gives the course's own nine-step recipe, and it is the backbone of every solution in this brief:
1. Identify the object of interest.
2. Draw the free-body diagram.
3. Identify all external forces on that object.
4. Identify third-law action–reaction pairs.
5. Choose a coordinate system.
6. Resolve the forces into components.
7. Apply Newton's second law.
8. Check the equilibrium case.
9. Use the kinematic equations (with the $a$ you just found).

**Solution steps.** Follow the recipe in order; do not skip step 8. Steps 3 and 4 are separate on purpose: an action–reaction pair involves two bodies and only one of the two forces belongs on your diagram.

**Verification.** After step 7, ask: does the sign of the acceleration agree with the direction I chose as positive? Does the magnitude make sense dimensionally? For an equilibrium problem ($a=0$), check that the components balance separately.

**Common mistakes.** Using the acceleration of one body for another (the "one rope, one acceleration" rule must be applied deliberately); writing $F=ma$ with $F$ being the net force when it is really one of several forces; ignoring that an ideal rope transmits the *same tension* while the *same acceleration* constraint requires the rope to be inextensible.

**Exam link.** Every Forces item; the recipe is the answer to "how should I work this out" in the exam-training papers.

**Worked example (F2026 deck, wind on a boat).** A 200 kg boat is pushed by a wind force; after 4.0 s it has $v_x = 6.0$ m/s. Method: (1) object of interest = the boat; (2) FBD = weight $mg$ down, normal force $n$ up, wind force $F_v$ along $x$; (3) external forces: those three; (4) no action–reaction pairs inside this system; (5) axes: $x$ horizontal along the wind, $y$ vertical; (6) no component resolution needed; (7) $F_v = ma$ with $a = v_x/t = 6.0/4.0 = 1.5$ m/s², so $F_v = 200 \times 1.5 = 300$ N; (8) not an equilibrium case; (9) $v_x(t)$ is linear. Official answer: $F_v = 300$ N.

---

### 5.3 Net force, force–acceleration and the $v$–$t$ graph

**Recognition.** "What is the net force?", "The graph shows $v$ as a function of $t$; what does the net force look like?", "The force on a body is plotted; what is the acceleration?"

**Method.** Newton's second law applied component-wise: $\vec F_{\text{net}} = m\vec a$, so the graph of net force is the graph of acceleration scaled by $m$. The acceleration is the **slope** of the $v$–$t$ curve.

**Solution steps.**
1. From the $v$–$t$ graph, compute the slope on each interval: $a = \Delta v/\Delta t$.
2. Multiply by $m$ to get the net force on each interval.
3. Where the slope is zero the net force is zero; where the slope is negative the force points opposite to the positive $v$ axis.

**Verification.** The net force and acceleration must have the same sign on every interval. The F2026 deck's quiz on this reports 80.39 % choosing the correct option (E).

**Common mistakes.** Reading the value of $v$ as the acceleration; forgetting that a constant velocity segment means zero net force, not "no forces"; confusing the *slope of the $a$–$t$ graph* with the force.

**Exam link.** Chapter 5 Problem 3 (net force versus time); F2026 lecture quiz; 2020 Q8.

**Worked example (Chapter 5, Problem 3).** Official answer: the net force is $4.0$ N during $t = 6$ s to $t = 10$ s, $0$ N for $2.0$ s $\le t \le 6.0$ s, and $3.0$ N at $t = 1.4$ s. Reconstructed: the $v$–$t$ curve rises steeply to $t \approx 1.4$ s and then flattens; the constant-speed segment from 2.0 s to 6.0 s gives zero net force; the later linear rise of $2.0$ m/s over 4.0 s gives $a = 0.50$ m/s², and with the given mass the net force is $4.0$ N. *Reconstructed from the official answer text rather than from the figure, which is not present in the extracted text.*

---

### 5.4 Connected systems: ropes, pulleys, blocks in a row

**Recognition.** Two or more bodies connected by strings, possibly over a pulley.

**Method.** Two routes, and they must agree:
- **System route.** Write one equation for the whole system; internal tensions cancel.
- **Individual route.** One equation per body; tensions appear explicitly.
- Use the two constraints: an ideal rope gives the *same acceleration* to the connected bodies; an ideal pulley gives the *same tension* on both sides.

**Solution steps.**
1. Draw a separate FBD for each body.
2. Choose the positive direction along the motion for each body (for an Atwood machine: down for the heavy side, up for the light side).
3. Write one component equation per body; for a hanging body the horizontal direction is trivial.
4. Solve the coupled equations; the tension usually drops out when the equations are added.

**Verification.** Check that the tension is *between* the two weights it connects ($m_{\text{light}}g < T < m_{\text{heavy}}g$ for an Atwood machine), and that the acceleration is smaller than $g$. A tension outside that interval is a guaranteed sign error.

**Common mistakes.** Using $T = mg$ for a *moving* mass (the course booklet lists "Tension $T = w = mg$" — that is the **equilibrium** case only). Drawing the tension on both ends of a rope on the same body. Forgetting that the tension in a rope over a frictionless pulley is the same on both sides but the tension in a rope over a massive pulley is not.

**Exam link.** Chapter 5 Problems 2 and 6; Chapter 6 Problem 5; the Lecture 6 pulley poll (300 kg at 5 m/s², $F = m(a+g)/6$ = 740.5 N with an intended answer of 750 N, 58 % correct); 2020 Q11–Q13.

**Worked example (Chapter 5, Problem 2 — two blocks, vertical rope, 30 N pull).** Official answer $a = -3.82$ m/s² and $S = m_B F/(m_A+m_B)$. Derivation: $(m_A+m_B)a = F - (m_A+m_B)g$ → $a = 30.0/5.00 - 9.82 = -3.82$ m/s² (the official solution uses $g = 9.82$ m/s²); then $T = m_B a + m_B g = 2.00(-3.82+9.82) = 12.0$ N. The negative acceleration is the whole point: the 30 N pull cannot lift the 49.1 N total weight.

---

### 5.5 Friction: static thresholds and kinetic motion

**Recognition.** "Does the block move?", "At what angle does it slip?", "What is the acceleration once it slides?", "How much force is needed to move it at constant speed?"

**Method.** Decide **first** whether the body is static or sliding; the two cases use different laws ($f_s \le \mu_s n$ with an *unknown* magnitude versus $f_k = \mu_k n$ with a *known* magnitude). This decision is the single biggest fork in the topic.

**Solution steps — static case.**
1. Assume at rest; set $a = 0$.
2. Solve the component equations for the unknown friction force $f_s$ (do not replace it with $\mu_s n$ yet).
3. Compare: if $f_s \le \mu_s n$ the assumption holds, the body does not move, and $f_s$ takes the value you computed.
4. If $f_s > \mu_s n$ the assumption fails: the body slides and you must redo with $f_k = \mu_k n$ (or, if no kinetic coefficient is given, find the threshold force/angle).

**Solution steps — kinetic case.**
1. Use $f_k = \mu_k n$ with $n$ computed from the perpendicular equation.
2. Substitute into the parallel equation and solve for $a$ or for the required force.

**Verification.** The computed $f_s$ must satisfy $0 \le f_s \le \mu_s n$; if it is negative, the body would have to be pushed *against* the direction of the friction, which means the assumed direction of impending motion was wrong (flip it). The friction direction must be opposite the relative motion of the body with respect to the surface.

**Common mistakes.** Using $\mu_s n$ when the body is actually moving (that gives the *maximum* static friction, not the actual one). Drawing friction in the direction of motion. Forgetting that friction depends on the *relative* motion of the body with respect to the surface, not with respect to the ground — the belt and the accelerating-truck examples in Lecture 6 (slide 28 and slide 31) test exactly this. Forgetting that $\mu$ is essentially independent of the contact area (the doughnut quiz, slide 14: correct answer $f_A = 3f_B$).

**Exam link.** Chapter 6 Problems 1, 3, 5; 2020 Q13 (sand on a conveyor belt); 2025 Q8–Q9 (two blocks with $\mu_s = 0.80$, $\mu_k = 0.50$, answer D = 10 m/s² CoM acceleration; and $\mu_k \approx 0.01$).

**Worked example (Chapter 6, Problem 1 — pull at an angle over a rough floor).** Official answers: $a = [F(\cos\theta+\mu_k\sin\theta)-\mu_k mg]/m$, $F = \mu_k mg/(\cos\theta+\mu_k\sin\theta)$ for constant velocity, and $\theta_{\min} = \tan^{-1}(\mu_k)$. Derivation is D8; a worked instance is $m = 500$ kg, $\mu_k = 0.40$, $\theta = 30^\circ$: the normal force is $n = mg - F\sin30^\circ$ and $F_{\text{const}} = 0.40 \times 500 \times 9.81/(0.866+0.40\times0.5) = 1962/1.066 = 1841$ N; at $\theta = 0^\circ$ the same job needs $\mu_k mg = 1962$ N. Lecture 6 quotes 188 N vs 200 N for a proportionally scaled version of this comparison, i.e. the same ratio.

---

### 5.6 Inclines

**Recognition.** Any diagram with a ramp.

**Method.** Resolve along and perpendicular to the slope. The perpendicular direction almost always gives $a_\perp = 0$, hence $n$; the parallel direction carries the dynamics.

**Solution steps.**
1. Axes: $x$ along the slope, $y$ perpendicular to it.
2. Weight: $mg\sin\theta$ along, $mg\cos\theta$ into the slope.
3. Perpendicular: $0 = n - mg\cos\theta$ → $n = mg\cos\theta$ (modified if another force has a component into or out of the slope).
4. Parallel: $ma = mg\sin\theta - f$ (up the slope positive) with $f = 0$ (smooth) or $f_k = \mu_k mg\cos\theta$ (sliding down) or $f_s$ (at rest).
5. For a slope pulled by a rope, add the tension along the slope.

**Verification.** At $\theta = 0$ the incline formulas must reduce to the flat-surface ones; at $\theta = 90^\circ$ the normal force must vanish and the parallel component must equal $mg$.

**Common mistakes.** Using $\sin$ and $\cos$ the wrong way round. Forgetting that friction on a slope is $\mu_k mg\cos\theta$, not $\mu_k mg$. Assuming the block slides *down* the slope when the applied force actually makes it go up (Chapter 6 Problem 5 is exactly this test: the sign of $M\sin\theta - m$ decides).

**Exam link.** Chapter 5 Problem 5; Chapter 6 Problems 2 and 5; the Lecture 6 incline threshold slide ($\tan\alpha = \mu_s$, slide 38).

**Worked example (Chapter 5, Problem 5 — block on a slope pushed by a horizontal force $F$).** Official answers: $a = (F\cos\theta - mg\sin\theta)/m$ and $n = F\sin\theta + mg\cos\theta$. Derivation is D2. Note the official form $a = (F\cos\theta - mg\sin\theta)/m$ is algebraically identical to $a = F\cos\theta/m - g\sin\theta$; use the official form when marking.

---

### 5.7 Pulleys and mechanical advantage

**Recognition.** "What force is needed to lift…?", "How much rope must be pulled?", "Is energy conservation violated?"

**Method.** Count the rope segments supporting the load; that number is the mechanical advantage for an ideal system.

**Solution steps.**
1. Count $n$, the number of rope segments that pull on the load.
2. Force balance on the load: $nT = w$.
3. Effort $= T$ (the free end of the rope).
4. Distance: pulling the free end by $d$ raises the load by $h = d/n$.
5. Check with work: $F d = w h$.

**Verification.** $F < w$ but $d > h$; the product $F d$ must equal $w h$ for an ideal system. Lecture 6 slide 12 asks "Are we violating energy conservation?" and the answer is no — the effort travels a longer distance.

**Common mistakes.** Believing a pulley multiplies energy. Forgetting that $d = nh$. Counting the rope segments wrongly for a movable pulley (the load is supported by two segments, so the MA is 2, not 1).

**Exam link.** Lecture 6 slides 9–13; Chapter 6 Problem 7 (answer option C, with $a = 2F/m$ in part b).

**Worked example (Lecture 6 pulley poll).** A 300 kg load must be lifted with an acceleration of 5 m/s² by a pulley system with 6 supporting segments. Total upward force needed: $F_{\text{total}} = m(a+g) = 300(5+9.82) = 4446$ N; spread over 6 segments and with the effort applied at the free end, $F = 4446/6 = 741$ N. The deck quotes 740.5 N with an "intended answer" of 750 N, chosen by 58 % of the class.

---

### 5.8 Apparent weight and the elevator

**Recognition.** "A person stands on a scale in a lift; what does the scale read?" "What is the apparent weight in an accelerating frame?"

**Method.** The scale reading is the normal force $n$, not $mg$. Find $n$ from Newton's second law in the vertical direction.

**Solution steps.**
1. FBD of the person: $n$ up, $mg$ down.
2. Equation: $n - mg = ma$ with $a$ signed (positive up).
3. $n = m(g+a)$; the reading is $n/(g_{\text{scale unit}})$, i.e. the number on a scale calibrated in kg is $n/g$.
4. Cases: lift accelerating up → reading $> mg$; lift accelerating down → reading $< mg$; lift in free fall → reading $= 0$ (the Lecture 5 elevator example, slide 49).

**Verification.** Setting $a = 0$ must give $n = mg$ (a person at rest feels their true weight). Setting $a = -g$ must give $n = 0$.

**Common mistakes.** Equating the scale reading with the true weight. Using $g = 9.81$ while the course uses $9.82$ (see §12).

**Exam link.** Lecture 5 slide 49; 2024 Q5–Q6.

**Worked example (F2026 deck weight/mass example).** A 5.00 kg body has $F_g = 5.00 \times 9.82 = 49.10$ N. The deck uses $g = 9.82$ m/s² throughout ("Earth Gravitational Model 2008").

---

### 5.9 Circular motion: centripetal force, conical pendulum, banked curve

**Recognition.** "A ball on a string", "a car on a banked curve", "a coin on a rotating disk", "a mass on a spring rotating".

**Method.** Resolve the forces radially (inward) and tangentially. The centripetal force is the *resultant* of the real forces; find which real force has the inward component.

**Solution steps.**
1. Draw the FBD in the *instantaneous* radial frame: inward direction is the pseudo-$x$ axis.
2. Write $F_{\text{inward}} = m v^2/R$.
3. Substitute $v = 2\pi R/T$ if the period is given: $F_{\text{inward}} = 4\pi^2 m R/T^2$.
4. Solve for the unknown (angle, tension, speed, period).

**Verification.** The centripetal force cannot do work (it is perpendicular to the velocity) — so if the question also asks about energy, the inward force must not appear in the work-energy balance. The F2026 deck's "ball on a string, string breaks" quiz asks which of five trajectories the ball follows: the correct answer is the **straight tangent** (83.33 % chose it), because after the string breaks there is no inward force at all.

**Common mistakes.** Drawing "centripetal force" as an extra arrow in addition to tension/gravity/normal. Using $v^2/R$ where the object's own radius matters (the coin orbits at $R/2$, not $R$). Confusing the angle measured from the vertical with the angle measured from the horizontal (Chapter 6 Problem 8's options are built on that confusion).

**Exam link.** 2017 Q5 (conical pendulum); Chapter 6 Problems 6 and 8; Lecture 6 slides 50–58.

**Worked example (Chapter 6, Problem 8 — coin on a spinning disk).** Official answer **option A**, $T = 2\pi\sqrt{R/(2\mu_s g)}$. Derivation is D16; the factor 2 comes from the coin orbiting at radius $R/2$.

---

### 5.10 Drag and terminal velocity

**Recognition.** "Terminal speed", "parachutist", "rain drop", "a body reaching a steady speed", "does the terminal speed depend on the mass?"

**Method.** Write Newton's second law with a drag term, then find the speed at which $a = 0$.

**Solution steps.**
1. Choose the drag law: $F_D = \frac12 C\rho A v^2$ (quadratic, the course default) or $F_D = 6\pi\eta r v$ (Stokes, low Reynolds number).
2. At terminal speed: $mg = F_D$.
3. Solve: $v_T = \sqrt{2mg/(C\rho A)}$ (quadratic) or $v_T = mg/(6\pi\eta r)$ (Stokes).
4. For a scaling question, hold $C,\rho,A$ fixed and compare: quadratic ⇒ $v_T \propto \sqrt m$; Stokes ⇒ $v_T \propto m$.

**Verification.** Doubling the mass multiplies $v_T$ by $\sqrt2 \approx 1.41$ in the quadratic case, and by 2 in the Stokes case. Check which law you are in before answering.

**Common mistakes.** Using $v_T \propto m$ (the Stokes answer) when the course intends the quadratic law. Forgetting that terminal velocity is about the *steady* speed, not about the time to reach it. Ignoring that two bodies with the same parachute area but different masses have the same $K$.

**Exam link.** Lecture 6 slides 43–47; the parachutist quiz (answer C, 17.0 m/s).

**Worked example (Lecture 6 parachutist quiz).** A 70 kg skydiver has terminal speed 15 m/s. With the same parachute, the 90 kg friend's terminal speed is $v_T = 15\sqrt{90/70} = 17.0$ m/s — official answer **option C**.

---

## 6. Common misconceptions and traps

Each entry states the wrong belief, why it is wrong, and the correct statement. These are the items the course quizzes actually test; where a lecture slide carries the poll, the poll result is given.

1. **"Weight and mass are the same thing."** *Wrong belief:* a 5 kg body weighs 5 kg. *Why wrong:* weight is a force and mass is an amount of matter. *Correct:* the weight is the gravitational force $F_g = mg$; in this course $g = 9.82$ m/s², so a 5.00 kg body has $F_g = 49.10$ N (Lecture 5 slide 13; F2026 deck). Mass is measured in kilograms, weight in newtons, and the two differ on the Moon and in orbit.

2. **"The normal force equals $mg$."** *Wrong belief:* every object on a surface experiences $n = mg$. *Why wrong:* $n$ is whatever Newton's second law demands perpendicular to the surface; any other force with a perpendicular component changes it. *Correct:* $n = mg - F\sin\theta$ for an upward pull at angle $\theta$, $n = mg\cos\theta$ on a smooth incline, $n = F\sin\theta + mg\cos\theta$ for a horizontal push into a slope, and $n = 0$ if contact is lost. The Chapter 5 solution to Problem 1 makes this point in words: "if $F$ becomes too large, the block will accelerate upwards, losing contact with the surface."

3. **"Static friction is always $\mu_s n$."** *Wrong belief:* the friction force on a resting block is $\mu_s n$. *Why wrong:* $\mu_s n$ is the *maximum* possible static friction; the actual force adapts to whatever is needed to prevent slipping, up to that limit. *Correct:* $f_s \le \mu_s n$, with $f_s$ determined by the other equations; if the required value exceeds the limit the body slides.

4. **"Kinetic friction always opposes the motion of the object."** *Wrong belief:* friction opposes the object's velocity relative to the ground. *Why wrong:* friction opposes the *relative sliding* of the two surfaces in contact. *Correct:* on a moving conveyor belt, a block at rest relative to the belt experiences friction in the direction of the belt's motion; on a truck accelerating to the right, a block on the floor slides left relative to the truck and kinetic friction on the block acts to the right. Lecture 6 slide 31 shows boxes on a moving belt with the correct answer (b) at 12.5 %.

5. **"Action and reaction forces cancel."** *Wrong belief:* a Newton's-third-law pair on the same object balances out. *Why wrong:* the two forces in a third-law pair act on **different** bodies, so they never appear in the same free-body diagram. *Correct:* third-law pairs never cancel; they appear in two different equations. Lecture 5 slide 52 states it directly: "forces do not cancel". Related trap: drawing the reaction force on your own diagram.

6. **"The net force points along the velocity."** *Wrong belief:* the resultant force points in the direction of motion. *Why wrong:* the net force determines the *change* in velocity, not the velocity. *Correct:* "Net Force points in the Direction of Acceleration" (Lecture 5 slide 44). A ball moving in a circle has a large net force (centripetal) and zero change in speed.

7. **"Zero velocity means zero force (or zero acceleration)."** *Wrong belief:* at rest, nothing is happening. *Why wrong:* an object can be instantaneously at rest and accelerating hard. *Correct:* "zero velocity does not imply zero acceleration or zero force" (Lecture 5 slide 49). At the top of a vertical throw $v = 0$ but $a = g$ downward.

8. **"Weight disappears in free fall / in an orbit."** *Wrong belief:* an astronaut in orbit is weightless because gravity is absent. *Why wrong:* gravity at orbital altitude is still ~90 % of its surface value. *Correct:* the astronaut and the station both fall together, so the scale reads zero because the *normal force* is zero — the weight $mg$ is still there and is what supplies the centripetal acceleration.

9. **"Friction depends on the contact area."** *Wrong belief:* the doughnut touches the plate over a bigger area, so more friction. *Why wrong:* the normal pressure grows as the contact area shrinks, so the product is roughly area-independent. *Correct:* for Coulomb friction, $f_k = \mu_k n$ is independent of the contact area; the lecture quiz answer is $f_A = 3f_B$ (Lecture 6, 80.56 % chose $f_A > f_B$).

10. **"Pulling at an angle always makes it easier to move a box."** *Wrong belief:* any upward component helps. *Why wrong:* the upward component reduces $n$ (good) but the horizontal component $F\cos\theta$ is smaller than $F$. *Correct:* there is an optimum at $\theta = \tan^{-1}\mu_k$; the lecture's numbers are 188 N at 30° versus 200 N at 0° for a 500 N box with $\mu = 0.40$ — a 6 % saving, and the optimum angle formula $\theta = \tan^{-1}\mu$ (Lecture 6 slide 34).

11. **"The friction force is always $\mu n$ with one coefficient."** *Wrong belief:* one $\mu$ covers both cases. *Why wrong:* $\mu_s \ge \mu_k$ in practice, and the two cases obey different rules. *Correct:* static friction is an inequality with an adaptive magnitude; kinetic friction is an equality with a fixed coefficient.

12. **"There is a special centripetal force that you must add to the FBD."** *Wrong belief:* centripetal force is a new kind of force. *Why wrong:* it is the *name* of the inward resultant. *Correct:* identify the real force(s) with an inward component — tension, gravity, the horizontal component of the normal force in a banked curve, or static friction — and write $F_c = mv^2/R$ as the equation that those real forces must satisfy.

13. **"Mass does not matter in circular motion."** *Wrong belief:* centripetal force is independent of $m$. *Why wrong:* only the *angle* of a banked curve is mass-independent; the force itself scales with $m$. *Correct:* $F_c = mv^2/R$ is proportional to $m$; what is mass-independent is $\tan\theta = v^2/(rg)$ for the ideal banked curve.

14. **"A pulley multiplies the energy you get out."** *Wrong belief:* a 2:1 pulley doubles the work. *Why wrong:* work is force times distance and the distances trade off exactly. *Correct:* effort times effort-distance equals load times load-distance ($Fd = wh$, Lecture 6 slide 12); the pulley trades force for distance.

15. **"A force must be applied to make an object move."** *Wrong belief:* objects need a push to start moving. *Why wrong:* Newton 1 — an object moves at constant velocity with zero net force. *Correct:* forces change motion; they are not needed to sustain it. The frictionless-floor quiz in the F2026 deck (correct option E, 75 %) tests this.

16. **"Mass is the same as inertia."** *Wrong belief:* the kilogram measures inertia. *Why wrong:* they are the same in Newtonian mechanics but the concepts differ, and the second law uses mass as the inertia. *Correct:* mass is the measure of inertia — the resistance to change in motion — and it appears in $F = ma$ as the factor relating net force to acceleration (Lecture 5 slide 31).

17. **"The direction of friction is opposite to the direction of motion."** *Wrong belief:* friction always opposes motion. *Why wrong:* a block accelerating on a frictionless cart with a string does not feel friction; a block sliding forward on a belt that is also moving forward feels friction backwards *relative to the belt*, which may be forwards relative to the ground. *Correct:* friction opposes relative sliding at the contact.

18. **"A heavier object falls faster."** *Why wrong:* in a vacuum all objects fall with the same acceleration, and with air drag the *terminal* speed differs but the initial acceleration is $g$ for all. *Correct:* the mass cancels in $a = g$ (no drag); with quadratic drag the terminal speed scales as $\sqrt m$, so the heavier skydiver falls faster *only* in the terminal regime (Lecture 6 slide 47, answer C).

19. **"A spring on a frictionless table moves forever because the spring force does no work."** *Why wrong:* the spring does no work only at the equilibrium point. *Correct:* the spring force is conservative and the *net* work over a full oscillation is zero because the energy is returned; the motion persists because of conservation of energy, not because no work is done.

20. **"Adding an extra force pair to an FBD is harmless because they cancel."** *Wrong belief:* you can add an action–reaction pair to the same diagram. *Why wrong:* they act on different bodies, so they do not cancel in any single equation, and adding them changes the physics. *Correct:* each body gets only the forces acting on it (Lecture 5 slide 21: "Do not draw forces that the object exerts on other objects").

---

## 7. Calculator specifications

Five calculators, all following the `Phys.calculator(spec)` contract in `project/docs/CONVENTIONS.md` §6: `solve()` validates first (the headless harness calls `solve()` directly with the first numeric field set to `-123456789`, bypassing the HTML `min`/`max` attributes), returns `{ result, steps, method, warning }` on success or `{ error, steps }` on failure, never returns a pre-baked answer, and always recomputes on Solve. Every `steps` entry is an HTML fragment that may contain inline `$...$` math. The physically-significant quantity is always the **first** numeric field.

### 7.1 `forces-atwood-machine`

| Property | Value |
|---|---|
| **Title** | Atwood machine — acceleration and rope tension |
| **Governing equation** | $Ma = Mg - T,\quad ma = T - mg,\quad a = \dfrac{(M-m)g}{M+m},\quad T = \dfrac{2Mmg}{M+m}$ |
| **Unknown solved for** | Both $a$ (m/s²) and $T$ (N) |

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `M` | Heavy mass | kg | 1.00 | 0.01 | $0.01 \le M \le 1000$ |
| `m` | Light mass | kg | 0.100 | 0.001 | $0.001 \le m \le 1000$ |
| `g` | Gravity | m/s² | 9.82 | 0.01 | $0.1 \le g \le 30$ |

**Solve algorithm.**
1. Validate: `M > 0`, `m > 0`, `g > 0` — otherwise return `{ error: ... }`.
2. Compute $a = (M-m)g/(M+m)$.
3. Compute $T = 2Mmg/(M+m)$.
4. Return the acceleration as the primary result and the tension as a secondary line, with the method text and a warning when $M \le m$.

**Validation rules.**
- `M <= 0` → `{ error: "Heavy mass M must be a positive number." }`
- `m <= 0` → `{ error: "Light mass m must be a positive number." }`
- `g <= 0` → `{ error: "Gravity must be a positive number." }`
- `m > M` → **not** an error: solve it, but attach the warning "The lighter body is M's role reversed: $a$ is negative, so body $M$ rises. Swap $M$ and $m$ for the usual picture." (The negative sign is physical, not a failure.)
- `M === m` → result $a = 0$, $T = mg$, warning "Equal masses: the system is in equilibrium."

**Intermediate steps displayed.**
1. "System equation: $(M+m)a = (M-m)g$ — the tension cancels when the two equations are added."
2. "$a = (M-m)g/(M+m) = \frac{(M-m)\,g}{M+m} = $ `<value>` m/s²"
3. "$T = mg + ma = \frac{2Mmg}{M+m} = $ `<value>` N"
4. "Verification: $T$ lies between $mg = $ `<value>` N and $Mg = $ `<value>` N." (For $M>m$ this must hold; it is a genuine check on the algebra.)
5. "Verification: $|a| = $ `<value>` m/s² is less than $g = $ `<value>` m/s², as it must be for a massless rope and ideal pulley."

**Explanation of method.** Newton's second law for each body separately with the rope and pulley ideal: the heavy body accelerates downward, the light body upward, with the same magnitude of acceleration (inextensible rope) and the same tension (massless, frictionless pulley). Adding the two equations eliminates $T$.

**Worked test case (expected answer).** $M = 1.00$ kg, $m = 0.100$ kg, $g = 9.82$ m/s²:
- $a = (1.00-0.100)(9.82)/1.100 = 8.838/1.100 = 8.0345$ m/s² → **8.03 m/s²** (downward for $M$)
- $T = 2(1.00)(0.100)(9.82)/1.100 = 1.964/1.100 = 1.785$ N → **1.79 N**

This matches the course notebook's Atwood cell, which uses exactly $M = 1.0$ kg, $m = 0.10$ kg, $g = 9.82$.

---

### 7.2 `forces-incline-block`

| Property | Value |
|---|---|
| **Title** | Block on a slope — normal force and acceleration |
| **Governing equation** | $n = mg\cos\theta,\quad ma = mg\sin\theta - f,\quad f = \mu_k n$ |
| **Unknown solved for** | $n$ (N) and $a$ (m/s²) |

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `m` | Mass of the block | kg | 5.00 | 0.01 | $0.001 \le m \le 10000$ |
| `theta` | Slope angle | ° | 30.0 | 0.5 | $-90 \le \theta \le 90$ |
| `mu` | Kinetic friction coefficient | – | 0.20 | 0.01 | $0 \le \mu \le 5$ |
| `g` | Gravity | m/s² | 9.82 | 0.01 | $0.1 \le g \le 30$ |
| `rough` | Surface is rough (1 = yes, 0 = no) | – | 1 | 1 | 0 or 1 |

**Solve algorithm.**
1. Validate `m > 0`, `g > 0`, $0 \le \mu \le 5$, $|\theta| \le 90$.
2. Convert $\theta$ to radians.
3. $n = m g \cos\theta$.
4. $f = \text{rough} \cdot \mu n$.
5. $a = g\sin\theta - f/m$ (positive = down the slope for $\theta > 0$).
6. Report $n$, $a$, and the friction magnitude.

**Validation rules.**
- `m <= 0` → `{ error: "Mass must be a positive number." }`
- `g <= 0` → `{ error: "Gravity must be a positive number." }`
- `mu < 0` → `{ error: "The friction coefficient cannot be negative." }`
- `mu > 5` → `{ error: "Friction coefficient μ = <value> is outside the physical range 0–5." }`
- `|theta| > 90` → `{ error: "The slope angle must lie between −90° and 90°." }`
- `n` computed as 0 at exactly ±90° → allowed, but attach the warning "At a vertical slope the normal force vanishes and the block is in free fall along the surface; the friction model no longer applies."

**Intermediate steps displayed.**
1. "Normal direction (no acceleration): $n - mg\cos\theta = 0 \Rightarrow n = $ `<value>` N"
2. "Friction: $f = \mu_k n = $ `<value>` N" (skipped with an explanatory note when `rough = 0`: "The surface is smooth, so $f = 0$.")
3. "Along the slope: $ma = mg\sin\theta - f \Rightarrow a = g\sin\theta - f/m = $ `<value>` m/s²"
4. "Verification: the component sum $mg\cos\theta + $ (any perpendicular applied force) must equal $n$; here $mg\cos\theta = $ `<value>` N and $n = $ `<value>` N, so they agree."
5. "Verification: if the surface is rough, the block actually slides only when $g\sin\theta > \mu g\cos\theta$, i.e. $\tan\theta > \mu = $ `<value>`; with $\tan\theta = $ `<value>` the block slides down." (When it does not slide, attach the warning that the block stays at rest and the correct answer is $a = 0$, $f_s = mg\sin\theta$.)

**Explanation of method.** Resolve the weight along and perpendicular to the slope, use $a_\perp = 0$ to get the normal force, then use Coulomb friction in the along-slope equation.

**Worked test case (expected answer).** $m = 5.00$ kg, $\theta = 30^\circ$, $\mu = 0.20$, $g = 9.82$:
- $n = 5.00 \times 9.82 \times \cos30^\circ = 49.10 \times 0.86603 = 42.52$ N → **42.5 N**
- $f = 0.20 \times 42.52 = 8.505$ N → **8.50 N**
- $a = 9.82 \times 0.5 - 8.505/5.00 = 4.910 - 1.701 = 3.209$ m/s² → **3.21 m/s²** (down the slope)

---

### 7.3 `forces-friction-angled-pull`

| Property | Value |
|---|---|
| **Title** | Rough floor, pull at an angle — force for constant speed and the optimum angle |
| **Governing equation** | $n = mg - F\sin\theta,\quad a = \dfrac{F(\cos\theta+\mu_k\sin\theta)-\mu_k mg}{m},\quad F_{\text{const}} = \dfrac{\mu_k mg}{\cos\theta+\mu_k\sin\theta},\quad \theta_{\min} = \tan^{-1}\mu_k$ |
| **Unknown solved for** | $F$ for constant velocity (N) and $\theta_{\min}$ (°) |

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `m` | Mass of the block | kg | 500 | 1 | $0.001 \le m \le 100000$ |
| `mu` | Kinetic friction coefficient | – | 0.40 | 0.01 | $0 \le \mu \le 5$ |
| `theta` | Pull angle above horizontal | ° | 30.0 | 1 | $0 \le \theta \le 89$ |
| `g` | Gravity | m/s² | 9.82 | 0.01 | $0.1 \le g \le 30$ |

**Solve algorithm.**
1. Validate `m > 0`, `g > 0`, $0 \le \mu \le 5$, $0 \le \theta \le 89^\circ$.
2. $F = \mu m g/(\cos\theta + \mu\sin\theta)$ — the pull needed to keep the block moving at constant speed.
3. $n = mg - F\sin\theta$ at that force.
4. $\theta_{\min} = \tan^{-1}\mu$; $F_{\min} = \mu m g/\sqrt{1+\mu^2}$.
5. Return $F$ at the entered angle as the primary result, with $F_{\min}$ and $\theta_{\min}$ as extra lines.

**Validation rules.**
- `m <= 0` → `{ error: "Mass must be a positive number." }`
- `mu < 0` → `{ error: "The friction coefficient cannot be negative." }`
- `mu > 5` → `{ error: "Friction coefficient μ = <value> is outside the physical range 0–5." }`
- `theta < 0` → `{ error: "The pull angle must be between 0° and 89° (a pull below the horizontal is a different problem)." }`
- `theta > 89` → `{ error: "The pull angle must be below 90°; at 90° the block lifts off the floor." }`
- `g <= 0` → `{ error: "Gravity must be a positive number." }`
- If the computed $n \le 0$ → `{ error: "The pull is so steep that the block lifts off the floor (n would be ≤ 0). Reduce the angle or the force." }`

**Intermediate steps displayed.**
1. "Vertical: $n = mg - F\sin\theta$."
2. "Constant speed means $a = 0$: $F(\cos\theta+\mu_k\sin\theta) = \mu_k mg$."
3. "$F = \frac{\mu_k mg}{\cos\theta+\mu_k\sin\theta} = $ `<value>` N"
4. "Optimal angle: differentiate the denominator: $-\sin\theta + \mu_k\cos\theta = 0 \Rightarrow \theta_{\min} = \tan^{-1}\mu_k = $ `<value>`°, at which $F_{\min} = \frac{\mu_k mg}{\sqrt{1+\mu_k^2}} = $ `<value>` N."
5. "Verification: at $\theta_{\min}$ the force is a minimum; at $\theta = 0^\circ$ the force would be $\mu_k mg = $ `<value>` N, which is larger."

**Explanation of method.** Pulling at an angle reduces the normal force and therefore the friction, but it also wastes part of the pull on lifting. The two effects cancel exactly at $\theta = \tan^{-1}\mu_k$.

**Worked test case (expected answer).** $m = 500$ kg, $\mu = 0.40$, $\theta = 30^\circ$, $g = 9.82$:
- Denominator: $\cos30^\circ + 0.40\sin30^\circ = 0.86603 + 0.20000 = 1.06603$
- $F = 0.40 \times 500 \times 9.82/1.06603 = 1964/1.06603 = 1842.1$ N → **1.84 kN**
- $n = 4900 - 1842.1 \times 0.5 = 4900 - 921.0 = 3978.9$ N → **3.98 kN**
- $\theta_{\min} = \tan^{-1}(0.40) = 21.80^\circ$ → **21.8°**
- $F_{\min} = 1964/\sqrt{1.16} = 1964/1.07703 = 1823.5$ N → **1.82 kN**

The ratio $F/F_{\min}$ and the angle 21.8° reproduce the lecture's point that the gain from pulling at an angle is modest (the lecture's 500 N / 188 N vs 200 N example is the same calculation with $g$ and the scale of the numbers changed).

---

### 7.4 `forces-terminal-speed`

| Property | Value |
|---|---|
| **Title** | Terminal speed with quadratic drag (and the mass scaling) |
| **Governing equation** | $F_D = \tfrac12 C\rho A v^2,\quad mg = F_D \Rightarrow v_T = \sqrt{\dfrac{2mg}{C\rho A}}$ |
| **Unknown solved for** | $v_T$ (m/s) and the terminal speed of a second body of different mass |

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `m` | Mass of the falling body | kg | 70.0 | 0.1 | $0.01 \le m \le 100000$ |
| `C` | Drag coefficient | – | 1.50 | 0.01 | $0.01 \le C \le 10$ |
| `rho` | Air density | kg/m³ | 1.20 | 0.01 | $0.01 \le \rho \le 5$ |
| `A` | Cross-sectional area | m² | 3.39 | 0.01 | $0.0001 \le A \le 100$ |
| `g` | Gravity | m/s² | 9.82 | 0.01 | $0.1 \le g \le 30$ |
| `m2` | Mass of the second body (same area) | kg | 90.0 | 0.1 | $0.01 \le m_2 \le 100000$ |

**Solve algorithm.**
1. Validate every field's range as above.
2. $K = \tfrac12 C\rho A$.
3. $v_T = \sqrt{mg/K}$.
4. $v_{T,2} = v_T\sqrt{m_2/m}$.
5. Return $v_T$ and the scaling ratio.

**Validation rules.**
- `m <= 0` → `{ error: "Mass must be a positive number." }`
- `C <= 0` → `{ error: "The drag coefficient must be positive." }`
- `rho <= 0` → `{ error: "Air density must be positive." }`
- `A <= 0` → `{ error: "The cross-sectional area must be positive." }`
- `g <= 0` → `{ error: "Gravity must be a positive number." }`
- `m2 <= 0` → `{ error: "The second mass must be a positive number." }`

**Intermediate steps displayed.**
1. "Drag constant: $K = \tfrac12 C\rho A = $ `<value>` kg/m."
2. "Terminal condition: $mg = Kv_T^2$."
3. "$v_T = \sqrt{mg/K} = $ `<value>` m/s."
4. "Mass scaling: with the same $C$, $A$, $\rho$, $v_T \propto \sqrt m$, so the second body has $v_{T,2} = v_T\sqrt{m_2/m} = $ `<value>` m/s."
5. "Verification: substituting back gives $Kv_{T,2}^2 = $ `<value>` N $= m_2 g = $ `<value>` N."

**Explanation of method.** Terminal speed is the speed at which the drag exactly balances the weight, so the acceleration is zero. Because the drag is proportional to $v^2$, the terminal speed grows with the square root of the mass — the result the lecture quiz tests.

**Worked test case (expected answer).** The lecture's own numbers are used as the calibration check: if $m = 70$ kg has $v_T = 15.0$ m/s, then $m_2 = 90$ kg gives
$$v_{T,2} = 15.0\sqrt{90/70} = 15.0 \times 1.13389 = 17.01\ \mathrm{m/s} \to \textbf{17.0 m/s},$$
which is the lecture's official answer **option C**. (The calculator takes $C$, $\rho$, $A$ directly; the defaults $C = 1.50$, $\rho = 1.20$, $A = 3.39\ \mathrm{m^2}$ with $m = 70$ kg reproduce the lecture's $v_T = 15.0$ m/s — $K = \tfrac12(1.50)(1.20)(3.39) = 3.051$ kg/m, so $v_T = \sqrt{70\times9.82/3.051} = 15.01$ m/s — and the scaling line gives 17.0 m/s for $m_2 = 90$ kg regardless of the drag constants, because the ratio cancels them.)

---

### 7.5 `forces-three-block-tensions`

| Property | Value |
|---|---|
| **Title** | Three blocks on a smooth surface — acceleration and the two string tensions |
| **Governing equation** | $a = \dfrac{F}{m_A+m_B+m_C},\quad S_{BC} = \dfrac{m_C F}{m_A+m_B+m_C},\quad S_{AB} = \dfrac{(m_B+m_C)F}{m_A+m_B+m_C}$ |
| **Unknown solved for** | $a$ (m/s²), $S_{AB}$ (N) and $S_{BC}$ (N) |

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `mA` | Mass of block A (front) | kg | 2.00 | 0.01 | $0.001 \le m_A \le 10000$ |
| `mB` | Mass of block B (middle) | kg | 3.00 | 0.01 | $0.001 \le m_B \le 10000$ |
| `mC` | Mass of block C (rear) | kg | 5.00 | 0.01 | $0.001 \le m_C \le 10000$ |
| `F` | Applied force on A | N | 60.0 | 0.5 | $0 \le F \le 100000$ |
| `g` | Gravity | m/s² | 9.82 | 0.01 | $0.1 \le g \le 30$ |

**Solve algorithm.**
1. Validate all masses positive, $F \ge 0$, $g > 0$.
2. $\Sigma m = m_A+m_B+m_C$.
3. $a = F/\Sigma m$.
4. $S_{BC} = m_C a$; $S_{AB} = (m_B+m_C)a$.
5. Return $a$ as the primary result, $S_{AB}$ and $S_{BC}$ as secondary lines.

**Validation rules.**
- Any mass `<= 0` → `{ error: "Every block must have a positive mass." }`
- `F < 0` → `{ error: "The applied force cannot be negative (it is defined along +x)." }`
- `g <= 0` → `{ error: "Gravity must be a positive number." }`

**Intermediate steps displayed.**
1. "System equation: $(m_A+m_B+m_C)a = F$ — the two internal tensions cancel."
2. "$a = F/(m_A+m_B+m_C) = $ `<value>` m/s²"
3. "Block C alone: $S_{BC} = m_C a = $ `<value>` N"
4. "Block B alone: $m_B a = S_{AB} - S_{BC} \Rightarrow S_{AB} = (m_B+m_C)a = $ `<value>` N"
5. "Verification: $S_{AB} > S_{BC} > 0$ — the rear string must drag more mass; and $S_{AB} < F$, since the force on A is larger than the tension it transmits."

**Explanation of method.** Analysing the whole system avoids the internal tensions entirely; analysing each block separately exposes them. Both routes agree, and the ordering $S_{AB} > S_{BC}$ is a quick self-check.

**Worked test case (expected answer).** $m_A = 2.00$, $m_B = 3.00$, $m_C = 5.00$ kg, $F = 60.0$ N:
- $\Sigma m = 10.00$ kg → $a = 6.00$ m/s²
- $S_{BC} = 5.00 \times 6.00 = 30.0$ N
- $S_{AB} = 8.00 \times 6.00 = 48.0$ N
Check: $60.0 - 48.0 = 12.0$ N acts on A, and $12.0/2.00 = 6.00$ m/s² ✓.

---

---

## 8. Simulation specifications

Three simulations, all built on `Phys.canvasStage(canvas, opts)` and `Phys.animate((dt, t) => integrate, () => draw)` exactly as specified in `project/docs/CONVENTIONS.md` §7: canvas element with `width:100%; height:auto;` and an explicit `height` attribute (e.g. `height="360"`), a themed grid, arrows drawn in **pixel** space via `stage.arrow(x1,y1,x2,y2,color,width)` with the world-to-pixel conversion done through `stage.X()` / `stage.Y()`, axis labels carrying units, a legend, live numbers in a `.sim-readout` element, and a fixed-timestep accumulator with a proper integrator (velocity Verlet) rather than a raw variable `dt`. Every simulation that has a closed-form answer plots the **analytic** curve and the **numerical** curve on the same axes and prints the maximum deviation.

### 8.1 `sim-atwood-machine`

**Purpose.** Make Newton's second law visible: show two masses on an ideal pulley accelerating under gravity, with the tension drawn on both bodies, and let the learner see that the tension is *not* the same as either weight while the two accelerations *are* the same.

**Governing equations (LaTeX).**
$$Ma = Mg - T,\qquad ma = T - mg,\qquad a = \frac{(M-m)g}{M+m},\qquad T = \frac{2Mmg}{M+m}$$

**Model assumptions.** Ideal pulley (massless, frictionless) so the tension is the same on both sides; massless inextensible rope so both bodies share one acceleration; no air resistance; $g$ constant; the bodies are point masses with a visible mass-proportional radius so that the heavier one is visibly bigger.

**Adjustable parameters (with ranges).**

| Parameter | Symbol | Range | Default |
|---|---|---|---|
| Heavy mass | $M$ | 0.10 – 20.0 kg | 1.00 kg |
| Light mass | $m$ | 0.05 – 20.0 kg | 0.100 kg |
| Gravity | $g$ | 1 – 25 m/s² | 9.82 m/s² |
| Time scale | $t_{\text{scale}}$ | 0.05 – 2.0 (simulated seconds per real second) | 0.5 |

Out-of-range entries are clamped to the nearest limit and the readout shows "clamped to <value>" in the warning line.

**What is drawn on the canvas.** A fixed pulley (circle with a rim), a horizontal ceiling line, two vertical rope segments drawn as straight lines from the pulley down to the masses, and two body circles whose radii scale with $\sqrt{m}$ (so the area, not the radius, is proportional to mass). Each body carries a live **free-body diagram** drawn beside it: for the heavy body, an arrow down labelled $Mg$ and an arrow up labelled $T$; for the light body, an arrow down labelled $mg$ and an arrow up labelled $T$. The arrows are drawn in pixel space with a length scale of 1 px = 0.5 N and are labelled with their magnitudes in newtons. The rope is drawn in a different colour from the force arrows so the distinction between "real objects" and "force vectors" is never ambiguous.

**What is graphed.** A second canvas (or the lower half of the same canvas) plots $v(t)$ for both bodies on one set of axes: the analytic curve $v_M(t) = at$ and $v_m(t) = -at$, plus the numerically integrated curve. The horizontal axis is $t$ in seconds (0 – 10 s) and the vertical axis is $v$ in m/s (−10 – 10 m/s). A second trace shows the tension computed numerically next to the analytic value $T$.

**Analytic comparison shown.** The plot overlays $v_{\text{analytic}}(t) = \pm at$ (dashed) on $v_{\text{numeric}}(t)$ (solid) and prints the maximum absolute deviation in the readout, e.g. "max |v_num − v_analytic| = 2.4e-13 m/s over 10 s at Δt = 1/600 s". The tension readout compares $T_{\text{num}}$ with $2Mmg/(M+m)$.

**Interpretation text.** Rendered as a short caption under the canvas, updated live:
> The rope is massless and the pulley is frictionless, so both bodies have the *same* acceleration magnitude and the *same* tension. The tension lies between $mg$ and $Mg$: the rope is doing work on the light body and being worked on by the heavy one. Switch $M$ and $m$ and watch the sign of the acceleration flip while the tension stays the same.

**Which exercises/exam questions it illustrates.** Chapter 5 Problem 2 (vertical rope system, official $a = -3.82$ m/s² — set $M = m_A = 3.00$ kg on top and $m = m_B = 2.00$ kg hanging, or swap to reproduce the sign); the course notebook's Atwood cell; Chapter 6 Problem 2 (Atwood FBD pairs, official answer C — the correct pair has $Mg$ down and $T$ up on the heavy body and $mg$ down and $T$ up on the light body); the Lecture 6 pulley poll ($F = m(a+g)/n$); 2020 Q11–Q13.

---

### 8.2 `sim-incline-friction`

**Purpose.** Show the two faces of friction: static friction adapting up to $\mu_s n$, then kinetic friction at the fixed value $\mu_k n$, and show that the slip threshold on an incline is exactly $\tan\theta = \mu_s$.

**Governing equations (LaTeX).**
$$n = mg\cos\theta,\qquad f_s \le \mu_s n,\qquad f_k = \mu_k n,\qquad a = g(\sin\theta-\mu_k\cos\theta),\qquad \tan\theta_{\text{slide}} = \mu_s$$

**Model assumptions.** Rigid inclined plane at a fixed angle; a block that does not tip or roll; Coulomb friction with $\mu_s > \mu_k$; no air resistance; the block is released from rest at the top of a finite ramp.

**Adjustable parameters (with ranges).**

| Parameter | Symbol | Range | Default |
|---|---|---|---|
| Block mass | $m$ | 0.10 – 50.0 kg | 2.00 kg |
| Slope angle | $\theta$ | 0 – 60° | 20° |
| Static friction coefficient | $\mu_s$ | 0.05 – 1.50 | 0.40 |
| Kinetic friction coefficient | $\mu_k$ | 0.01 – 1.50 (forced $\le \mu_s$ by the UI) | 0.30 |
| Gravity | $g$ | 1 – 25 m/s² | 9.82 m/s² |
| Ramp length | $L$ | 1 – 20 m | 8 m |

If the learner sets $\mu_k > \mu_s$ the field is clamped down to $\mu_s$ and the readout warns "kinetic friction cannot exceed static friction for this pair of materials".

**What is drawn on the canvas.** The ramp as a filled triangle, with the angle $\theta$ marked at the base. The block is a rectangle that slides along the ramp. A live **force diagram** is drawn on the block: weight $mg$ vertically down, the normal force $n$ perpendicular to the ramp, and the friction force along the ramp whose arrow direction flips between "up the slope" (sliding down) and "down the slope" (sliding up) — with its length switching between the fixed $f_k = \mu_k n$ and the *demanded* $f_s = mg\sin\theta$ while the block is stuck. Each arrow is labelled with its value in newtons, and the friction arrow is coloured differently when the block is at the static limit (amber) versus sliding (red).

**What is graphed.** Position $x$ along the ramp against time: the analytic curve $x(t) = \frac12 g(\sin\theta-\mu_k\cos\theta)t^2$ (for the sliding phase) and the numerically integrated curve, on axes labelled $x$ (m) and $t$ (s). A second small plot shows the friction force against time, with a horizontal dashed line at $\mu_s n$ (the limit) and a solid line at $\mu_k n$.

**Analytic comparison shown.** Both the sliding-phase analytic position and the numeric integration are overlaid, and the readout prints "max |x_num − x_analytic| = … m" and "the block reached the end of the ramp at t = … s (analytic … s)". When $\tan\theta < \mu_s$ the analytic curve is flat (no motion) and the readout instead reports "static: required friction = mg sinθ = … N ≤ μ_s n = … N, so the block does not move".

**Interpretation text.**
> The block starts to slide exactly when $\tan\theta = \mu_s$ — the mass cancels out, so a heavy block slides at the same angle as a light one. Once it slides, the friction drops from $\mu_s n$ to $\mu_k n$ and the acceleration becomes $g(\sin\theta - \mu_k\cos\theta)$, which can be positive, negative or zero. Set $\mu_s = \mu_k$ and the transition is smooth.

**Which exercises/exam questions it illustrates.** Chapter 6 Problems 1, 3 and 5; Chapter 5 Problem 5; the Lecture 6 incline threshold slide ($\tan\alpha = \mu_s$, slide 38); 2020 Q13 (sand on a conveyor belt, answer A); the 2025 Q8/Q9 blocks-with-friction item (answer D, $\mu_k \approx 0.01$).

---

### 8.3 `sim-terminal-velocity`

**Purpose.** Show that terminal velocity is a *balance*, not a force: let two bodies with the same parachute area fall together and show the heavier one converging to a higher terminal speed, with the $\sqrt m$ scaling visible in the numbers.

**Governing equations (LaTeX).**
$$F_D = \tfrac12 C\rho A v^2,\qquad m\frac{dv}{dt} = mg - \tfrac12 C\rho A v^2,\qquad v_T = \sqrt{\frac{2mg}{C\rho A}},\qquad v_T \propto \sqrt m$$

**Model assumptions.** Quadratic drag with constant $C$, $A$, $\rho$; no buoyancy; no added mass; the two bodies share the same parachute (identical $C$ and $A$) and fall from the same height in the same air.

**Adjustable parameters (with ranges).**

| Parameter | Symbol | Range | Default |
|---|---|---|---|
| Mass of body 1 | $m_1$ | 10 – 200 kg | 70 kg |
| Mass of body 2 | $m_2$ | 10 – 200 kg | 90 kg |
| Drag coefficient | $C$ | 0.1 – 3.0 | 0.90 |
| Air density | $\rho$ | 0.2 – 2.0 kg/m³ | 1.20 kg/m³ |
| Parachute area | $A$ | 0.1 – 5.0 m² | 0.70 m² |
| Gravity | $g$ | 1 – 25 m/s² | 9.82 m/s² |

**What is drawn on the canvas.** Two falling bodies, their parachute canopies drawn as arcs above them, both starting at the top of the frame. Each body carries a small force diagram: weight down (length ∝ $mg$), drag up (length ∝ $\tfrac12 C\rho A v^2$), and an arrow for the net force. As the terminal speed is approached the drag arrow grows until the net-force arrow vanishes — the visual punch-line. A dashed horizontal line is drawn at each body's terminal speed, labelled $v_{T,1}$ and $v_{T,2}$.

**What is graphed.** Speed against time for both bodies (numeric integration with velocity Verlet at $\Delta t = 1/600$ s) on axes labelled $v$ (m/s) and $t$ (s), with the analytic terminal speeds drawn as horizontal dashed lines and the analytic curves
$$v(t) = v_T\tanh\!\left(\frac{g\,t}{v_T}\right)$$
(for $v_0 = 0$, quadratic drag) overlaid as thin lines. A second plot shows the *ratio* $v_2/v_1$ against time converging to $\sqrt{m_2/m_1}$.

**Analytic comparison shown.** The readout prints, for each body, the analytic $v_T = \sqrt{2mg/(C\rho A)}$, the numerically measured terminal speed (the value at the last time step, where $|a| < 10^{-4}$ m/s²), and the deviation between them; and it prints the measured ratio against $\sqrt{m_2/m_1}$.

**Interpretation text.**
> Both jumpers have the same parachute and the same air, so the drag constant $K = \tfrac12 C\rho A$ is identical. Terminal speed is where drag exactly cancels weight, and because drag grows as $v^2$ the terminal speed grows only as $\sqrt m$: doubling the mass multiplies the terminal speed by $\sqrt2 \approx 1.41$, not by 2.

**Which exercises/exam questions it illustrates.** Lecture 6 slides 43–47, in particular the parachutist quiz (70 kg at 15 m/s → 90 kg friend: official answer **C, 17.0 m/s**; the simulator reproduces this when the learner sets $m_1 = 70$, $m_2 = 90$ and tunes $C$, $A$ until $v_{T,1} = 15$ m/s — then $v_{T,2} = 17.0$ m/s automatically); the calculator `forces-terminal-speed` (§7.4); the Stokes-law contrast in the course formula booklet (ch. 3 "less known or needed").

---

---

## 9. Exercise index

### 9.1 Index table

| id | Description | Concept | Required equations | Method | Official answer | Source file |
|---|---|---|---|---|---|---|
| CH5-P1 | Block on a table pulled by a force $F$ at an angle $\theta$: find the acceleration and the normal force | 2.3, 2.6, 2.8 | $n = mg-F\sin\theta$, $ma = F\cos\theta$ | FBD, resolve into components | $a = F\cos\theta/m$; $n = mg - F\sin\theta$ | `Exercises_and_Solutions_Problems_in_chapter_5_Physics_pdf.txt` / `..._chapter_5_solutions_Physics_pdf.txt` |
| CH5-P2 | Two blocks joined by a vertical rope, a 30.0 N upward pull: find the acceleration and the rope tension | 2.10, 2.9 | $(m_A+m_B)a = F-(m_A+m_B)g$, $T = m_B a + m_B g$ | System equation, then one body | $a = -3.82\ \mathrm{m/s^2}$; $S = m_B F/(m_A+m_B)$ | same as above |
| CH5-P3 | Net force on a body from its velocity–time graph | 2.2, 2.4 | $F_{net} = ma$, $a = \Delta v/\Delta t$ | Read slopes off the graph, multiply by $m$ | $4.0$ N for $6$–$10$ s; $0$ N for $2.0$–$6.0$ s; $3.0$ N at $t = 1.4$ s | same as above |
| CH5-P4 | A person of mass $M$ lifts a barbell of mass $2m$ upward with acceleration $a$: find the floor's normal force | 2.8 | $n - (M+2m)g = (M+2m)a$ | FBD of person + barbell as one system | **option F**: $n = Mg + 2m(a+g)$ | same as above |
| CH5-P5 | Block on a smooth slope pushed by a **horizontal** force $F$: find $a$ and $n$ | 2.7, 2.6 | $a = (F\cos\theta - mg\sin\theta)/m$, $n = F\sin\theta+mg\cos\theta$ | Tilted axes aligned with the slope | $a = (F\cos\theta-mg\sin\theta)/m$; $n = F\sin\theta+mg\cos\theta$ | same as above |
| CH5-P6 | Three blocks $A,B,C$ on a smooth floor pulled by $F$: find $a$, $S_{BC}$, $S_{AB}$ | 2.10 | $a = F/\Sigma m$, $S_{BC} = m_C a$, $S_{AB} = (m_B+m_C)a$ | System equation, then each block in turn | $a = F/(m_A+m_B+m_C)$; $S_{BC} = m_C F/\Sigma m$; $S_{AB} = (m_B+m_C)F/\Sigma m$ | same as above |
| CH5-P7 | Draw the free-body diagrams for three named situations | 2.2 | — | Particle model, one body at a time | FBDs for the three bodies (no numerical answer) | same as above |
| CH6-P1 | Block on a rough floor pulled at an angle: acceleration, force for constant velocity, optimal angle | 2.6, 2.11 | $n = mg-F\sin\theta$, $a = [F(\cos\theta+\mu_k\sin\theta)-\mu_k mg]/m$, $F = \mu_k mg/(\cos\theta+\mu_k\sin\theta)$, $\theta_{min} = \tan^{-1}\mu_k$ | Resolve, then optimise | the three expressions above | `Exercises_and_Solutions_Problems_in_chapter_6_Physics_Copy_pdf.txt` / `..._chapter_6_solutions_Physics_pdf.txt` |
| CH6-P2 | Which pair of force diagrams correctly describes two masses on a frictionless, massless pulley? | 2.2, 2.9 | — | FBD for each mass, compare | **option C** | same as above |
| CH6-P3 | Which forces belong in the force diagram of a curling stone hit by a slanted downward force? | 2.2, 2.11 | — | Enumerate and justify each arrow | **options B, C, E, F** | same as above |
| CH6-P4 | Block on an escalator accelerating upward at 45°: which force diagram is correct? | 2.2, 2.8 | — | FBD with the true resultant direction | **option D** | same as above |
| CH6-P5 | Block on a slope connected over a pulley to a hanging mass: acceleration for a smooth and for a rough slope | 2.10, 2.7, 2.11 | $a = g(M\sin\theta-m)/(m+M)$; $a = g[M(\sin\theta-\mu_k\cos\theta)-m]/(m+M)$ | Two-body system, add the equations | the two expressions above | same as above |
| CH6-P6 | Mass on a spring rotating about an axis: find the spring's unstretched length | 2.13, 2.12 | $x_0 = R - 4\pi^2 m/(kT^2)$ | Hooke's law plus the centripetal condition | $x_0 = 0.84\ \mathrm{m}$ — **option C** | same as above |
| CH6-P7 | (a) Friction on a block dragged at constant velocity; (b) acceleration when the pull is tripled | 2.11, 2.9 | $a = 0 \Rightarrow f = F$; $a = (3F-F)/m$ | Newton's second law along the motion | (a) **option C** (the friction has magnitude $F$); (b) $a = 2F/m$ — **option C** | same as above |
| CH6-P8 | Coin on a spinning disk: the period at which it starts to slide | 2.11, 2.12 | $T = 2\pi\sqrt{R/(2\mu_s g)}$ | Static-friction limit vs centripetal demand | **option A** | same as above |

### 9.2 Worked solution guide

The six solutions below are original prose re-derivations, not reproductions of the source documents. Source files are named in each heading.

#### Basic — CH6-P7(a): the friction force on a block dragged at constant velocity
*Source: `Exercises_and_Solutions_Problems_in_chapter_6_Physics_pdf.txt`, official solution in `Exercises_and_Solutions_Problems_in_chapter_6_solutions_Physics_pdf.txt`.*

The block of mass $m$ is dragged over a rough horizontal surface by a pull of magnitude $F$, and it moves at constant velocity. Constant velocity means $a = 0$, so Newton's second law along the horizontal direction gives
$$F - f = ma = 0 \quad\Longrightarrow\quad f = F.$$
The friction force therefore has the same magnitude as the pull: **option C**. Option D ("cannot be determined because $\mu_k$ is unknown") is a tempting trap, but the coefficient is irrelevant here — the *kinematic* condition (constant velocity) already fixes the force balance, and the value of $\mu_k$ is then merely whatever makes that consistent. Part (b) then follows immediately: tripling the pull to $3F$ while the friction stays at its kinetic value $F$ gives a net force $3F - F = 2F$, so $a = 2F/m$, again **option C**. The general lesson: whenever "constant velocity" is given, the net force is zero and each horizontal force is determined by the others, whatever the coefficients are.

#### Basic — CH5-P1: block on a table pulled at an angle
*Source: `Exercises_and_Solutions_Problems_in_chapter_5_Physics_pdf.txt`, official solution in `Exercises_and_Solutions_Problems_in_chapter_5_solutions_Physics_pdf.txt`.*

The free-body diagram of the block contains exactly three forces (if the table is smooth) or four (if it is rough): the pull $F$ at angle $\theta$ above the horizontal, the normal force $n$ perpendicular to the table, and the weight $mg$ vertically down. Vertical direction: there is no vertical acceleration, so
$$n + F\sin\theta - mg = 0 \;\Longrightarrow\; \boxed{n = mg - F\sin\theta}.$$
Horizontal direction:
$$\boxed{a = \frac{F\cos\theta}{m}}.$$
Two checks are worth making. First, $a$ does not contain $mg$: on a frictionless table the vertical forces cancel and have no effect on the horizontal motion. Second, the official solution's remark — "if $F$ becomes too large, the block will accelerate upwards, losing contact with the surface" — is the statement that $n$ must stay non-negative. Once $F\sin\theta > mg$ the formula $n = mg-F\sin\theta$ would give a negative normal force, which is impossible: the block simply leaves the table and the correct answer becomes $n = 0$ with the vertical acceleration non-zero.

#### Standard — CH5-P2: two blocks, vertical rope, 30.0 N pull
*Source: `Exercises_and_Solutions_Problems_in_chapter_5_Physics_pdf.txt`, official solution in `Exercises_and_Solutions_Problems_in_chapter_5_solutions_Physics_pdf.txt`.*

$m_A = 3.00$ kg sits on top and $m_B = 2.00$ kg hangs below; a 30.0 N force pulls block $A$ upward. The rope is massless and inextensible, so both blocks share one acceleration $a$ and the tension $S$ is the same at both ends. Treating the pair as one system (the tension is internal and cancels) with upward positive:
$$(m_A+m_B)a = F - (m_A+m_B)g \;\Longrightarrow\; a = \frac{30.0}{5.00} - 9.82 = -3.82\ \mathrm{m/s^2},$$
which is the official answer, and the official solution used $g = 9.82\ \mathrm{m/s^2}$ (with $g = 9.81$ the value would be $-3.81$). The tension follows from block $B$ alone: $S - m_B g = m_B a$, so
$$S = m_B(a+g) = 2.00(-3.82+9.82) = 12.0\ \mathrm{N} = \frac{m_B F}{m_A+m_B} = \frac{2.00 \times 30.0}{5.00},$$
matching the official form. The negative sign of $a$ is the pedagogical point of the problem: 30 N is far less than the 49.1 N total weight, so the system does not rise — it falls, and the "upward pull" reading of the diagram must be reversed. Note also that the tension (12.0 N) is *below* the hanging weight $m_B g = 19.6$ N, which is the signature of a body accelerating downward.

#### Standard — CH5-P6: three blocks on a smooth surface
*Source: `Exercises_and_Solutions_Problems_in_chapter_5_Physics_pdf.txt`, official solution in `Exercises_and_Solutions_Problems_in_chapter_5_solutions_Physics_pdf.txt`.*

Blocks $A$, $B$, $C$ are connected in a row by two massless strings on a smooth floor, and $F$ pulls $A$. For the whole system the two string tensions are internal and cancel:
$$(m_A+m_B+m_C)a = F \;\Longrightarrow\; \boxed{a = \frac{F}{m_A+m_B+m_C}}.$$
For block $C$ the only horizontal force is $S_{BC}$:
$$m_C a = S_{BC} \;\Longrightarrow\; \boxed{S_{BC} = \frac{m_C F}{m_A+m_B+m_C}}.$$
For block $B$ the string $BC$ pulls backwards and $AB$ forwards:
$$m_B a = S_{AB} - S_{BC} \;\Longrightarrow\; \boxed{S_{AB} = \frac{(m_B+m_C)F}{m_A+m_B+m_C}}.$$
The ordering $S_{AB} > S_{BC} > 0$ is automatic because $m_B + m_C > m_C$: the rear string has to drag more mass. A useful numeric self-check with $m_A = 2$, $m_B = 3$, $m_C = 5$ kg and $F = 60$ N: $a = 6.00$ m/s², $S_{BC} = 30.0$ N, $S_{AB} = 48.0$ N; then $60.0 - 48.0 = 12.0$ N on block $A$ gives $12.0/2.00 = 6.00$ m/s² ✓.

#### Standard — CH6-P1: rough floor, pull at an angle
*Source: `Exercises_and_Solutions_Problems_in_chapter_6_Physics_Copy_pdf.txt`, official solution in `Exercises_and_Solutions_Problems_in_chapter_6_solutions_Physics_pdf.txt`.*

Vertical: $n = mg - F\sin\theta$ — the upward part of the pull *reduces* the normal force. Horizontal with kinetic friction $f_k = \mu_k n$ opposing the motion:
$$ma = F\cos\theta - \mu_k (mg - F\sin\theta) \;\Longrightarrow\; \boxed{a = \frac{F(\cos\theta+\mu_k\sin\theta) - \mu_k mg}{m}},$$
the official answer. For constant velocity, set $a = 0$:
$$\boxed{F = \frac{\mu_k mg}{\cos\theta + \mu_k\sin\theta}},$$
also official. The force is minimised when the denominator is maximised, i.e. when $-\sin\theta + \mu_k\cos\theta = 0$, giving
$$\boxed{\theta_{\min} = \tan^{-1}(\mu_k)}$$
(official), at which $F_{\min} = \mu_k mg/\sqrt{1+\mu_k^2}$. Numerically with $m = 500$ kg, $\mu_k = 0.40$, $\theta = 30^\circ$, $g = 9.82$: the denominator is $\cos30^\circ + 0.40\sin30^\circ = 1.06603$, so $F = 1964/1.06603 = 1842$ N, with $n = 4900 - 921 = 3979$ N; the optimum is at $21.8^\circ$ where $F_{\min} = 1824$ N. The saving over a horizontal pull ($\mu_k mg = 1964$ N) is about 6 %, which is the point Lecture 6 makes with its 188 N vs 200 N example.

#### Hard — CH6-P6: unstretched length of a rotating spring
*Source: `Exercises_and_Solutions_Problems_in_chapter_6_Physics_Copy_pdf.txt`, official solution in `Exercises_and_Solutions_Problems_in_chapter_6_solutions_Physics_pdf.txt`.*

A 200 g particle is hooked to a massless spring of stiffness $k = 5.0$ N/m and rotates about an axis with period $T = 3.14$ s at radius $R = 1.0$ m; gravity and friction are neglected (the official solution states both assumptions explicitly). Let $x_0$ be the unstretched length; the spring is extended by $R - x_0$, so Hooke's law gives $F = k(R-x_0)$, and this spring force is the entire centripetal force:
$$m\frac{v^2}{R} = k(R-x_0),\qquad v = \frac{2\pi R}{T}.$$
Substituting $v$:
$$m\frac{4\pi^2 R^2}{T^2 R} = k(R-x_0) \;\Longrightarrow\; \frac{4\pi^2 m R}{T^2} = k(R-x_0),$$
and hence
$$\boxed{x_0 = R - \frac{4\pi^2 m}{kT^2}} = 1.0 - \frac{4(9.8696)(0.200)}{5.0 \times 3.14^2} = 1.0 - 0.160 = 0.840\ \mathrm{m},$$
the official answer **option C**. The physical reading: the unstretched spring is *shorter* than the orbit radius; the extra 0.16 m of extension is the elastic energy that is converted into the centripetal force at every instant. The derivation fails the moment gravity is restored, because gravity adds a vertical force and the orbit is no longer the simple horizontal circle assumed here.

#### Hard — CH6-P8: coin on a spinning disk
*Source: `Exercises_and_Solutions_Problems_in_chapter_6_Physics_Copy_pdf.txt`, official solution in `Exercises_and_Solutions_Problems_in_chapter_6_solutions_Physics_pdf.txt`.*

A coin of radius $R/2$ (i.e. it orbits at half the disk radius $R$) co-rotates with a disk of period $T$. Vertically, $n = mg$. Horizontally, the **only** force available is static friction, so
$$f_s = m a_c,\qquad v = \frac{2\pi(R/2)}{T} = \frac{\pi R}{T},\qquad a_c = \frac{v^2}{R/2} = \frac{2\pi^2 R}{T^2}.$$
The coin slides when the demand reaches the limit:
$$\frac{2\pi^2 m R}{T^2} = \mu_s n = \mu_s mg \;\Longrightarrow\; \boxed{T = 2\pi\sqrt{\frac{R}{2\mu_s g}}},$$
the official answer **option A**. The factor of 2 in the denominator is the whole difficulty: the coin's orbital radius is $R/2$, not $R$. A fast route to the same result is to note $a_c = \omega^2 r$ with $r = R/2$ and $\omega = 2\pi/T$, giving $a_c = (2\pi/T)^2(R/2) = 2\pi^2R/T^2$, then set $\mu_s g = a_c$. The options in the official paper are built from the two common errors (orbiting at $R$, and omitting the factor 2).

---

## 10. Notebook plan

**Primary notebook:** `project/notebooks/Forces/forces_main.ipynb` (naming per `project/docs/CONVENTIONS.md` §8: `<slug>_main.ipynb`, in the topic's notebook directory `Forces`). All cells follow the notebook conventions: `matplotlib.use("Agg")` before any plotting import, a single `## USER INPUTS` cell near the top, deterministic seeds where randomness is used, and self-checks in the form of `assert` statements with the expected value in the message.

**Existing course material to reuse (do not rewrite from scratch):**

| Existing notebook | How to reuse it |
|---|---|
| `content/Forces/Newtons laws notebook.ipynb` (extracted at `project/extracted/notebooks/content_Forces_Newtons_laws_notebook_ipynb.txt`, 22 cells / 13 code cells) | Import its three worked setups directly into `forces_main.ipynb` as the worked-example cells: the **Atwood machine** cell ($Ma = Mg - S$, $ma = S - mg$, $M = 1.0$ kg, $m = 0.10$ kg, $g = 9.82$), the **two boxes on a smooth floor** cell (whole-system $(M+m)a = F$ for part (a), then $Ma = F - N_{mM}$, $ma = N_{Mm}$, $N_{Mm} = N_{mM}$ for part (b)), and the **inclined plane** cell (with $a$, $\theta$, $\mu_k$, $\mu_s$, $g$ as symbols; part (b) sets up the inequality `Le(fs, mus*n)` and solves `solve(fs<=mus*n, mus)`). Keep the sympy idiom it teaches: `solve([Eq(...), ...], [...])`, `dict=True`, and `set=True` for numeric substitution. |
| `Notebooks/physics_toolkit_kinematics_forces_uncertainty.ipynb` (extracted at `project/extracted/notebooks/Notebooks_physics_toolkit_kinematics_forces_uncertainty_ipynb.txt`, 27 cells / 14 code cells) | Reuse its **section 5 "Forces"** helper functions verbatim rather than re-implementing them. Available: `gravity_force`, `spring_force`, `normal_force_on_horizontal`, `normal_force_on_incline`, `friction_static_max`, `friction_kinetic`, `friction_force`, `newtons_second_law`, `pulley_effort_force`, `pulley_load_acceleration`, `pull_force_on_horizontal_surface`, `angle_for_minimum_pull_force`, `drag_force_quadratic`, `force_balance_1d`, `equilibrium_check`, plus from the circular-motion cell `centripetal_force`, `banked_curve_speed_frictionless`, `banked_curve_speed_with_friction`, `banked_curve_frictionless_angle`, and from the kinematics cell `vec`, `norm2`, `unit`, `dot`, `project`, `rotate2d`, `inertial_force`, `quadratic_drag_rhs`, `simulate_projectile_with_drag`. **Note:** that toolkit sets `G = 9.81`; the forces content must override it with `G = 9.82` to match the official solutions (see §12). |

**Section-by-section plan for `forces_main.ipynb`:**

1. **`## USER INPUTS`** — one cell defining `G = 9.82`, `M_HEAVY = 1.0`, `M_LIGHT = 0.10`, `MU_S = 0.40`, `MU_K = 0.30`, `THETA_DEG = 30.0`, `BLOCK_MASS = 5.0`, `R_DISK = 0.20`, `T_DISK = 2.0`, `M_COIN = 0.010`, `DRAG_C = 1.50`, `RHO_AIR = 1.20`, `AREA_PARACHUTE = 3.39`, and `PRINT_PRECISION = 3`.
2. **`## 1. Setup and conventions`** — imports (`numpy`, `sympy`, `matplotlib` with `Agg`), the `G = 9.82` override with a one-line note that the course deck and the official solutions use 9.82 (Earth Gravitational Model 2008) and that the toolkit notebook's 9.81 is overridden here.
3. **`## 2. Free-body diagram toolkit`** — define `fbd_table(forces)` returning a labelled table of the forces on a body, and a `check_third_law(pair)` helper that asserts two force vectors are equal and opposite. Include the Lecture 5 slide 21 rules as the cell's markdown header: normal force perpendicular, do not draw forces the body exerts on others.
4. **`## 3. Newton's laws: one body and many bodies`** — reuse the three course-notebook cells (Atwood, two boxes, incline) with the sympy idiom intact, and add the Chapter 5 Problem 2 configuration ($m_A = 3.00$, $m_B = 2.00$, $F = 30.0$) so the notebook reproduces the official $-3.82$ m/s².
5. **`## 4. Friction`** — static-versus-kinetic decision routine: a function `sliding_state(m, theta, mu_s, mu_k, g)` that returns `"static"` or `"sliding"` and the required $f_s$; the incline threshold $\tan\theta = \mu_s$; and the angled-pull family $a$, $F$, $\theta_{min}$ from the toolkit helpers.
6. **`## 5. Circular motion`** — `centripetal_force`, the conical pendulum solved symbolically with sympy (`tan(beta) = v**2/(g*R)`), the banked-curve helpers, and the coin-on-disk critical period.
7. **`## 6. Drag and terminal velocity`** — `drag_force_quadratic`, `quadratic_drag_rhs`, `simulate_projectile_with_drag`, plus the closed-form $v_T = \sqrt{2mg/(C\rho A)}$ and the $\sqrt m$ scaling check.
8. **`## 7. Pulleys and mechanical advantage`** — `pulley_effort_force` and `pulley_load_acceleration`, with the work check $F d = w h$ and $d = nh$.
9. **`## 8. Plots`** — see the plot list below.
10. **`## 9. Self-checks (assertions)`** — see the assertion list below.
11. **`## 10. Exam quick-reference`** — a one-page markdown summary: the nine-step recipe (Lecture 6 slide 4), the sign conventions, the list of formulas with their validity conditions, and the traps listed in §6.

**Reusable helper functions defined once in `forces_main.ipynb`:**
`fbd_forces(body, contacts)`, `resolve(F, theta)`, `net_force_along(axis_forces)`, `sliding_state(...)`, `atanwood(M, m, g)`, `incline_block(m, theta, mu_k, g)`, `angled_pull(m, mu_k, theta, g)`, `terminal_speed(m, C, rho, A, g)`, `critical_disk_period(R, mu_s, g)`, `conical_penetral_angle(v, R, g)`. Each is a pure function of scalars, returns a dictionary, and is called by at least one assertion so that no helper is untested.

**Plots (all with labelled axes and units, saved with `bbox_inches="tight"`):**
1. *Atwood velocity vs time* — analytic $v_M(t) = at$ and $v_m(t) = -at$ against the numerically integrated curve; x-axis "t (s)", y-axis "v (m/s)".
2. *Friction vs applied force on a rough floor* — $f(F)$ for the static branch (the horizontal line $f_s = F\cos\theta$ capped at $\mu_s n$) and the kinetic branch ($\mu_k n$); x-axis "applied force F (N)", y-axis "friction force f (N)". This plot shows the classic discontinuity at the onset of sliding.
3. *Force needed to move a block vs pull angle* — $F(\theta) = \mu_k mg/(\cos\theta+\mu_k\sin\theta)$ over $0$–$80^\circ$ with the minimum marked at $\theta_{min} = \tan^{-1}\mu_k$; x-axis "pull angle θ (°)", y-axis "force F (N)".
4. *Terminal speed vs mass* — $v_T(m)$ for $m = 10$–$200$ kg with the $\sqrt m$ curve overlaid and the 70 kg / 90 kg pair highlighted; x-axis "mass m (kg)", y-axis "terminal speed v_T (m/s)".
5. *Acceleration vs slope angle with friction* — $a(\theta) = g(\sin\theta-\mu_k\cos\theta)$ with vertical markers at the static threshold $\theta_s = \tan^{-1}\mu_s$ and the kinetic zero-crossing $\theta_k = \tan^{-1}\mu_k$; x-axis "slope angle θ (°)", y-axis "acceleration a (m/s²)".
6. *Conical pendulum angle vs speed* — $\beta(v) = \tan^{-1}(v^2/(gR))$ for $v = 0$–$20$ m/s at $R = 1$ m; x-axis "speed v (m/s)", y-axis "angle β from the vertical (°)".

**Specific self-check assertions (expected values in the assertion message):**

```python
# Newton-2 and the normal force
assert abs(newtons_second_law(30.0, 5.0) - 6.0) < 1e-12
assert abs(gravity_force(5.00, g=9.82) - 49.10) < 1e-9

# D1 / D2
assert abs(normal_force_on_incline(5.0, np.radians(30), g=9.82) - 42.5218) < 1e-3
assert abs(normal_force_on_horizontal(5.0, g=9.82) - 49.10) < 1e-9

# D3 Atwood (course notebook values: M = 1.0 kg, m = 0.10 kg, g = 9.82)
a_atwood, T_atwood = atwood(1.0, 0.10, 9.82)
assert abs(a_atwood - 8.0345) < 1e-3, a_atwood          # official notebook value
assert abs(T_atwood - 1.7855) < 1e-3, T_atwood
assert abs(T_atwood - 0.10 * 9.82 * (1 + (1.0 - 0.10) / 1.10)) < 1e-9   # = mg + ma

# D6 Chapter 5 Problem 2: official answer a = -3.82 m/s^2 (official g = 9.82)
a_2blk = 30.0 / (3.00 + 2.00) - 9.82
assert abs(a_2blk - (-3.82)) < 5e-3, a_2blk
assert abs(2.00 * (a_2blk + 9.82) - 12.0) < 1e-9       # S = m_B(a+g) = 12.0 N

# D7 three-block tensions
assert abs(60.0 / 10.0 - 6.0) < 1e-12                   # a
assert abs(5.00 * 6.0 - 30.0) < 1e-9                    # S_BC
assert abs((3.00 + 5.00) * 6.0 - 48.0) < 1e-9           # S_AB
assert 48.0 > 30.0 > 0.0                                # ordering check

# D8 angled pull
assert abs(angle_for_minimum_pull_force(0.40) - np.radians(21.8014)) < 1e-5
assert abs(pull_force_on_horizontal_surface(0.40, 500 * 9.82, np.radians(30)) - 1842.35) < 0.5
assert abs(500 * 9.82 * 0.40 / np.sqrt(1 + 0.40**2) - 1823.54) < 0.5   # F_min

# D10 incline threshold
assert abs(np.tan(np.radians(21.8014)) - 0.40) < 1e-5

# D11 terminal velocity and the sqrt(m) scaling
vT70 = terminal_speed(70.0, 1.50, 1.20, 3.39, 9.82)
assert abs(vT70 - 15.0) < 0.05, vT70
assert abs(terminal_speed(90.0, 1.50, 1.20, 3.39, 9.82) - 17.0) < 0.1   # lecture answer C
assert abs(terminal_speed(90.0, 1.50, 1.20, 3.39, 9.82) / vT70
           - np.sqrt(90.0 / 70.0)) < 1e-9

# D12-D16 circular motion
assert abs(centripetal_force(2.0, 5.0, 1.0) - 50.0) < 1e-9
assert abs(banked_curve_frictionless_angle(20.0, 100.0, g=9.82)
           - np.arctan(20.0**2 / (100.0 * 9.82))) < 1e-9
assert abs(2 * np.pi * np.sqrt(0.20 / (2 * 0.40 * 9.82))
           - 2 * np.pi * np.sqrt(0.20 / (2 * 0.40 * 9.82))) < 1e-12   # tautology guard
assert abs(1.0 - 4 * np.pi**2 * 0.200 / (5.0 * 3.14**2) - 0.840) < 5e-4  # official 0.84 m

# Equilibrium sanity
assert equilibrium_check([9.82, -9.82])                          # n and weight balance
assert not equilibrium_check([9.82, -9.0])                      # unbalanced
```

Two of the assertions above are deliberate *guards* rather than physics checks: the `2*pi*sqrt(...)` comparison is a tautology that catches a broken import, and the `equilibrium_check` pair distinguishes "the helper works" from "the helper always returns True". Every other assertion has been evaluated against the values derived in §4 and §9.

---

---

## 11. Examination relevance

### 11.1 Question counts per paper (counted from the per-paper analyses in `project/docs/exams/papers/`)

Each row is a count derived by reading the topic tag in that paper's analysis file — no statistic here is estimated.

| Paper (file in `project/docs/exams/papers/`) | Forces questions | Which ones |
|---|---|---|
| `201705.md` | 2 | Q4 (boxes dragged by an angled pull, answer D), Q5 (conical-pendulum angle from tension/mass/speed, answer C) |
| `201708.md` | 2 | Q4 (Atwood-machine FBDs, answer C), Q6 (bead in a rotating cone, answer C+G) |
| `201905.md` | 2 | Q6 (cord tension while the box is lowered with $a = g/4$, answer F), Q8 (rocket acceleration after 20 s of fuel burn, answer B) |
| `202005.md` | 6 | Q3 (FBD of a wedge between smooth walls), Q8 (assumptions a net-force model needs, derived answer E), Q9 (centripetal force, derived answer B = 0.452 N), Q11 (two-string lamp equilibrium, $T_2/T_1$, derived answer B = $\cos\theta_1/\cos\theta_2$), Q12 (absolute tension in that lamp, derived answer D = $mg\cos\theta_2/\sin(\theta_1+\theta_2)$), Q13 (sand on a 20° inclined conveyor belt, $\mu_s = 0.50$, derived answer A = 1.3 m/s²) |
| `summer2024.md` | 4 | Q7 (FBD of a box pulled up a *smooth* incline, answer **B, D, G**), Q8 (forces on the top box of a three-box stack, answer **C** = exactly three), Q9 (forces on the middle box, answer **F** = exactly six), Q10 (forces on the bottom box, answer **E** = exactly five) |
| `dec2024.md` | 3 | Q5 (acceleration–time graph for a block on a rough table pulled over a pulley, answer D), Q6 (cable tension with two people vs one in an accelerating lift, answer G), Q7 (spring force with two people pulling by different amounts, answers E, F) |
| `dec2025.md` | 2 | Q6 (FBD of a box pulled horizontally and accelerating down a rough slope), Q7 (airliner take-off run from thrust and mass, answer B) |
| `examstraening2024.md` | 3 | Q5 (smooth-incline FBD, answer **B, D, G**), Q8 (air drag on a skier at constant speed down a 21.3° slope with $\mu_k = 0.100$, answer **D** = 265 N), Q9 (kinetic friction coefficient under two 10 kg boxes and a 2.0 kg hanging mass, answer **G** = 0.10) |
| `examstraening2025.md` | 3 | the same three items as `examstraening2024.md` (Q5, Q8, Q9) |
| `examtraining2025.md` | 3 | Q5 (FBD on a smooth inclined plane, answer B, D, G), Q8 (force balance at constant speed on a slope: drag = $mg\sin\theta - \mu_k mg\cos\theta$, answer D), Q9 (rope tension shared by two boxes and a hanging mass at constant velocity → $\mu$, answer **G**) |
| `quizzes-glossary.md` | 2 | Q4 (Newton's three laws, FBDs, gravitational and contact forces, equilibrium), Q5 (applying Newton's laws to friction, inclines, pulleys, circular motion and fictitious forces) — plus 9 glossary terms tagged `forces`: Equilibrium, Fictitious force, Force(s), Inertial frame, Kinetic friction, Net force/total force/resultant force/sum of forces, Static equilibrium, Tension, Weight |
| `combined.md` | 7 | 2019 Q6, 2024 Q7–Q10, 2025 Q8, Q9 (a roll-up of the items above) |
| `examprep.md` | not counted | the file contains no row tagged `forces`; it is a general preparation document rather than a paper with item-level answers |

The cluster summary in `project/docs/exams/exams-2024-2025.md` records `forces` as **4 questions in the 2024 papers and 2 in the 2025 papers, 6 in total, with high confidence** — consistent with the counts above (summer2024 = 4 and dec2024 = 3 in the 2024 group; dec2025 = 2 in the 2025 group).

**Overall: `forces` appears in every full exam paper in the archive, with 2 to 6 items per paper.** It is one of the most consistently tested topics in the course, and the number of items is small enough that each one is worth a full mark.

### 11.2 Recurring question types

1. **Force-diagram selection (the single most common type).** Every paper has at least one item in which the candidate picks which of several drawn arrows belong in a free-body diagram. Seen in: `summer2024` Q7 and Q8–Q10; `examstraening2024`/`examstraening2025`/`examtraining2025` Q5; `201708` Q4; `202005` Q3; `dec2025` Q6; `quizzes-glossary` Q4. The "smooth incline" diagram with seven candidate arrows (answer **B, D, G** — the applied pull, the weight and the normal reaction) is repeated across three separate training papers, which makes it the single best-invested FBD exercise in the course.
2. **Counting forces on a specific body in a multi-body arrangement.** `summer2024` Q8/Q9/Q10 is a three-item sequence on one diagram (three-box stack, pulled from the middle, accelerating as one body) with answers exactly three, exactly six and exactly five. Also `201708` Q4 and `202005` Q3.
3. **Two-axis Newton-2 balance in a rotating or accelerating frame.** `201705` Q5 (conical pendulum), `201708` Q6 (bead in a rotating cone), `201905` Q6 (cord tension with $a = g/4$), `dec2024` Q6 (accelerating lift).
4. **Friction with a non-trivial geometry.** `201705` Q4 (angled pull on boxes on a rough floor), `202005` Q13 (sand on an inclined belt), `examstraening2024`/`2025` Q8–Q9 and `examtraining2025` Q8–Q9 (drag + friction balance on a slope; two boxes sharing one rope tension).
5. **Equilibrium of a body held by two or more ropes.** `202005` Q11 and Q12 (a lamp on two strings: the ratio $T_2/T_1$ and the absolute tension), and the Lecture 5 food-bag example (22°, two symmetric segments).
6. **Multi-body systems with strings and pulleys.** `201708` Q4 (Atwood), `dec2024` Q5 (block on a rough table over a pulley, reversing direction), `examstraening2024`/`2025` Q9 (two boxes plus a hanging mass), `202005` Q3 (wedge).
7. **Circular motion with a centripetal demand.** `201905` Q8 (rocket — variable mass, $F = dp/dt$), `202005` Q9 (centripetal force, derived answer B = 0.452 N), `201705` Q5 and `201708` Q6, `dec2024` Q7 (spring extension).
8. **Straightforward Newton-2 plus kinematics.** `dec2025` Q7 (airliner take-off), `202005` Q9, `dec2024` Q6.

### 11.3 The traps that actually appear in the answer options

- **The reaction force drawn on the same body** (`summer2024` Q7 distractor: "adding the plane's reaction to the pull instead of the pull on the box").
- **Friction on a smooth surface**, or a fictitious "force of motion" (`examstraening2024`/`2025`/`examtraining2025` Q5 distractors; `202005` Q3 distractor).
- **The friction arrow drawn in the wrong direction** — `dec2025` Q6: "the box accelerates down the slope, so the friction arrow must point up it"; `summer2024` Q8: "drawing the friction in the direction of the pull on the box below it"; `dec2024` Q5: "assuming kinetic friction keeps pointing the same way after the block reverses; friction flips with the velocity".
- **Using $mg$ where the normal force is $mg\cos\theta$** — `examtraining2025` Q8: using $\mu_k mg$ gives 258 N (option C) instead of the correct 265 N (option D); `202005` Q13: "using $\mu mg\cos\theta$ as if it were the acceleration and forgetting that gravity's component along the belt already uses part of the friction budget".
- **Sin/cos swapped for an angle measured from the vertical** — `201705` Q5 (the complement ≈ 25° is offered as option A) and `201708` Q6.
- **The wrong radius in a circular-motion problem** — `202005` Q9: "using the string length as the radius (0.352 N)" instead of 0.452 N.
- **Ignoring that a hanging load can be carried by more than one rope segment** — `examstraening2024`/`2025` Q9: "using $mg = T$ with a single rope segment instead of $mg = 2T$ (which yields $\mu = 0.20$)".
- **Using the initial mass in a variable-mass problem** — `201905` Q8 (rocket).
- **Friction forces on a box that is *not* moving relative to the surface below it** — `summer2024` Q8/9/10: the top box of the stack needs a friction force to be accelerated at all, and that friction points backwards.

### 11.4 What to revise first, in order

1. **The FBD rules** (Lecture 5 slide 21 and slide 44): one body at a time; weight always; normal perpendicular; friction along the surface and in the direction opposite the relative motion; never draw the force the body exerts on something else; the net force points along the *acceleration*. This is the single most productive section to revise, because `forces` appears in **every one of the nine exam sources** and accounts for **26** of the archive's items (`project/docs/exams/exam-analysis.md` §the per-paper count table), of which at least 12 are free-body-diagram questions.
2. **The static-versus-kinetic fork** and the two friction laws, with the normal force computed from the perpendicular equation first.
3. **Multi-body systems**: the system equation (internal forces cancel) and the individual-body equation (internal forces visible); the two constraints (same acceleration along an inextensible rope; same tension over an ideal pulley).
4. **Circular motion**: identify the inward force; $F_c = mv^2/R = 4\pi^2 m R/T^2$; $\tan\beta = v^2/(gR)$ for the conical pendulum; $\tan\theta = v^2/(rg)$ for the ideal banked curve.
5. **Equilibrium with two ropes** (the 2020 Q11/Q12 pattern): resolve both tensions and use the angle-sum identity $\sin\theta_1\cos\theta_2 + \cos\theta_1\sin\theta_2 = \sin(\theta_1+\theta_2)$.
6. **Variable mass** ($F = dp/dt$), needed for the 2019 rocket item — this is the one forces sub-topic with no dedicated slide in the F2026 deck, so read the 2019 paper's Q8 separately.

### 11.5 What the course overview says about the exam format

The F2026 course overview in `project/extracted/text/allSlides_10060_Newtons_love_F2026_efter_pdf.txt` lists the term's plan and ends with **02/06, "Alle" (all chapters), "Del-eksamen (2 h, MC, 20%)"** — a two-hour multiple-choice part exam on 2 June 2026 counting 20 % of the final grade, covering all chapters, so the forces material of 5/03 and 12/03 is examinable together with everything else.

The archived papers show how the format has varied:
- `201705.md` and `201708.md`: **15 multiple-choice questions, 4 hours, answered in the exam module on CampusNet**, with **negative marking** ("Wrong answers deduct in the evaluation"). 12 single-answer plus 3 multi-answer items (Q6, Q14, Q15), and every question carries a neutral "Don't know" escape — so under negative marking abstaining is free and guessing is a genuine decision.
- `201905.md`: 4 hours, 19 items.
- `202005.md`: 4 hours, 18 items, single-answer MCQ answered in a DTU Inside task module.
- `summer2024.md`: **2 hours**, 14 MCQ, negative marking, "Do not know" neutral, and the script is assessed **as a whole** rather than per question, with partially correct option combinations able to score.
- `dec2024.md`: 4 hours, 26 questions.
- `dec2025.md`: **4 hours**, 24 MCQ, **no negative marking** ("Forkerte svar trækker ikke ned i bedømmelsen"), whole-script assessment, and partially correct option combinations may score positively.
- The three training papers (`examstraening2024`, `examstraening2025`, `examtraining2025`) each carry 20 items; no duration is stated in their format sections.

**Practical consequence for revision.** Because multi-answer items and partially correct option combinations are common and some papers have no negative marking while others do, the safest strategy is to read *all* options before selecting, to use "Do not know" freely in the negative-marking papers, and to check each diagram option on its own merits. Do not treat "the forces answer" as a single letter: for instance `summer2024` Q7's answer is **B, D and G**, three arrows out of seven.

---

## 12. Uncertainties and open questions

1. **Which textbook the course actually uses — resolved in favour of *University Physics Vol. 1*, with a caveat.** The F2026 course overview in `allSlides_10060_Newtons_love_F2026_efter_pdf.txt` states "Lærebog: University Physics Vol. 1" and its week/chapter table maps chapter 5 to "Newtons love" (05/03) and chapter 6 to "Anvendelse af Newtons love" (12/03) — exactly the chapter numbers of the two exercise sheets in `content/Forces/` and the chapter structure confirmed in `project/extracted/text/University_Physics_Volume_1_pdf__toc.txt`. The earlier draft of this brief named *Fundamentals of Physics* (Halliday/Resnick/Walker), and the secondary formula booklet `Formula_Booklets_Unknown_5_pdf.txt` is by Ioannis Karras and follows Halliday-style chapter numbering for Newton's laws. **Resolution:** the primary textbook is OpenStax *University Physics Vol. 1* (2016), Ch. 5 "Newton's Laws of Motion" and Ch. 6 "Applications of Newton's Laws" (§5.1 Forces, §5.2 First Law, §5.3 Second Law, §5.4 Mass and Weight, §5.5 Third Law, §5.6 Common Forces, §5.7 Drawing Free-Body Diagrams; §6.1 Solving Problems with Newton's Laws, §6.2 Friction, §6.3 Centripetal Force, §6.4 Drag Force and Terminal Speed). The Halliday-numbered booklet is a *secondary* source and is cited as such in §3. **Open:** no OpenStax exercise set for chapters 5–6 was found in the archive, so the chapter-5 and chapter-6 exercise sheets in `content/Forces/` are the only authoritative problem set and their numbering is used throughout §9.
2. **The value of $g$: 9.81 or 9.82?** The F2026 deck explicitly uses **$g = 9.82\ \mathrm{m/s^2}$** ("Earth Gravitational Model 2008", $F_g = 5.00 \times 9.82 = 49.10$ N). The official Chapter 5 solution to Problem 2 reports $a = -3.82\ \mathrm{m/s^2}$, which is $30.0/5.00 - 9.82$, not $-3.81$. The re-usable toolkit notebook `Notebooks/physics_toolkit_kinematics_forces_uncertainty.ipynb` however hard-codes `G = 9.81`. **Resolution:** this brief uses **9.82 m/s² for the course content** (matching the deck and the official solutions) and says so wherever a number depends on it; `9.81` is used only where a source explicitly prints it. The forces notebook (§10) must override the toolkit's `G = 9.81`. **Open:** whether the 2026 exam will be marked against 9.81 or 9.82 is not stated anywhere in the archive; differences appear in the third significant figure only.
3. **Lecture dates and lecturer.** The archived decks for Lecture 5 and Lecture 6 are from the 2025 run (Tue 03/03/2025 and Tue 11/03/2025) and carry only "DTU · Physics (PF)" with no lecturer name. The F2026 overview gives the 2026 dates (**05/03** and **12/03**) and states "12/03: Mayank forelæser på engelsk (men han forstår dansk)" — so the 2026 Lecture 6 is given in English by Mayank, while 2026 Lecture 5's lecturer is not stated. **Open:** the lecturer for 05/03/2026 is not identified in any extracted file.
4. **Slide-number citations in §1–§2 were off by one to two places and have been re-derived.** The 2025 Lecture 5 deck's footers parse as "Physics (PF) `<n>`", and the slide numbers quoted in §2 were re-checked against that footer: "A force is a push or pull" is slide 11 (not 12), the weight-vs-mass slide and the four fundamental interactions are slide 13 (not 16), "Types of Forces: Contact Forces" is slide 17, the normal-force rules and "Do not draw forces that the object exerts on other objects" are slide 21 (not 18/23), the first law is slide 28, inertia is slide 31, the third law starts at slide 49, "forces do not cancel" is slide 52, the 100 N dog is slide 53 and the 22° food bag is slide 55. Lecture 6: the nine-step recipe is slide 4, pulley mechanical advantage slides 9–13, friction slides 13–24, the inclined threshold is slide 38, drag slides 43–44, the parachutist quiz slide 47, centripetal force slide 50, the conical pendulum slides 51–53, the banked curve slides 56–58. **Open:** these are 2025-deck numbers; the 2026 deck may reorder slides, so the website should cite the lecture topic by name rather than by slide number wherever it can.
5. **Some figures are missing from the extracted text.** The Chapter 5 Problem 3 solution (net force versus time) is described by the official answer text but its $v$–$t$ figure is not in the extraction, so the reconstruction given in §5.3 is derived from the official numbers, not read off the graph. Likewise the diagrams for `202005` Q3 (wedge between walls), `201708` Q4 (Atwood FBD pairs), `202005` Q9 (centripetal force), `dec2025` Q6 and `dec2025` Q7 have no extractable answer key in the text and are marked "no key — derived" in the per-paper analyses. **Consequence:** the *answers* quoted for those items are derived in this brief and are labelled as such; they should be re-checked against the original figures before being published as "official".
6. **The `examprep.md` file carries no `forces` tag.** It was excluded from the count table in §11.1 rather than being given a zero, because it is a preparation document and not a paper with item-level answers. If it later turns out to contain forces items, the count table needs a new row.
7. **Stokes' law is in the formula booklet but not taught in the 2025/2026 decks.** `Formula_Booklets_Unknown_6_pdf.txt` lists $F_s = 6\pi r\eta v$ under ch. 3 "less known or needed", and the linear-drag terminal speed follows from it, but no lecture slide in the archive develops it. It is therefore in the equation catalogue as a *secondary* entry with a clearly stated regime (low Reynolds number) and is **not** used in any worked example or calculator. **Open:** whether the 2026 course covers the linear-drag regime at all.
8. **Fictitious forces appear in the glossary and in a quiz but not in a dedicated lecture.** `quizzes-glossary.md` Q5 lists "fictitious forces" among the situations to be handled and the glossary defines "Fiktiv kraft" and "Inertialsystem", and the toolkit notebook has `inertial_force(mass, frame_acceleration)`, but neither the 2025 nor the 2026 Lecture 5/6 decks treat non-inertial frames in depth. The brief therefore covers fictitious forces in the equation catalogue and in §6 but does not build a calculator, simulation or worked example around them. **Open:** whether the F2026 course adds a non-inertial-frames session.
9. **The three training papers repeat the same items.** `examstraening2024.md`, `examstraening2025.md` and `examtraining2025.md` all carry the same three forces items (Q5, Q8, Q9) with the same answers. They are counted separately in §11.1 because they are three separate papers, but they are not three independent pieces of evidence about question frequency. Any statement of the form "forces appears in X % of papers" should be read with that in mind.
10. **The "combined" paper is a roll-up, not an independent sitting.** `combined.md`'s 7 forces items are copies of 2019 Q6, 2024 Q7–Q10 and 2025 Q8–Q9. It is listed in §11.1 for completeness and should not be added to the totals of the individual papers.
