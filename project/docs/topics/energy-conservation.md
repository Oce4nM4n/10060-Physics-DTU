# Energy Conservation - Topic Brief

| Field | Value |
|---|---|
| **Slug** | `energy-conservation` |
| **Title** | Energy Conservation |
| **Notebook directory** | `Energy Conservation` |
| **Website directory** | `project/web/topics/energy-conservation/` |
| **Priority** | MEDIUM (block: Mechanics; topic #8 of 21 in the curriculum map) |
| **Lectures** | **Lecture 9 — "Potentiel energi og energibevarelse" / "Kapitel 8 Energibevarelse"**, Wed **8 April 2026**, DTU Fysik, Fysik PG 10060 Forårs-forelæsning #9 — lecturer **Anders Henry Nielsen**, Seniorforsker, DTU Fysik (`allSlides_Lecture_9_energibevarelse_Copy_pdf.txt`). A parallel English deck **"Conservation of Energy"**, **7 April 2026**, DTU Physics, is presented by **Luise Theil Kuhn**, **Mayank Jain** and **Juan Maria Garcia Lastra** (`content_Energy_consv_Energy_Conservation_Copy_pdf.txt`). Prior/adjacent: Lecture 8 *Arbejde og Energi* (25/3, Kap. 7); Lecture 10 *Stød og Impulsbevarelse* (15/4, Kap. 9); Lecture 13 *Energitema 1* (6/5) is the follow-up that reuses this material for the sustainability theme (`allSlides_10060_F2024_Lecture13_Sustainability_with_notes_pdf.txt`, F2024 edition). |
| **Textbook chapters** | **Chapter 8** of *Fundamentals of Physics* (Halliday/Resnick/Walker) — the course exercise sheet is literally "Chapter 8 - Problems"; §4 of the same text (work, kinetic energy) is the prerequisite and is covered by `work-and-energy`. |
| **Formula-booklet chapter** | **Chapter 4 "Work and energy"** of `Notebooks/FormulaBooklet.pdf` (`Notebooks_FormulaBooklet_pdf.txt`, lines 278–320): work along a path, work by gravity and by a 1-D spring, work–energy theorem, \(K=\tfrac12mv^2\), \(E_{\text{pot,g}}=mgh\), \(E_{\text{pot,s}}=\tfrac12kx^2\), \(E_{\text{mech}}=E_{\text{kin}}+E_{\text{pot}}\), and the 2-D conservative-force test \((\partial F_y/\partial x)=(\partial F_x/\partial y)\). |
| **Block** | Mechanics (spring half of the course) |
| **Prerequisites** | `work-and-energy` (work, power, work–energy theorem), `potential-energy` (conservative forces, \(U\)), `kinematics-1d`/`kinematics-2d` (projectile motion, uniform acceleration), `forces` (Newton-2 in the radial direction, \(N=mg\), friction laws), `uncertainties` (propagation for derived quantities) |
| **Leads to** | `collisions` (elastic vs inelastic = is mechanical energy conserved?), `rotation` (\(E_{\text{rot}}=\tfrac12 I\omega^2\) is the same book-keeping with a different kinetic term), `harmonic-motion` (energy picture of SHM), `gravitation` (potential energy of a two-body system), `sustainability-flywheels` (energy storage as kinetic energy), `thermodynamics` (internal energy, first law) |
| **Source files (the ones read)** | `project/extracted/text/allSlides_Lecture_9_energibevarelse_Copy_pdf.txt`; `project/extracted/text/content_Energy_consv_Energy_Conservation_Copy_pdf.txt`; `project/extracted/text/Exercises_and_Solutions_Problems_in_chapter_8_Physics_pdf.txt`; `project/extracted/text/Exercises_and_Solutions_Problems_in_chapter_8_solutions_Physics_pdf.txt`; `project/extracted/text/Notebooks_FormulaBooklet_pdf.txt`; `project/extracted/text/allSlides_10060_F2024_Lecture13_Sustainability_with_notes_pdf.txt`; plus exam papers `Exams_201705_English_Exam_pdf.txt`, `Exams_201708_English_Exam_pdf.txt`, `Exams_201905_English_Exam_pdf.txt`, `Exams_202005_English_Exam_pdf.txt`, `Exams_Exam_Physics_PF_Summer_2024_pdf.txt`, `Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt`, `..._202412_Exam_pdf.txt`, `..._Exam_training_Physics_PF_10060_2025_Copy_pdf.txt`; and `project/extracted/notebooks/content_Work_and_Energy_Work_and_Energy_ipynb.txt` |

---

## 1. Topic identity and scope

**What the topic is.** Energy conservation is the *book-keeping law* of mechanics. Where `work-and-energy` teaches how to compute the work done by a force and the kinetic energy it produces, this topic takes the next step: it introduces the *potential energy* function that belongs to a **conservative** force, shows that the work done by such a force depends only on the endpoints and not on the path, and therefore that a quantity \(K+U\) is constant along the motion. It then shows what to do when the forces in play are **not** all conservative (friction, air resistance): the mechanical energy \(K+U\) is not conserved, but the *total* energy still is, and the missing part appears as internal (thermal) energy \(E_{\text{int}}\).

**Why it exists in the course.** The Danish Lecture 9 deck opens with a course overview (slide 2) that places this at *Lektion 9: Energibevarelse (8/4, Kap. 8)*, immediately after Lecture 8 (Arbejde og Energi, Kap. 7) and immediately before Lecture 10 (Stød og Impulsbevarelse, Kap. 9). The pair *Energy Conservation → Collisions* is the reason the topic exists: conservation of momentum is the model of a **collisional** energy/impulse balance, and conservation of energy is the model of the **smooth** one, so students must learn to tell the two apart (elastic = both conserved; inelastic = momentum only). The lecture's own "Dagens Menu" (slide 2) is the topic's agenda: *Konservative kræfter → Mekanisk energi → Potential energi (Gravitation, Fjeder) → Ikke-konservative kræfter → Energibevarelse*.

The English deck states the thesis in one line (slide 4): *"Energy isn't created or destroyed; it's just shuffled around from one form to another."* and lists the forms the course cares about — kinetic, elastic, thermal, chemical, electric, nuclear — with the remark *"Consistent with the idea of a 'closed system'"*. Lecture 9 slide 7 then repeats the list with the formulas the course expects students to know: kinetic \(\tfrac12mv^2\), gravitational \(mgh\), electric \(I^2R\Delta t\), internal \(c_vNT\), nuclear \(mc^2\), radiation \(\hbar\omega\) — and closes slide 8 with the operational definition of energy that the exam wants: *"Energien er bevaret. Men hvad er energi? Evnen til at udføre arbejde"* — energy is **the capacity to do work**.

**The method the course teaches.** One single sentence covers almost every problem in this topic. Lecture 9 slide 24 states the extended energy theorem:

$$K_1 + U_1 + E_{\text{int}} = K_2 + U_2$$

with \(U\) the *total* potential energy belonging to **all** conservative forces, and \(E_{\text{int}}\) the work done by **all** non-conservative forces along the chosen path. Slide 18 then adds the crucial caveat: *"NB: Kun konservative kræfter"* — the plain mechanical-energy statement \(\Delta K+\Delta U=0\) holds **only** for conservative forces.

**What is NOT covered here (scope boundary for the website agent).**

- **Collisions and momentum** — `collisions`. This topic supplies the energy criterion (elastic vs inelastic) but does not develop impulse or momentum conservation.
- **Rotational energy** \(\tfrac12 I\omega^2\), torque, and angular momentum — `rotation`. Rotational kinetic energy appears here only as a *contrast* in the exam relevance discussion.
- **Power** \(P=\Delta W/\Delta t\) — `work-and-energy` (formula booklet ch. 5).
- **The first law of thermodynamics**, internal energy of an ideal gas, heat and entropy — `thermodynamics`. Here \(E_{\text{int}}\) is a single scalar bookkeeping term for the work of friction, nothing more.
- **Electric and nuclear energy** as physical realities — `electric-potential-currents`, `electromagnetic-induction`. The formulas \(I^2R\Delta t\), \(\hbar\omega\), \(mc^2\) appear on Lecture 9 slide 7 only as a list of "other forms"; they are not examinable content of this topic.
- **Gravitational potential energy of a two-body system** \(-GMm/r\) and orbital mechanics — `gravitation`.
- **Flywheel design and energy-density limits** — `sustainability-flywheels` (Lecture 13). The energy-storage idea is introduced here as motivation; the engineering is not.
- **Uncertainty propagation** mechanics — `uncertainties`. Only the "which input dominates" comparison is used, in exam questions.

**Notation used throughout.** \(E\) total energy (J), \(K\) kinetic energy (J), \(U\) potential energy (J), \(E_{\text{int}}\) internal/thermal energy gained by non-conservative work (J), \(W\) work (J), \(W_{\text{nc}}\) work of the non-conservative forces (J), \(m\) mass (kg), \(g\) gravitational field strength (\(\mathrm{m\,s^{-2}}\)), \(h\) height (m), \(x\) spring extension / horizontal coordinate (m), \(k\) spring constant (\(\mathrm{N\,m^{-1}}\)), \(F\) force (N), \(v\) speed (\(\mathrm{m\,s^{-1}}\)), \(f_k\) kinetic friction force (N), \(\mu_k\) kinetic coefficient of friction (dimensionless), \(N\) normal force (N), \(T\) string tension (N), \(\theta\) angle (rad), \(R\) radius (m), \(L\) length (m).

**Source-of-truth rule.** Every numerical result quoted in this brief was checked against the official solutions file `Exercises_and_Solutions_Problems_in_chapter_8_solutions_Physics_pdf.txt`. Where a source states its own \(g\), that value is used and named. The course default is \(g = 9.81\,\mathrm{m/s^2}\) (CONVENTIONS §3); the bungee-jump example in the English deck explicitly uses \(g = 9.82\,\mathrm{m/s^2}\).

---

## 2. Concepts

### 2.1 Conservative and non-conservative forces

**Principle.** A force is **conservative** if the work it does around *any closed path* is zero. Lecture 9 slide 9 gives the definition verbatim (Danish): *"En konservativ kraft, er enhver kraft, for hvilken arbejdet \(W\) langs enhver lukket vej ('path') er lig nul. Kræfter, som ikke opfylder dette, kaldes for ikke-konservative kræfter."* The English deck slide 20 phrases it as: *"A conservative force is one in which the work is reversible (i.e. there are no losses), and it is a difference between initial and final states of a potential energy function (i.e. it's independent of the path taken)."*

Two equivalent consequences follow, and both are used in the lecture:

1. **Path independence.** The work of a conservative force between two points \(A\) and \(B\) is the same for *every* route (Lecture 9 slide 12: *"Alle ruter fra A til B giver det samme arbejde"*).
2. **Reversibility.** Because the work can be stored and given back, a conservative force can convert *potential* energy into *kinetic* energy and back (slides 10–11: gravity going up, gravity going down; friction doing neither).

Gravity is conservative; friction is not (slides 10–11, English deck slide 20: *"Gravity is a conservative force, but friction is nonconservative"*).

**Governing equations.**

$$\oint_C \vec F\cdot d\vec r = 0 \qquad \textbf{FUNDAMENTAL LAW (definition of a conservative force)}$$

$$\left(\frac{\partial F_y}{\partial x}\right)=\left(\frac{\partial F_x}{\partial y}\right) \qquad \textbf{MATHEMATICAL IDENTITY (2-D conservative-force test, formula booklet ch.\ 4)}$$

**Definitions.**
- \(\oint_C \vec F\cdot d\vec r\) — line integral of the force around the closed curve \(C\); SI unit J; dimension \(ML^2T^{-2}\). Zero for conservative forces.
- \(F_x, F_y\) — Cartesian components of a force field \(\vec F(x,y)\); N; \(MLT^{-2}\).
- The partial-derivative test is valid only in a region where \(\vec F\) is differentiable and singly valued; it is a *sufficient* but not necessary criterion in general (a field can have a non-zero curl yet be conservative if the region is multiply connected — the classic exception is the magnetic force, which is excluded from energy arguments anyway).

**Assumptions and validity.** The force must depend only on position (not on time, not on velocity) for a global potential to exist; a velocity-dependent force such as drag is non-conservative. The closed-path test must be applied on paths that stay inside one connected region. Gravity's near-surface approximation \(F_y=-mg\) is constant-field, so the closed-path integral vanishes trivially.

**Common misconception.** *"Gravity is conservative because it always points down."* Constancy of direction is irrelevant; what matters is that the **work around a closed loop is zero**, which holds because the gravitational force is a function of position only and the path integral reduces to a difference of \(mgh\).

**Exam note.** The course's recurring trap is the converse: a force that *looks* like it should be conservative but is not, because the work depends on the path. The May-2023 exam problem reproduced in the English deck (slide 14) is exactly this: a glass slides along a counter with kinetic friction and stops; when the coefficient of friction is halved, **how far does it go now?** A student who thinks "friction is a force, forces are conservative if position-dependent" will get the wrong answer. The correct reasoning is \(W_f=-\mu_k mg\,x\) and \(\tfrac12mv^2=\mu_k mg\,x\), so \(x\propto 1/\mu_k\) — halving \(\mu_k\) **doubles** the distance. Also note the 2025 Danish/English exam (2 June 2025) Q9 asks the inverse question directly for a curling stone: *"Hvad er den kinematiske friktionskoefficient mellem sten og is?"* — the same energy equation with \(\mu_k\) as the unknown.

### 2.2 Potential energy and its relation to force

**Principle.** Potential energy is the *stored* form of the work done by a conservative force. English deck slide 21 gives the definition chain: because the work of a conservative force equals a difference of a state function, \(\Delta U = -\Delta W = -F\Delta x\), and in the limit of small changes

$$F = -\frac{dU}{dx}, \qquad U = -\int F\,dx$$

(Lecture 9 slides 15 and 21 both show \(F = -\dfrac{dU}{dx}\).) The **minus sign** is not cosmetic: the English deck slide 13 explains it as *"En konservativ kraft udfører negativt arbejde (ligesom gravitationskraften når et objekt løftes). Den opsamlede potentielle energi skal være positiv, derfor −"*. A conservative force *opposes* motion towards higher potential energy, so raising an object stores positive energy.

**Governing equations.**

$$\Delta U = -W_{\text{cons}} = -\int_{x_1}^{x_2} F(x)\,dx \qquad \textbf{DERIVED FORMULA UNDER ASSUMPTIONS (1-D, conservative force)}$$

$$F(x) = -\frac{dU}{dx} \qquad \textbf{DERIVED FORMULA UNDER ASSUMPTIONS (1-D)}$$

$$F = -\frac{dU}{dr}\quad\text{along the direction of motion} \qquad \textbf{DERIVED FORMULA UNDER ASSUMPTIONS}$$

$$\vec F = -\nabla U \qquad \textbf{DERIVED FORMULA UNDER ASSUMPTIONS (3-D, conservative field)}$$

**Definitions.**
- \(U(x)\) — potential energy associated with the conservative force field; J; dimension \(ML^2T^{-2}\). It is defined **only up to an additive constant**: shifting the zero of \(U\) changes every value but no physics.
- \(F(x)\) — the conservative force in 1-D; N; \(MLT^{-2}\).
- \(dU/dx\) — slope of the potential-energy curve; units J/m = N; dimension \(MLT^{-2}\).

**Assumptions and validity.** Only valid for conservative forces; a single-valued \(U(x)\) does not exist for friction. The 1-D form \(F=-dU/dx\) generalises to \(\vec F = -\nabla U\) in 3-D. Potential energies belonging to *different* conservative forces are additive: Lecture 9 slide 24 calls \(U\) *"Samlet potentiel energi (hørende til alle konservative kræfter)"*.

**Common misconception.** *"Potential energy is stored in the object."* It is stored in the **object–environment system** (the spring is compressed, the Earth–mass pair is separated); the object alone carries no potential energy. The English deck's thought experiment on slide 5 (springs of different compression dissolved in acid: *"Would they release the same energy? Or different?!?!"*) is the course's way of making this point — the chemical energy of the acid, not the spring, is what is released.

**Exam note.** Exam question types test the *sign* and the *shape*: (i) matching a position–graph to a force graph via \(F=-dU/dx\) (Lecture 9 slide 33 asks: "1) The point where the force is largest; 2) The rightmost position where the total energy is \(E_1\); 3) The leftmost position where the total energy is \(E_2\) and starts out right of D; 4) Where the force is zero; 5) Where the force points to the left"); (ii) identifying which of four curves is gravitational PE, elastic PE, kinetic, or total mechanical energy (2025 exam-training paper Q7 — see §11). The relation \(F=-dU/dx\) is the only way to answer the "where is the force largest" type: the force is largest where the \(U\)-curve is **steepest**.

### 2.3 Gravitational potential energy

**Principle.** Near the Earth's surface the gravitational force is uniform, \(\vec F_g = (0,-mg)\) (Lecture 9 slide 15, 1-D case: *"F = g(0,−mg)"*). The work it does in moving a body from height \(h_1\) to \(h_2\) depends only on the height difference, so a potential energy exists:

$$U_g = mgh$$

The zero of \(U_g\) is conventionally taken at the ground / the reference level; the **absolute value of \(U_g\) is meaningless**, only differences matter. Lecture 9 slide 5 states the relation directly: \(\Delta U = mg\,\Delta h\), i.e. the change in gravitational potential energy when the height changes by \(\Delta h\).

**Governing equations.**

$$\Delta U_g = mg\,\Delta h \qquad \textbf{DERIVED FORMULA UNDER ASSUMPTIONS (uniform } g \text{ near Earth's surface)}$$

$$U_g = mgh \qquad \textbf{DERIVED FORMULA UNDER ASSUMPTIONS (with } U_g=0 \text{ at } h=0)$$

$$W_{g,AB} = -mg\,(y_A-y_B) \qquad \textbf{DERIVED FORMULA UNDER ASSUMPTIONS (formula booklet ch.\ 4)}$$

**Definitions.**
- \(m\) — mass of the body; kg; dimension \(M\).
- \(g\) — gravitational field strength; \(\mathrm{m\,s^{-2}}\); dimension \(LT^{-2}\). Course value \(9.81\,\mathrm{m/s^2}\); some course problems state \(9.82\,\mathrm{m/s^2}\).
- \(h\) (or \(y\)) — vertical height above the chosen reference; m; dimension \(L\).

**Assumptions and validity.** Valid only for \(g\) effectively constant over the height range (true to <0.5 % over 1 km) and for \(h\) small compared with the Earth's radius. For the two-body problem \(-GMm/r\) see `gravitation`. For a *curved* path, only the **vertical** component of the displacement matters — English deck slides 10–11: *"Short answer: Consider only the vertical change."*

**Common misconception.** *"The Earth does work on a falling object, so the object gains energy from the Earth."* The Earth does positive work and the object's kinetic energy grows, but the *total* of the object–Earth system does not change: \(K\) grows by exactly the amount \(U_g\) shrinks. The zero of \(U_g\) is arbitrary — setting the ground to zero is a choice, not a fact.

**Exam note.** The exam tests the **reference-level** trap directly. In Chapter 8 Problem 2 (official solution, p. 2) the reference is set at position (3) *"so that the potential energy is in position (3)"* and then the answer \(v_3=\sqrt{2gh}\) follows from \(mgh=\tfrac12mv_3^2\). A student who leaves the reference at the ground of the *whole* landscape (where the block never goes) adds a spurious constant and gets \(v_3=\sqrt{2g(h+H)}\) — wrong. The exam's own wording in Problem 2 says: *"Consider the motion from (3) to (4) and determine the speed of the block in position (3)"*, i.e. **choose the reference at the point you want to eliminate**.

### 2.4 Elastic potential energy

**Principle.** A Hookean spring stores energy in its deformation. The spring force is \(F_s=-kx\) (restoring, directed toward the unstretched state), and integrating gives the energy stored:

$$U_s = \frac{1}{2}kx^2$$

Lecture 9 slide 18 shows the derivation by area under the \(F\)-\(x\) curve (the figure is a force–displacement diagram with the triangle under the line), and the formula booklet gives the corresponding work: \(W_{\text{spring},AB} = -\tfrac12 k(x_B^2-x_A^2)\).

**Governing equations.**

$$F_s = -kx \qquad \textbf{DERIVED FORMULA UNDER ASSUMPTIONS (Hooke's law, linear spring)}$$

$$U_s = \frac{1}{2}kx^2 \qquad \textbf{DERIVED FORMULA UNDER ASSUMPTIONS (Hookean spring, } x \text{ measured from the unstretched length)}$$

$$W_{\text{spring},AB} = -\frac{1}{2}k\left(x_B^2-x_A^2\right) \qquad \textbf{DERIVED FORMULA UNDER ASSUMPTIONS}$$

**Definitions.**
- \(k\) — spring constant (stiffness); \(\mathrm{N\,m^{-1}}\) = \(\mathrm{kg\,s^{-2}}\); dimension \(MT^{-2}\).
- \(x\) — extension (or compression) measured from the **unstretched** length; m; dimension \(L\).
- \(U_s\) — elastic potential energy; J; \(ML^2T^{-2}\).

**Assumptions and validity.** Hooke's law is linear only up to the elastic limit; a real spring gives \(F_s=-kx\) only for small extensions. \(x\) must be measured from the natural (unstretched) length, not from the position of the spring in space. \(U_s\) is always \(\ge 0\) and is **not** a signed quantity.

**Common misconception.** *"Elastic potential energy can be negative."* It cannot: \(U_s=\tfrac12kx^2\ge 0\) for all real \(x\). Only the **difference** \(U_s(B)-U_s(A)\) can be negative, and only because of the change in \(x^2\).

**Exam note.** Two traps. (i) *Where the spring is attached* changes which energies count: in Chapter 8 Problem 5 the weight falls **h = 0.80 m** and then compresses the spring by a further \(d\), so the gravitational energy drop is \(m g (h+d)\), not \(mgh\) — the official solution writes *"mgm(h+d)"* and the quadratic \(\tfrac12kd^2-2mgd-2mgh=0\). (ii) *Choosing the right root*: the quadratic has a negative root \(d<0\) (physically meaningless) and the official solution explicitly selects the positive one, \(d=0.12\ \mathrm{m}\). Lecture 9 slide 22 repeats the pattern for a spring + gravity: *"K₀ + U₀ = K + U"*.

### 2.5 Conservation of mechanical energy

**Principle.** When **every** force acting on the body is conservative, the total mechanical energy \(E_{\text{mech}}=K+U\) is constant along the motion. The English deck slide 8 states it as *"ΔE = ΔK + ΔU = 0"*, and slides 8–9 make the sign logic explicit: *"Conservation of energy means that the amount of energy can't increase or decrease... Which in turn explains why potential and kinetic energy have opposite signs!"* Lecture 9 slide 19 puts the constraint on the formula itself: *"NB: Kun konservative kræfter"* — mechanical-energy conservation holds **only** for conservative forces.

**Governing equations.**

$$\Delta K + \Delta U = 0 \quad\Longleftrightarrow\quad K_1+U_1 = K_2+U_2 \qquad \textbf{FUNDAMENTAL LAW (valid only if all forces are conservative)}$$

$$E_{\text{mech}} = E_{\text{kin}} + E_{\text{pot}} = \frac{1}{2}mv^2 + mgh + \frac{1}{2}kx^2 \qquad \textbf{DERIVED FORMULA UNDER ASSUMPTIONS (gravity + one spring)}$$

$$\frac{1}{2}mv_2^2 = \frac{1}{2}mv_1^2 + mg(h_1-h_2) \qquad \textbf{DERIVED FORMULA UNDER ASSUMPTIONS (gravity only, free motion)}$$

$$v_2^2 = v_1^2 + 2g(h_1-h_2) \qquad \textbf{DERIVED FORMULA UNDER ASSUMPTIONS (gravity only)}$$

**Definitions.**
- \(E_{\text{mech}}\) — mechanical energy; J; \(ML^2T^{-2}\). Constant under conservative forces only.
- \(K=\tfrac12mv^2\) — kinetic energy; J; \(ML^2T^{-2}\).
- \(U\) — total potential energy of all conservative forces in play; J; \(ML^2T^{-2}\).

**Assumptions and validity.** Requires: (a) the body can be treated as a **particle** (no rotation, or the rotational energy is separately accounted for); (b) all forces are conservative — no friction, no air resistance, no drag; (c) \(g\) constant for the gravitational term; (d) the spring is Hookean. When the body has several simultaneous conservative forces (gravity *and* a spring), the potential energies **add**.

**Common misconception.** *"Energy is conserved, so the speed is conserved."* Mechanical-energy conservation lets you compute the speed at a new height, but the speed **decreases** as the body climbs — the *total* is conserved, not the kinetic part. The mirror-image mistake is to apply \(\Delta K+\Delta U=0\) on a rough surface, where energy is conserved only as \(K+U+E_{\text{int}}\).

**Exam note.** The exam's favourite discriminators here are (i) "which of the four energies is constant" (2025 exam-training Q7) and (ii) the ballistics statement in the English deck slide 9: *"Typically exampling involving throwing balls, objects, etc (common in exams!)"* — with the three sub-questions *"How does the horizontal velocity change throughout the jump? How does the vertical velocity change? How does the speed change throughout the jump?"* The answers: the horizontal velocity is **constant** (no horizontal force), the vertical velocity decreases uniformly, and the **speed decreases on the way up and increases on the way down**, with the speed minimum at the apex. The same slide asks *"What about curved paths?"* (slides 10–11) — answer: only the **vertical** change enters the gravitational term.

### 2.6 The extended energy theorem: non-conservative forces and internal energy

**Principle.** When a non-conservative force (friction, air resistance, drag) acts, the mechanical energy \(K+U\) is **not** constant, but the total energy still is. Lecture 9 slide 24 gives the general statement:

$$K_1 + U_1 + E_{\text{int}} = K_2 + U_2$$

where \(E_{\text{int}}\) is *"Arbejdet fra alle ikke-konservative kræfter ved bevægelsen af legemet fra position 1 til position 2 langs en given vej"* — the work of all non-conservative forces along the chosen path. Slide 25 rewrites it as the "energy balance" form \(\Delta K + \Delta U = E_{\text{int}}\). Slide 26 makes the physical picture explicit: mechanical energy can become heat through rubbing (*"Mekanisk energi kan blive til varme ved f.eks. gnidning"*), and asks *"Kan varme blive til mekanisk energi?"* (yes — via a heat engine, which is the `thermodynamics` topic).

For a body sliding on a rough horizontal surface, slide 27 works the bookkeeping in two stages:
- \(0 \to x_0\): \(U \to K\) (conservative stage, e.g. the spring does work);
- \(x_0 \to x_0+\Delta x\): \(K \to E_{\text{int}}\) (non-conservative stage), with \(W_f = -f_k\Delta x = -\mu_k N\,\Delta x\).

**Governing equations.**

$$\Delta K + \Delta U = E_{\text{int}} = W_{\text{nc}} \qquad \textbf{FUNDAMENTAL LAW (general energy balance along a path)}$$

$$W_f = f_k\Delta s\cos 180^\circ = -\mu_k N\,\Delta s \qquad \textbf{DERIVED FORMULA UNDER ASSUMPTIONS (kinetic friction, } N \text{ constant)}$$

$$f_k = \mu_k N, \qquad N = mg \ \text{(horizontal surface)} \qquad \textbf{DERIVED FORMULA UNDER ASSUMPTIONS}$$

**Definitions.**
- \(E_{\text{int}}\) — internal (thermal) energy produced by the non-conservative work; J; \(ML^2T^{-2}\). Non-negative for friction and drag.
- \(W_{\text{nc}}\) — work done by all non-conservative forces; J; \(ML^2T^{-2}\). For friction this is negative.
- \(\mu_k\) — dimensionless coefficient of kinetic friction (dimension \(1\)).
- \(N\) — normal force; N; \(MLT^{-2}\). On a horizontal surface \(N=mg\).
- \(\Delta s\) — **path length** travelled along the surface; m; \(L\). Note: a *distance*, not a displacement.

**Assumptions and validity.** The extended theorem is the general statement; it always holds (for a closed system). It becomes "mechanical energy conservation" only when \(E_{\text{int}}=0\). Kinetic friction is modelled as constant (\(f_k=\mu_k N\)); a velocity-dependent drag law needs the work integrated along the path instead.

**Common misconception.** *"Friction destroys energy."* Friction does not destroy energy; it **transports** it out of the mechanical part of the system into the internal (thermal) part. English deck slide 13 is explicit: *"Friction is the object doing work on its environment, i.e. a negative work!!!"* The total is unchanged. A second misconception: *"friction depends on the displacement, so it is conservative."* Friction's work depends on the **path length**, not the endpoints, which is exactly why it is non-conservative.

**Exam note.** The most examined instance is the **glass on the counter** (May 2023, reproduced in the English deck slides 14–15) and the **curling stone** (2 June 2025 Q9). The 2025 exam-training paper Q6 is the same idea with a number: a ski jumper of 95.3 kg lands 130 m below the start with \(v=28.0\ \mathrm{m/s}\); *"How much thermal energy \(E_v\) has been generated by air resistance and sliding friction?"* — answer via \(E_v = mgh - \tfrac12mv^2\). Chapter 8 Problem 6 in the course sheet is the two-segment version: a block slides through a valley with two rough horizontal segments, and the question is the height \(h\) at which it finally stops.

### 2.7 Reading the energy landscape: \(F=-dU/dx\) and turning points

**Principle.** The potential-energy curve is a *complete* description of the motion of a single conservative degree of freedom: the slope of the curve gives the force, and the total energy sets a horizontal line on it. Lecture 9 slides 22 and 28–29 present this as the "energy landscape" (slide 9 shows a landscape picture next to the definition). The consequences students must be able to read off the graph:

- **Force** at a point = the negative slope of \(U(x)\) there; the force is zero at a **stationary point** of \(U\) (a local min or max); the force is largest where \(|dU/dx|\) is largest.
- **Turning point**: a point where \(v=0\), i.e. where the horizontal line \(E=E_{\text{tot}}\) meets the curve. A body cannot move past a turning point; if the line is tangent to the curve, that is a **separatrix** (the marginal case, e.g. the loop-the-loop of Chapter 8 Problem 4).
- **Equilibrium**: at a local minimum of \(U\) the force is zero and the energy is minimal — the stable equilibrium. At a local maximum the equilibrium is unstable.
- **Accessible region**: the body is confined to the region where \(U(x)\le E_{\text{tot}}\).

**Governing equations.**

$$F = -\frac{dU}{dx} \qquad \textbf{DERIVED FORMULA UNDER ASSUMPTIONS (1-D conservative motion)}$$

$$E_{\text{tot}} = \frac{1}{2}m\dot x^{\,2} + U(x) \qquad \textbf{DERIVED FORMULA UNDER ASSUMPTIONS (1-D, all forces conservative)}$$

$$v(x) = \sqrt{\frac{2}{m}\left[E_{\text{tot}}-U(x)\right]} \qquad \textbf{DERIVED FORMULA UNDER ASSUMPTIONS}$$

$$\text{turning point: } U(x_t) = E_{\text{tot}} \qquad \textbf{MATHEMATICAL IDENTITY}$$

**Definitions.**
- \(x\) — generalised coordinate along the path; m; \(L\).
- \(E_{\text{tot}}\) — the constant total mechanical energy of the 1-D system; J.
- \(\dot x\) — time derivative of \(x\), i.e. the speed; \(\mathrm{m\,s^{-1}}\); \(LT^{-1}\).
- Turning point \(x_t\) — a position where \(v=0\) and the motion reverses; m.

**Assumptions and validity.** One-dimensional, single particle, conservative forces only. For a multi-dimensional system the same idea holds on a straight line but the "landscape" becomes a surface and the separatrix a curve.

**Common misconception.** *"A horizontal tangent on the \(U\)-curve means the body stops there."* No — a horizontal tangent means the **force** is zero there. The body stops where the **total-energy line** meets the \(U\)-curve, which is generally *not* at the stationary point. The 2019 exam Q10 (mass between two springs) is a case where students must use \(v(x)=\sqrt{\tfrac{2}{m}[E_{\text{tot}}-U(x)]}\) rather than Newton-2.

**Exam note.** Lecture 9 slide 33 is a literal list of five questions of exactly this type ("find the point where the force is largest; the rightmost position where the total energy is \(E_1\); the leftmost position where the total energy is \(E_2\); where the force is zero; where the force points to the left"), and the exam papers are the same type in the exam: **May 2019 Q10** (a mass between two springs, released from \(x=A\), asked for \(v(x)\); official answer **C**), **May 2019 Q9** (a pendulum swung to 1.0 m above its lowest point, a 50 kg child jumps on the 100 kg bob at the bottom, asked for the change in angle; official answer **F**, 21°) and **training-exam 2024 Q7** (the bungee-jump energy curves; official answer **A, E, H, L**) are all energy-landscape questions. §11 lists them.

---
## 3. Equation catalogue

| Symbol | Equation | Physical meaning | SI unit | Dimension | Validity condition | Derived in |
|---|---|---|---|---|---|---|
| \(W\) | \(W=\int_{A}^{B}\vec F\cdot d\vec r\) | Work done by a force along a path | J | \(ML^2T^{-2}\) | Any force field; general path | §4 D1 |
| \(W\) | \(W=Fs\cos\theta\) | Work by a **constant** force on a straight path | J | \(ML^2T^{-2}\) | Constant \(F\); straight displacement | `work-and-energy` |
| \(W_{\text{net}}\) | \(W_{\text{net}}=K_2-K_1=\Delta K\) | Work–energy theorem | J | \(ML^2T^{-2}\) | Newtonian mechanics; particle model | §4 D1 |
| \(K\) | \(K=\frac12 mv^2\) | Kinetic energy | J | \(ML^2T^{-2}\) | Non-relativistic (\(v\ll c\)); point mass or rigid body with \(\tfrac12mv^2\) form | `work-and-energy` |
| \(E_{\text{mech}}\) | \(E_{\text{mech}}=K+U\) | Mechanical energy | J | \(ML^2T^{-2}\) | Closed system; conservative forces for constancy | §2.5 |
| \(\Delta K+\Delta U\) | \(\Delta K+\Delta U=0\) | Conservation of mechanical energy | J | \(ML^2T^{-2}\) | **All** forces conservative; constant \(g\); Hookean spring | §4 D5 |
| \(\Delta K+\Delta U\) | \(\Delta K+\Delta U=E_{\text{int}}=W_{\text{nc}}\) | Extended energy theorem (energy balance) | J | \(ML^2T^{-2}\) | Always true for a closed system; path-dependent term | §4 D5 |
| \(E_{\text{int}}\) | \(E_{\text{int}}>0\) | Internal (thermal) energy produced by friction/drag | J | \(ML^2T^{-2}\) | Non-negative for dissipative forces | §2.6 |
| \(U\) | \(\Delta U=-W_{\text{cons}}\) | Definition of potential energy | J | \(ML^2T^{-2}\) | Conservative force only; \(U\) defined up to a constant | §4 D2 |
| \(U\) | \(\Delta U=-\int_{x_1}^{x_2}F(x)\,dx\) | 1-D work–potential relation | J | \(ML^2T^{-2}\) | Conservative force; 1-D | §4 D2 |
| \(U_g\) | \(U_g=mgh\) | Gravitational potential energy | J | \(ML^2T^{-2}\) | Constant \(g\) (near Earth's surface) | §4 D2 |
| \(\Delta U_g\) | \(\Delta U_g=mg\,\Delta h\) | Change in gravitational PE | J | \(ML^2T^{-2}\) | Constant \(g\); vertical height only | §2.3 |
| \(U_s\) | \(U_s=\frac12 kx^2\) | Elastic potential energy | J | \(ML^2T^{-2}\) | Hooke's law \(F_s=-kx\) valid; \(x\) from unstretched length | §4 D3 |
| \(W_{\text{spring}}\) | \(W_{\text{spring}}=-\frac12 k\left(x_2^2-x_1^2\right)\) | Work done by a 1-D spring force | J | \(ML^2T^{-2}\) | Hookean spring | §4 D3 |
| \(F_s\) | \(F_s=-kx\) | Spring force | N | \(MLT^{-2}\) | Linear elastic regime | §2.4 |
| \(F\) | \(F=-\dfrac{dU}{dx}\) | Force from a 1-D potential energy | N | \(MLT^{-2}\) | Conservative force; \(U\) differentiable | §4 D4 |
| \(\vec F\) | \(\vec F=-\nabla U\) | Force from a 3-D potential energy | N | \(MLT^{-2}\) | Conservative field; \(U\) differentiable | §4 D4 |
| \(v(x)\) | \(v(x)=\sqrt{\dfrac{2}{m}\left[E_{\text{tot}}-U(x)\right]}\) | Speed as a function of position | \(\mathrm{m\,s^{-1}}\) | \(LT^{-1}\) | 1-D, conservative motion | §4 D6 |
| \(v\) | \(v^2=v_0^2+2g(h_0-h)\) | Speed–height relation (gravity only) | \(\mathrm{m\,s^{-1}}\) | \(LT^{-1}\) | Conservative gravity only; no friction | §4 D7 |
| \(y(x)\) | \(y(x)=h-\dfrac{g\,x^2}{2v_x^2}\) | Projectile path for a **horizontal** launch | m | \(L\) | Horizontal launch; no air resistance; constant \(g\) | §4 D8 |
| \(f_k\) | \(f_k=\mu_k N\) | Kinetic friction force | N | \(MLT^{-2}\) | Sliding contact; Coulomb model | `forces` |
| \(W_f\) | \(W_f=-\mu_k N\,\Delta s\) | Work done by friction | J | \(ML^2T^{-2}\) | \(\mu_k\) and \(N\) constant along the path | §2.6 |
| \(N\) | \(N=mg\) | Normal force on a horizontal surface | N | \(MLT^{-2}\) | No vertical acceleration; no other vertical force | §2.6 |
| \(x_{\text{stop}}\) | \(x_{\text{stop}}=\dfrac{v_0^2}{2\mu_k g}\) | Stopping distance on a rough horizontal surface | m | \(L\) | \(\mu_k\) constant; \(N=mg\); level surface | §4 D9 |
| \(E_v\) | \(E_v=mgh-\frac12mv^2\) | Thermal energy generated in a fall from height \(h\) to speed \(v\) | J | \(ML^2T^{-2}\) | Closed system; all loss is dissipative | §4 D10 |
| \(v_P\) | \(v_P=\sqrt{2gR\left(1+\cos\theta\right)}\) | Speed on a circular track at angle \(\theta\) | \(\mathrm{m\,s^{-1}}\) | \(LT^{-1}\) | Smooth track; loss of contact not yet occurred | §4 D11 |
| \(\theta_c\) | \(\cos\theta_c=-\dfrac23\), \(\theta_c=131.8^\circ\) | Angle where a block leaves a circular track | deg | \(1\) | Block starts from rest at the top of a loop of radius \(R\) | §4 D11 |
| \(v_{\text{bottom}}\) | \(v_{\text{bottom}}=\sqrt{2gR(1-\cos\theta)}\) | Speed of a pendulum bob at the lowest point | \(\mathrm{m\,s^{-1}}\) | \(LT^{-1}\) | Released from rest at angle \(\theta\); massless string | §4 D12 |
| \(T\) | \(T=mg(3-2\cos\theta)\) | String tension at the bottom of a pendulum swing | N | \(MLT^{-2}\) | Massless string; released from rest at \(\theta\) | §4 D12 |
| \(d\) | \(d_{\min}=\dfrac35 L\) | Smallest nail distance allowing a full rotation | m | \(L\) | Released from rest at \(90^\circ\); string hits nail, radius \(L-d\) | §4 D13 |
| \(d\) | \(\frac12 kd^2=mg(h+d)\) | Maximum compression of a spring hit by a falling weight | m | \(L\) | Weight dropped from height \(h\) onto a vertical spring; Hookean | §4 D14 |
| \(F_{\text{curl}}\) | \(\left(\dfrac{\partial F_y}{\partial x}\right)=\left(\dfrac{\partial F_x}{\partial y}\right)\) | 2-D test for a conservative force field | — | \(1\) | \(F_x,F_y\) differentiable and single-valued on the region | formula booklet ch. 4 |
| \(\oint \vec F\cdot d\vec r\) | \(\oint_C \vec F\cdot d\vec r=0\) | Closed-path test for a conservative force | J | \(ML^2T^{-2}\) | Any closed path inside one connected region | §2.1 |
| \(E\) | \(E=mc^2,\; E=I^2R\Delta t,\; E=c_vNT,\; E=\hbar\omega\) | Other forms of energy (context only) | J | \(ML^2T^{-2}\) | Context slides, not examinable content of this topic | Lecture 9 slide 7 |

---

## 4. Derivations

### D1. The work–energy theorem from Newton's second law

**Starting point.** Newton's second law for a particle of mass \(m\) along a straight line: \(F(x)=ma(x)=m\,dv/dt\), and the kinematic identity \(a=v\,dv/dx\) (a *mathematical identity*, valid instantaneously for any differentiable \(v(x)\)).

**Mathematical assumptions.** Constant mass; 1-D motion; \(v(x)\) differentiable (no infinite acceleration jumps); Newtonian mechanics.

**Steps.**

1. Write \(F(x)=m\dfrac{dv}{dt}=m\dfrac{dv}{dx}\dfrac{dx}{dt}=m v\dfrac{dv}{dx}\).
2. Multiply by \(dx\) and integrate from initial position \(x_1\) (speed \(v_1\)) to final position \(x_2\) (speed \(v_2\)):
   $$F(x)\,dx = m v\,dv$$
   $$W_{A\to B}=\int_{x_1}^{x_2}F(x)\,dx=m\int_{v_1}^{v_2}v\,dv$$
3. Evaluate:
   $$W_{A\to B}=m\left[\frac{v^2}{2}\right]_{v_1}^{v_2}=\frac12 mv_2^2-\frac12 mv_1^2 = K_2-K_1=\Delta K$$

**Final expression.** \(W_{\text{net}}=\Delta K\).

**Physical interpretation.** Work is the *transfer* of energy. Whatever net force acts on the body changes its kinetic energy by exactly the net work done. This is the statement that makes energy a useful book-keeping quantity: the work is computable along paths that are impossible to follow in detail.

**Where it breaks down.** It does **not** tell you the speed as a function of time or position; only the endpoints. It fails for relativistic speeds (replace \(K\) by \(\gamma mc^2\)) and it silently assumes no other energy channel (rotation, internal energy) is being excited — a rigid body spinning while translating needs \(K=\tfrac12mv^2+\tfrac12I\omega^2\).

### D2. Potential energy: \(U_g=mgh\) from the definition

**Starting point.** The definition of potential energy for a conservative force, \(\Delta U=-W\), together with the work done by the near-surface gravitational force \(F_g=-mg\) (constant magnitude).

**Mathematical assumptions.** \(g\) constant; purely vertical displacement (horizontal components do no work because \(\vec F_g\perp d\vec r\) horizontally); the work of gravity depends only on the height difference (path independence).

**Steps.**

1. Work done by gravity in moving the body from \(h_1\) to \(h_2\):
   $$W_g=\int_{h_1}^{h_2}F_g\,dh=\int_{h_1}^{h_2}(-mg)\,dh=-mg(h_2-h_1)=-mg\,\Delta h$$
2. By definition of potential energy, \(\Delta U=-W_g\):
   $$\Delta U=-[-mg(h_2-h_1)]=mg(h_2-h_1)=mg\,\Delta h$$
3. Choosing \(U_g=0\) at \(h=0\) makes the relation an equality rather than a difference:
   $$U_g=mgh$$

**Final expression.** \(U_g=mgh\), \(\Delta U_g=mg\,\Delta h\).

**Physical interpretation.** Gravitational potential energy is the *stored* work that gravity did while the body was lifted. It belongs to the Earth–body system, not to the body alone. It is only defined up to an additive constant: shifting the zero of \(U_g\) changes no physical prediction.

**Where it breaks down.** For heights comparable with the Earth's radius, or when the body's mass is not negligible compared with the Earth's, \(g\) is not constant and the correct expression is \(U=-GMm/r\) (see `gravitation`). For a body that also rotates, part of the energy goes into \(E_{\text{rot}}\) and the translational speed drops below the value predicted here.

### D3. Elastic potential energy: \(U_s=\frac12 kx^2\) from the spring force

**Starting point.** Hooke's law \(F_s=-kx\) and the definition \(\Delta U=-\int F\,dx\).

**Mathematical assumptions.** Linear spring; \(x=0\) is the unstretched length; the spring is massless; no other force is included in this integration.

**Steps.**

1. Work done by the spring in expanding from \(x_1\) to \(x_2\):
   $$W_s=\int_{x_1}^{x_2}(-kx)\,dx=-\left[\frac12 kx^2\right]_{x_1}^{x_2}=-\frac12 k\left(x_2^2-x_1^2\right)$$
2. Then \(\Delta U_s=-W_s=\frac12 k(x_2^2-x_1^2)\).
3. Setting \(x_1=0\) (unstretched) gives
   $$U_s=\frac12 kx^2$$

**Final expression.** \(U_s=\frac12 kx^2\); \(W_{\text{spring},AB}=-\frac12 k(x_B^2-x_A^2)\).

**Physical interpretation.** The stored energy is the **area under the force–displacement curve**, which for a linear spring is a triangle of base \(x\) and height \(kx\), i.e. \(\frac12 kx^2\). Note the resulting energy depends on \(x^2\), so compressing and stretching by the same amount store the same energy — which is why \(U_s\ge 0\) always.

**Where it breaks down.** A real spring is linear only up to its elastic limit; beyond that \(F(x)\) is nonlinear and \(U_s=\int_0^x F(x')dx'\) must be evaluated from the measured curve. Real springs also have hysteresis (the return path differs from the loading path), so the spring force is not exactly conservative in the strict sense.

### D4. Force from potential energy: \(F=-dU/dx\)

**Starting point.** The definition \(\Delta U=-\int_{x_1}^{x_2}F(x)\,dx\) (D2/D3).

**Mathematical assumptions.** \(F\) and \(U\) continuous and differentiable; 1-D.

**Steps.**

1. Write the definition for two nearby positions \(x\) and \(x+dx\):
   $$\Delta U=-\int_x^{x+dx}F(x')\,dx'\approx -F(x)\,dx$$
   (the integral of a smooth function over a tiny interval equals the function value times the interval).
2. Divide by \(dx\):
   $$\frac{dU}{dx}=-F(x)$$
3. Rearranged:
   $$F(x)=-\frac{dU}{dx}$$
4. In 3-D, each component gives \(\vec F=-\nabla U=-(dU/dx)\hat x-(dU/dy)\hat y-(dU/dz)\hat z\).

**Final expression.** \(F=-dU/dx\); \(\vec F=-\nabla U\).

**Physical interpretation.** The force is the **negative slope** of the potential-energy curve. This is the single most useful relation for reading an energy diagram: the steepest descent of \(U\) is where the force is largest; a horizontal tangent of \(U\) is a point of zero force.

**Where it breaks down.** It says nothing about the *time* evolution — two different potential curves can give the same force at one point but different motion. It also fails if \(U\) has a kink (then \(F\) is a step function, formally a distribution) and it cannot be applied at all to non-conservative forces, for which no single-valued \(U(x)\) exists.

### D5. The extended energy theorem: \(\Delta K+\Delta U=E_{\text{int}}\)

**Starting point.** The work–energy theorem (D1) plus the split of the total work into a conservative part and a non-conservative part.

**Mathematical assumptions.** Closed system (no energy crosses the system boundary); particle model; work of the non-conservative forces evaluated along the actual path.

**Steps.**

1. Work–energy theorem with the total force split:
   $$W_{\text{net}}=W_{\text{cons}}+W_{\text{nc}}=\Delta K$$
2. For the conservative part, use the definition of potential energy, \(W_{\text{cons}}=-\Delta U\):
   $$-\Delta U+W_{\text{nc}}=\Delta K$$
3. Rearrange:
   $$\Delta K+\Delta U=W_{\text{nc}}$$
4. Recognise \(W_{\text{nc}}\) as energy deposited into the environment as internal (thermal) energy:
   $$\Delta K+\Delta U=E_{\text{int}}$$
   or, in the absolute form used on Lecture 9 slide 24,
   $$K_1+U_1+E_{\text{int}}=K_2+U_2$$
5. Special case: if \(W_{\text{nc}}=0\) (all forces conservative) this reduces to \(\Delta K+\Delta U=0\) — mechanical energy conservation.

**Final expression.** \(\Delta K+\Delta U=E_{\text{int}}=W_{\text{nc}}\); \(\Delta K+\Delta U=0\) when \(E_{\text{int}}=0\).

**Physical interpretation.** The classical statement "energy is conserved" is the statement that \(K+U+E_{\text{int}}\) is constant. Friction and drag do not destroy energy; they *move* it from the mechanical part of the system into the internal part. The choice of what counts as "the system" determines where the loss appears.

**Where it breaks down.** The balance is only as good as the system boundary. If the system is defined too narrowly (e.g. just the sliding block), the frictional energy leaves the system as heat in the counter and the equation looks violated. It also does not, on its own, tell you the *direction* of heat flow or the entropy increase — that needs the second law (`thermodynamics`).

### D6. Speed as a function of position from the energy landscape

**Starting point.** \(E_{\text{tot}}=K+U\) (conservative 1-D motion) with \(K=\frac12 mv^2\).

**Mathematical assumptions.** All forces conservative; 1-D; \(m\) constant.

**Steps.**

1. Write \(E_{\text{tot}}=\frac12 m\dot x^2+U(x)\).
2. Solve for the speed:
   $$\frac12 mv^2=E_{\text{tot}}-U(x)\quad\Longrightarrow\quad v(x)=\pm\sqrt{\frac{2}{m}\left[E_{\text{tot}}-U(x)\right]}$$
3. The radicand must be non-negative; the boundary \(U(x)=E_{\text{tot}}\) is a **turning point**.

**Final expression.** \(v(x)=\pm\sqrt{2\left(E_{\text{tot}}-U(x)\right)/m}\).

**Physical interpretation.** The total energy is a horizontal line on the \(U\)-diagram; the kinetic energy is the vertical gap between that line and the curve. The body can only exist where the curve lies **below** the line. Where the line is tangent to the curve, the motion is marginal — the body reaches the point with \(v=0\) and the force there is zero (a separatrix).

**Where it breaks down.** It gives only the *speed*, not the direction of travel and not the time history. In 2-D or 3-D one must replace it with an energy-conservation constraint on the full trajectory, and the "one horizontal line" picture becomes a surface.

### D7. Speed–height relation for a body falling under gravity

**Starting point.** \(K_1+U_1=K_2+U_2\) with \(U=mgh\), \(K=\frac12mv^2\).

**Mathematical assumptions.** Gravity only (no friction, no drag); constant \(g\).

**Steps.**

1. \(\frac12 mv_1^2+mgh_1=\frac12 mv_2^2+mgh_2\).
2. Divide by \(m\): \(\frac12 v_1^2+gh_1=\frac12 v_2^2+gh_2\).
3. Solve for \(v_2^2\): \(v_2^2=v_1^2+2g(h_1-h_2)\).

**Final expression.** \(v_2^2=v_1^2+2g(h_1-h_2)\).

**Physical interpretation.** This is the energy version of the constant-acceleration kinematics \(v^2=v_0^2+2a\,\Delta x\) with \(a=-g\) and \(\Delta x=h_1-h_2\) measured downward. It is valid *only* when the energy is conserved; the moment friction is present the term \(W_f\) must be added back.

**Where it breaks down.** If the motion has a significant horizontal component, the *speed* still obeys this relation (gravity is the only force), but the **horizontal** velocity is separately constant. This is exactly the exam structure of the "stone thrown upward" questions: \(v_x\) constant, \(v_y\) changing, and \(v=\sqrt{v_x^2+v_y^2}\) therefore **not** constant.

### D8. Projectile path and horizontal range from an elevated, horizontal launch

**Starting point.** Energy conservation (D7) to find the launch speed, plus the kinematic trajectory for a horizontal launch.

**Mathematical assumptions.** No air resistance; constant \(g\); launch is purely horizontal; the landing surface is at the launch height minus \(h\).

**Steps.**

1. Energy from the bottom of the ramp (1) to the ramp edge (2): \(\frac12 mv_1^2=\frac12 mv_2^2+mgh\), so
   $$v_2^2=v_1^2-2gh$$
2. Kinematics of a horizontal launch from height \(h\) above the ground:
   $$x=v_2t,\qquad y=h-\frac12 gt^2$$
3. Eliminate \(t\): \(t=x/v_2\), so
   $$y(x)=h-\frac{g x^2}{2v_2^2}$$
4. Set \(y=0\) at the impact point \(x=L\):
   $$0=h-\frac{gL^2}{2v_2^2}\quad\Longrightarrow\quad L^2=\frac{2h\,v_2^2}{g}$$
5. Substitute the energy result:
   $$L=\sqrt{\frac{2h}{g}}\;\sqrt{v_1^2-2gh}$$

**Final expression.** \(L=\sqrt{\dfrac{2h}{g}\left(v_1^2-2gh\right)}\), with \(v_2^2=v_1^2-2gh\ge 0\).

**Physical interpretation.** The range is the product of two factors: the "free-fall time" \(\sqrt{2h/g}\) (the time a dropped object takes to fall \(h\)) and the horizontal launch speed. If \(v_1^2<2gh\) the body cannot even reach the ramp edge — the radicand is negative and there is no projectile phase at all.

**Where it breaks down.** Assumes a perfectly horizontal launch (any upward component requires the full two-component projectile treatment) and ignores air resistance, which dominates for small light objects.

### D9. Stopping distance of a sliding body on a rough horizontal surface

**Starting point.** Energy balance with friction, D5, applied to a horizontal surface.

**Mathematical assumptions.** Level surface; \(\mu_k\) constant; \(N=mg\) (no vertical acceleration); the only force doing work is friction.

**Steps.**

1. Reference \(U=0\) (constant height). Initial state: \(K_1=\frac12 mv_0^2\). Final state: \(K_2=0\).
2. \(\frac12 mv_0^2 + 0 + W_f = 0 + 0\), with \(W_f=-\mu_k N\Delta s=-\mu_k mg\,\Delta s\).
3. \(\frac12 mv_0^2=\mu_k mg\,\Delta s\).
4. Cancel \(m\): \(\Delta s=\dfrac{v_0^2}{2\mu_k g}\).

**Final expression.** \(\Delta s=\dfrac{v_0^2}{2\mu_k g}\).

**Physical interpretation.** The stopping distance is inversely proportional to the friction coefficient. This is the May-2023 exam problem reproduced in the English deck (slides 14–15): the bartender sends the glass off at the same speed but the coefficient of kinetic friction has been **halved**, so the glass travels **twice as far** (\(x_2=2x_1\)).

**Where it breaks down.** It ignores the possibility that the body reaches a slope, that \(\mu_k\) varies with speed (real surfaces: \(\mu\) is not constant), and that a static-friction threshold must be exceeded for the motion to begin at all.

### D10. Thermal energy generated in a fall with a known landing speed

**Starting point.** Energy balance with dissipation, D5.

**Mathematical assumptions.** Closed system; the only non-conservative process is friction/air resistance; start from rest.

**Steps.**

1. Start: \(K_1=0\), \(U_1=mgh\) (reference at the landing level). End: \(K_2=\frac12 mv^2\), \(U_2=0\).
2. \(0+mgh+E_{\text{int}}=\frac12 mv^2+0\).
3. Therefore
   $$E_{\text{int}}=mgh-\frac12 mv^2$$

**Final expression.** \(E_v=mgh-\frac12mv^2\ge 0\).

**Physical interpretation.** The thermal energy generated equals the mechanical energy the body *failed* to keep. This is the exam-training-2025 Q6 form: a ski jumper of 95.3 kg lands 130 m below the start with \(v=28.0\ \mathrm{m/s}\), so \(E_v=95.3\cdot9.81\cdot130-\frac12\cdot95.3\cdot28.0^2=121\,536-37\,358=84\,179\ \mathrm{J}\approx84.2\ \mathrm{kJ}\) (option C).

**Where it breaks down.** If the landing is inelastic in a way that also involves rotation or sound, the split between "thermal" and other channels needs more detail; the total is still right.

### D11. Speed on a circular track and the angle of loss of contact

**Starting point.** Energy conservation for a block sliding on a smooth circular track, plus Newton's second law in the radial direction.

**Mathematical assumptions.** Track smooth (frictionless); the block is a particle; it starts from rest at the top of a loop of radius \(R\); reference for \(U\) at the bottom of the loop; the block stays on the track until \(N=0\).

**Steps — part (b), the speed at angle \(\theta\).**

1. Height above the bottom of the loop at angle \(\theta\) (measured from the bottom): \(y=R-R\cos\theta\).
2. Energy from the top (1) to \(P\):
   $$mg(2R)+0=mg\left(R-R\cos\theta\right)+\frac12 mv_P^2$$
3. Divide by \(m\) and rearrange:
   $$v_P^2=2gR-2gR+2gR\cos\theta=2gR(1+\cos\theta)$$
   $$\boxed{v_P=\sqrt{2gR(1+\cos\theta)}}$$

**Steps — part (c), loss of contact.**

4. Radial direction, positive towards the centre: the forces on the block are the normal force \(n\) (inward, since the block is on the inside of the track) and gravity. The inward component of gravity is \(-mg\cos\theta\) (it points inward only for \(\theta>90^\circ\), hence the sign).
   $$ma_{\text{rad}}=n-mg\cos\theta,\qquad a_{\text{rad}}=\frac{v_P^2}{R}$$
5. The block loses contact when the normal force becomes zero:
   $$m\frac{v_P^2}{R}=-mg\cos\theta\quad\Longrightarrow\quad\frac{v_P^2}{R}=-g\cos\theta$$
6. Substitute the energy result:
   $$\frac{2gR(1+\cos\theta)}{R}=-g\cos\theta$$
7. Cancel \(g\):
   $$2+2\cos\theta=-\cos\theta\quad\Longrightarrow\quad 3\cos\theta=-2$$
   $$\cos\theta_c=-\frac23,\qquad \theta_c=\cos^{-1}\!\left(-\frac23\right)=131.8^\circ$$

**Final expression.** \(v_P=\sqrt{2gR(1+\cos\theta)}\); \(\theta_c=131.8^\circ\).

**Physical interpretation.** The block leaves the track at \(131.8^\circ\) from the bottom, i.e. \(48.2^\circ\) *past* the horizontal — because by then gravity's inward component has grown too large for the (already-reduced) speed to supply the needed centripetal force. If the block had started with extra speed it would stay on the track all the way round; the minimum speed at the top is \(\sqrt{gR}\), obtained by setting \(v_P^2=gR\) at \(\theta=180^\circ\).

**Where it breaks down.** Assumes the block is on the **inside** of the loop and the track is frictionless. On the outside of a hill (a "roller coaster" over a crest) the contact condition is \(n=mg\cos\theta-mv^2/R\) and the loss-of-contact condition becomes \(\cos\theta=v^2/(gR)\), a different result.

### D12. Pendulum released from rest: speed and tension at the bottom

**Starting point.** Energy conservation (D2) and Newton's second law in the radial direction.

**Mathematical assumptions.** Massless, inextensible string; point-mass bob; no air resistance; released from rest at angle \(\theta\) from the vertical.

**Steps.**

1. Height drop from the release point to the bottom: \(h=R-R\cos\theta=R(1-\cos\theta)\) (from the right triangle in the official figure).
2. Energy from (1) to (2): \(mgR(1-\cos\theta)+0=0+\frac12 mv_2^2\), so
   $$v_2=\sqrt{2gR(1-\cos\theta)}$$
3. Radial direction at the bottom (upwards, towards the pivot): \(T-mg=ma_{\text{rad}}=mv_2^2/R\).
4. Substitute:
   $$T=mg+\frac{m\cdot 2gR(1-\cos\theta)}{R}=mg\left[1+2(1-\cos\theta)\right]=mg(3-2\cos\theta)$$

**Final expression.** \(v_2=\sqrt{2gR(1-\cos\theta)}\); \(T=mg(3-2\cos\theta)\).

**Physical interpretation.** The tension is the weight **plus** the centripetal requirement, and it exceeds the weight by a factor \(3-2\cos\theta\), ranging from \(mg\) (released at rest at the bottom) to \(5mg\) (released at rest at the horizontal). The 2025 exam (2 June 2025, Q10) is exactly this: a pendulum released from the horizontal with a horizontal speed asks for the tension when the string becomes horizontal, where the radial equation degenerates to \(T=mv^2/R\) (gravity is perpendicular to the string).

**Where it breaks down.** For large amplitudes the string may go slack (the tension would have to become negative); the formula is then meaningless and the bob follows a free-fall parabola instead. The massless-string assumption also breaks for a heavy bob with a light string.

### D13. The pendulum that hits a nail: minimum nail distance for a full rotation

**Starting point.** Energy conservation for a pendulum, plus the condition for marginal rotation (string tension zero at the top).

**Mathematical assumptions.** Released from rest at \(\theta=90^\circ\); the nail is a distance \(d\) below the pivot; after the string hits the nail the bob swings on radius \(R'=L-d\) about the nail; the reference for \(U\) is the height of the nail; the string remains taut; the impact of the string on the nail is treated as lossless (speed continuous across the change of pivot).

**Steps.**

1. For the bob to *just* complete the circle, the tension at the top must be zero: gravity is then the only force, so \(ma_{\text{rad}}=mg\).
2. The circular motion is about the nail, with radius \(R'=L-d\), so \(a_{\text{rad}}=v^2/(L-d)\). Hence
   $$\frac{v^2}{L-d}=g\quad\Longrightarrow\quad v^2=g(L-d)$$
3. Heights, measured from the nail (the zero of \(U\)):
   - Position (1), the release point at \(\theta=90^\circ\): the bob is at the height of the pivot, i.e. \(d\) above the nail, so \(U_1=mg\,d\).
   - Position (2), the top of the new circle: the top of a circle of radius \(L-d\) centred on the nail is \(L-d\) above the nail, so \(U_2=mg(L-d)\).
4. Energy conservation (1 → 2), with the bob released from rest:
   $$mg\,d+0=mg(L-d)+\frac12 mv^2$$
   $$\frac12 mv^2=mg\big[d-(L-d)\big]=mg(2d-L)\quad\Longrightarrow\quad v^2=2g(2d-L)=g(4d-2L)$$
5. Substitute into the marginal-rotation condition of step 2:
   $$\frac{g(4d-2L)}{L-d}=g\quad\Longrightarrow\quad 4d-2L=L-d\quad\Longrightarrow\quad 5d=3L$$
   $$d=\frac35 L$$

**Final expression.** \(d_{\min}=\dfrac35 L\) (official answer, Chapter 8 Problem 8a), with the new rotation radius \(L-d=\dfrac25L\) and the top-of-circle speed \(v^2=g(L-d)=\dfrac25 gL\).

**Physical interpretation.** The nail must be at least \(3/5\) of the way down the string. Physically, the bob must *rise* after the string catches: the top of the new circle sits at \(L-2d\) above the pivot, so the bob only has net height to climb (and therefore kinetic energy at the top) when \(2d>L\), i.e. \(d>L/2\). The marginal case \(d=3L/5\) is where the tension at the top is exactly zero; for a larger \(d\) the bob has surplus speed and the tension at the top is positive, so the rotation is completed with margin.

**Where it breaks down.** The analysis assumes the string hits the nail when the bob is at the bottom (vertical) and that the change of pivot costs no energy — an idealisation the exam accepts. A real string wrapping a nail does lose a little energy at the kink. Note also that the bob is a *particle* on a *string*: a string cannot push, so the tension must stay non-negative everywhere; this is exactly what the marginal condition enforces. A rigid rod instead of a string would allow \(d=L/3\), because a rod can push and the marginal condition is then \(v^2=0\) at the top.

### D14. Maximum compression of a spring hit by a falling weight

**Starting point.** Energy conservation with two potential-energy terms (gravity and the spring).

**Mathematical assumptions.** Weight dropped from rest at height \(h\) above the **top of the spring**; vertical spring; Hookean; the weight is in contact with the spring only while compressing it; no dissipation.

**Steps.**

1. Positions: (1) at release, (2) at maximum compression \(d\). The weight's centre of mass falls \(h+d\) in total.
2. Energy:
   $$mg(h+d)+0+0=0+\frac12 kd^2+0$$
   (gravity's PE at (2) is zero because the reference is at the bottom of the spring.)
3. Rearrange into a quadratic in \(d\):
   $$\frac12 kd^2-mgd-mgh=0\quad\Longrightarrow\quad kd^2-2mgd-2mgh=0$$
4. Solve the quadratic and keep the **positive** root:
   $$d=\frac{2mg+\sqrt{(2mg)^2+8kmgh}}{2k}=\frac{mg+\sqrt{m^2g^2+2kmgh}}{k}$$
   equivalently
   $$d=\frac{mg}{k}\left(1+\sqrt{1+\frac{2kh}{mg}}\right)$$
5. Insert the course numbers \(m=1.20\ \mathrm{kg}\), \(h=0.80\ \mathrm{m}\), \(k=1600\ \mathrm{N/m}\), \(g=9.81\ \mathrm{m/s^2}\):
   $$d=\frac{11.772+\sqrt{138.6+2\cdot1600\cdot11.772\cdot0.80}}{1600}=\frac{11.772+\sqrt{30274.9}}{1600}=\frac{185.77}{1600}=0.1161\ \mathrm{m}\approx0.12\ \mathrm{m}$$
   (official answer: \(d=0.12\ \mathrm{m}\)).

**Final expression.** \(d=\dfrac{mg+\sqrt{m^2g^2+2kmgh}}{k}\).

**Physical interpretation.** The "+d" inside \(mg(h+d)\) is the whole point: the weight keeps converting gravitational energy into spring energy *while* compressing the spring. Forgetting it (using \(mgh\) only) gives \(d_{\text{naive}}=\sqrt{2mgh/k}=0.1085\ \mathrm{m}\), which is 6.55 % smaller than the correct \(0.1161\ \mathrm{m}\) — a small error, but one that is bigger than the 1 % the official answer rounds to, so it is worth checking.

**Where it breaks down.** It assumes the weight is released just above the spring with zero initial speed and that the spring's own mass and any damping are negligible. The negative root \(d<0\) is mathematically admissible and physically meaningless.

---
## 5. Problem categories

Ten recurrent problem types. Each entry gives the recognition cue, the method, the numbered solution steps, a verification, the mistakes that cost marks, and the paper where it appears.

### 5.1 Multi-phase motion read from an energy/velocity graph

**Recognition.** A figure with several phases (slide down a hill, launch off a ramp, fly, land) and four candidate graphs of speed or energy against time. The graph itself is *not* in the text layer, so the reasoning must be qualitative.

**Method.** Build the energy budget phase by phase, then eliminate graphs that violate it.

**Steps.** 1. List the phases in order and the energy in each: on the hill \(K\) grows from 0; on the ramp the *vertical* component of \(K\) is converted back into \(U_g\) while the horizontal component is unchanged; in the air \(U_g\to K\); at landing all \(K\to 0\). 2. Apply the two hard constraints: (a) the body starts and ends at rest, so \(v=0\) and \(K=0\) at both ends; (b) with \(v_1=0\) initially, \(U\) can never exceed the initial \(U\) — the body can never climb above its starting height. 3. Eliminate the graph that violates (a); then the one that violates (b).

**Verification.** The surviving graph must also have \(K\ge0\) throughout and show a continuous \(v\) (no jumps).

**Common mistakes.** Reading a *vertical*-launch graph as if the whole speed reversed; forgetting that the horizontal component of the speed is unchanged by gravity; assuming the maximum speed on the jump exceeds the maximum speed down the hill (it need not).

**Official answer.** Chapter 8 Problem 1 → **C** (options A and D eliminated by "starts and ends at rest", B eliminated by "potential energy can never exceed the initial potential energy").

### 5.2 Speed at a point and the friction work of a complete route

**Recognition.** A block released at height \(H\), down a smooth hill, across a rough horizontal segment of length \(L\), then up a second smooth hill to a final height \(h< H\). Question (a) asks for the speed at the end of the rough segment; question (b) asks for the work done by friction.

**Method.** Two energy equations over two different intervals — (3)→(4) for the speed, (1)→(3) for the work.

**Steps.** 1. Set the zero of \(U\) at position (3). Energy (3)→(4): \(0+\frac12mv_3^2=mgh+0\), so \(v_3=\sqrt{2gh}\). 2. Energy (1)→(3) *including* friction: \(mgH+0+W=\ 0+\frac12mv_3^2\). 3. Substitute \(v_3^2=2gh\): \(W=\frac12m(2gh)-mgH=mg(h-H)\). 4. Sign check: \(h<H\), so \(W<0\), as friction work must be.

**Verification.** \(W<0\) and \(|W|=mg(H-h)\), which is exactly the mechanical energy the block lost between the two heights.

**Common mistakes.** Using \(mgH=mg h\) (ignoring friction) to get \(v_3\); forgetting the sign of \(W\); using the *total* drop \(H\) instead of the post-rough-segment drop \(h\) in part (a).

**Official answer.** Problem 2a → **D** (\(v_3=\sqrt{2gh}\)); Problem 2b → **C** (\(W=mg(h-H)\)).

### 5.3 Elevated horizontal launch combined with an energy step

**Recognition.** A sled or a block reaches a speed \(v_1\) at the bottom, climbs a slippery ramp of height \(h\), leaves the ramp horizontally, and lands on the ground; find the horizontal distance from the ramp edge.

**Method.** Energy for the climb (to get the horizontal launch speed), then projectile kinematics for the flight.

**Steps.** 1. Energy (1)→(2): \(\frac12mv_1^2=\frac12mv_2^2+mgh\), so \(v_2^2=v_1^2-2gh\). 2. Projectile with a horizontal launch: \(x=v_2t\), \(y=h-\frac12gt^2\), hence \(y(x)=h-\frac{gx^2}{2v_2^2}\). 3. Impact at \(y=0\): \(L^2=\frac{2h\,v_2^2}{g}\). 4. Substitute: \(L=\sqrt{\frac{2h}{g}\left(v_1^2-2gh\right)}\).

**Verification.** With \(v_1=10\ \mathrm{m/s}\), \(h=3\ \mathrm{m}\), \(g=9.81\): \(v_2^2=100-58.86=41.14\ \mathrm{m^2/s^2}\), \(v_2=6.41\ \mathrm{m/s}\), \(L=\sqrt{(2\cdot3/9.81)\cdot41.14}=\sqrt{25.16}=5.02\ \mathrm{m}\approx5.0\ \mathrm{m}\).

**Common mistakes.** Forgetting the ramp's energy cost (\(v_2\ne v_1\)); using a launch angle of \(45^\circ\) by habit; confusing "distance from the edge" with "total distance from the bottom of the hill"; failing to check \(v_1^2\ge2gh\).

**Official answer.** Problem 3 → **A** (\(5.0\ \mathrm{m}\)).

### 5.4 Circular motion on a smooth track: speed vs angle and loss of contact

**Recognition.** A small block released from rest on a smooth track whose circular part has radius \(R\); asked for (a) a force diagram at point \(P\), (b) the speed as a function of the angle \(\theta\), (c) the angle at which contact is lost.

**Method.** Energy for the speed; Newton's second law in the radial direction for the contact condition.

**Steps.** 1. Zero of \(U\) at the bottom of the loop; the block starts at rest at the top, height \(2R\). 2. At angle \(\theta\) measured from the bottom, the height is \(R-R\cos\theta\). 3. Energy: \(mg(2R)=mg(R-R\cos\theta)+\frac12mv_P^2\), giving \(v_P=\sqrt{2gR(1+\cos\theta)}\). 4. Radial equation with the inward direction positive: \(m v_P^2/R=n-mg\cos\theta\). 5. Contact is lost when \(n=0\): \(v_P^2/R=-g\cos\theta\). 6. Substitute: \(2(1+\cos\theta)=-\cos\theta\), so \(\cos\theta=-2/3\) and \(\theta_c=131.8^\circ\).

**Verification.** The special case \(\theta=180^\circ\) (top) gives \(v^2=0\): a block released from rest at the top can never reach the top with any speed, so it must lose contact first — the result is self-consistent. A block given extra initial speed could complete the loop only if \(v_{\text{top}}\ge\sqrt{gR}\).

**Common mistakes.** Measuring \(\theta\) from the top instead of the bottom (giving \(v_P=\sqrt{2gR(1-\cos\theta)}\)); getting the sign of gravity's radial component wrong; writing \(n+mg\cos\theta\) instead of \(n-mg\cos\theta\); forgetting that the condition is \(n=0\) (a string/track can pull but the *contact* force vanishes).

**Official answer.** Problem 4b → \(v_P=\sqrt{2gR(1+\cos\theta)}\); Problem 4c → \(\theta_c=131.8^\circ\).

### 5.5 Vertical spring impact: maximum compression

**Recognition.** A weight of mass \(m\) dropped from height \(h\) above a vertical spring of constant \(k\); find the maximum compression \(d\).

**Method.** One energy equation containing *both* potential-energy terms; the resulting equation is a quadratic.

**Steps.** 1. Two states: (1) released at rest, \(h\) above the top of the spring; (2) at maximum compression \(d\), at rest. 2. The weight falls \(h+d\) in total, so the gravitational energy released is \(mg(h+d)\). 3. Energy: \(mg(h+d)=\frac12kd^2\). 4. Rearrange: \(kd^2-2mgd-2mgh=0\). 5. Positive root: \(d=\frac{mg+\sqrt{m^2g^2+2kmgh}}{k}\). 6. Numerically with \(m=1.20\ \mathrm{kg}\), \(h=0.80\ \mathrm{m}\), \(k=1600\ \mathrm{N/m}\): \(d=0.1161\ \mathrm{m}\approx0.12\ \mathrm{m}\).

**Verification.** The negative root is rejected as non-physical. Check \(d<h\)? Not required here, but \(d<h\) indicates a very stiff spring.

**Common mistakes.** Writing \(mgh=\frac12kd^2\) (omitting the \(mgd\) term) — this gives \(d=\sqrt{2mgh/k}=0.1085\ \mathrm{m}\), which is 6.55 % smaller than the correct \(0.1161\ \mathrm{m}\); forgetting that \(U_g\) at state (2) is not zero if the zero is set at the spring's base rather than the release point; forgetting the weight continues to accelerate while the spring compresses.

**Official answer.** Problem 5a → \(d=0.12\ \mathrm{m}\).

### 5.6 Multi-segment landscape with friction: where does the block stop?

**Recognition.** A block released at rest in a valley whose two horizontal segments have \(\mu_k=1/2\) and whose remaining segments are smooth; find the height \(h\) at which it first comes to rest.

**Method.** One energy balance over the whole route, with the friction work computed from the *total horizontal (rough) path length*.

**Steps.** 1. Zero of \(U\) at the lowest point of the landscape. The block starts at rest at height \(d+d/2=3d/2\), so \(U_1=mg(3d/2)\), \(K_1=0\). 2. The rough path is the sum of the two horizontal segments: \(\Delta s=d+\frac d2=\frac{3d}{2}\). 3. On the horizontal segments \(N=mg\) (Newton's first law, vertical equilibrium), so \(W_f=-\mu_kN\Delta s=-\frac12 mg\cdot\frac{3d}{2}=-\frac34 mgd\). 4. Energy (1)→(2): \(\frac32 mgd+0+W_f=mgh+0\). 5. Solve: \(\frac32mgd-\frac34mgd=mgh\), so \(h=\frac34 d\).

**Verification.** \(h<d\), so the block does climb above the long horizontal segment — consistent with the option list. Also \(h=0\) is excluded because the friction loss (\(3md/4\)) is smaller than the initial height (\(3md/2\)), so the block cannot stop on the way down.

**Common mistakes.** Using only *one* horizontal segment in \(\Delta s\); using \(\mu_k=1/2\) as \(N=\frac12 mg\) instead of \(f_k=\mu_k N=\frac12 mg\); forgetting that friction acts only on the horizontal segments; using the wrong reference height.

**Official answer.** Problem 6 → **D** (\(h=\frac34 d\)).

### 5.7 Pendulum released from rest: speed and tension at the bottom

**Recognition.** A pendulum of length \(R\) released from rest at angle \(\theta\) from the vertical; find the speed and the string tension when the string first becomes vertical.

**Method.** Energy for the speed; radial Newton's second law for the tension.

**Steps.** 1. Height drop: \(h=R-R\cos\theta=R(1-\cos\theta)\) (from the right triangle). 2. Energy: \(mgh=\frac12mv_2^2\), so \(v_2=\sqrt{2gR(1-\cos\theta)}\). 3. Radial equation at the bottom (upwards, towards the pivot): \(T-mg=mv_2^2/R\). 4. Substitute: \(T=mg+\frac{m\cdot2gR(1-\cos\theta)}{R}=mg(3-2\cos\theta)\).

**Verification.** Limits: \(\theta=0\) gives \(v_2=0\), \(T=mg\) (no swing); \(\theta=90^\circ\) gives \(v_2=\sqrt{2gR}\) and \(T=3mg\); \(\theta=180^\circ\) gives \(v_2=2\sqrt{gR}\) and \(T=5mg\).

**Common mistakes.** Using \(h=R\cos\theta\) instead of \(R(1-\cos\theta)\); writing \(T=mv^2/R\) and forgetting the weight at the bottom; treating the tension as \(mg(2+2\cos\theta)\).

**Official answer.** Problem 7a → \(v_2=\sqrt{2gR(1-\cos\theta)}\); Problem 7b → \(T=mg(3-2\cos\theta)\).

### 5.8 Pendulum that catches a nail: minimum nail distance

**Recognition.** A pendulum released from rest at \(90^\circ\) whose string catches a nail at distance \(d\) below the pivot; find the smallest \(d\) for which the bob still completes a full rotation.

**Method.** Radial Newton's second law (marginal condition) plus energy from the release point to the top of the *new* circle.

**Steps.** 1. Marginal rotation ⇒ tension zero at the top ⇒ \(v^2/(L-d)=g\). 2. Heights measured from the nail: release point at height \(d\), top of the new circle at height \(L-d\). 3. Energy: \(mg\,d=mg(L-d)+\frac12mv^2\), so \(v^2=g(4d-2L)\). 4. Combine: \(g(4d-2L)=g(L-d)\) ⇒ \(5d=3L\) ⇒ \(d=3L/5\).

**Verification.** \(d=3L/5>L/2\), so the bob genuinely climbs after the string catches; the new radius is \(2L/5\) and \(v_{\text{top}}^2=\frac25 gL=g(L-d)\).

**Common mistakes.** Taking the reference height at the pivot instead of at the nail (which changes the energy equation and gives the rigid-rod answer \(d=L/3\)); forgetting that the circular motion after the catch is about the *nail*, not the pivot.

**Official answer.** Problem 8a → \(d=\frac35 L\).

### 5.9 Friction on a horizontal surface: stopping distance

**Recognition.** A sliding body with initial speed \(v_0\) on a rough horizontal surface; either "how far does it travel?" or "the coefficient of friction is halved — what happens to the distance?".

**Method.** Energy balance with friction, mass cancels.

**Steps.** 1. \(K_1=\frac12mv_0^2\), \(U_1=0\), \(K_2=0\), \(U_2=0\). 2. \(\frac12mv_0^2=\mu_k mg\,\Delta s\). 3. \(\Delta s=\frac{v_0^2}{2\mu_k g}\). 4. If \(\mu_k\to\mu_k/2\) at the same \(v_0\): \(\Delta s'=\frac{v_0^2}{2(\mu_k/2)g}=2\Delta s\).

**Verification.** The result is independent of \(m\), as it must be for Coulomb friction.

**Common mistakes.** Forgetting the factor 2; using \(v_0\) instead of \(v_0^2\); using \(\mu_s\) instead of \(\mu_k\); assuming the distance is unchanged because the *work* done by friction is unchanged (the work is the same per metre, so a smaller \(\mu_k\) means fewer joules are removed per metre — the distance must grow).

**Official answer.** The May 2023 exam problem reproduced in the English deck (7 April 2026), slides 14–15: the glass travels **twice as far** when \(\mu_k\) is halved.

### 5.10 Energy curves: reading a landscape and partitioning the energy

**Recognition.** A figure showing \(U(x)\) for a particle, or a multi-part system (a bungee jumper) with several energy channels; asked where the object turns, how fast it is at a point, or how the energy is split.

**Method.** Draw the total-energy line on the landscape; read the kinetic energy as the vertical gap; for multi-part systems, keep a running ledger of \(K\), \(U_g\), \(U_s\), \(E_{\text{int}}\).

**Steps.** 1. Identify all the energy channels in the system; write \(E_{\text{tot}}=K+U_g+U_s+E_{\text{int}}\). 2. Choose a reference for each \(U\) and state it. 3. Apply \(\Delta K+\Delta U=E_{\text{int}}\) between the states of interest. 4. Turn points are where \(U(x)=E_{\text{tot}}\); equilibrium points are where \(dU/dx=0\); stability: a minimum of \(U\) is stable, a maximum is unstable, a stationary inflection is neutral. 5. For a bungee system, the elastic energy is \(\frac12kx^2\) with \(x\) the *stretch*, so it is zero until the cord is taut.

**Verification.** Check that the ledger sums to a constant (to rounding) at every stage; check that the speed goes to zero exactly where \(U=E_{\text{tot}}\).

**Common mistakes.** Setting \(U_s=\frac12 kx^2\) with \(x\) measured from the *current* position rather than the unstretched length; using the stretched length instead of the stretch; forgetting that the cord is slack (and carries no energy) before it becomes taut; reading a horizontal tangent of \(U\) as a turning point when it is an equilibrium point.

**Exam link.** Lecture 9 slide 33 poses five energy-curve questions; exam-training 2025 Q7 asks for several correct statements about bungee-jump energy curves (official correct set: A, E, H, L).

---
## 6. Common misconceptions and traps

Each entry: the wrong belief, why it is wrong, and the correct statement.

1. **"Friction destroys energy."** Friction is a force, and forces do not destroy energy; they transfer it. Friction transfers kinetic energy into internal (thermal) energy of the block and the surface. Correct statement: *the total energy of the block-plus-surface system is conserved; the mechanical part \(K+U\) is not.* The extended theorem \(\Delta K+\Delta U=E_{\text{int}}\) is the precise form (Lecture 9 slides 24–26).

2. **"Mechanical energy is always conserved."** It is conserved only if every force doing work is conservative. The moment friction or air resistance acts, \(K+U\) decreases. Correct statement: *mechanical energy is conserved iff \(W_{\text{nc}}=0\); otherwise use \(\Delta K+\Delta U=E_{\text{int}}\).*

3. **"A body always follows the path of steepest descent of \(U\)."** No. The body follows the path dictated by its momentum; the potential only supplies the force, \(F=-dU/dx\). Correct statement: *\(U(x)\) determines the force at each position, and the total energy determines the speed at each position; the trajectory is then obtained by integrating the equation of motion.*

4. **"A horizontal throw has constant speed."** Only the *horizontal* component is constant. The vertical component grows as the body falls, so the speed increases up to a maximum at the impact. Correct statement: *\(v_x\) is constant, \(v_y\) changes with \(g\), and \(v=\sqrt{v_x^2+v_y^2}\).* This is the trap in Chapter 8 Problem 1.

5. **"The speed of a body thrown upward is the same at the same height going up and coming down."** This is **true only in the absence of friction**, and it is the content of the energy method. Correct statement: *with friction, the descending speed is smaller than the ascending speed at the same height; the missing energy is \(E_{\text{int}}\).*

6. **"The final height of a sliding block depends only on the drop height."** It also depends on the length of the rough path. Correct statement: *\(h_{\text{final}} = h_{\text{initial}} - \mu_k N\Delta s / (mg)\); with \(N=mg\), \(h_{\text{final}} = h_{\text{initial}}-\mu_k\Delta s\).* This is Chapter 8 Problem 6.

7. **"The coefficient of friction is what should be halved."** The *friction force* is \(\mu_k N\); halving \(\mu_k\) halves the force and therefore doubles the stopping distance. Correct statement: *\(\Delta s = v_0^2/(2\mu_k g)\), so \(\Delta s \propto 1/\mu_k\).* This is the May 2023 exam example.

8. **"Weight is the same as gravitational potential energy."** Weight is a *force*, \(mg\), in newtons; potential energy is an *energy*, \(mgh\), in joules. They differ by a distance. Correct statement: *\(U_g=mgh\) is the energy; \(mg\) is the force that conserves it.*

9. **"Potential energy belongs to the object."** Gravitational potential energy belongs to the *system* of the body and the Earth; elastic potential energy belongs to the spring. Correct statement: *\(U_g\) is a property of the Earth–body configuration; changing the body's mass changes \(U_g\).*

10. **"The zero of potential energy is unique."** It is arbitrary; only differences matter. Correct statement: *any additive constant in \(U\) is unobservable; fix \(U=0\) at a stated reference (the ground, the bottom of the loop, the nail) and use it consistently.*

11. **"The height a body reaches tells you nothing about its speed there."** It tells you the *minimum* speed. Correct statement: *\(v^2=v_0^2+2g(h_0-h)\) only if all forces are conservative; otherwise \(v^2=v_0^2+2g(h_0-h)+2W_{\text{nc}}/m\).*

12. **"On a circular track, the block stays on the track because the track pushes it hard enough."** The contact force is set by the dynamics and can fall to zero. Correct statement: *the block leaves the track when \(n=0\); for a block released from rest at the top of a loop this happens at \(\theta_c=131.8^\circ\).*

13. **"A string can push the bob."** A string can only pull. Correct statement: *the tension must satisfy \(T\ge0\); when the required \(T\) would be negative, the string goes slack and the bob follows a parabola (or a rigid rod, which can push).* This is what limits the nail distance to \(d=3L/5\).

14. **"At the top of a loop, the centripetal acceleration is provided by the normal force only."** At the top of an *inside-of-the-loop* ride, gravity also points toward the centre and contributes. Correct statement: *\(n+mg=mv^2/R\) at the top, so a minimum speed \(v\ge\sqrt{gR}\) is needed to keep contact.* The marginal case \(v=\sqrt{gR}\) is exactly the condition used in Problem 8.

15. **"A spring stores the same energy whether you compress or stretch it."** This one is **true**, and students often doubt it: \(U_s=\frac12 kx^2\) depends on \(x^2\), so \(+x\) and \(-x\) store equal energy. Correct statement: *the elastic energy is symmetric in the displacement from the unstretched length; the force is not (\(F=-kx\) reverses sign).*

16. **"The maximum compression of the spring equals the free-fall drop."** The weight keeps falling while the spring compresses. Correct statement: *the weight falls \(h+d\), so \(mg(h+d)=\frac12kd^2\); omitting the \(d\) underestimates the compression by 6.55 % (0.1085 m instead of 0.1161 m).*

17. **"Energy conservation tells you the time of flight."** It does not. Energy gives the speed at each position; the time requires either kinematics or integration of \(dx/dt=v(x)\). Correct statement: *the energy method is a shortcut around the dynamics, not a replacement for them.*

18. **"A faster body has more kinetic energy, so it travels further on a rough surface."** True in this case, but the relevant relation is quadratic. Correct statement: *\(\Delta s \propto v_0^2\), so doubling the speed quadruples the stopping distance.*

19. **"Because \(g=9.81\), every answer must use 9.81."** The course uses 9.81 m/s² by default, but the sources are not uniform: the August 2023 bungee-jump exam problem states \(g=9.82\ \mathrm{m/s^2}\) explicitly, and the formula booklet is quoted with the value in force. Correct statement: *use the value printed in the problem; quote the value used in your solution.*

20. **"An MCQ option that looks dimensionally wrong can be eliminated — but a dimensionally correct option is not thereby right."** Several options in the chapter-8 sheet are dimensionally equivalent (\(v=\sqrt{2gh}\) vs \(v=\sqrt{2g(h-H)}\) vs \(v=\sqrt{gh}\)). Correct statement: *use dimensions to eliminate, then physics to choose.*

---

## 7. Calculator specifications

Five calculators for the website (`#calculators` section). All follow the `Phys.calculator(spec)` API in CONVENTIONS §6: `{id, title, equation, description, fields:[{key,label,unit,value,step}], solve(v)}` returning `{result, steps[], method, warning}` or `{error, steps[]}`. **Never hard-code a numerical answer** — `solve(v)` must recompute from the field values every time the user presses Solve. Every field carries a `step`; every field has a documented range and the solver must return an `error` string (not `NaN`, not `Infinity`) when a value is out of range.

### 7.1 `energy-loop-speed-angle`

| Property | Value |
|---|---|
| **Title** | Block on a circular track: speed and loss of contact |
| **Equation** | \(v_P=\sqrt{2gR(1+\cos\theta)}\); \(\cos\theta_c=-\tfrac23\) |
| **Description** | Speed of a block released from rest at the top of a smooth circular track of radius \(R\), evaluated at angle \(\theta\) measured from the bottom of the loop, together with the angle at which the block loses contact with the track. |
| **Fields** | `R` — "Track radius" — m — default `2.00` — step `0.1` — range \(0.1\le R\le1000\). `theta` — "Angle from bottom" — deg — default `90` (the worked test case in the row below, and the value the built calculator uses) — step `1` — range \(0\le\theta\le360\). `g` — "g" — m/s² — default `9.81` — step `0.01` — range \(1\le g\le30\). `m` — "Block mass" — kg — default `1.00` — step `0.1` — range \(0.001\le m\le10000\) (not needed for the speed, but reported so the user can see the mass cancels). |
| **Unknown solved** | \(v_P\) (m/s), the angle \(\theta_c\) (deg) at which contact is lost, and the speed at that angle. |
| **Solve algorithm** | 1. Convert \(\theta\) to radians. 2. \(v_P^2=2gR(1+\cos\theta)\). 3. If the radicand is \(<0\) (only possible for \(\theta>180^\circ\) where \(\cos\theta<-1\) is impossible, so it is never negative for physical input) return the value anyway; note that \(v_P\) is defined for all \(\theta\in[0,360^\circ]\). 4. Contact: set \(n=0\), i.e. \(v_P^2/R=-g\cos\theta\), substitute to get \(2(1+\cos\theta)=-\cos\theta\), so \(\cos\theta_c=-2/3\) and \(\theta_c=\arccos(-2/3)=2.30052\ \mathrm{rad}=131.810^\circ\). 5. Report \(v_c=\sqrt{2gR(1-2/3)}=\sqrt{2gR/3}\). |
| **Validation** | \(R>0\); \(0\le\theta\le360\); \(g>0\). A negative \(R\) returns `error: "Track radius R must be positive."`. |
| **Steps displayed** | (i) height above the bottom \(y=R-R\cos\theta\); (ii) energy equation \(mg(2R)=mgy+\frac12mv_P^2\); (iii) \(v_P^2=2gR(1+\cos\theta)\); (iv) radial equation \(mv_P^2/R=n-mg\cos\theta\); (v) \(n=0\Rightarrow\cos\theta_c=-2/3\). |
| **Method** | "Energy conservation with the reference for potential energy at the bottom of the loop, then Newton's second law in the radial direction with the contact condition \(n=0\)." |
| **Verification** | Mass cancels entirely — the result must be independent of `m`; state this in the output. Also report \(v_P\) at \(\theta=180^\circ\) (should be \(0\)) and confirm \(\theta_c\) is unchanged by \(R\). |
| **Worked test case** | \(R=2.00\ \mathrm{m}\), \(\theta=90^\circ\), \(g=9.81\): \(v_P=\sqrt{2\cdot9.81\cdot2\cdot(1+0)}=\sqrt{39.24}=6.26\ \mathrm{m/s}\); \(\theta_c=131.8^\circ\); \(v_c=\sqrt{2\cdot9.81\cdot2/3}=3.62\ \mathrm{m/s}\). |

### 7.2 `energy-spring-compression`

| Property | Value |
|---|---|
| **Title** | Maximum compression of a vertical spring |
| **Equation** | \(\tfrac12 kd^2=mg(h+d)\;\Longrightarrow\;d=\dfrac{mg+\sqrt{m^2g^2+2kmgh}}{k}\) |
| **Description** | A weight dropped from rest a height \(h\) above the top of a vertical spring compresses it by \(d\) at maximum compression. |
| **Fields** | `m` — "Mass" — kg — default `1.20` — step `0.05` — range \(0.01\le m\le1000\). `h` — "Drop height above spring" — m — default `0.80` — step `0.05` — range \(0\le h\le1000\). `k` — "Spring constant" — N/m — default `1600` — step `10` — range \(1\le k\le10^6\). `g` — "g" — m/s² — default `9.81` — step `0.01` — range \(1\le g\le30\). |
| **Unknown solved** | Maximum compression \(d\) (m), the spring energy \(\frac12kd^2\) (J), and the speed at the moment the spring first makes contact (just before compression): \(v=\sqrt{2gh}\). |
| **Solve algorithm** | 1. Compute the quadratic \(kd^2-2mgd-2mgh=0\). 2. Discriminant \(\Delta=(2mg)^2+8kmgh\). 3. \(d=\dfrac{2mg+\sqrt{\Delta}}{2k}\) (positive root). 4. Report the rejected root in the steps so the user sees why it was dropped. 5. Contact speed \(v_c=\sqrt{2gh}\). |
| **Validation** | \(k>0\) (error: "Spring constant must be positive."); \(m>0\); \(h\ge0\). \(h=0\) is legal and gives \(d=2mg/k\). |
| **Steps displayed** | (i) the weight falls \(h+d\); (ii) \(mg(h+d)+0+0=0+\frac12kd^2+0\); (iii) the quadratic; (iv) the two roots \(d_\pm\) and the selection of \(d_+\); (v) the spring energy and the contact speed. |
| **Method** | "Energy conservation including both the gravitational and the elastic potential energy; the maximum compression is the turning point where the kinetic energy is zero." |
| **Verification** | Cross-check against the "naive" value \(d_{\text{naive}}=\sqrt{2mgh/k}\) and report the percentage difference; with the course numbers this shows why the \(+d\) matters (0.1085 m vs 0.1161 m, i.e. the naive value is 6.55 % too small). |
| **Worked test case** | \(m=1.20\ \mathrm{kg}\), \(h=0.80\ \mathrm{m}\), \(k=1600\ \mathrm{N/m}\): \(d=0.1161\ \mathrm{m}\), official answer **0.12 m**; spring energy \(10.8\ \mathrm{J}\); contact speed \(3.96\ \mathrm{m/s}\). |

### 7.3 `energy-friction-stop-distance`

| Property | Value |
|---|---|
| **Title** | Stopping distance and the effect of changing the friction coefficient |
| **Equation** | \(\Delta s=\dfrac{v_0^2}{2\mu_k g}\) |
| **Description** | A body slides on a rough horizontal surface (\(\mu_k\) constant, \(N=mg\)) and stops. The calculator also reports what happens if the coefficient of kinetic friction is halved or doubled, and the thermal energy produced. |
| **Fields** | `v0` — "Initial speed" — m/s — default `5.00` — step `0.1` — range \(0\le v_0\le10^4\). `mu_k` — "Kinetic friction coefficient" — — default `0.30` — step `0.01` — range \(0<\mu_k\le10\). `g` — "g" — m/s² — default `9.81` — step `0.01` — range \(1\le g\le30\). `m` — "Mass" — kg — default `2.00` — step `0.1` — range \(0.001\le m\le10^6\) (reported to show it cancels in the distance but not in the thermal energy). |
| **Unknown solved** | Stopping distance \(\Delta s\) (m), the frictional work \(W_f\) (J), the thermal energy \(E_{\text{int}}\) (J), and the distance for \(\mu_k/2\) and \(2\mu_k\). |
| **Solve algorithm** | 1. \(\frac12mv_0^2=\mu_k mg\Delta s\). 2. \(\Delta s=v_0^2/(2\mu_k g)\). 3. \(E_{\text{int}}=\mu_k mg\Delta s=\frac12mv_0^2\). 4. Halved coefficient: \(\Delta s' = 2\Delta s\); doubled: \(\Delta s''=\Delta s/2\). |
| **Validation** | \(\mu_k>0\) (error: "mu_k must be greater than zero; the distance diverges as mu_k approaches 0."); \(v_0\ge0\); \(g>0\). |
| **Steps displayed** | (i) the energy balance; (ii) \(N=mg\) from Newton's first law; (iii) \(\Delta s\); (iv) the scaled distances; (v) the thermal energy. |
| **Method** | "Energy balance with friction as the only non-conservative force; the mass cancels from the distance but not from the energy." |
| **Verification** | The distance must be independent of `m`; the thermal energy must equal \(\frac12mv_0^2\) exactly. |
| **Worked test case** | \(v_0=5.00\ \mathrm{m/s}\), \(\mu_k=0.30\), \(g=9.81\), \(m=2.00\): \(\Delta s=25/(2\cdot0.30\cdot9.81)=4.25\ \mathrm{m}\); with \(\mu_k\) halved: \(8.49\ \mathrm{m}\); \(E_{\text{int}}=25.0\ \mathrm{J}\). |

### 7.4 `energy-valley-stop-height`

| Property | Value |
|---|---|
| **Title** | Where does the block stop in the valley? |
| **Equation** | \(\tfrac32 mgd-\mu_k mg\,\Delta s=mgh\), with \(\Delta s=\tfrac32 d\) |
| **Description** | A block released at rest in a valley whose two horizontal segments have coefficient of kinetic friction \(\mu_k\) and whose other segments are smooth. The block starts at height \(3d/2\) above the lowest point; the total rough horizontal path is \(3d/2\). The calculator returns the height at which the block first comes to rest. |
| **Fields** | `d` — "Characteristic length d" — m — default `2.00` — step `0.1` — range \(0.1\le d\le10^4\). `mu_k` — "Friction coefficient on the horizontal segments" — — default `0.50` — step `0.05` — range \(0\le\mu_k\le10\). `g` — "g" — m/s² — default `9.81` — step `0.01` — range \(1\le g\le30\). `m` — "Mass" — kg — default `1.00` — step `0.1` — range \(0.001\le m\le10^6\). |
| **Unknown solved** | \(h\) (m), the frictional work \(W_f\) (J), and the ratio \(h/d\). |
| **Solve algorithm** | 1. \(U_1=mg(3d/2)\), \(K_1=0\). 2. \(\Delta s=d+d/2=3d/2\). 3. \(W_f=-\mu_k N\Delta s=-\mu_k mg(3d/2)\). 4. \(mgh=\frac32mgd-\frac32\mu_k mgd\), so \(h=d(\frac32-\frac32\mu_k)\). 5. Report \(h/d\). |
| **Validation** | \(d>0\), \(\mu_k\ge0\). If \(\mu_k\ge1\) the block does not reach the far side (\(h\le0\)): return `warning: "With mu_k >= 1 the block loses all its energy before climbing; it stops on the way down."` and set \(h=\max(h,0)\). If \(\mu_k>1\), \(h<0\) is returned as `0` with that warning. |
| **Steps displayed** | (i) reference at the lowest point; (ii) \(\Delta s\); (iii) \(N=mg\); (iv) \(W_f\); (v) the energy balance and \(h=\frac34 d\) for the course value \(\mu_k=\frac12\). |
| **Method** | "One energy balance over the whole route; friction is counted once, over the total rough path length." |
| **Verification** | With the course values (\(\mu_k=1/2\)) the calculator must return \(h=\frac34 d\), official answer **D**. Mass must cancel. |
| **Worked test case** | \(d=2.00\ \mathrm{m}\), \(\mu_k=0.50\): \(h=1.50\ \mathrm{m}\); \(h/d=0.75\); \(W_f=-3mgd/4=-14.7\ \mathrm{J}\) for \(m=1.00\ \mathrm{kg}\). |

### 7.5 `energy-pendulum-nail-depth`

| Property | Value |
|---|---|
| **Title** | Pendulum, nail and the tension at the bottom |
| **Equation** | \(v_2=\sqrt{2gR(1-\cos\theta)}\), \(T=mg(3-2\cos\theta)\), \(d_{\min}=\tfrac35 L\) |
| **Description** | A pendulum of length \(R\) released from rest at angle \(\theta\); the calculator returns the speed at the bottom, the string tension at the bottom, and — for a separate nail sub-question — the minimum nail distance \(d\) for a full rotation of a pendulum of length \(L\) released from \(90^\circ\). |
| **Fields** | `R` — "Pendulum length" — m — default `1.00` — step `0.05` — range \(0.05\le R\le1000\). `theta` — "Release angle from vertical" — deg — default `60` — step `1` — range \(0\le\theta\le180\). `m` — "Bob mass" — kg — default `0.50` — step `0.05` — range \(0.001\le m\le10^5\). `g` — "g" — m/s² — default `9.81` — step `0.01` — range \(1\le g\le30\). `L` — "String length for the nail case" — m — default `1.00` — step `0.05` — range \(0.05\le L\le1000\) (only used for \(d_{\min}\)). |
| **Unknown solved** | \(v_2\) (m/s), \(T\) (N), \(d_{\min}\) (m), the new rotation radius \(L-d_{\min}\) (m), and the top-of-circle speed. |
| **Solve algorithm** | 1. \(h=R(1-\cos\theta)\). 2. \(v_2=\sqrt{2gh}\). 3. \(T=mg+mv_2^2/R=mg(3-2\cos\theta)\). 4. Nail: \(v_{\text{top}}^2=g(L-d)\) (marginal, \(T=0\)); energy from the release point at height \(d\) above the nail to the top of the new circle at height \(L-d\) above the nail: \(mgd=mg(L-d)+\frac12mv_{\text{top}}^2\), i.e. \(v_{\text{top}}^2=g(4d-2L)\). 5. Equate: \(g(4d-2L)=g(L-d)\) ⇒ \(d=3L/5\). |
| **Validation** | All lengths positive; \(0\le\theta\le180\); \(m,g>0\). A negative length returns `error: "Pendulum length must be positive."` |
| **Steps displayed** | (i) the geometry \(h=R(1-\cos\theta)\); (ii) the energy step; (iii) the radial equation \(T-mg=mv_2^2/R\); (iv) the nail energy balance with the heights measured from the nail; (v) the marginal-rotation condition. |
| **Method** | "Energy conservation plus Newton's second law in the radial direction; the marginal rotation case is the one where the string tension vanishes at the top of the new circle." |
| **Verification** | At \(\theta=0\): \(v_2=0\), \(T=mg\). At \(\theta=90^\circ\): \(v_2=\sqrt{2gR}\), \(T=3mg\). At \(\theta=180^\circ\): \(T=5mg\). The nail result \(d=3L/5\) is independent of \(m\) and \(g\). |
| **Worked test case** | \(R=1.00\ \mathrm{m}\), \(\theta=60^\circ\), \(m=0.50\ \mathrm{kg}\): \(h=0.500\ \mathrm{m}\), \(v_2=3.13\ \mathrm{m/s}\), \(T=9.81\ \mathrm{N}\); for \(L=1.00\ \mathrm{m}\): \(d_{\min}=0.600\ \mathrm{m}\), new radius \(0.400\ \mathrm{m}\). |

---
## 8. Simulation specifications

Three simulations for the website (`#simulations` section). All use `Phys.canvasStage(canvas, opts)` with `{padding, xMin, xMax, yMin, yMax, xLabel, yLabel, equalScale, grid}` and the helpers `stage.X(x)`, `stage.Y(y)`, `stage.drawGrid()`, `stage.theme()`, `stage.arrow(x1,y1,x2,y2,opts)`, `stage.label(x,y,text,opts)`. Any animation uses `Phys.animate` with a **fixed-timestep accumulator** (never a variable `dt` tied to the frame rate), so the physics is reproducible and frame-rate independent. Colours must come from `stage.theme()` so the dark-mode variant works; no hard-coded hex colours outside the theme.

### 8.1 `energy-landscape`

**Purpose.** Make \(F=-dU/dx\) tangible: the student moves a marker along a potential-energy curve and sees the force arrow respond.

**Governing equations.** \(F(x)=-dU/dx\); \(v(x)=\pm\sqrt{2(E_{\text{tot}}-U(x))/m}\).

**Model assumptions.** 1-D motion; a single conservative force; massless test particle; the total energy \(E_{\text{tot}}\) is set by the initial conditions and is constant.

**Adjustable parameters.**
- Potential shape — a selector with four presets: `harmonic` \(U=\frac12kx^2\); `gravity` \(U=mgx\) (a straight line); `double-well` \(U=a(x^2-b^2)^2\); `custom` (cubic spline through draggable control points).
- `k` — spring constant — 0.2 to 20 N/m (default 2.0) — only for the harmonic preset.
- `m` — particle mass — 0.1 to 10 kg (default 1.0).
- `E_tot` — total energy — set automatically from the initial position, but draggable along a slider to show the effect of changing the initial energy; range: the minimum of \(U\) to the maximum of \(U\) on screen.
- `x0` — initial position — draggable on the canvas.

**Canvas drawing.**
- Axes: \(x\) (m) horizontal, \(U\) (J) vertical; grid on; equal scale off.
- The potential curve \(U(x)\) drawn as a thick line in the primary series colour.
- A horizontal dashed line at \(E_{\text{tot}}\) in the accent colour, labelled "total energy".
- The particle drawn as a filled circle at \(x\), moving on the curve.
- A force arrow at the particle, horizontal, length \(\propto |F|\) with a sign indicated by direction (right = positive \(F\)), colour-coded by sign.
- A kinetic-energy bar from the curve up to the \(E_{\text{tot}}\) line at the particle's \(x\), labelled "K".
- Readout panel: \(x\), \(U(x)\), \(K\), \(F=-dU/dx\), and \(v\).
- Legend: potential curve, total-energy line, force arrow, kinetic-energy bar.

**What is graphed.** \(U(x)\) with the \(E_{\text{tot}}\) line and the live \(F\) and \(K\).

**Analytic comparison.** The arrow length is computed from the analytic derivative of the preset (e.g. \(F=-kx\) for the harmonic well), not from a finite difference, and the simulation prints both the analytic and the numerically differentiated values so the student can see they agree.

**Interpretation text (shown under the canvas).** "The force is the negative slope of the curve. Where the curve is flat the force vanishes. Where the total-energy line touches the curve the body stops — that is a turning point. Where the curve itself has a horizontal tangent the body can rest: a minimum of \(U\) is stable, a maximum is unstable."

**Exercises/exam questions illustrated.** Chapter 8 Problem 6 (friction-free energy landscape) and Lecture 9 slide 33 (the five energy-curve questions); the "which statements are true" style of training-exam Q7.

### 8.2 `energy-bungee-partition`

**Purpose.** Reproduce the bungee-jump energy-curve question (training exam Q7, official correct set **A, E, H, L**) as an interactive plot, and give the four curves their physical meaning.

**Governing equations.** For a fall distance \(x\) measured downward from the bridge:
- free fall (\(0\le x\le l\)): \(U_g=mgx\) (with \(U_g(0)=0\), downward positive), \(U_s=0\), \(K=mgx\), \(E_{\text{tot}}=mgl\).
- rope stretching (\(x>l\), stretch \(s=x-l\)): \(U_g=mgx\), \(U_s=\frac12ks^2\), \(K=E_{\text{tot}}-U_g-U_s\), \(E_{\text{tot}}\) constant.
- The lowest point is where \(K=0\), i.e. \(mgx+\frac12k(x-l)^2=mgl\).

**Model assumptions.** Massless, Hookean rope; no air resistance; the rope is slack (stores no energy) until \(x=l\); the jumper is a point mass; \(g\) constant.

**Adjustable parameters.**
- `m` — jumper mass — 40 to 120 kg (default 90.0, matching the August 2023 exam example).
- `l` — unstretched rope length — 5 to 30 m (default 20.0, matching training-exam Q7).
- `k` — rope spring constant — 20 to 500 N/m (default 120).
- `g` — 9.81 or 9.82 selectable (default 9.82, matching the August 2023 problem statement).
- `h_bridge` — bridge height above the water — 10 to 60 m (default 30.0).
- `m_jumper` — jumper height — 1.0 to 2.5 m (default 2.00); used to compute the drop of the centre of mass.

**Canvas drawing.**
- Axes: fallen distance \(x\) (m) horizontal, energy (kJ) vertical; grid on.
- Four curves, colour-coded from `stage.theme()` and identified in the legend:
  (i) \(U_g\): a straight line rising from 0 with slope \(mg\) — *gravity raises the potential energy as you fall, because the reference is at the bridge*;
  (ii) \(U_s\): zero until \(x=l\), then a parabola — *the rope stores energy only once it is taut*;
  (iii) \(K\): rises linearly, then falls to zero — *kinetic energy is always positive and vanishes at the lowest point*;
  (iv) \(E_{\text{tot}}\): a horizontal line — *only conservative forces act, so mechanical energy is constant*.
- A vertical dashed marker at \(x=l\) labelled "rope becomes taut" and another at the lowest point \(x_{\min}\) labelled "lowest point".
- Optional: a small inset drawing of the jumper and rope at the current \(x\).

**Analytic comparison.** The plot is drawn from the closed-form expressions above; a numerical integrator (velocity Verlet on \(\ddot x=g-\frac{k}{m}\max(0,x-l)\)) is run in parallel and its \(K(x)\) is overlaid as a dotted line to demonstrate that it agrees with the analytic curve to within the integrator tolerance.

**Interpretation text.** "Only conservative forces act, so the total mechanical energy is constant (iv). The gravitational potential energy changes linearly with the fallen distance (i). The elastic potential energy is zero while the rope is slack and grows quadratically once the rope is stretched (ii). The kinetic energy is always positive and vanishes at the lowest point (iii)."

**Exercises/exam questions illustrated.** Training exam Q7 (official answer **A, E, H, L**); the August 2023 bungee-jump exam problem (spring constant from the lowest point, and the speed just before the rope becomes taut).

### 8.3 `energy-loop-track`

**Purpose.** Show that the analytic \(v_P=\sqrt{2gR(1+\cos\theta)}\) and the numerical integration agree, and that the contact force \(n\) hits zero at \(\theta_c=131.8^\circ\).

**Governing equations.** \(m v^2/R = n - mg\cos\theta\); \(v_P^2=2gR(1+\cos\theta)\); tangential equation \(\dot v=-g\sin\theta\) (for \(\theta\) measured from the bottom, the tangential direction of motion).

**Model assumptions.** Smooth (frictionless) track; the block is a particle; it is released from rest at the top of the loop; the contact force is unilateral (it cannot pull); when \(n\le0\) the block leaves the track and follows a ballistic path.

**Adjustable parameters.**
- `R` — loop radius — 0.2 to 5 m (default 1.0).
- `m` — block mass — 0.1 to 20 kg (default 1.0).
- `v0_top` — initial speed at the top of the loop — 0 to 10 m/s (default 0; values above \(\sqrt{gR}\) keep the block on the track all the way round).
- `g` — 1 to 30 m/s² (default 9.81).
- `show_numeric` — toggle for the numerical overlay.

**Canvas drawing.**
- The circular track drawn as an arc of radius \(R\) centred on the loop centre, with the release point at the top and the bottom of the loop at the origin of the stage.
- The block as a filled square on the track, animated.
- At the block: the normal-force arrow (inward, length \(\propto n\), colour-coded, fading to zero at the contact limit) and the gravity arrow (always drawn, labelled \(mg\)).
- A dashed radial line from the loop centre to the block, labelled with the angle \(\theta\) measured from the bottom.
- A secondary small panel (or an inset canvas) plotting \(n(\theta)\) with the zero line marked and the point where it crosses labelled \(\theta_c=131.8^\circ\).
- A readout of \(\theta\), \(v\), \(n\), and \(E_{\text{mech}}=K+U\).

**What is graphed.** \(n(\theta)\) on the inset panel; the block's motion on the main canvas.

**Analytic comparison.** The analytic \(v(\theta)\) and the analytic \(\theta_c=\arccos(-2/3)=131.8^\circ\) are drawn as reference lines; the numerical trajectory (RK4 on the tangential equation with the unilateral contact condition) must agree.

**Interpretation text.** "The block leaves the track when the normal force becomes zero. For a block released from rest at the top this happens at \(\theta_c=\cos^{-1}(-2/3)=131.8^\circ\), i.e. \(48.2^\circ\) past the horizontal. Give the block an initial speed at the top and it can complete the loop; the minimum is \(v_{\text{top}}=\sqrt{gR}\)."

**Exercises/exam questions illustrated.** Chapter 8 Problem 4b–c; the loop-the-loop variant of Chapter 8 Problem 7 (pendulum) and Problem 8 (nail) — both are the same "circular motion + contact condition" skill.

---
## 9. Exercise index

### 9.1 Index table

| id | Description | Concept | Required equations | Method | Official answer | Source |
|---|---|---|---|---|---|---|
| CH8-P1 | Snowboarder: which graph of the jump is correct? | 5.1 multi-phase energy/velocity graph | \(K=\frac12mv^2\), \(U=mgh\), \(\Delta K+\Delta U=0\) | Qualitative energy budget per phase; two constraints (starts/ends at rest; \(U\le U_{\text{initial}}\)) | **C** | `Exercises_and_Solutions/Problems_in_chapter_8_Physics.pdf` p.1 |
| CH8-P2a | Block slides from height \(H\), across a rough segment, up to height \(h\): speed at (3) | 5.2 speed from a height difference | \(\frac12mv_3^2=mgh\) | Energy (3)→(4) with the reference at (3) | **D** \(v_3=\sqrt{2gh}\) | same, p.2 |
| CH8-P2b | Same system: the work done by friction on the segment of length \(L\) | 5.2 friction work from a closed budget | \(\Delta K+\Delta U=W_f\), \(W_f=mg(h-H)\) | Energy (1)→(3) including friction | **C** \(W=mg(h-H)\) | same, p.2 |
| CH8-P3 | Sled at 10 m/s climbs a 3 m ramp, leaves horizontally: horizontal distance | 5.3 elevated horizontal launch | \(v_2^2=v_1^2-2gh\), \(y(x)=h-\frac{gx^2}{2v_2^2}\) | Energy up the ramp, then projectile kinematics | **A** \(5.0\ \mathrm{m}\) | same, p.3 |
| CH8-P4a | Force diagram for a block on a circular track at \(P\) | 5.4 circular motion | — | Draw \(n\) (inward) and \(mg\) (down) with a radial axis | diagram (no option) | same, p.4 |
| CH8-P4b | Speed as a function of the angle \(\theta\) on the circular track | 5.4 | \(v_P=\sqrt{2gR(1+\cos\theta)}\) | Energy with the reference at the bottom of the loop | \(v_P=\sqrt{2gR(1+\cos\theta)}\) | same, p.4 |
| CH8-P4c | The angle at which the block loses contact | 5.4 | \(n=0\Rightarrow\cos\theta_c=-\frac23\) | Radial Newton's second law | \(\theta_c=131.8^\circ\) | same, p.4 |
| CH8-P5 | Weight \(m=1.20\ \mathrm{kg}\) dropped \(h=0.80\ \mathrm{m}\) onto a spring \(k=1600\ \mathrm{N/m}\): maximum compression | 5.5 spring impact | \(\frac12kd^2=mg(h+d)\) | One energy equation, two potential terms, quadratic | \(d=0.12\ \mathrm{m}\) | same, p.4 |
| CH8-P6 | Block in a valley with two rough horizontal segments (\(\mu_k=\frac12\)): height at which it first stops | 5.6 landscape with friction | \(\frac32mgd-\frac34mgd=mgh\) | Energy over the whole route; total rough path \(\Delta s=\frac32 d\) | **D** \(h=\frac34 d\) | same, p.5 |
| CH8-P7a | Pendulum of length \(R\) released at \(\theta\): speed when the string is first vertical | 5.7 pendulum | \(v_2=\sqrt{2gR(1-\cos\theta)}\) | Energy, height \(h=R(1-\cos\theta)\) | \(v_2=\sqrt{2gR(1-\cos\theta)}\) | same, p.6 |
| CH8-P7b | Same: the tension when the string is first vertical | 5.7 | \(T=mg(3-2\cos\theta)\) | Radial Newton's second law | \(T=mg(3-2\cos\theta)\) | same, p.6 |
| CH8-P8 | Pendulum released from \(90^\circ\) whose string catches a nail at depth \(d\): smallest \(d\) for a full rotation | 5.8 pendulum and nail | \(d=\frac35 L\) | Marginal rotation \(v^2=g(L-d)\) + energy | \(d=\frac35 L\) | same, p.7 |
| EXAM-2023-05 | Bartender's glass slides across the counter; \(\mu_k\) is halved — how far does it go? | 5.9 friction stopping distance | \(\Delta s=v_0^2/(2\mu_k g)\) | Energy balance; \(\Delta s\propto1/\mu_k\) | **twice as far** | `content/Energy_consv/Energy Conservation Copy.pdf` slides 14–15 (reproduces the May 2023 exam problem) |
| EXAM-2023-08 | Bungee jumper: student 90.0 kg, 2.00 m tall, bridge 30.0 m above the river, elastic 10.0 m unstretched, \(g=9.82\) — speed before the elastic stretches, and the spring constant when the head touches the water | 5.10 energy partition, §2.4, §2.6 | \(v=\sqrt{2g\,l}\); \(mg\,\Delta h=\frac12kx^2\) | Two-stage energy balance | **no official solution available** — reconstructed in §12; \(v\approx14.0\ \mathrm{m/s}\), \(k\approx1.3\times10^2\ \mathrm{N/m}\) | `content/Energy_consv/Energy Conservation Copy.pdf` slides 16–18 |
| EXAM-2019-Q9 | Pendulum (100 kg bob, 2.0 m) swung to 1.0 m above its lowest point; a 50 kg child jumps on the bob at the bottom: the change in angle at the new maximum height | 5.7 pendulum + energy landscape | \(v=\sqrt{2gh}\), momentum, \(\frac12mv^2=mgh'\) | Energy to the bottom, inelastic collision (momentum), energy to the new top | **F** (21°) | `Exams_201905_English_Exam_pdf.txt` Q9 + `Exams_201905_English_Answers_pdf.txt` |
| EXAM-2019-Q10 | A mass between two springs of constants \(k_1,k_2\), displaced to \(x=A\) and released: the velocity as a function of displacement | 2.7 / 4 D6 energy landscape | \(U=\frac12(k_1+k_2)x^2\), \(v(x)=\sqrt{\frac{2}{m}(E-U)}\) | Energy conservation with \(U(x)\) | **C** | same, Q10 |
| TRAIN-2024-Q6 | Ski jumper, 95.3 kg, 130 m drop, landing speed 28.0 m/s: thermal energy generated | 5.10 thermal energy balance | \(E_v=mgh-\frac12mv^2\) | Energy balance; identify the missing energy | **C** \(E_v=84.2\ \mathrm{kJ}\) | `Exam_training_Physics_PF_10060_2025.pdf` Q6 (Physics (PG) December 2024 training exam, 20 MCQ) + solutions |
| TRAIN-2024-Q7 | Bungee jumper with a 20 m rope: which of the four energy curves is which? | 5.10 reading energy curves | \(U_g=mgx\), \(U_s=\frac12ks^2\), \(E_{\text{tot}}=\text{const}\) | Identify each curve from its shape | **A, E, H, L** | same, Q7 + solutions |
| TRAIN-2024-Q8 | Skier at constant velocity down a 21.3° slope: the air-resistance force | 5.9 / force balance on a slope | \(F_{\text{air}}=mg\sin\theta-\mu_k mg\cos\theta\) | Force balance along the slope | **D** \(F_l=265\ \mathrm{N}\) | same, Q8 + solutions |
| EXAM-2025-Q9 | Curling stone sliding on ice: the kinetic friction coefficient | 5.9 friction | \(W_f=-\mu_k N\Delta s\) | Read from the given deceleration (no numerical solution needed) | **A** \(\mu_k\cong0.01\) | `Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt` Q9 (2 June 2025, 15 MCQ, 2 h) |
| EXAM-2025-Q10 | Pendulum with a horizontal speed at the bottom: the string force when the string is horizontal | 5.7 pendulum | \(v_2^2=v^2-2gR\), \(T=mv_2^2/R\) | Energy for the rise, then the radial equation (gravity is perpendicular to the string) | **F** \(T=80.4\ \mathrm{N}\) | same, Q10 |
| EXAM-2025-Q11 | Two blocks and a free spring on a smooth table: the speed of block A | 5.2 / energy and momentum | \(\frac12mv^2=\frac12kx^2\), momentum | Energy + momentum conservation | **D** \(3\ \mathrm{m/s}\) | same, Q11 |
| EXAM-2024-Q7 | Two people pull a horizontal spring apart by \(\Delta x_A\) and \(\Delta x_B\): the force on each | 2.4 elastic PE | \(F=-k\,\Delta x\) | Hooke's law with the total extension \(\Delta x_A+\Delta x_B\) | **E, F** | `..._202412_Exam_pdf.txt` Q7 + `..._202412_Answers_pdf.txt` (Dec 2024, 26 MCQ) |
| EXAM-2025-12-Q8 | Cyclist rolls up a hill against a tailwind: the work done by the wind | 2.6 extended energy theorem | \(\Delta K+\Delta U=W_{\text{nc}}\) | Work–energy with gravity and wind | **A** \(W=+399\ \mathrm{J}\) (computed; no answer key in the workspace) | `..._20251222_pdf.txt` Q8 (22 Dec 2025, 24 MCQ, 4 h) |

### 9.2 Worked solution guide — basic level

**CH8-P3 (sled and ramp).** Step 1: energy from the bottom of the hill (1) to the ramp edge (2): \(\frac12m(10)^2=\frac12mv_2^2+mg(3)\), so \(v_2^2=100-2(9.81)(3)=41.14\ \mathrm{m^2/s^2}\) and \(v_2=6.41\ \mathrm{m/s}\). Step 2: the projectile leaves horizontally, so \(x=v_2t\) and \(h=\frac12gt^2\), hence \(t=\sqrt{2h/g}=\sqrt{6/9.81}=0.782\ \mathrm{s}\). Step 3: \(L=v_2t=6.41\times0.782=5.01\ \mathrm{m}\). **Answer: A, 5.0 m.** Note the clean factorization \(L=\sqrt{2h/g}\sqrt{v_1^2-2gh}\).

**CH8-P5 (spring compression).** Step 1: the weight falls \(h+d\). Step 2: \(mg(h+d)=\frac12kd^2\). Step 3: \(1600d^2-2(1.20)(9.81)d-2(1.20)(9.81)(0.80)=0\), i.e. \(1600d^2-23.544d-18.835=0\). Step 4: \(d=\frac{23.544+\sqrt{554.3+120545}}{3200}=\frac{23.544+347.99}{3200}=0.1161\ \mathrm{m}\). **Answer: 0.12 m.** Check: the naive \(d=\sqrt{2mgh/k}=0.1085\ \mathrm{m}\) is 6.55 % too small, because the weight keeps falling while the spring compresses.

**CH8-P7 (pendulum).** Step 1: \(h=R(1-\cos\theta)\). Step 2: \(\frac12mv_2^2=mgh\Rightarrow v_2=\sqrt{2gR(1-\cos\theta)}\). Step 3: at the bottom \(T-mg=mv_2^2/R\Rightarrow T=mg+2mg(1-\cos\theta)=mg(3-2\cos\theta)\). **Answers: as stated above.**

### 9.3 Worked solution guide — standard level

**CH8-P6 (valley).** Step 1: reference at the lowest point; the block starts at rest at \(U_1=mg(d+d/2)=\frac32mgd\). Step 2: the rough path is \(\Delta s=d+\frac d2=\frac32d\), and on the horizontal segments \(N=mg\), so \(W_f=-\mu_kN\Delta s=-\frac12mg\cdot\frac32d=-\frac34mgd\). Step 3: \(\frac32mgd+0+W_f=mgh+0\Rightarrow h=\frac32d-\frac34d=\frac34d\). **Answer: D.** Traps: using only one horizontal segment; forgetting that friction acts only on the horizontal parts; taking \(N=\mu_kmg\).

**CH8-P2 (speed and friction work).** Step 1: energy (3)→(4) with the reference at (3): \(0+\frac12mv_3^2=mgh+0\Rightarrow v_3=\sqrt{2gh}\). **Answer: D.** Step 2: energy (1)→(3) including friction: \(mgH+0+W_f=0+\frac12mv_3^2\), so \(W_f=\frac12m(2gh)-mgH=mg(h-H)\). **Answer: C.** Traps: forgetting to include friction; wrong sign.

**EXAM-2023-05 (the glass).** Step 1: \(\frac12mv^2=\mu_kmg\,x\Rightarrow x=\frac{v^2}{2\mu_k g}\). Step 2: with \(\mu_k\to\mu_k/2\), \(x\to2x\). **Answer: the glass travels twice as far.** Traps: assuming the work done by friction is unchanged (the *work per metre* changes, not the total).

### 9.4 Worked solution guide — hard level

**CH8-P4b–c (circular track).** Step 1: reference at the bottom; the block starts at rest at height \(2R\); at angle \(\theta\) from the bottom its height is \(R-R\cos\theta\). Step 2: \(mg(2R)=mg(R-R\cos\theta)+\frac12mv_P^2\Rightarrow v_P=\sqrt{2gR(1+\cos\theta)}\). Step 3: radially inward, \(m v_P^2/R=n-mg\cos\theta\). Step 4: contact is lost at \(n=0\): \(v_P^2/R=-g\cos\theta\). Step 5: substitute, \(2(1+\cos\theta)=-\cos\theta\Rightarrow\cos\theta=-\frac23\Rightarrow\theta_c=131.8^\circ\). Traps: measuring \(\theta\) from the top; sign errors in the radial equation; forgetting that the normal force cannot be negative.

**CH8-P8 (pendulum and nail).** Step 1: marginal rotation ⇒ \(T=0\) at the top of the new circle ⇒ \(v^2=g(L-d)\). Step 2: heights from the nail: the release point is at height \(d\), the top of the new circle at height \(L-d\). Step 3: \(mg\,d=mg(L-d)+\frac12mv^2\Rightarrow v^2=g(4d-2L)\). Step 4: \(g(4d-2L)=g(L-d)\Rightarrow 5d=3L\Rightarrow d=\frac35L\). Traps: taking the reference at the pivot (which yields the rigid-rod answer \(L/3\)); forgetting that the circular motion is now about the nail.

**TRAIN-2024-Q6 (ski jumper).** Step 1: \(U_1=mgh=95.3\times9.81\times130=121\,536\ \mathrm{J}\). Step 2: \(K_2=\frac12mv^2=\frac12\times95.3\times28.0^2=37\,358\ \mathrm{J}\). Step 3: \(E_v=U_1-K_2=121\,536-37\,358=84\,179\ \mathrm{J}=84.2\ \mathrm{kJ}\). **Answer: C.** Traps: reporting the mechanical energy left instead of the thermal energy generated; forgetting that the jumper starts at rest.

**EXAM-2025-12-Q8 (cyclist and wind).** Step 1: \(W_g=-mgh=-70.0\times9.82\times5.00=-3437\ \mathrm{J}\). Step 2: \(\Delta K=\frac12m(v_2^2-v_1^2)=35\left((30.0/3.6)^2-(45.0/3.6)^2\right)=-3038\ \mathrm{J}\). Step 3: \(W_{\text{wind}}+W_g=\Delta K\Rightarrow W_{\text{wind}}=-3038+3437=+399\ \mathrm{J}\). **Answer: A, \(W=+399\ \mathrm{J}\)** (the wind does positive work; a tailwind and the climb both favour the cyclist). Traps: omitting the gravity term; sign errors on the \(v^2-v_1^2\) difference; forgetting to convert km/h to m/s.

---
## 10. Notebook plan

**Target notebook.** `project/notebooks/Energy Conservation/energy-conservation_main.ipynb` — the directory already exists but is **empty**, and `project/docs/topic-sources.json` lists `"notebooks": []` for this topic, so the notebook is written **from scratch** rather than copied.

**Reference material to mine (idioms, not content).**
- `/Users/ayushman/02-Resources/Physics/content/Work_and_Energy/Work and Energy.ipynb` (extracted dump: `project/extracted/notebooks/content_Work_and_Energy_Work_and_Energy_ipynb.txt`) — 40 cells / 21 code cells; the established patterns for sympy (`symbols, Matrix, diff, integrate`), numpy, `scipy.integrate.trapezoid`, `scipy.optimize.fsolve`, `scipy.integrate.solve_ivp` for ODEs, and matplotlib figures.
- `/Users/ayushman/02-Resources/Physics/Notebooks/physics_python_cheatsheet.ipynb` and `Notebooks/physics_toolkit_kinematics_forces_uncertainty.ipynb` — the house style for a "toolkit" notebook: short reusable functions, `assert`-based self-checks, tidy parameter blocks.
- `/Users/ayushman/02-Resources/Physics/springContent/Work and Energy.ipynb` and `/Users/ayushman/02-Resources/Physics/Unfilled Notebooks/Work and Energy.ipynb` — the "filled" and "student" versions of the work-and-energy notebook.

**Hard notebook conventions (CONVENTIONS §8).** `matplotlib.use("Agg")` before any pyplot import; **exactly** the nine-section order below; a `USER INPUTS` block with every tunable parameter in one cell; code cells ≤ ~60 lines; at least one `sympy` cell; and a self-check cell that prints `PASS`/`FAIL` per assertion.

### 10.1 Section plan

| # | Section | Content | Key cells |
|---|---|---|---|
| 1 | **Title and introduction** | What energy conservation is, why it replaces \(F=ma\) for whole trajectories, the four canonical tasks: *find the speed at a point*, *find the highest point*, *find the stopping distance*, *find the spring constant*. Note that this notebook uses \(g=9.81\ \mathrm{m/s^2}\) unless a cell says otherwise. | Markdown + a short motivation with the ski-jumper number \(84.2\ \mathrm{kJ}\). |
| 2 | **Theory** | The two boxed statements (conservative and extended energy theorem), the definitions of \(K\), \(U_g=mgh\), \(U_s=\frac12kx^2\), \(E_{\text{int}}\), and the list of what is *not* covered (momentum, rotation, power, thermodynamics). Cross-reference the formula booklet chapter 4. | Markdown with LaTeX; a small table of symbols/units. |
| 3 | **Imports and configuration** | `import numpy as np`, `matplotlib`, `matplotlib.use("Agg")`, `import sympy as sp`, `from scipy.integrate import solve_ivp`, `from scipy.optimize import fsolve`; set `plt.rcParams`; define the global constants `G_DEFAULT = 9.81`, `G_EXAM_0823 = 9.82`. | Code cell (≈15 lines). |
| 4 | **USER INPUTS** | One cell holding every parameter: `m`, `h`, `k`, `mu_k`, `v0`, `R`, `theta`, `L`, `d`, `g`, `g_source` (a string saying which value is in force). | Code cell with a comment "EDIT THESE". |
| 5 | **Calculations** | (a) sympy derivation of \(U_s=\frac12kx^2\) from \(F=-kx\) and of \(F=-dU/dx\); (b) the spring-compression quadratic solved symbolically and then numerically; (c) the stopping distance; (d) the valley stopping height; (e) the loop speed and \(\theta_c\) computed with `sp.solve`/`sp.acos`; (f) the pendulum speed and tension; (g) the bungee lowest point solved with `fsolve`. | 5–6 code cells. |
| 6 | **Visualisations** | (a) the energy landscape \(U(x)\) with the total-energy line, the kinetic-energy band and the force \(-dU/dx\); (b) the bungee energy partition (the four curves of training-exam Q7) with the "rope taut" marker; (c) \(v(\theta)\) and \(n(\theta)\) around the loop, with \(\theta_c\) marked; (d) the ski-jumper energy budget bar chart. | 4 code cells, each with a `savefig` to `figures/`. |
| 7 | **Interpretation** | Markdown + a printed summary of every computed quantity with its physical meaning and its sign check: the force points downhill on the \(U\)-diagram; the kinetic energy band vanishes at the turning point; \(n(\theta)\) crosses zero at \(131.8^\circ\); the bungee ledger sums to a constant. | Markdown + one printed summary cell. |
| 8 | **Additional experiments** | (a) vary \(\mu_k\) and plot the stopping distance (confirm \(\propto1/\mu_k\)); (b) vary the initial energy \(E_{\text{tot}}\) on the landscape and watch the turning point move; (c) run the numerical loop with `solve_ivp` and compare with the analytic \(v(\theta)\) and \(\theta_c\); (d) a parameter sweep of the bungee spring constant and the resulting lowest point. | 3–4 code cells. |
| 9 | **Exercise applications** | The chapter-8 problems as executable exercises with the official answers hard-coded *only* as the expected values for the self-check, never as the computed result: CH8-P3 (5.0 m), CH8-P5 (0.12 m), CH8-P6 (\(\frac34 d\)), CH8-P4c (131.8°), CH8-P7b (\(mg(3-2\cos\theta)\)), CH8-P8 (\(3L/5\)), plus the training-exam Q6 (84.2 kJ) and Q7 (A, E, H, L). | 4–5 code cells + one self-check cell. |

### 10.2 Reusable helper functions

```python
def energy_of_state(v, m, h=0.0, x_spring=0.0, k=0.0):
    """Return (K, U_g, U_s, E_total) for a state. U_g is measured from h=0."""
    K = 0.5 * m * v**2
    U_g = m * G * h
    U_s = 0.5 * k * x_spring**2
    return K, U_g, U_s, K + U_g + U_s

def spring_compression(m, h, k, g=G_DEFAULT):
    """Positive root of k d^2 - 2 m g d - 2 m g h = 0 (weight dropped onto a spring)."""
    return (m*g + np.sqrt((m*g)**2 + 2*k*m*g*h)) / k

def stopping_distance(v0, mu_k, g=G_DEFAULT):
    """Distance for a block to stop on a level rough surface (mass cancels)."""
    return v0**2 / (2.0 * mu_k * g)

def loop_speed(theta, R, g=G_DEFAULT):
    """Speed of a block released from rest at the top of a smooth circular loop."""
    return np.sqrt(2.0 * g * R * (1.0 + np.cos(theta)))

def loop_contact_angle():
    """Angle (rad, from the bottom) at which the block leaves the track."""
    return np.arccos(-2.0/3.0)

def pendulum_bottom(theta, R, m, g=G_DEFAULT):
    """Return (v_bottom, tension) for a pendulum released from rest at angle theta."""
    v = np.sqrt(2.0 * g * R * (1.0 - np.cos(theta)))
    return v, m * (g + v**2 / R)
```

### 10.3 Self-check assertions (expected values)

Each assertion prints `PASS` or `FAIL` and the notebook must end with every line `PASS`.

| # | Assertion | Expected value |
|---|---|---|
| 1 | `assert abs(spring_compression(1.20, 0.80, 1600) - 0.1161) < 5e-4` | \(d=0.1161\ \mathrm{m}\) (official \(0.12\ \mathrm{m}\)) |
| 2 | `assert abs(stopping_distance(5.0, 0.30) - 4.2476) < 1e-3` | \(4.2476\ \mathrm{m}\) |
| 3 | `assert abs(stopping_distance(5.0, 0.15) - 2*stopping_distance(5.0, 0.30)) < 1e-9` | halving \(\mu_k\) exactly doubles the distance |
| 4 | `assert abs(3*d_valley/4 - h_valley) < 1e-12` for \(d_{\text{valley}}=2.0\) | \(h=1.50\ \mathrm{m}\) (official \(3d/4\)) |
| 5 | `assert abs(np.degrees(loop_contact_angle()) - 131.8103) < 1e-3` | \(131.8^\circ\) |
| 6 | `assert abs(loop_speed(np.pi, 1.0)) < 1e-12` | \(v=0\) at the top when released from rest |
| 7 | `assert abs(loop_speed(np.pi/2, 1.0) - np.sqrt(2*9.81)) < 1e-12` | \(v=\sqrt{2gR}\) at \(\theta=90^\circ\) |
| 8 | `assert abs(pendulum_bottom(0.0, 1.0, 1.0)[1] - 9.81) < 1e-12` | \(T=mg\) at \(\theta=0\) |
| 9 | `assert abs(pendulum_bottom(np.pi, 1.0, 1.0)[1] - 5*9.81) < 1e-12` | \(T=5mg\) at \(\theta=180^\circ\) |
| 10 | `assert abs(3*L/5 - d_nail) < 1e-12` for \(L=1.0\) | \(d_{\text{nail}}=0.60\ \mathrm{m}\) (official \(3L/5\)) |
| 11 | Energy conservation with an energy-conserving integrator: run `solve_ivp` on \(\ddot x=g\) for 2 s and assert the total mechanical energy is constant to \(1\times10^{-10}\) relative | \(|\Delta E|/E < 10^{-10}\) |
| 12 | Numerical loop speed agrees with the analytic value within 1 % at \(\theta=90^\circ\) and \(\theta=150^\circ\) | relative error \(<1\%\) |
| 13 | Numerical \(\theta_c\) from the integrator (first zero of \(n\)) agrees with \(131.8^\circ\) within \(1^\circ\) | \(\theta_c=131.8^\circ\) |
| 14 | The bungee ledger \(\sum(K+U_g+U_s)\) is constant along the trajectory to \(1\times10^{-9}\) relative | constant |
| 15 | Ski jumper: `assert abs(E_v - 84.18e3) < 50` | \(E_v=84.2\ \mathrm{kJ}\) (official option C) |
| 16 | The sled projectile range: `assert abs(L - 5.0) < 0.05` for \(v_1=10\ \mathrm{m/s}\), \(h=3\ \mathrm{m}\) | \(L=5.0\ \mathrm{m}\) (official option A) |
| 17 | `assert abs(0.5*m*v**2 + m*g*h - (0.5*m*v2**2 + m*g*h2)) < 1e-12` for the loop — a *pure* energy identity that must hold exactly by construction of the analytic expression | exact |

### 10.4 Notebook hygiene

- Every numeric default lives in the `USER INPUTS` cell; no magic numbers inside the calculation cells.
- Every figure is saved to `project/notebooks/Energy Conservation/figures/` with a descriptive name (`energy_landscape.png`, `bungee_partition.png`, `loop_speed_and_contact.png`, `ski_jumper_budget.png`).
- The two \(g\) values are never mixed in one calculation; each cell states which one it uses, and the `g_source` string is printed in the summary.
- Use `sympy` for at least the spring-compression quadratic and the \(F=-dU/dx\) identity, so the notebook contains an exact symbolic step, not only floating-point arithmetic.

---

## 11. Examination relevance

### 11.1 The papers (counts read from the papers' own front matter)

| Paper | File (under `project/extracted/text/`) | Course | Duration | Questions | Marking rule |
|---|---|---|---|---|---|
| May 2017 (English) | `Exams_201705_English_Exam_pdf.txt` | 10018 | 4 h | 15 | Wrong answers **deduct**; unanswered = "Don't know"; some questions are combinations |
| August 2017 (English) | `Exams_201708_English_Exam_pdf.txt` | 10018 | 4 h | 15 | Same as May 2017 |
| May 2019 (English) | `Exams_201905_English_Exam_pdf.txt` | 10018 | 4 h | 19 | Wrong answers have a **negative impact**; "Do not know" neutral; combinations |
| May 2020 (English) | `Exams_202005_English_Exam_pdf.txt` | 10018 ("Physics 1") | 4 h | 18 | Negative impact; **plus a mandatory upload of a file with short arguments/equations** |
| Summer 2024 | `Exams_Exam_Physics_PF_Summer_2024_pdf.txt` (+ `..._Answers_pdf.txt`) | 10060 / 10063 | 2 h | 14 | Incorrect answers lower the assessment; "Do not know" neutral; partially correct may earn credit |
| December 2024 | `…_202412_Exam_pdf.txt` (+ `…_202412_Answers_pdf.txt`) | 10063 | 4 h | 26 | Incorrect answers **do not** count negatively; **partially correct answers contribute positively** |
| 2 June 2025 | `Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt` | 10060 | 2 h | 15 | Wrong answers do **not** count negatively; partially correct answers may contribute positively |
| 22 December 2025 | `…_20251222_pdf.txt` | 10060 | 4 h | 24 | Wrong answers do not lower the assessment; partially correct may contribute positively |
| Training exam, Physics (PG) December 2024 | `examTraining_Exam_training_Physics_PF_10060_2025_pdf.txt` (+ `examTraining_Exam_training_Physics_PF_10062_2025_solutions_pdf.txt`) | — | — | 20 | All aids except internet; the set is marked as a whole |

**The rule has changed across the series.** The 2017–2024 papers deduct for wrong answers; the December 2024, June 2025 and December 2025 papers do not, and instead award partial credit for partially correct multi-option answers. *Do not quote "negative marking" as a current rule without checking the paper in front of you.* The December 2024 and June 2025 papers also use **combination questions** ("several answers are correct"), so "Do not know" and a partial combination are different answers.

**Coverage is whole-course, both terms.** The papers range over kinematics, forces, energy, rotation, oscillations, electricity and thermodynamics — the December 2025 paper, for instance, opens with kinematics (Q2), vectors (Q3), uncertainty propagation (Q4), then a newtonian-mechanics problem (Q7), the energy-conservation question (Q8) and then thermodynamics and electromagnetism (Q10–Q16). Energy conservation is therefore always a small slice of a full-course paper; the skill tested is *applying* the energy method quickly and correctly, not elaborating it.

### 11.2 Energy-conservation questions actually observed, with answers

| Paper | Question | Content | Official / computed answer |
|---|---|---|---|
| 2 June 2025 | Q9 | Curling stone sliding on ice: the kinetic friction coefficient | **A**, \(\mu_k\cong0.01\) |
| 2 June 2025 | Q10 | Pendulum with a horizontal speed at the bottom; string force when the string is horizontal | **F**, \(T=80.4\ \mathrm{N}\) |
| 2 June 2025 | Q11 | Two blocks and a free spring on a smooth table: the speed of block A | **D**, \(3\ \mathrm{m/s}\) |
| 22 December 2025 | Q8 | Cyclist rolls up a 5.00 m hill against a tailwind: the work done by the wind | **A**, \(W=+399\ \mathrm{J}\) (computed here; no answer key in the workspace) |
| December 2024 | Q7 | Two people pull a horizontal spring apart by \(\Delta x_A\) and \(\Delta x_B\) | **E, F** (from `…_202412_Answers_pdf.txt`) |
| Summer 2024 | Q12 | A falling box of mass \(m\) pulling a **massive** pulley of mass \(M\) through a string that does not slip; the item asks for the shape of \(\omega(y)\) and is filed under `rotation` in the paper fragment, because the answer is a graph reading — but the **energy method** is what solves it | **C**, \(\omega \propto \sqrt{y}\) (from `Exams_Exam_Physics_PF_Summer_2024_Answers_pdf.txt`). *Do not confuse it with Summer 2024 Q11*, which is the equal-mass oblique collision (key **B**) and is filed under `collisions`. |
| May 2019 | Q9 | Pendulum (100 kg bob, 2.0 m) swung 1.0 m up; a 50 kg child jumps on the bob at the bottom: the change in angle at the new maximum height | **F** (21°). *Check:* \(v_0=\sqrt{2g(1.0)}=4.43\ \mathrm{m/s}\); after the inelastic jump \(v'=\frac{100}{150}v_0=2.95\ \mathrm{m/s}\); \(h'=v'^2/(2g)=0.444\ \mathrm{m}\); the original angle was \(\cos^{-1}(1-1.0/2.0)=60^\circ\), the new one \(\cos^{-1}(1-0.444/2.0)=38.9^\circ\), a change of \(21.1^\circ\). |
| May 2019 | Q10 | Mass between two springs, released from \(x=A\): the velocity as a function of displacement | **C** |
| Training exam Dec 2024 | Q6 | Ski jumper: thermal energy generated | **C**, \(84.2\ \mathrm{kJ}\) |
| Training exam Dec 2024 | Q7 | Bungee jumper: which curve is which energy? | **A, E, H, L** |
| Training exam Dec 2024 | Q8 | Skier at constant velocity: the air-resistance force | **D**, \(265\ \mathrm{N}\) |
| May 2019 | — | 19 questions; the official key is `1.B 2.C 3.C 4.B 5.A 6.F 7.D 8.B 9.F 10.C 11.D 12.A 13.A 14.G 15.B 16.C 17.D 18.D 19.A` | see key file |

The full keys that exist in the workspace are `Exams_201905_English_Answers_pdf.txt`, `Exams_Exam_Physics_PF_Summer_2024_Answers_pdf.txt`, `…_202412_Answers_pdf.txt`, `Exams_Exam_Physics_PF_Summer_2025_Answers_Copy_1_pdf.txt` and `examTraining_Exam_training_Physics_PF_10062_2025_solutions_pdf.txt`. For the December 2025 paper **no answer key exists in the workspace**; the Q8 value above was computed from the stated data and should be presented as a computed answer, not an official one.

### 11.3 Recurring question types for this topic

1. **Find the speed at a point from a height change** (pendulum released from rest; stone thrown upward; sled off a ramp). The single most common form.
2. **Find the height reached, given a speed** (or the speed, given the height reached). The mirror image of (1).
3. **Work done by a non-conservative force** (friction, wind, a pulling force). Always \(\Delta K+\Delta U=W_{\text{nc}}\); the sign of \(W_{\text{nc}}\) decides the option.
4. **Friction coefficient from a measured deceleration**, or the stopping distance from \(\mu_k\). Mass cancels from the distance but not from the energy.
5. **A string/spring/rod tension**, where the energy result feeds the radial equation. The pendulum and the loop-the-loop share the same two-step structure (energy, then \(T-mg\cos\theta=mv^2/R\)).
6. **Multi-select statements about energy curves and conservation** (the bungee question; the "which statements are true" format that dominates the 2024–2025 papers). Here the marks come from *recognising* the shape of each curve, not from computing.
7. **Thermal/internal energy produced** by friction or drag (the ski jumper; the skier). Requires identifying what is missing from the mechanical budget.

### 11.4 Traps that recur in the papers

- Confusing \(\theta\) measured from the top of a loop with \(\theta\) measured from the bottom.
- Writing \(T=mv^2/R\) at the bottom of a pendulum (forgetting the \(mg\) term) or at the horizontal (where gravity is perpendicular and contributes nothing).
- Sign errors on the work done by a non-conservative force — the option set almost always contains both \(+399\ \mathrm{J}\) and \(-399\ \mathrm{J}\)-style pairs.
- Treating \(U=mgh\) as the potential energy of the object alone and then adding the height of the object's own centre of mass.
- Using \(g=9.81\) when the problem prints \(g=9.82\) (the Summer 2024 Q1, the December 2025 Q8, and the August 2023 bungee problem all print 9.82).
- Answering a combination question with only one of the correct options.

### 11.5 What to revise first

1. The two boxed statements and the sign conventions (15 minutes).
2. The three standard "single-step" results: \(v^2=v_0^2+2g(h_0-h)\), \(\Delta s=v_0^2/(2\mu_k g)\), \(\frac12kd^2=mg(h+d)\).
3. The radial-equation pattern: energy first, then \(T\) or \(n\) from \(ma_{\text{rad}}=v^2/R\).
4. Reading a \(U(x)\) diagram: turning points, equilibrium, stable vs unstable.
5. The energy ledger for a two-channel system (bungee): \(K+U_g+U_s+E_{\text{int}}=\text{const}\).

---

## 12. Uncertainties and open questions

1. **No official solution for the August 2023 bungee-jump exam problem.** The English deck (7 April 2026) reproduces it — a 90.0 kg student, 2.00 m tall, on a bridge 30.0 m above the river, a 10.0 m unstretched elastic, \(g=9.82\ \mathrm{m/s^2}\) — but the **figures (A/B/C) and the official answers are not in the text layer** and there is **no 2023 exam paper anywhere in the workspace** (the only file matching "2023" is `springContent_20230627_101440_Therm_csv.txt`). The reconstruction used in §9.1 assumes the elastic is attached at the student's waist/centre of mass and that the unstretched length is measured from the bridge anchor: the centre of mass starts at \(31.0\ \mathrm{m}\) and ends at \(-1.00\ \mathrm{m}\) (a 32.0 m drop), the stretch at the lowest point is \(21.0\ \mathrm{m}\), giving \(v=\sqrt{2\times9.82\times10.0}=14.0\ \mathrm{m/s}\) before the elastic stretches and \(k=\frac{2(90.0)(9.82)(32.0)}{(21.0)^2}\approx128\ \mathrm{N/m}\). **Both numbers are reconstructions, not official answers.** If the elastic is instead attached at the feet, the stretch is \(22.0\ \mathrm{m}\) and \(k\approx117\ \mathrm{N/m}\). The speed \(14.0\ \mathrm{m/s}\) is robust to that ambiguity. *Action for the website agent: present this example with the assumption stated explicitly, or omit the numerical answer.*
2. **Date discrepancy between the two Lecture-9 decks.** The English deck `content_Energy_consv_Energy_Conservation_Copy.pdf` is dated **7 April 2026** and lists the lecturers Luise Theil Kuhn, Mayank Jain and Juan Maria Garcia Lastra; the Danish deck `allSlides_Lecture_9_energibevarelse_Copy.pdf` is dated **8 April 2026** and is by Anders Henry Nielsen (Seniorforsker, DTU Fysik). These are two presentations of the same lecture, one day apart, in two languages — not two different lectures. The header table lists both so the provenance is unambiguous.
3. **The May 2023 "bartender glass" example** is presented in the English deck as an exam problem (slides 14–15) but the original paper and its official answer are likewise absent. Only the *structure* of the result is secure (halving \(\mu_k\) doubles the stopping distance, because \(\Delta s\propto1/\mu_k\)); the specific numbers are not given in the deck's text layer.
4. **Chapter 8 Problem 6 figure geometry is inferred.** The text layer gives the answer \(h=\frac34d\) and the official working (\(U_1=mg(d+d/2)\), \(\Delta s=d+d/2=\frac32d\), \(W_f=-\frac34mgd\)), which fixes the *physics*. What the text layer does **not** preserve is which horizontal segment is long and which is short, and where exactly the block starts relative to the two segments. The worked solution in §5.6 and §9.3 reproduces the official algebra exactly; a diagram for the website must be redrawn from the official working, and the artist's version may differ in layout from the original figure. **Do not invent dimensions beyond \(d\), \(d/2\) and the heights implied by \(3d/2\) and \(3d/4\).**
5. **Chapter 8 Problem 1 is a graph question and the graphs are images.** The text layer preserves only the option labels (Graph A–D). The reasoning in §5.1 is reconstructed from the official solution's text ("starts and ends at rest → \(v=K=0\)"; "the potential energy can never exceed the initial potential energy"), which is sufficient to justify the official answer **C**, but the four candidate graphs themselves cannot be reproduced. The website must therefore use a *different* set of graphs or explain the constraints in prose rather than reproducing the original figure.
6. **The official Problem 8 solution is self-consistent — read it with the reference height at the nail.** The official text prints the energy step as \(mg\,d + 0 = mg(L-d)+\frac12mv^2\), with the reference point for potential energy set at the height of the nail, the release point at height \(d\) and the top of the new circle at height \(L-d\). That gives \(v^2 = g(4d-2L)\) — exactly the line the official prints next — and combined with \(v_{\text{top}}^2 = g(L-d)\) it gives \(5d = 3L\), i.e. the official answer \(d = \frac35 L\). §4 D13 follows the same self-consistent reading and passes the internal check \(v_{\text{top}}^2 = g(L-d)\). *Extraction note:* the glyphs of that one energy line are damaged in `project/extracted/text/` — the three characters of the left-hand mass term come out as six italic `m` glyphs — so the term cannot be read letter-by-letter from the text; it is fixed by the algebra above and by the official's own final answer \(d = \frac35 L\). Reading it as \(mgL\) instead would give \(v^2 = 2gd\) and \(d = L/3\), which contradicts the official answer — so the \(mgL\) reading is the *misreading*, not a typo in the solution, and the solution should not be presented to students as faulty.
7. **No course notebook exists for this topic.** `project/docs/topic-sources.json` gives `"notebooks": []` for `energy-conservation`, and `project/notebooks/Energy Conservation/` is an empty directory. The notebook must be written from scratch; `project/notebooks/Work and Energy/` and `project/notebooks/Shared Utilities/` are likewise empty, so nothing can be imported directly — only the *source* notebooks under `/Users/ayushman/02-Resources/Physics/content/` and `/Users/ayushman/02-Resources/Physics/Notebooks/` can serve as idiom references.
8. **No answer key exists for the December 2025 paper** (`…_20251222_pdf.txt`). The Q8 value \(W=+399\ \mathrm{J}\) in §11.2 is a computation from the stated data (\(m=70.0\ \mathrm{kg}\), \(g=9.82\), \(\Delta h=5.00\ \mathrm{m}\), \(45.0\to30.0\ \mathrm{km/h}\)), not an official answer. It should be labelled as such wherever it appears.
9. **The May 2019 answer key in the workspace is complete (19 letters).** Q9 (the pendulum with the child jumping on the bob, answer **F**) and Q10 (the mass between two springs, answer **C**) were re-derived and are now listed in §9.1 and §11.2 with the full working for Q9. The other seventeen questions in that paper were **not** individually re-checked against this topic in this pass; the key is quoted verbatim in §11.2 for reference only.
10. **`g=9.81\ \mathrm{m/s^2}\) is the course default**, but three of the exam papers in the workspace print \(g=9.82\pm0.01\ \mathrm{m/s^2}\) in the question text (Summer 2024 Q1, December 2025 Q8) and the August 2023 bungee problem states 9.82. Every worked number in this brief uses **9.81** unless the source explicitly states otherwise; the bungee reconstruction uses 9.82 because the problem states it.
11. **The Danish deck's five energy-curve questions (slide 33) have no answer key in the workspace.** They are used in §8.1 as the motivating example for the landscape simulation; no answers are asserted for them.
12. **The chapter-8 exercise sheet and its solution are the only worked-problem sources with official answers** for this topic. The exam papers are MCQ; their options constrain the answer but rarely give a derivation. Where this brief derives something that is not in the official solutions (the bungee reconstruction, the December 2025 Q8 computation, the Dec 2024 Q7 spring reading), it says so explicitly.

---
