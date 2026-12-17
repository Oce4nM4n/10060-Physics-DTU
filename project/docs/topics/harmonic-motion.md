# Harmonic Motion and Oscillations - Topic Brief

| Field | Value |
|---|---|
| **Slug** | `harmonic-motion` |
| **Title** | Harmonic Motion and Oscillations |
| **Notebook directory** | `Harmonic Motion` (under `project/notebooks/`) |
| **Website directory** | `project/web/topics/harmonic-motion/` |
| **Priority** | HIGH |
| **Lectures** | **No standalone lecture exists.** The topic is taught inside **Lecture 7 — "Equations of Motion (numerical simulation)", Tuesday 27/03/2026**, lecturer **Mayank Jain** (footer `Tuesday 127/3-2026 DTU Physics (PF)`; author line `Mayank Jain` in `Slides_Lecture7_Eq_of_Motion_after_pdf.txt`). Slides 29–49 are the oscillator block: 29 *Simple Harmonic Oscilator*, 30 *Equations of an oscillator* (Euler), 31 *Euler's method grows the amplitude*, 32–33 *Euler–Cromer keeps the amplitude constant*, 35–36 *solve_ivp*, 39–40 *phase plot (clockwise orbit)*, 41 *Damped Oscillator*, 42–45 *Forced oscillations*, 46–47 *Resonance*, 48–49 *adaptive time steps / `t_eval`*. The companion deck `allSlides_Lecture_7_Equations_of_Motion_with_notes_pdf.txt` adds slides 30–34 (*Svingninger*, general equation `m ẍ + b ẋ + kx = A sin ωt`, resonance sweep) and a Vevox knowledge-check on `solve_ivp` **event flags** (`maximum.direction = Max`, `hit_ground.direction = ±1`, `terminal = True/False`). Consolidation lecture: **Lecture 13 — exam prep, 01/12/2026** (`Slides_Lecture_13_exam_prep_011226_pdf.txt`), a figure-based recap deck with no extractable oscillator text. |
| **Textbook chapters** | The course's own **Formula Booklet ch. 9 "Harmonic motion"** is the authoritative internal reference (§9.1 *Simple harmonic motion*, §9.2 *Pendulums*, §9.3 *Oscillations*). The course exercise sheet keyed to this material is **`Problems_in_chapter_8_Physics.pdf`** ("Chapter 8 – Problems", 7 pp.) — in *Fundamentals of Physics* (Halliday/Resnick/Walker) numbering, chapter 8 is **Potential Energy and Energy Conservation**, whose Problems 5, 7 and 8 are the spring-compression, pendulum and pendulum-on-a-nail items; the matching official file is `Exercises_and_Solutions_Problems_in_chapter_8_solutions_Physics_pdf.txt`. The **secondary formula booklet** (`Formula_Booklets_Unknown_7_pdf.txt`) covers the same ground in its own numbering: §4.9 *Oscillations and Resonance*, §5.10 *Simple Harmonic Motion*, §10.4 *The simple Pendulum*, §10.5 *Physical Pendulum*, plus §5.4 *Spring Force (Hooke's Law)*. The autumn course overview (`allSlides_E26_00_kursusoversigt_10060_alec_pdf.txt`) names *University Physics Vol. 1* as the lærebog but the decks never cite a chapter number for oscillations — the matching *University Physics Vol. 1* chapter is **Ch. 15 "Oscillations"** (§15.1–15.8: SHM, SHM and circular motion, SHM and energy, simple pendulum, torsional pendulum, damped oscillations, forced oscillations, resonance). |
| **Formula-booklet chapter** | Course booklet **ch. 9 "Harmonic motion"** (`Notebooks_FormulaBooklet.pdf` → `project/extracted/text/Notebooks_FormulaBooklet_pdf.txt`, lines 528–620). Secondary booklet: §4.9, §5.10, §10.4, §10.5 (`Formula_Booklets_Unknown_7_pdf.txt`). |
| **Block** | Mechanics |
| **Prerequisites** | `forces` (Newton's second law, free-body diagrams), `kinematics-1d` (velocity and acceleration from position; sinusoidal kinematics), `work-and-energy` / `potential-energy` (work by a spring `W = −½kx²`, conservation of energy), `rotation` (moment of inertia `I`, torque `τ = Iα`), `equations-of-motion` (second-order ODEs, `solve_ivp`, numerical integration error), `uncertainties` (propagation for derived periods and amplitudes) |
| **Leads to** | `electromagnetic-induction` (LC/RLC resonators), `magnetic-fields-forces` (charged-particle motion in periodic fields), `thermodynamics` (statistical mechanics of oscillators), `gravitation` (small-amplitude orbits as near-circular motion), `collisions` (spring-mediated two-body problems) |
| **Source files (read)** | `project/extracted/text/Slides_Lecture7_Eq_of_Motion_after_pdf.txt`; `project/extracted/text/allSlides_Lecture_7_Equations_of_Motion_with_notes_pdf.txt`; `project/extracted/text/Notebooks_FormulaBooklet_pdf.txt`; `project/extracted/text/Formula_Booklets_Unknown_7_pdf.txt`; `project/extracted/text/Exercises_and_Solutions_Problems_in_chapter_8_Physics_pdf.txt`; `project/extracted/text/Exercises_and_Solutions_Problems_in_chapter_8_solutions_Physics_pdf.txt`; `project/extracted/notebooks/content_SimulatingMotion_Simulation_notebook_ipynb.txt`; `content/SimulatingMotion/Simulation Problems.ipynb`; `content/SimulatingMotion/Simulation Problems Solutions.ipynb`; `project/extracted/text/Exams_201705_English_Exam_pdf.txt`; `Exams_201708_English_Exam_pdf.txt`; `Exams_201905_English_Exam_pdf.txt`; `Exams_202005_English_Exam_pdf.txt`; `Exams_Exam_Physics_PF_Summer_2024_pdf.txt`; `Exams_Exam_Physics_PF_Summer_2024_Answers_pdf.txt`; `10060_Physics_Polytechnical_Foundation_Spring_2026_12102026_601_PM_202412_Exam_pdf.txt`; `Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt`; `examTraining_Eksamenstr_ning_Fysik_PG_10060_2025_Copy_pdf.txt`; `project/docs/CONVENTIONS.md`; `project/docs/CURRICULUM.md`; `project/docs/topics/forces.md` |

---

## 1. Topic identity and scope

**What the topic is.** Harmonic motion is the family of motions in which a body is pulled back toward a **stable equilibrium** by a force that is (to leading order) **proportional to the displacement and directed opposite to it**. The single sentence that defines it is on Lecture 7 slide 29: *"Newton's second law: F = ma; force on a spring: F = −kx; thus m a = −kx"*, giving the equation of motion **m ẍ + kx = 0** and the state vector **y = (x, v)** with **ẏ = (v, −kx/m)**. Everything else in this topic is a consequence of that one line: the sinusoidal solution, the amplitude/phase bookkeeping, the energy exchange, the pendulum, damping, driving, resonance, and the numerical schemes the course asks students to implement.

**Why it exists in the course.** Three reasons, all visible in the course's own material.

1. **It is the course's worked example of a second-order ODE.** Lecture 7 is titled *Equations of Motion (numerical simulation)* and its oscillator block runs from slide 29 to slide 49. The deck does not present SHM as physics to memorise; it presents it as the system the student must **solve numerically** — Euler (slide 30), Euler–Cromer (slides 32–33), `solve_ivp` (slide 35), event detection (with-notes slide 26: *"Event when the oscillation reaches a maximum"* vs *"Event when the trajectory of a projectile hits the ground"*), adaptive steps and `t_eval` (slides 48–49). The physics supplies the test bed for the numerics.
2. **It is the bridge between mechanics and the rest of the syllabus.** The oscillator appears as a *system* in the thermal block (the classical oscillator model of a solid), in the EM block (LC resonance, alternating current, charged particles in periodic fields), and in gravitation (small-amplitude near-circular orbits).
3. **It is genuinely examined.** The pendulum and spring questions below appear in the May-2017, August-2017, 2019, December-2024 and June-2025 papers (§11).

**What the course's own lecture deck says about it (quoted content, slide by slide).**

- Slide 29: *Simple Harmonic Oscilator* — `F = ma`, `F = −kx`, `m a = −kx`, **equation of motion m ẍ + kx = 0**, state vector `y = (x, v)ᵀ`, dynamical system `ẏ = (v, −kx/m)ᵀ`.
- Slide 31: *"Euler's method causes the amplitude to grow (numerical energy gain)."*
- Slide 33: *"Amplitude remains constant"* — for the Euler–Cromer update `x(t+Δt) = x(t) + v(t+Δt)Δt`.
- Slide 40: *"Phase plot shows velocity as a function of position. Arrow shows direction of time, the orbit moves around clockwise."*
- Slide 41: *Damped Oscillator* — `F_drag = −bv`, giving `m ẍ + b ẋ + kx = 0` and `v̇ = −(b/m)v − (k/m)x`.
- Slide 42: *Forced oscillations* — examples the course gives: **a swing being pushed repeatedly, a washing-machine drum, a bridge experiencing periodic wind forces**.
- Slide 44: each term of `m ẍ + b ẋ + kx = A sin ωt` is given a physical meaning: `m ẍ` inertia, `b ẋ` damping (energy loss), `kx` restoring spring force, `A sin ωt` external periodic driving force.
- Slide 45: two regimes — **transient** (a mixture of the natural frequency and the driving frequency) and **steady state**; *"Damping gradually removes the initial oscillation amplitude… No memory."*
- Slide 47: resonance sweep; *"Natural frequency of the undamped oscillator: ω₀ = √(k/m). For our parameters: k = 10, m = 0.5, so ω₀ = √20 ≈ 4.47"*, with the resonance curve drawn for `b = 0.1` and `b = 1.0`.
- With-notes slide 32 states the **general** oscillator equation used by the course: **`m ẍ + b ẋ + kx = A sin ωt`**, and with-notes slide 34 shows the resonance workflow: *"Vary angular frequency / Compute and add amplitude / b = 0.1 / Skip transient."*

**What is NOT covered (so the website agent does not drift).**

- **No standalone lecture and no dedicated exercise sheet for SHM.** The topic has no deck of its own; anything presented as "Lecture 12 — Harmonic Motion" is invented. Say explicitly on the page that this material lives inside Lecture 7.
- **Wave propagation, wave equations, superposition of waves, interference, diffraction, Doppler effect** — not in this topic, and not in the course's mechanics half.
- **AC circuits, LC circuits, impedance, phasors, alternating fields** — these belong to `electromagnetic-induction` and `sources-magnetic-field`. Only the *analogy* (resonance) may be mentioned.
- **Coupled oscillators, normal modes, beat frequencies between two coupled systems** — not taught anywhere in the extracted course material.
- **Quantum harmonic oscillator, ladder operators, zero-point energy** — not taught.
- **Nonlinear oscillators** — the course material contains two *nonlinear* extensions: the nonlinear spring in the Lecture-7 notebook (period of a nonlinear oscillation, and the force-versus-extension plot that shows where Hooke's law fails) and the **Lennard-Jones two-atom problem** of `Simulation Problems.ipynb` (Problem 3, with official answers in `Simulation Problems Solutions.ipynb`), in which the phase-space trajectory is elliptical only for small oscillations about the potential minimum. Both are **extensions**, not examinable physics, and must be labelled as such — but they are the course's own way of showing where the harmonic idealisation stops.
- **Statistical mechanics of oscillators (equipartition), phonons** — not in this topic.
- **Rotating systems with precession, gyroscopes** — separate.
- The **Klein–Gordon / Schrödinger** equation — no.
- **Seismology and acoustic resonance in rooms** — no.

**Notation and constants used throughout this brief.** \(m\) mass, \(k\) spring constant, \(x\) displacement from equilibrium, \(A\) amplitude, \(\phi\) phase constant, \(\omega\) angular frequency, \(f\) frequency, \(T\) period, \(b\) viscous damping constant, \(F_0\) driving-force amplitude, \(L\) pendulum length, \(R\) pendulum radius (the course's chapter-8 sheet uses \(R\) for the string length in Problem 7 and \(L\) in Problem 8 — keep the distinction when quoting the source), \(\theta\) angular displacement, \(I\) moment of inertia, \(d\) pivot-to-CoG distance, \(\kappa\) torsion constant. **\(g = 9.81\,\mathrm{m/s^2}\)** is used throughout this brief *except* where a source explicitly prints 9.82 (the chapter-8 official solutions and the December-2024 exam use **9.82 m/s²**, "Earth Gravitational Model 2008"); in those places the computation is done with the source's own value and noted.

---

## 2. Concepts

### 2.1 Hooke's law, the restoring force, and the SHM condition

**Principle.** A **restoring force** is a force whose direction is always toward the equilibrium position, so the force does negative work on any displacement away from equilibrium. The archetype is the ideal spring: the force it exerts is proportional to its extension and opposite in sign, **F = −kx** (Lecture 7 slide 29; secondary booklet §5.4: *"Spring Force (Hooke's Law) — restoring force proportional to displacement: F_spring = −k Δx x̂"*). An oscillator whose net force is exactly of this form, **F_net = −kx** with a **constant** \(k\), performs **simple harmonic motion (SHM)**. The defining criterion is therefore a statement about the *force*, not about the shape of the motion: *"Condition for simple harmonic frequency: Fₓ = −kx"* (course booklet §9.1).

**Governing equations.**

$$F_x = -k x \qquad \text{(FUNDAMENTAL LAW — Hooke's law for an ideal spring)}$$
$$m\ddot{x} = -k x \;\Longleftrightarrow\; \ddot{x} = -\frac{k}{m}\,x \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — Newton's 2nd law + Hooke's law)}$$
$$U = \tfrac{1}{2} k x^2 \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — spring potential energy, zero at natural length)}$$
$$W_{\text{spring},A\to B} = -\tfrac{1}{2}k\,(x_B^2 - x_A^2) \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — work by a spring is path-independent)}$$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| \(F_x\) | x-component of the spring force | N | \(MLT^{-2}\) |
| \(k\) | spring constant (force per unit extension) | N m\(^{-1}\) | \(MT^{-2}\) |
| \(x\) | displacement from the spring's natural/equilibrium position | m | \(L\) |
| \(U\) | elastic potential energy | J | \(ML^2T^{-2}\) |
| \(m\) | mass of the oscillating body | kg | \(M\) |
| \(\ddot x\) | acceleration of the body | m s\(^{-2}\) | \(LT^{-2}\) |

**Assumptions and validity.** Hooke's law holds only in the **linear elastic regime**: the spring must be massless (or its mass must be negligible compared with \(m\)), must not be stretched beyond its elastic limit, and must not be plastically deformed. A real spring's \(k\) is *force-dependent* once it is compressed solid or over-stretched — the course notebook demonstrates exactly this failure for a nonlinear spring (its force departs from the straight line from roughly the middle of the travel). A mass on a horizontal frictionless table also needs the *table's* normal force to be the only other force, otherwise \(m\ddot x = -kx\) picks up a constant offset; in a vertical spring gravity adds the constant \(-mg\), which is absorbed by redefining the equilibrium position \(x = 0\) at the static stretch. The **condition \(F = -kx\) is the definition of SHM**; if \(F\) is only *approximately* linear in \(x\), the motion is not exactly sinusoidal (the period then depends on the amplitude — see §4.4).

**Common misconception.** *"Hooke's law says the spring pushes with the same force it is pulled with, so the force is always in the direction of the motion."* Wrong: the force is always **opposite** to the displacement from equilibrium, which is exactly why it is a *restoring* force and why the body oscillates instead of running away. The sign in \(F = -kx\) is the whole physics.

**Exam note.** The course's most direct spring question that is *not* an SHM question is December-2024 **Q7**: two people hold the ends of a horizontal spring whose force is initially zero; each moves a distance; the options ask which force magnitude now acts on A or B. The trap is the **extension** of the spring: the two end displacements *add* (or cancel) depending on direction, and the force on each person is \(k\Delta x_{\text{total}}\), not \(k\Delta x_A\) or \(k\Delta x_B\) separately.

---

### 2.2 The simple harmonic oscillator solution

**Principle.** Substituting Hooke's law into Newton's second law gives the linear, homogeneous, second-order ODE \(\ddot x + \omega_0^2 x = 0\) with \(\omega_0^2 = k/m > 0\). Its general solution is **sinusoidal**: \(x(t) = A\cos(\omega t + \phi)\), where \(A\) is the **amplitude** (maximum displacement from equilibrium) and \(\phi\) the **phase constant** (which encodes the initial conditions). The angular frequency \(\omega = 2\pi/T = 2\pi f\) is set **entirely by the system** (\(k\) and \(m\)) and is **independent of the amplitude and of the initial conditions** — the defining "isochronous" property of the ideal linear oscillator. Differentiating once and twice gives the velocity and acceleration, which are the same sinusoid shifted by ±90° and ±180°.

**Governing equations.**

$$\ddot{x} + \omega_0^2 x = 0,\qquad \omega_0 = \sqrt{\frac{k}{m}} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$
$$x(t) = A\cos(\omega t + \phi),\qquad A = x_{\max},\quad \phi = \text{phase constant} \qquad \text{(MATHEMATICAL IDENTITY — general solution of the linear oscillator)}$$
$$v(t) = \dot x = -A\omega \sin(\omega t + \phi),\qquad v_{\max} = A\omega \qquad \text{(MATHEMATICAL IDENTITY)}$$
$$a(t) = \ddot x = -A\omega^2 \cos(\omega t + \phi) = -\omega^2 x,\qquad a_{\max} = A\omega^2 \qquad \text{(MATHEMATICAL IDENTITY)}$$
$$\omega = \frac{2\pi}{T} = 2\pi f,\qquad T = 2\pi\sqrt{\frac{m}{k}},\qquad f = \frac{1}{2\pi}\sqrt{\frac{k}{m}} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$
$$\phi = \arctan2\!\left(-\frac{v_0}{A\omega},\ \frac{x_0}{A}\right),\qquad A = \sqrt{x_0^2+\left(\frac{v_0}{\omega}\right)^2} \qquad \text{(MATHEMATICAL IDENTITY — initial-condition matching)}$$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| \(x(t)\) | position relative to equilibrium | m | \(L\) |
| \(A\) | amplitude, \(x_{\max}\) | m | \(L\) |
| \(\omega_0\) | natural angular frequency (undamped, unforced) | rad s\(^{-1}\) | \(T^{-1}\) |
| \(\omega\) | angular frequency of the motion | rad s\(^{-1}\) | \(T^{-1}\) |
| \(\phi\) | phase constant | rad (dimensionless) | \(1\) |
| \(v(t)\) | velocity | m s\(^{-1}\) | \(LT^{-1}\) |
| \(a(t)\) | acceleration | m s\(^{-2}\) | \(LT^{-2}\) |
| \(T\) | period | s | \(T\) |
| \(f\) | frequency | Hz | \(T^{-1}\) |

**Assumptions and validity.** The solution above is valid **only** for the *linear, undamped, unforced* oscillator: a constant \(k\), no friction, no driving term, and a point mass with no rotational degrees of freedom. Two traps follow. (i) **Amplitude independence of the period** holds only for the ideal linear spring; for a real spring the period grows slightly with amplitude. (ii) The relation \(a = -\omega^2 x\) is a *consequence* of the ODE, not a separate law — using it as "the acceleration is proportional to displacement" without the minus sign loses the restoring character. The phase constant is only defined modulo \(2\pi\); using `atan2` (not `atan`) is required if \(v_0\) can be negative.

**Common misconception.** *"The amplitude is set by the initial displacement alone."* Wrong: \(A = \sqrt{x_0^2 + (v_0/\omega)^2}\). A body released with a large *speed* from the equilibrium position has an amplitude much larger than its initial displacement, and the energy — not the displacement — is what fixes the amplitude.

**Exam note.** June-2025 **Q3** is the scaling version of this concept and is answered by a **log–log fit**: the oscillation time \(T\) of a system depends on a parameter \(k\), with measurements \(k=[1.2,1.5,2.2,2.4,3.4]\) and \(T=[2.56,2.29,1.89,1.81,1.52]\), and \(T\propto k^{\alpha}\). Fitting \(\ln T = \ln C + \alpha\ln k\) gives **\(\alpha = -0.50\)** (option E), i.e. the mass–spring law \(T = 2\pi\sqrt{m/k}\) with \(m\) fixed. Options run from \(-0.10\) to \(-1.0\) in steps of 0.10, so the student must *compute* the slope rather than guess a sign.

---

### 2.3 Energy in simple harmonic motion

**Principle.** The ideal oscillator is a **conservative** system: the spring force is path-independent and stores energy as elastic potential energy \(U = \tfrac12 kx^2\), which is continuously converted into kinetic energy \(K = \tfrac12 m v^2\) and back. The **total energy is constant**, \(E = U + K = \tfrac12 k A^2\), and the *exchange* is sinusoidal: \(U = \tfrac12 kA^2\cos^2(\omega t+\phi)\), \(K = \tfrac12 kA^2\sin^2(\omega t+\phi)\) — the course booklet states this explicitly: *"Energy: E = U + K = ½kx² + ½mv² = ½kA², in this case U acts as cos²θ and K acts like sin²θ"*. Eliminating \(t\) between the energy and the position gives the **phase-plane relation** \(v^2 = \frac{k}{m}(A^2 - x^2)\), an ellipse in the \((x,v)\) plane — exactly the "phase plot" the course draws on Lecture 7 slide 40 and in the course notebook.

**Governing equations.**

$$E = U + K = \tfrac{1}{2}kx^2 + \tfrac{1}{2}mv^2 = \tfrac{1}{2}kA^2 \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — no dissipation)}$$
$$U(t) = \tfrac{1}{2}kA^2\cos^2(\omega t+\phi),\qquad K(t) = \tfrac{1}{2}kA^2\sin^2(\omega t+\phi) \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$
$$|v| = \pm\sqrt{\frac{k}{m}\left(A^2 - x^2\right)} \qquad \text{(MATHEMATICAL IDENTITY — ellipse of the phase portrait)}$$
$$x^2 + \frac{v^2}{\omega^2} = A^2 \qquad \text{(MATHEMATICAL IDENTITY — normalised phase ellipse)}$$
$$\Delta U = \tfrac{1}{2}k(x_f^2 - x_i^2),\qquad \Delta K = -\Delta U \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$

**Definitions.** \(U\) elastic potential energy [J, \(ML^2T^{-2}\)]; \(K\) kinetic energy [J, \(ML^2T^{-2}\)]; \(E\) total mechanical energy [J, \(ML^2T^{-2}\)]; the phase-plane axes \(x\) [m] and \(v\) [m s\(^{-1}\)].

**Assumptions and validity.** Valid for the conservative, undamped, unforced oscillator only. Once damping is present (§2.5) \(E\) decays; once a driving force is present (§2.6) the system does work on/with the driver. The energy route is also the *fastest* route to a velocity when the position is known and the amplitude is known, which is exactly how the 2019 **Q10** exam question is meant to be solved. The relation \(|v| = \pm\sqrt{(k/m)(A^2-x^2)}\) is **two-valued**: the sign must be chosen from the direction of motion, and the two branches correspond to the two halves of the cycle.

**Common misconception.** *"The kinetic energy is largest at the extremes and zero at the centre."* It is exactly the opposite: \(K\) is **maximum at the equilibrium position** (\(x=0\), \(v=\pm A\omega\)) and **zero at the turning points** (\(x=\pm A\)). The course booklet's own sentence "U acts as cos²θ and K acts like sin²θ" is the memorisation hook.

**Exam note.** 2019 **Q10** — *"The figure shows a mass between 2 springs of varying spring constants. Each spring is attached to a non-movable wall. The displacement is x = 0 when the springs are in equilibrium. The mass is given the displacement x = A and released. What is the velocity as a function of these parameters as well as displacement x?"* The correct option is **C**, \(v = \pm\sqrt{\frac{k_1+k_2}{m}(A^2-x^2)}\) — the two springs act **in parallel** (each contributes a restoring force proportional to the *same* displacement), so \(k_{\rm eff} = k_1 + k_2\), and the energy route gives the answer directly. (The official key `Exams_201905_English_Answers_pdf.txt` lists "10. C", and option C of the paper is exactly this formula.) Option F is the same structure with an extra \(\tfrac12\) inside the root, \(\sqrt{\frac{k_1+k_2}{2m}(A^2-x^2)}\); option E has \(A^2+x^2\) (sign trap).

---

### 2.4 Pendulums: simple, physical and torsional

**Principle.** A pendulum is a body that can swing about a horizontal axis under gravity. Three variants are used in the course and all three appear in exam questions.

- **Simple pendulum** (§10.4 of the secondary booklet): a point mass \(m\) on a massless string of length \(L\). Its equation of motion is **exact** and nonlinear: \(\ddot\theta = -\frac{g}{L}\sin\theta\). For **small angles** (\(\sin\theta \approx \theta\)) this becomes a linear oscillator with \(\omega = \sqrt{g/L}\) and \(T = 2\pi\sqrt{L/g}\).
- **Physical (compound) pendulum** (§10.5 of the secondary booklet): a rigid body swinging about a horizontal axis, of moment of inertia \(I\) about that axis, whose centre of gravity lies a distance \(d\) from the axis. Equation: \(I\ddot\theta = -mgd\sin\theta\), and in the small-angle limit \(T = 2\pi\sqrt{I/(mgd)}\). Note that the **mass cancels except through \(d\)**: only the *distribution* of mass matters.
- **Torsional pendulum**: an angular version with a restoring **torque** \(\tau = -\kappa\theta\), giving \(\omega = \sqrt{\kappa/I}\) and \(T = 2\pi\sqrt{I/\kappa}\).

**Governing equations.**

$$\ddot\theta = -\frac{g}{L}\sin\theta \qquad \text{(FUNDAMENTAL LAW for the simple pendulum — Newton's 2nd law in the tangential direction)}$$
$$\ddot\theta + \frac{g}{L}\theta = 0,\qquad \omega = \sqrt{\frac{g}{L}},\qquad T = 2\pi\sqrt{\frac{L}{g}} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — small-angle approximation)}$$
$$T \approx T_0\left[1 + \tfrac{1}{4}\sin^2\!\frac{\theta_0}{2} + \tfrac{9}{64}\sin^4\!\frac{\theta_0}{2} + \cdots\right],\quad T_0 = 2\pi\sqrt{L/g} \qquad \text{(APPROXIMATION — finite-amplitude correction)}$$
$$I\ddot\theta = -mgd\sin\theta \;\Rightarrow\; \ddot\theta + \frac{mgd}{I}\theta = 0,\qquad T = 2\pi\sqrt{\frac{I}{mgd}} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — small-angle approximation)}$$
$$\tau = -\kappa\theta,\qquad \ddot\theta + \frac{\kappa}{I}\theta = 0,\qquad T = 2\pi\sqrt{\frac{I}{\kappa}} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$
$$\omega_{\text{phys}} = \sqrt{\frac{mgd}{I}},\qquad \omega_{\text{tors}} = \sqrt{\frac{\kappa}{I}} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$

**Definitions.** \(L\) pendulum length (pivot to CoM of the bob) [m, \(L\)]; \(\theta\) angular displacement from the downward vertical [rad, 1]; \(d\) pivot-to-CoG distance [m, \(L\)]; \(I\) moment of inertia about the pivot [kg m², \(ML^2\)]; \(\kappa\) torsion constant [N m rad\(^{-1}\), \(ML^2T^{-2}\)]; \(\theta_0\) release amplitude [rad, 1].

**Assumptions and validity.** The small-angle approximation needs \(|\theta_0| \lesssim 15^\circ\) for the period to be within 1 % of \(T_0\) — the threshold the course's own secondary booklet states: *"For small angles (less than 15 degrees), sin θ and θ differ by less than 1 %"*. At 45°, \(\sin 45^\circ = 0.7071\) versus \(\theta = 0.7854\) rad — a **10 % error** — and the true period is ≈ 1.040 × \(T_0\), which the December-2024 exam exploits (§4.4, §5.6). The simple pendulum also requires a **massless, inextensible** string (or rod) and a **point bob**; the moment of inertia of a real bob enters as a correction. For the physical pendulum the small-angle requirement applies to the *same* \(\theta_0\), and the same finite-amplitude correction multiplies the small-angle period (because the equation \(\ddot\theta + \frac{mgd}{I}\sin\theta = 0\) is exactly the simple-pendulum equation with an effective length \(L_{\rm eff} = I/(md)\)).

**Common misconception.** *"The period of a pendulum depends on how hard you swing it."* For the ideal small-amplitude simple pendulum it does **not** — but for a **physical** pendulum the period depends on \(I/(md)\), i.e. on *where the mass is distributed* (a rod swung from its end has a different period from the same rod swung from its centre), and for *any* pendulum at large amplitude it does. The second misconception is *"a longer pendulum has a longer period"*: true, but as \(\sqrt L\), not linearly — doubling \(L\) multiplies \(T\) by only \(\sqrt 2 \approx 1.41\).

**Exam note.** The physical pendulum appears in **three** papers: May-2017 Q8/Q9 (a vertical rod + a horizontal rod hung from a point A), August-2017 Q9 (a child on a swing modelled as a rod of length \(L/3\) with \(I_0 = \tfrac{19}{27}ML^2\)), and December-2024 Q4 (a 1.00 m ruler pivoted at one end, amplitude **45°**, with the equation of motion *given* as \(\ddot\theta = -\frac{3g}{2\ell}\sin\theta\)). The physical-pendulum period is the single most over-represented formula in the exam record for this topic.

---

### 2.5 Damped oscillations

**Principle.** Real oscillators lose energy to their surroundings. The course models this with a **linear viscous drag** force \(F_{\rm drag} = -bv\) (Lecture 7 slide 41), which adds a term \(b\dot x\) to the equation of motion. The **damping constant** \(b\) decides the qualitative behaviour: the system is **underdamped** (it oscillates with a decaying amplitude), **critically damped** (it returns to equilibrium as fast as possible without oscillating), or **overdamped** (it creeps back without oscillating). The energy is not conserved; it is dissipated as heat at a rate \(\dot E = -b\dot x^2\).

**Governing equations.**

$$m\ddot x + b\dot x + kx = 0 \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — Newton's 2nd law + Hooke + linear drag)}$$
$$\alpha \equiv \frac{b}{2m}\qquad \text{(MATHEMATICAL IDENTITY — damping constant used in the solution)}$$
$$\omega_d = \sqrt{\omega_0^2 - \alpha^2} = \sqrt{\frac{k}{m} - \left(\frac{b}{2m}\right)^2} = \sqrt{\omega_0^2 - \frac{b^2}{4m^2}} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — damped natural frequency, underdamped case)}$$
$$x(t) = A_0 e^{-\alpha t}\cos(\omega_d t + \phi) \qquad \text{(MATHEMATICAL IDENTITY — underdamped solution)}$$
$$\underbrace{b^2 - 4mk \gtrless 0}_{\text{under / critical / over}}\qquad\text{(MATHEMATICAL IDENTITY — discriminant of the characteristic equation)}$$
$$\dot E = -b\dot x^{\,2} \le 0 \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — energy dissipation rate)}$$
$$Q = \frac{m\omega_0}{b} = \frac{\sqrt{km}}{b} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — quality factor)}$$

**Definitions.** \(b\) viscous damping constant [kg s\(^{-1}\), \(MT^{-1}\)]; \(\alpha\) decay constant [s\(^{-1}\), \(T^{-1}\)]; \(\omega_d\) damped natural frequency of the free oscillator, \(\sqrt{\omega_0^2-b^2/(4m^2)}\) [rad s\(^{-1}\), \(T^{-1}\)]; \(A_0\) initial amplitude [m]; \(Q\) quality factor [dimensionless].

**Assumptions and validity.** Linear drag \(F=-bv\) is a *model*, valid when the drag is proportional to velocity (viscous regime); it under-predicts the drag at high speed (quadratic drag \(F=-\tfrac12\rho C_d A v|v|\) is the better model there, and the course's drag example in the with-notes deck uses \(f = D v^2\), \(D = \tfrac12\rho_{\rm air} C A\)). The **underdamped solution requires \(\alpha < \omega_0\)**, i.e. \(b < 2\sqrt{mk}\). The exponential decay is a statement about the **amplitude envelope**, not about the instantaneous position: \(x(t)\) is not \(A_0 e^{-\alpha t}\) but the sinusoid times that envelope. Also note that the *damped* frequency is **less** than the natural frequency, so \(T_d = 2\pi/\omega_d > T_0\) — the damped period is longer, not shorter.

**Common misconception.** *"Damping reduces the amplitude, so the oscillator oscillates faster."* Both halves are wrong: damping reduces the amplitude *and* lengthens the period (\(\omega_d < \omega_0\)). A second trap: *"the energy decays as \(e^{-\alpha t}\)"* — it is the **amplitude** that decays as \(e^{-\alpha t}\), so the **energy** decays as \(e^{-2\alpha t} = e^{-bt/m}\).

**Exam note.** Damping is **not** directly examined as a formula in any of the seven exam papers read (§11); it appears only as the mechanism that kills the transient in forced oscillations. Its exam value is *conceptual*: it is the reason the steady state exists at all, and it is the reason the resonance peak has finite height and finite width. The course's own lecture slide 45 makes exactly this point: *"Damping gradually removes the initial oscillation amplitude. The system eventually settles into a steady oscillation at the driving frequency. No memory."*

---

### 2.6 Forced oscillations and resonance

**Principle.** When a periodic external force \(F_{\text{drive}} = F_0\sin(\omega t)\) is applied, the oscillator has two responses superposed: a **transient** at the natural frequency \(\omega_0\) (which damping removes) and a **steady state** at the driving frequency \(\omega\). The steady-state amplitude is set by the *dynamic* balance between the driving force and the inertia + damping, and it has a maximum when the driving frequency is close to the natural frequency — **resonance**. The course gives the resonance workflow on with-notes slide 34 (*vary ω, compute and add amplitude, skip the transient*) and draws the amplitude-versus-frequency curve for `b = 0.1` and `b = 1.0` on slide 47.

**Governing equations.**

$$m\ddot x + b\dot x + kx = F_0\sin(\omega t) \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — the course's general oscillator equation)}$$
$$x(t) = A\sin(\omega t - \phi)\quad\text{(steady state)},\qquad A = \frac{F_0}{\sqrt{m^2(\omega^2-\omega_0^2)^2 + b^2\omega^2}} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$
$$\tan\phi = \frac{b\omega}{m(\omega_0^2-\omega^2)} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — phase lag of displacement behind the drive; take the quadrant from }\operatorname{atan2}\!\left(b\omega,\,m(\omega_0^2-\omega^2)\right)\text{: }0<\phi<\tfrac{\pi}{2}\text{ for }\omega<\omega_0,\ \phi=\tfrac{\pi}{2}\text{ at }\omega=\omega_0,\ \tfrac{\pi}{2}<\phi<\pi\text{ for }\omega>\omega_0\text{)}$$
$$\omega_d = \sqrt{\omega_0^2 - \left(\frac{b}{2m}\right)^2} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — damped natural frequency of the free oscillator, §2.5)}$$
$$\omega_r = \sqrt{\omega_0^2 - \frac{b^2}{2m^2}} = \omega_0\sqrt{1 - \frac{1}{2Q^2}} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — displacement-peak resonance frequency; a peak exists only while } b^2 < 2mk\text{)}$$
$$A_{\max} = \frac{F_0}{b\omega_d}\quad\text{(at }\omega_r\text{)},\qquad A\Big|_{\omega_0} = \frac{F_0}{b\omega_0} = \frac{F_0 Q}{m\omega_0^2} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$
$$\Delta\omega = \frac{b}{m} = \frac{\omega_0}{Q} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — half-power bandwidth)}$$
$$\frac{\Delta E}{E} = \frac{\Delta\omega}{\omega_0} = \frac{1}{Q} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — quality factor as relative energy width)}$$

**Definitions.** \(F_0\) amplitude of the driving force [N, \(MLT^{-2}\)]; \(\omega\) driving angular frequency [rad s\(^{-1}\)]; \(A\) steady-state amplitude [m]; \(\phi\) phase lag [rad]; \(\omega_d\) damped natural frequency of the *free* oscillator, \(\sqrt{\omega_0^2-b^2/(4m^2)}\) [rad s\(^{-1}\)]; \(\omega_r\) **displacement-peak** resonance angular frequency, \(\sqrt{\omega_0^2-b^2/(2m^2)}\) [rad s\(^{-1}\)]; \(Q\) quality factor [dimensionless]; \(\Delta\omega\) resonance bandwidth [rad s\(^{-1}\)].

**Assumptions and validity.** The amplitude formula is the **steady-state** amplitude: it describes the behaviour *after* the transient has decayed, so it is only valid for \(t \gg 1/\alpha\). It also requires **linear** damping (the \(b\dot x\) model) and a **linear** spring. With \(b = 0\) the formula degenerates: the amplitude diverges at \(\omega = \omega_0\) — the textbook resonance singularity, which is unphysical and is exactly why real damping exists. The resonance peak of the *displacement* amplitude sits at \(\omega_r = \sqrt{\omega_0^2-b^2/(2m^2)} < \omega_0\), and it exists only while \(b^2 < 2mk\) (for stronger damping \(A(\omega)\) has no peak at all); the peak of the *velocity* amplitude sits exactly at \(\omega_0\); the peak of the *power* absorbed also sits at \(\omega_0\). Mixing these three up is the classic trap — and so is confusing \(\omega_r\) with the **damped natural frequency** \(\omega_d = \sqrt{\omega_0^2-b^2/(4m^2)}\), which is the weak-damping *approximation* to the peak, not the peak itself.

**Common misconception.** *"Resonance occurs when the driving frequency equals the natural frequency."* True **only** in the undamped limit. With damping, the displacement-amplitude resonance is at \(\omega_r = \sqrt{\omega_0^2 - b^2/(2m^2)} < \omega_0\), and for weak damping the shift is small (for the course's own parameters \(k=10,\ m=0.5,\ b=0.1\): \(\omega_0 = \sqrt{20} = 4.472\), \(\omega_r = \sqrt{20 - 0.02} = 4.4699\), a shift of 0.050 % below \(\omega_0\)). The often-quoted \(\sqrt{\omega_0^2-b^2/(4m^2)} = \omega_d = 4.4710\ \mathrm{rad/s}\) is the **damped natural frequency** — the weak-damping approximation to the peak — and not the peak itself.

**Exam note.** Forced oscillations and the resonance curve are **not directly examined** in any paper read (§11) — they are lecture content (Lecture 7 slides 42–47) and are exactly the kind of material a student should be able to derive from scratch if the stem changes. The closest exam item is the *spring-release* questions (2017 Q6, 2025 Q11), where a spring's stored energy drives two bodies apart — the same "energy stored in a spring" content without the periodic drive.

---

### 2.7 (Bridge) Numerically integrating the oscillator

**Principle.** The oscillator is the course's vehicle for learning how to integrate a second-order ODE. The state is the two-vector \(\mathbf y = (x, v)^\mathsf T\), and the system is written in **first-order form** \(\dot{\mathbf y} = (v, -kx/m)^\mathsf T\) (Lecture 7 slide 29) so that any standard ODE solver can be used. The course compares explicit **Euler**, **Euler–Cromer** (semi-implicit Euler), and `scipy.integrate.solve_ivp`, and the physical diagnostic of a correct integrator is **that the energy must not drift**: for an undamped oscillator the energy must stay constant. Euler's scheme fails this test (slide 31: *"Euler's method causes the amplitude to grow (numerical energy gain)"*), while Euler–Cromer passes it (slide 33: *"Amplitude remains constant"*).

**Governing equations.**

$$\mathbf y = \begin{pmatrix}x\\ v\end{pmatrix},\qquad \dot{\mathbf y} = \begin{pmatrix}v\\ -\dfrac{k}{m}x\end{pmatrix} \qquad \text{(MATHEMATICAL IDENTITY — first-order reformulation)}$$
$$x_{n+1} = x_n + v_n\Delta t,\qquad v_{n+1} = v_n - \frac{k}{m}x_n\Delta t \qquad \text{(MATHEMATICAL IDENTITY — explicit Euler)}$$
$$v_{n+1} = v_n - \frac{k}{m}x_n\Delta t,\qquad x_{n+1} = x_n + v_{n+1}\Delta t \qquad \text{(MATHEMATICAL IDENTITY — Euler–Cromer / semi-implicit Euler)}$$
$$E_n = \tfrac12 m v_n^2 + \tfrac12 k x_n^2,\qquad \Delta E_n = E_{n+1}-E_n \qquad \text{(MATHEMATICAL IDENTITY — energy drift diagnostic)}$$
$$\tau_{\rm step} = \frac{1}{\omega_0}\qquad\text{(DIMENSIONAL CONSISTENCY — the natural step scale; a step must satisfy }\Delta t \ll \tau_{\rm step}\text{)}$$

**Definitions.** \(\mathbf y\) state vector [mixed: m, m s\(^{-1}\)]; \(\Delta t\) time step [s]; \(E_n\) numerical energy at step \(n\) [J]; `solve_ivp` events: a root of a scalar function of \(\mathbf y\) with attributes `direction` (\(+1\)/\(-1\)/0) and `terminal` (True/False).

**Assumptions and validity.** Explicit Euler is **first-order accurate** and is **not energy-conserving**: for the harmonic oscillator its discrete energy grows by \(O(\Delta t^2)\) per step, so the amplitude drifts *upward* over long integrations. Euler–Cromer is also first-order but has a **bounded, oscillating** energy error (it is symplectic in structure) and is the standard choice for long harmonic runs. `solve_ivp` with `rtol = atol = 1e-8` (the course notebook's setting) is accurate to machine-like precision for these problems. The `t_eval` argument is needed because an adaptive solver returns only its internal steps; without it the plotted trajectory is a coarse polygon (slide 48: *"Connecting these points can produce a coarse ellipse"*).

**Common misconception.** *"If the numerical solution looks sinusoidal, it is correct."* Wrong — Euler's solution *looks* perfectly sinusoidal and still has a growing amplitude. The correct diagnostic is the **energy plot**, not the shape of the \(x(t)\) curve. The course notebook makes this point with a stored figure: the plain-Euler curve has visibly increasing amplitude.

**Exam note.** The course tests `solve_ivp` *event handling* in a Vevox knowledge-check inside the Lecture-7 "with notes" deck: *"What is solve_ivp event flags/attributes?"* with options `maximum.terminal=False`, `hit_ground(terminal=False)`, `maximum.terminal=None`, `hit_ground.terminal=True`, `maximum.direction=Max`, `hit_ground.direction=0`, `hit_gound.direction=-1`, `hit_ground.direction=+1`. The correct selections are the *attributes* `direction` (a sign filter on the crossing: `+1` upward, `-1` downward, `0`/omitted = all crossings) and `terminal` (True stops the integration at the first event). The Vexox "Preparing Results" slide shows the class split — the trap is `terminal=None`, which is not a valid value.

---

## 3. Equation catalogue

Every equation the topic needs, including the rearrangements the exercise sheets and exam papers actually ask for. "Derived in" refers to §4 of this brief.

| # | Symbol | Equation | Physical meaning | SI unit | SI dimension | Validity condition | Derived in |
|---|---|---|---|---|---|---|---|
| 1 | \(F_x\) | \(F_x = -kx\) | Hooke's law: restoring force of an ideal spring | N | \(MLT^{-2}\) | Linear elastic regime, \(k\) constant, massless spring | §2.1 |
| 2 | \(\ddot x\) | \(m\ddot x = -kx\) | Newton's 2nd law for a mass on a spring | m s\(^{-2}\) | \(LT^{-2}\) | Point mass, frictionless, gravity absorbed into the equilibrium offset | §4.1 |
| 3 | \(\omega_0\) | \(\omega_0 = \sqrt{k/m}\) | Natural angular frequency | rad s\(^{-1}\) | \(T^{-1}\) | Undampled, unforced, linear spring | §4.1 |
| 4 | \(T\) | \(T = 2\pi\sqrt{m/k}\) | Period of a mass–spring oscillator | s | \(T\) | Undamped, small motion | §4.1 |
| 5 | \(f\) | \(f = \frac{1}{2\pi}\sqrt{k/m}\) | Frequency | Hz | \(T^{-1}\) | Undamped | §4.1 |
| 6 | \(x(t)\) | \(x(t) = A\cos(\omega t+\phi)\) | SHM position | m | \(L\) | Undamped, unforced, linear | §4.2 |
| 7 | \(v(t)\) | \(v(t) = -A\omega\sin(\omega t+\phi)\) | SHM velocity | m s\(^{-1}\) | \(LT^{-1}\) | Undamped | §4.2 |
| 8 | \(a(t)\) | \(a(t) = -A\omega^2\cos(\omega t+\phi) = -\omega^2 x\) | SHM acceleration | m s\(^{-2}\) | \(LT^{-2}\) | Undamped | §4.2 |
| 9 | \(v_{\max}, a_{\max}\) | \(v_{\max}=A\omega,\quad a_{\max}=A\omega^2\) | Peak velocity and acceleration | m s\(^{-1}\), m s\(^{-2}\) | \(LT^{-1}\), \(LT^{-2}\) | Undamped | §4.2 |
| 10 | \(A\) | \(A = \sqrt{x_0^2 + (v_0/\omega)^2}\) | Amplitude from initial conditions | m | \(L\) | Undamped | §4.2 |
| 11 | \(\phi\) | \(\phi = \operatorname{atan2}(-v_0/(\omega A),\, x_0/A)\) | Phase constant | rad | 1 | Undamped; use `atan2` | §4.2 |
| 12 | \(U\) | \(U = \tfrac12 kx^2\) | Elastic potential energy | J | \(ML^2T^{-2}\) | Linear spring, \(U=0\) at natural length | §4.3 |
| 13 | \(W_{\rm spring}\) | \(W_{\rm spring,A\to B} = -\tfrac12 k(x_B^2-x_A^2)\) | Work done by the spring | J | \(ML^2T^{-2}\) | Conservative linear spring | §4.3 |
| 14 | \(E\) | \(E = \tfrac12 kx^2+\tfrac12 mv^2 = \tfrac12 kA^2\) | Total energy of the oscillator | J | \(ML^2T^{-2}\) | No dissipation | §4.3 |
| 15 | \(v(x)\) | \(|v| = \pm\sqrt{\frac{k}{m}(A^2-x^2)}\) | Speed from displacement (phase ellipse) | m s\(^{-1}\) | \(LT^{-1}\) | Undamped; two branches, sign from direction | §4.3 |
| 16 | phase ellipse | \(x^2 + v^2/\omega^2 = A^2\) | Normalised phase portrait | — | — | Undamped | §4.3 |
| 17 | \(\theta\) | \(\ddot\theta = -\frac{g}{L}\sin\theta\) | Exact simple-pendulum equation | rad s\(^{-2}\) | \(T^{-2}\) | Massless string, point bob, fixed pivot | §4.4 |
| 18 | \(\omega_p\) | \(\omega_p = \sqrt{g/L}\) | Small-angle pendulum angular frequency | rad s\(^{-1}\) | \(T^{-1}\) | \(|\theta_0| < 15^\circ\) | §4.4 |
| 19 | \(T_p\) | \(T_p = 2\pi\sqrt{L/g}\) | Small-angle pendulum period | s | \(T\) | \(|\theta_0| < 15^\circ\) | §4.4 |
| 20 | \(T(\theta_0)\) | \(T \approx T_0\left[1+\tfrac14\sin^2(\theta_0/2)+\tfrac{9}{64}\sin^4(\theta_0/2)\right]\) | Finite-amplitude pendulum period | s | \(T\) | Series expansion; excellent to \(60^\circ\), good to \(90^\circ\) | §4.4 |
| 21 | \(I\ddot\theta\) | \(I\ddot\theta = -mgd\sin\theta\) | Exact physical-pendulum equation | N m | \(ML^2T^{-2}\) | Rigid body, fixed horizontal axis | §4.5 |
| 22 | \(T_{\rm phys}\) | \(T_{\rm phys} = 2\pi\sqrt{I/(mgd)}\) | Small-angle physical-pendulum period | s | \(T\) | Small angle, rigid body | §4.5 |
| 23 | \(\tau\) | \(\tau = -\kappa\theta\) | Torsional restoring torque | N m | \(ML^2T^{-2}\) | Linear torsion, Hooke's law in angle | §2.4 |
| 24 | \(T_{\rm tors}\) | \(T_{\rm tors} = 2\pi\sqrt{I/\kappa}\) | Torsional-pendulum period | s | \(T\) | Small angle | §2.4 |
| 25 | \(b\) | \(m\ddot x + b\dot x + kx = 0\) | Damped oscillator equation | — | — | Linear viscous drag \(F=-bv\) | §4.6 |
| 26 | \(\alpha\) | \(\alpha = b/(2m)\) | Damping (decay) constant | s\(^{-1}\) | \(T^{-1}\) | Linear drag model | §4.6 |
| 27 | \(\omega_d\) | \(\omega_d = \sqrt{\omega_0^2-\alpha^2} = \sqrt{\omega_0^2-b^2/(4m^2)}\) | Damped natural frequency of the free oscillator | rad s\(^{-1}\) | \(T^{-1}\) | Underdamped only (\(b<2\sqrt{mk}\)) | §4.6 |
| 28 | \(x(t)\) | \(x(t) = A_0 e^{-\alpha t}\cos(\omega_d t+\phi)\) | Underdamped solution | m | \(L\) | Underdamped | §4.6 |
| 29 | regime | \(b^2 - 4mk \lessgtr 0\) | Under / critical / over-damped | — | — | — | §4.6 |
| 30 | \(\dot E\) | \(\dot E = -b\dot x^2\) | Energy dissipation rate | W | \(ML^2T^{-3}\) | Linear drag | §4.6 |
| 31 | \(Q\) | \(Q = m\omega_0/b\) | Quality factor | — | 1 | Linear damping | §4.6, §4.8 |
| 32 | \(F_0\) | \(m\ddot x+b\dot x+kx = F_0\sin(\omega t)\) | Forced, damped oscillator equation | — | — | Linear system, sinusoidal drive | §4.7 |
| 33 | \(A\) | \(A = \dfrac{F_0}{\sqrt{m^2(\omega^2-\omega_0^2)^2+b^2\omega^2}}\) | Steady-state amplitude | m | \(L\) | Steady state (\(t\gg 1/\alpha\)), linear damping | §4.7 |
| 34 | \(\phi\) | \(\tan\phi = \dfrac{b\omega}{m(\omega_0^2-\omega^2)}\) | Phase lag of \(x\) behind the drive | rad | 1 | Steady state | §4.7 |
| 35 | \(\omega_r\) | \(\omega_r = \sqrt{\omega_0^2 - b^2/(2m^2)} = \omega_0\sqrt{1-1/(2Q^2)}\) | Displacement-peak resonance frequency | rad s\(^{-1}\) | \(T^{-1}\) | Non-zero damping and a peak exists only while \(b^2 < 2mk\) (i.e. \(b < \sqrt{2mk}\)); for stronger damping \(A(\omega)\) has no maximum | §4.8 |
| 36 | \(A_{\max}\) | \(A_{\max}=F_0/(b\omega_d)\) with \(\omega_d = \sqrt{\omega_0^2-b^2/(4m^2)}\) | Peak steady-state displacement amplitude | m | \(L\) | Weak damping; the peak sits at \(\omega_r\), its height is set by the damped natural frequency \(\omega_d\) | §4.8 |
| 37 | \(\Delta\omega\) | \(\Delta\omega = b/m = \omega_0/Q\) | Resonance bandwidth (half-power) | rad s\(^{-1}\) | \(T^{-1}\) | Weak damping; the half-power points are \(\omega_0 \pm b/(2m)\) to first order | §4.8 |
| 38 | \(k_{\rm eff}\) | \(k_{\rm eff} = k_1+k_2\) (parallel) / \(k_1k_2/(k_1+k_2)\) (series) | Effective spring constant | N m\(^{-1}\) | \(MT^{-2}\) | Linear springs | §4.10 |
| 39 | \(d\) | \(d = \frac{1}{k}\left[mg + \sqrt{m^2g^2 + 2kmgh}\right]\) | Maximum compression of a vertical spring | m | \(L\) | Massless spring, no damping, \(mg\) weight | §5.3 |
| 40 | \(v\) | \(v = \sqrt{2gR(1-\cos\theta)}\) | Speed of a pendulum bob at the lowest point | m s\(^{-1}\) | \(LT^{-1}\) | Energy conservation, string taut | §5.4 |
| 41 | \(T_{\rm string}\) | \(T_{\rm string} = mg(3-2\cos\theta)\) | String tension at the bottom of a pendulum swing | N | \(MLT^{-2}\) | Released from rest at \(\theta\), string taut | §5.4 |
| 42 | \(d_{\rm nail}\) | \(d_{\rm nail} = \tfrac35 L\) | Minimum nail depth for a full rotation | m | \(L\) | Massless string, particle bob, no air resistance | §5.5 |
| 43 | \(\alpha_{\rm exp}\) | \(\ln T = \ln C + \alpha_{\rm exp}\ln k\) | Log–log fit for a power law \(T\propto k^{\alpha_{\rm exp}}\) | — | 1 | Power law assumed | §5.1 |
| 44 | Euler | \(x_{n+1}=x_n+v_n\Delta t,\; v_{n+1}=v_n-\frac{k}{m}x_n\Delta t\) | Explicit Euler step | m, m s\(^{-1}\) | — | Small \(\Delta t\); energy *grows* | §2.7 |
| 45 | Euler–Cromer | \(v_{n+1}=v_n-\frac{k}{m}x_n\Delta t,\; x_{n+1}=x_n+v_{n+1}\Delta t\) | Semi-implicit Euler step | m, m s\(^{-1}\) | — | Small \(\Delta t\); bounded energy error | §2.7 |
| 46 | \(E_n\) | \(E_n = \tfrac12 mv_n^2+\tfrac12 kx_n^2\) | Numerical energy diagnostic | J | \(ML^2T^{-2}\) | — | §2.7 |

**Rearrangements the course actually asks for** (all derived from the table above):

- Solve for \(k\) given \(T\): \(k = 4\pi^2 m/T^2\).
- Solve for \(m\) given \(T\): \(m = kT^2/(4\pi^2)\).
- Solve for \(A\) given \(v_{\max}\) and \(\omega\): \(A = v_{\max}/\omega\).
- Solve for \(k\) given \(A\) and \(v_{\max}\): \(k = m v_{\max}^2/A^2\).
- Solve for the pendulum length: \(L = gT^2/(4\pi^2)\).
- Solve for the physical pendulum's \(d\): \(d = 4\pi^2 I/(m g T^2)\).
- Solve for \(A\) given \(x\) and \(v\): \(A = \sqrt{x^2 + (v/\omega)^2}\).
- Solve for the compression \(d\) of a vertical spring: \(d = \frac{mg+\sqrt{m^2g^2+2kmgh}}{k}\) (row 39).
- Solve for the damping constant from the amplitude envelope: \(b = -2m\,\frac{\ln(A_2/A_1)}{t_2-t_1}\).
- Solve for the driving amplitude from a measured steady-state amplitude: \(F_0 = A\sqrt{m^2(\omega^2-\omega_0^2)^2+b^2\omega^2}\).

---

## 4. Derivations

### 4.1 Newton's law → the oscillator equation and its natural frequency

**Starting point.** Newton's second law \(F = ma\) (Lecture 7 slide 29) and Hooke's law \(F_x = -kx\).

**Mathematical assumptions.** (i) The mass is a point mass (or the spring is massless, so it has no appreciable inertia). (ii) The spring is linear over the whole motion, so \(k\) is a constant. (iii) No friction and no other horizontal force, so the spring force is the *only* horizontal force. (iv) \(x\) is measured from the equilibrium position (for a vertical spring this means the static stretch due to gravity is already subtracted).

**Step-by-step algebra.**

1. Newton's second law along the direction of motion: \(F_x = m\ddot x\).
2. Substitute the spring force: \(m\ddot x = -kx\).
3. Divide through by \(m\) (with \(m > 0\)): \(\ddot x = -\dfrac{k}{m}x\).
4. Write it in the standard linear form \(\ddot x + \omega_0^2 x = 0\) by moving the term across: \(\ddot x + \dfrac{k}{m}x = 0\).
5. Compare with the template \(\ddot x + \omega_0^2 x = 0\) and read off: \(\omega_0^2 = \dfrac{k}{m}\), so \(\boxed{\omega_0 = \sqrt{k/m}}\) (take the positive root — \(\omega_0\) is a frequency).
6. The angular frequency relates to the period by \(\omega_0 = 2\pi/T\), hence \(2\pi/T = \sqrt{k/m}\Rightarrow T = \dfrac{2\pi}{\sqrt{k/m}} = 2\pi\sqrt{\dfrac{m}{k}}\).
7. And \(f = 1/T = \dfrac{1}{2\pi}\sqrt{\dfrac{k}{m}}\).

**Final expression.** \(m\ddot x + kx = 0\), \(\omega_0 = \sqrt{k/m}\), \(T = 2\pi\sqrt{m/k}\), \(f = \frac{1}{2\pi}\sqrt{k/m}\).

**Physical interpretation.** The equation has the form "acceleration = -(constant) × displacement": the further the mass is from equilibrium, the harder it is pulled back, and the ratio of the two is fixed by the mass and the stiffness. The period depends on \(k\) and \(m\) **only** — not on the amplitude and not on how the motion was started.

**Where it breaks down.** (i) If the spring's force is nonlinear, \(\omega_0\) is amplitude-dependent and the motion is not sinusoidal. (ii) If damping is present, add \(b\dot x\) and the frequency changes to \(\omega_d\) (§4.6). (iii) If a driving force is present, the motion is not free oscillation (§4.7). (iv) If the spring has appreciable mass, \(\ddot x = -kx/m\) is replaced by a non-local equation and the motion is no longer exactly sinusoidal.

### 4.2 The solution of the oscillator equation, and matching the initial conditions

**Starting point.** \(\ddot x + \omega_0^2 x = 0\).

**Mathematical assumptions.** \(\omega_0^2 > 0\) (a genuine restoring force — if \(k<0\) the solutions are exponentials, not oscillations).

**Method A — trial solution (the course's route).** Assume \(x(t) = A\cos(\omega t + \phi)\).
1. First derivative: \(\dot x = -A\omega\sin(\omega t+\phi)\).
2. Second derivative: \(\ddot x = -A\omega^2\cos(\omega t+\phi)\).
3. Substitute: \(-A\omega^2\cos(\omega t+\phi) + \omega_0^2 A\cos(\omega t+\phi) = 0\).
4. Factor: \(A\cos(\omega t+\phi)\left(\omega_0^2 - \omega^2\right) = 0\).
5. For a non-trivial solution (\(A \neq 0\)) this requires \(\omega_0^2 = \omega^2\), i.e. \(\omega = \omega_0\) (positive root). **The frequency is not free — it is fixed by the system.**
6. Therefore \(x(t) = A\cos(\omega_0 t + \phi)\), with \(A\) and \(\phi\) still undetermined: two constants for a second-order ODE.

**Method B — characteristic equation (for completeness).**
1. Try \(x = e^{rt}\): \(\ddot x = r^2 e^{rt}\), so \(r^2 + \omega_0^2 = 0\).
2. Roots \(r = \pm i\omega_0\).
3. Real general solution \(x(t) = C_1\cos(\omega_0 t) + C_2\sin(\omega_0 t)\).
4. Reparametrise with \(A = \sqrt{C_1^2+C_2^2}\), \(\phi = \operatorname{atan2}(-C_2, C_1)\) to recover \(x(t) = A\cos(\omega_0 t + \phi)\).

**Matching the initial conditions.** At \(t = 0\):
\(x_0 = A\cos\phi\) and \(v_0 = \dot x(0) = -A\omega_0\sin\phi\).
Squaring and adding: \(x_0^2 + \dfrac{v_0^2}{\omega_0^2} = A^2(\cos^2\phi+\sin^2\phi) = A^2\), so
\(\boxed{A = \sqrt{x_0^2 + (v_0/\omega_0)^2}}\).
Dividing: \(\tan\phi = -v_0/(\omega_0 x_0)\), resolved with the two-argument form \(\phi = \operatorname{atan2}\!\left(-v_0/(\omega_0 A),\, x_0/A\right)\) so that the correct quadrant is chosen.

**Final expression.** \(x(t)=A\cos(\omega_0 t+\phi)\), \(v(t)=-A\omega_0\sin(\omega_0 t+\phi)\), \(a(t)=-A\omega_0^2\cos(\omega_0 t+\phi)=-\omega_0^2 x(t)\), \(v_{\max}=A\omega_0\), \(a_{\max}=A\omega_0^2\).

**Physical interpretation.** Velocity and acceleration are the *same* sinusoid as the position, shifted by a quarter period and a half period respectively; the acceleration is in *antiphase* with the displacement, which is the restoring force made visible.

**Where it breaks down.** It is the solution of the *undamped, unforced* equation only. It also requires \(A\) to be defined from \(x_0, v_0\) at the same instant; the alternative constant \(C = \sqrt{x^2 + (v/\omega)^2}\) is **conserved** for the undamped oscillator and is the cheapest way to test a numerical solution (§4.9, §10).

### 4.3 Energy of the oscillator, and the phase-plane ellipse

**Starting point.** Work done by the spring, \(W = \int F\,dx\), with \(F = -kx\).

**Step-by-step algebra (work).**
1. \(W_{A\to B} = \int_{x_A}^{x_B} F_x\,dx = \int_{x_A}^{x_B} (-kx)\,dx = -k\left[\dfrac{x^2}{2}\right]_{x_A}^{x_B} = -\dfrac{k}{2}(x_B^2 - x_A^2)\).
2. This is a function of the endpoints only → the spring force is **conservative**.
3. Hence define \(U(x) = \tfrac12 kx^2\) with \(U(0)=0\), and \(W_{A\to B} = U_A - U_B = -(U_B - U_A)\).

**Step-by-step algebra (energy conservation).**
1. With no other forces doing work: \(K_A + U_A = K_B + U_B = E\).
2. Write \(K = \tfrac12 mv^2\) and \(U = \tfrac12 kx^2\): \(E = \tfrac12 mv^2 + \tfrac12 kx^2\).
3. Evaluate \(E\) at the turning point, where \(v=0\) and \(x = \pm A\): \(E = \tfrac12 kA^2\).
4. Therefore \(\tfrac12 mv^2 + \tfrac12 kx^2 = \tfrac12 kA^2\).
5. Isolate \(v^2\): \(mv^2 = k(A^2 - x^2)\), so \(\boxed{v^2 = \frac{k}{m}(A^2-x^2)}\), or \(|v| = \sqrt{\frac{k}{m}(A^2-x^2)}\) with the sign fixed by the direction of motion.
6. Dividing by \(A^2\): \(\dfrac{x^2}{A^2} + \dfrac{v^2}{A^2\omega_0^2} = 1\), an **ellipse** in the \((x,v)\) plane with semi-axes \(A\) (in \(x\)) and \(A\omega_0\) (in \(v\)).

**Step-by-step algebra (the exchange).** Substituting the solution \(x = A\cos(\omega t+\phi)\) and \(v=-A\omega\sin(\omega t+\phi)\):
\(U = \tfrac12 kA^2\cos^2(\omega t+\phi)\) and \(K = \tfrac12 m A^2\omega^2\sin^2(\omega t+\phi) = \tfrac12 kA^2\sin^2(\omega t+\phi)\) (using \(m\omega^2 = k\)).
Their sum is \(\tfrac12 kA^2[\cos^2+\sin^2] = \tfrac12 kA^2\), constant.

**Final expression.** \(E = \tfrac12 kA^2\); \(v^2 = \frac{k}{m}(A^2-x^2)\); \(U\propto\cos^2\), \(K\propto\sin^2\).

**Physical interpretation.** The ellipse is the oscillator's "orbit" in phase space; the *area* enclosed is a measure of the energy (for a harmonic oscillator the area of the phase ellipse is \(\pi A^2\omega_0\) — proportional to the energy, with the proportionality factor \(2\pi\)). This is exactly the "phase plot" drawn on Lecture 7 slide 40 and in the course notebook, and the reason the orbit is traversed **clockwise** when \(v\) is plotted against \(x\).

**Where it breaks down.** With damping, \(E\) is not constant: \(\dot E = -b\dot x^2\) (§4.6), and the phase orbit spirals inward instead of closing. With a driving force, the "energy" of the mass alone is not conserved either.

### 4.4 The simple pendulum, and the finite-amplitude period

**Starting point.** Newton's second law for the bob, resolved along the tangential direction.

**Exact equation (no approximation).**
1. The bob of mass \(m\) on a string of length \(L\) traces a circle of radius \(L\) about the pivot. The tangential component of gravity is \(-mg\sin\theta\) (restoring, toward the lowest point); the radial component is absorbed by the string tension.
2. Newton's 2nd law tangentially: \(m\,a_t = -mg\sin\theta\), and the tangential acceleration of a point moving on a circle is \(a_t = L\ddot\theta\).
3. Hence \(mL\ddot\theta = -mg\sin\theta\), i.e. \(\boxed{\ddot\theta = -\frac{g}{L}\sin\theta}\).

**Small-angle reduction.**
4. For \(|\theta| \lesssim 15^\circ\), \(\sin\theta \approx \theta\) (the secondary booklet: *"For small angles (less than 15 degrees), sin θ and θ differ by less than 1 %"*).
5. Then \(\ddot\theta + \frac{g}{L}\theta = 0\), which is the SHM equation with \(\omega = \sqrt{g/L}\).
6. \(T = 2\pi/\omega = 2\pi\sqrt{L/g}\), \(f = \frac{1}{2\pi}\sqrt{g/L}\).

**Finite-amplitude correction (needed for the December-2024 exam).**
7. The exact period is \(T = 4\sqrt{L/g}\,K(\sin(\theta_0/2))\), where \(K\) is the complete elliptic integral of the first kind.
8. Expanding \(K\) gives the standard series
\(T = T_0\left[1 + \tfrac{1}{4}\sin^2\frac{\theta_0}{2} + \tfrac{9}{64}\sin^4\frac{\theta_0}{2} + \cdots\right]\).
9. To leading order in \(\theta_0\) (radians), \(T \approx T_0\left(1 + \frac{\theta_0^2}{16}\right)\), since \(\sin^2(\theta_0/2)\approx \theta_0^2/4\) and the factor \(\tfrac14\) multiplies it.

**Final expression.** \(\ddot\theta = -\frac{g}{L}\sin\theta\); small-angle \(T_0 = 2\pi\sqrt{L/g}\); finite-amplitude \(T \approx T_0[1+\frac14\sin^2(\theta_0/2)+\frac{9}{64}\sin^4(\theta_0/2)+\cdots]\).

**Physical interpretation.** The pendulum is a *nonlinear* oscillator: its restoring force does **not** grow linearly with displacement. The consequence is that a larger swing takes **longer** per cycle, so the "isochronous" property of the ideal linear oscillator is only approximately true for the pendulum.

**Where it breaks down.** The small-angle formula understates the restoring force by 10 % at 45° (\(\sin 45^\circ/\theta = 0.9003\)) and by 36 % at 90° (\(\sin 90^\circ/(\pi/2) = 0.6366\)); the *true* period at 90° is \(1.1803\,T_0\), 18 % longer than the small-angle value. The three-term series of step 8, \(1+\tfrac14 s^2+\tfrac{9}{64}s^4+\tfrac{25}{256}s^6\) with \(s=\sin(\theta_0/2)\), reproduces the exact elliptic-integral period to 0.004 % at 45° and 0.7 % at 90°; adding the \(s^8\) term brings the 90° error down to 0.3 %. Also, if the bob is not a point mass, replace \(L\) by the effective length \(L + I_{\rm cm}/(mL)\).

### 4.5 The physical pendulum

**Starting point.** Newton's second law for a rigid body about a fixed axis: \(\sum\tau = I\alpha\).

**Step-by-step algebra.**
1. Take the pivot as the axis. The only force with a torque about the pivot is gravity; its torque is \(\tau = -mgd\sin\theta\), where \(d\) is the pivot-to-CoG distance and the minus sign is restoring.
2. \(I\ddot\theta = -mgd\sin\theta\).
3. Small angle: \(\ddot\theta + \frac{mgd}{I}\theta = 0\), i.e. SHM with \(\omega = \sqrt{mgd/I}\).
4. \(T = 2\pi\sqrt{\frac{I}{mgd}}\).
5. Equivalently, compare with the simple pendulum: \(T = 2\pi\sqrt{L_{\rm eff}/g}\) with \(L_{\rm eff} = I/(md)\). A physical pendulum is therefore *equivalent to* a simple pendulum of length \(L_{\rm eff}\), which is usually **shorter** than the CoG distance because \(I \le md^2\) for mass within distance \(d\) of the axis.
6. The same finite-amplitude correction as §4.4 applies, because the equation has the identical form with \(g/L \to mgd/I\).

**Final expression.** \(T_{\rm phys} = 2\pi\sqrt{I/(mgd)}\) (small angle); exact \(T = T_{\rm phys}\left[1+\frac14\sin^2\frac{\theta_0}{2}+\cdots\right]\).

**Physical interpretation.** The mass enters only through the *combination* \(I/(md)\): the mass cancels out of the "inertia" against the "restoring" comparison, so what matters is how the mass is *distributed* relative to the pivot. A long rod pivoted at its end (\(I = \tfrac13 mL^2\), \(d = L/2\)) gives \(T = 2\pi\sqrt{2L/(3g)}\) — the exact case in the December-2024 ruler question.

**Where it breaks down.** Requires a rigid body and a fixed, frictionless horizontal axis; needs the same small-angle condition; the "massless pivot" assumption fails if the pivot has comparable mass.

### 4.6 Damped oscillations — the characteristic equation and its three regimes

**Starting point.** Newton's 2nd law with a linear drag force \(F_{\rm drag} = -bv\) (Lecture 7 slide 41).

**Step-by-step algebra.**
1. \(m\ddot x = -kx - b\dot x\), i.e. \(m\ddot x + b\dot x + kx = 0\).
2. Divide by \(m\): \(\ddot x + \frac{b}{m}\dot x + \frac{k}{m}x = 0\).
3. Trial solution \(x = e^{rt}\): \(r^2 + \frac{b}{m}r + \frac{k}{m} = 0\).
4. Multiply by \(m\): \(mr^2 + br + k = 0\). Roots: \(r = \dfrac{-b \pm \sqrt{b^2-4mk}}{2m}\).
5. Define \(\alpha \equiv b/(2m)\); then \(r = -\alpha \pm \sqrt{\alpha^2 - \omega_0^2}\).
6. **Underdamped** (\(b^2 < 4mk\), i.e. \(\alpha < \omega_0\)): \(r = -\alpha \pm i\sqrt{\omega_0^2-\alpha^2}\). With \(\omega_d = \sqrt{\omega_0^2-\alpha^2}\),
\(x(t) = e^{-\alpha t}\left(C_1\cos\omega_d t + C_2\sin\omega_d t\right) = A_0 e^{-\alpha t}\cos(\omega_d t + \phi)\).
7. **Critically damped** (\(b^2 = 4mk\)): a repeated root \(r=-\alpha\); \(x(t) = (C_1 + C_2 t)e^{-\alpha t}\). No oscillation; the fastest non-oscillatory return.
8. **Overdamped** (\(b^2 > 4mk\)): two real roots \(r_{1,2} = -\alpha \pm \sqrt{\alpha^2-\omega_0^2}\); \(x(t)=C_1e^{r_1 t}+C_2 e^{r_2 t}\), a sum of two decaying exponentials — no oscillation.
9. Energy dissipation: \(\frac{dE}{dt} = \frac{d}{dt}\left(\tfrac12 mv^2+\tfrac12 kx^2\right) = mv\dot a + kxv = v(m\ddot x + kx) = v(-b\dot x) = -b\dot x^2 \le 0\).
10. Energy envelope: since \(U \propto x^2\), the *energy* decays like \(e^{-2\alpha t} = e^{-bt/m}\), while the *amplitude* decays like \(e^{-\alpha t}\).

**Final expression.** \(x(t) = A_0 e^{-\alpha t}\cos(\omega_d t + \phi)\), \(\alpha=b/2m\), \(\omega_d = \sqrt{\omega_0^2-\alpha^2} = \sqrt{\omega_0^2-b^2/(4m^2)}\) (the damped natural frequency), regimes from \(b^2-4mk\).

**Physical interpretation.** Damping converts mechanical energy irreversibly into heat. The damped frequency is *lower* than the natural one, so the damped period is *longer* than the undamped period — a fact students consistently get backwards.

**Where it breaks down.** Linear drag is only valid in the viscous regime; at high speed the drag is closer to \(-Dv^2\) (the course's own drag example uses \(f = Dv^2\), \(D=\tfrac12\rho_{\rm air}CA\)). Coulomb (dry) friction is a different model entirely — it gives a *constant* energy loss per cycle and a linear amplitude decay, not exponential.

### 4.7 Forced oscillations — the steady-state amplitude and phase

**Starting point.** \(m\ddot x + b\dot x + kx = F_0\sin(\omega t)\) (Lecture 7 slide 43; with-notes slide 32).

**Step-by-step algebra (complex-amplitude method).**
1. Write the forcing as the imaginary part of a complex exponential: \(F_0\sin(\omega t) = \Im\{F_0 e^{i\omega t}\}\).
2. Seek a steady-state solution with the **same** convention: \(x(t) = \Im\{\tilde A e^{i\omega t}\}\), with a complex amplitude \(\tilde A = A e^{-i\phi}\).
3. Then \(\dot x = \Im\{i\omega\tilde A e^{i\omega t}\}\) and \(\ddot x = \Im\{-\omega^2\tilde A e^{i\omega t}\}\).
4. Substitute and equate the complex amplitudes:
\(-m\omega^2\tilde A + ib\omega\tilde A + k\tilde A = F_0\), i.e. \(\tilde A (k - m\omega^2 + ib\omega) = F_0\).
5. Therefore \(\tilde A = \dfrac{F_0}{k - m\omega^2 + ib\omega}\).
6. The magnitude is \(A = \dfrac{F_0}{\sqrt{(k-m\omega^2)^2 + b^2\omega^2}} = \dfrac{F_0}{\sqrt{m^2(\omega_0^2-\omega^2)^2 + b^2\omega^2}}\).
7. The phase: writing \(k-m\omega^2+ib\omega = |\,k-m\omega^2+ib\omega\,|\,e^{i\phi}\) gives \(\tilde A = A e^{-i\phi}\), hence \(x(t) = A\sin(\omega t-\phi)\). So \(\phi = \arg(k-m\omega^2+ib\omega)\) is the **lag** of the displacement behind the drive, and \(\tan\phi = \dfrac{b\omega}{m(\omega_0^2-\omega^2)}\) (careful with the quadrant: for \(\omega<\omega_0\) the lag is \(0<\phi<\pi/2\); at \(\omega=\omega_0\), \(\phi = \pi/2\); for \(\omega>\omega_0\), \(\pi/2<\phi<\pi\)).
8. The general solution adds the homogeneous (transient) part: \(x(t) = A\sin(\omega t-\phi) + A_0 e^{-\alpha t}\cos(\omega_d t + \phi_0)\). With \(b>0\) the transient dies out, leaving the steady state.

**Final expression.** \(A = \dfrac{F_0}{\sqrt{m^2(\omega^2-\omega_0^2)^2+b^2\omega^2}}\), \(\phi = \operatorname{atan2}\!\left(b\omega,\,m(\omega_0^2-\omega^2)\right)\) (the lag), \(x_{\rm ss}(t) = A\sin(\omega t-\phi)\).

**Physical interpretation.** The steady-state amplitude is set by a *dynamic* impedance: the denominator is the magnitude of the complex combination of inertia (\(m\omega^2\)), restoring force (\(k\)) and damping (\(b\omega\)). Small denominator → large amplitude → resonance.

**Where it breaks down.** Valid only for the **linear** system with a sinusoidal drive. The formula describes the steady state only; a finite-time simulation must discard the transient (the course's own workflow: *"Skip transient"*). For a non-sinusoidal drive, superpose the Fourier components — a step beyond the course.

### 4.8 Resonance: the frequency of the peak, its height and its width

**Starting point.** The steady-state amplitude \(A(\omega) = F_0/\sqrt{m^2(\omega^2-\omega_0^2)^2+b^2\omega^2}\).

**Step-by-step algebra (peak location).**
1. Maximising \(A\) is equivalent to minimising the **squared** denominator \(D^2 \equiv D(\omega)^2 = m^2(\omega^2-\omega_0^2)^2 + b^2\omega^2\).
2. \(\frac{d(D^2)}{d\omega} = m^2\cdot 2(\omega^2-\omega_0^2)\cdot 2\omega + 2b^2\omega = 4m^2\omega(\omega^2-\omega_0^2) + 2b^2\omega\).
3. Factor: \(2\omega\left[2m^2(\omega^2-\omega_0^2) + b^2\right] = 0\).
4. Non-trivial root: \(2m^2(\omega^2-\omega_0^2)+b^2 = 0\Rightarrow \omega^2 = \omega_0^2 - \frac{b^2}{2m^2}\). This root is real only while \(b^2 < 2m^2\omega_0^2 = 2mk\); for stronger damping there is **no displacement peak**.
5. Hence \(\boxed{\omega_r = \sqrt{\omega_0^2 - \frac{b^2}{2m^2}} = \omega_0\sqrt{1-\frac{1}{2Q^2}}}\) with \(Q = m\omega_0/b\).
6. Peak height: substituting back, \(D^2(\omega_r) = \frac{b^4}{4m^2} + b^2\omega_r^2 = b^2\left(\omega_0^2 - \frac{b^2}{4m^2}\right) = b^2\omega_d^2\), where \(\omega_d = \sqrt{\omega_0^2-b^2/(4m^2)}\) is the **damped natural frequency** of the free oscillator, so \(A_{\max} = \dfrac{F_0}{b\omega_d}\) — *not* \(F_0/(b\omega_r)\).
7. At \(\omega = \omega_0\) exactly, \(A(\omega_0) = \dfrac{F_0}{b\omega_0} = \dfrac{F_0 Q}{m\omega_0^2}\) with \(Q=m\omega_0/b\); the form \(F_0 Q/(m\omega_0)\) would equal \(F_0/b\) and is dimensionally wrong.
8. **Bandwidth.** Define the half-power points by \(A(\omega) = A_{\max}/\sqrt2\), i.e. \(D^2(\omega) = 2D^2(\omega_r)\). For weak damping the half-power points are symmetric about \(\omega_0\) to first order, \(\omega_\pm \approx \omega_0 \pm \frac{b}{2m}\), so the full width is \(\Delta\omega = \frac{b}{m} = \frac{\omega_0}{Q}\).
9. **Quality factor.** \(Q \equiv \frac{\omega_0}{\Delta\omega} = \frac{m\omega_0}{b}\); equivalently the oscillator stores about \(Q\) times the energy it loses per radian.

**Final expression.** \(\omega_r = \sqrt{\omega_0^2-b^2/(2m^2)}\) (displacement peak, only while \(b^2<2mk\)), \(A_{\max}=F_0/(b\omega_d)\) with \(\omega_d = \sqrt{\omega_0^2-b^2/(4m^2)}\), \(\Delta\omega = b/m\), \(Q=m\omega_0/b\).

**Physical interpretation.** Damping is what keeps the resonance finite and what gives the peak a width. Larger \(b\) → lower, broader, flatter peak (the course draws exactly this for \(b=0.1\) vs \(b=1.0\) with \(k=10,\ m=0.5\), Lecture 7 slide 47). With \(b\to0\), \(A_{\max}\to\infty\) — the ideal undamped resonance, which is unphysical.

**Where it breaks down.** The band-width formula assumes weak damping (\(Q\gg1\)). The resonance of the *displacement* is at \(\omega_r = \sqrt{\omega_0^2-b^2/(2m^2)}\); the resonance of the **velocity** and of the **absorbed power** is at \(\omega_0\). Do not quote them interchangeably, and do not confuse \(\omega_r\) with the **damped natural frequency** \(\omega_d = \sqrt{\omega_0^2-b^2/(4m^2)}\), which is only the weak-damping approximation to the peak. If \(b^2 \ge 2mk\) there is **no displacement peak at all**: \(A(\omega)\) is then largest at \(\omega = 0\) and falls away monotonically.

### 4.9 Why explicit Euler gains energy, and why Euler–Cromer does not

**Starting point.** The exact equation \(\ddot x = -\omega_0^2 x\), integrated with explicit Euler:
\(v_{n+1} = v_n - \omega_0^2 x_n\Delta t\), \(x_{n+1} = x_n + v_n\Delta t\).

**Step-by-step algebra (energy after one step).**
1. Exact energy at step \(n\): \(E_n = \tfrac12 m v_n^2 + \tfrac12 m\omega_0^2 x_n^2\).
2. After the step, \(v_{n+1}^2 = (v_n - \omega_0^2 x_n\Delta t)^2 = v_n^2 - 2\omega_0^2 x_n v_n\Delta t + \omega_0^4x_n^2\Delta t^2\).
3. Also \(x_{n+1}^2 = (x_n + v_n\Delta t)^2 = x_n^2 + 2x_n v_n\Delta t + v_n^2\Delta t^2\).
4. Assemble: \(E_{n+1} = \tfrac12 m\left[v_n^2 - 2\omega_0^2x_nv_n\Delta t + \omega_0^4x_n^2\Delta t^2 + \omega_0^2x_n^2 + 2\omega_0^2x_nv_n\Delta t + \omega_0^2v_n^2\Delta t^2\right]\).
5. The cross terms **cancel** (the \(+2\omega_0^2x_nv_n\Delta t\) and \(-2\omega_0^2x_nv_n\Delta t\)), leaving
\(E_{n+1} = E_n + \tfrac12 m\Delta t^2\left(\omega_0^4x_n^2 + \omega_0^2v_n^2\right) = E_n + \tfrac12 m\omega_0^2\Delta t^2\left(\omega_0^2x_n^2+v_n^2\right)\).
6. The correction is **strictly positive**: the numerical energy can only **increase**. This is Lecture 7 slide 31: *"Euler's method causes the amplitude to grow (numerical energy gain)."*

**Euler–Cromer.**
1. Update the velocity first: \(v_{n+1} = v_n - \omega_0^2 x_n\Delta t\), and then use the **new** velocity for the position: \(x_{n+1} = x_n + v_{n+1}\Delta t\).
2. Now \(x_{n+1}^2 = (x_n + v_{n+1}\Delta t)^2 = x_n^2 + 2x_nv_{n+1}\Delta t + v_{n+1}^2\Delta t^2\).
3. Also \(v_{n+1}^2 = (v_n - \omega_0^2x_n\Delta t)^2 = v_n^2 - 2\omega_0^2x_nv_n\Delta t + \omega_0^4x_n^2\Delta t^2\).
4. Assemble: \(E_{n+1} - E_n = \tfrac12 m\left[(v_{n+1}^2 - v_n^2) + \omega_0^2(x_{n+1}^2 - x_n^2)\right]\)
   \(= \tfrac12 m\left[2\omega_0^2x_n\Delta t\,(v_{n+1} - v_n) + \omega_0^4x_n^2\Delta t^2 + \omega_0^2v_{n+1}^2\Delta t^2\right]\).
5. Now \(v_{n+1} - v_n = -\omega_0^2x_n\Delta t\), so the bracket's first term is \(-2\omega_0^4x_n^2\Delta t^2\), and
   \[
   E_{n+1} - E_n = \tfrac12 m\omega_0^2\Delta t^2\left(v_{n+1}^2 - \omega_0^2x_n^2\right).
   \]
   Unlike explicit Euler, this quantity **changes sign** step by step — the bracket is positive while the speed exceeds \(\omega_0|x_n|\) and negative near the turning points; the energy error is bounded and oscillatory rather than secularly growing.
6. Empirically (course slide 33 and the course notebook): *"Amplitude remains constant."*

**Final expression.** Explicit Euler: \(\Delta E_n = \tfrac12 m\omega_0^2\Delta t^2(\omega_0^2x_n^2+v_n^2) > 0\) — secular energy growth. Euler–Cromer: bounded, oscillating \(\Delta E_n\).

**Physical interpretation.** The correct numerical diagnostic of a harmonic-oscillator integrator is the energy, not the shape of the curve. A symplectic (volume-preserving) method conserves a *shadow* Hamiltonian; the energy error oscillates but does not drift.

**Where it breaks down.** These expansions are to \(O(\Delta t^2)\) and assume \(\omega_0\Delta t \ll 1\). For long runs use `solve_ivp` with tight `rtol`/`atol` and a dense `t_eval` grid, as the course does in the notebook.

### 4.10 Two springs: parallel and series effective constants

**Starting point.** Hooke's law applied to each spring.

**Parallel (mass between two walls, springs on opposite sides).**
1. Displace the mass by \(x\). Spring 1 stretches by \(x\) and spring 2 compresses by \(x\) (or both stretch, depending on the arrangement) — the point is that **each** spring's extension changes by the *same* \(x\).
2. Each exerts a restoring force: \(F_1 = -k_1x\), \(F_2 = -k_2x\).
3. Total: \(F = -(k_1+k_2)x\). Hence \(k_{\rm eff} = k_1+k_2\) and \(\omega_0 = \sqrt{(k_1+k_2)/m}\). This is the 2019 **Q10** exam setup.

**Series (two springs end to end).**
1. If the total extension is \(x\), the same tension \(F\) acts on both springs, so \(x = x_1+x_2 = F/k_1 + F/k_2\).
2. Therefore \(x = F\left(\frac1{k_1}+\frac1{k_2}\right)\), i.e. \(F = \dfrac{x}{1/k_1+1/k_2}\), so \(k_{\rm eff} = \dfrac{k_1k_2}{k_1+k_2}\).

**Physical interpretation.** Springs in parallel add stiffness; springs in series are *softer* than either one alone.

**Where it breaks down.** Requires the two springs to share the extension (parallel) or the tension (series) exactly, and to be linear.

---

## 5. Problem categories

Ten distinct problem types were found in the chapter-8 exercise sheet, the Lecture-7 material, the course notebook and the exam papers.

### 5.1 Period and frequency of a mass–spring system (and power-law scaling)

**Recognition.** The stem gives a spring constant \(k\) and a mass \(m\) (or gives *measurements* of a period \(T\) against a parameter \(k\)) and asks for the period, the frequency, the angular frequency, or the *exponent* of a power law. Look for: a spring, a mass, the words *period*, *frequency*, *oscillation time*, or a table of \((k, T)\) data.

**Method.** Newton's second law + Hooke's law → \(\ddot x + (k/m)x = 0\) → \(\omega_0=\sqrt{k/m}\), \(T=2\pi\sqrt{m/k}\). For the scaling version, take logarithms and fit a straight line: \(\ln T = \ln C + \alpha\ln k\); the slope is \(\alpha\). Analytic, no numerics.

**Solution steps (worked example — June-2025 Q3).** Data: \(k = [1.2, 1.5, 2.2, 2.4, 3.4]\), \(T = [2.56, 2.29, 1.89, 1.81, 1.52]\), and \(T \propto k^{\alpha}\).
1. Take logs: \(\ln k = [0.1823, 0.4055, 0.7885, 0.8755, 1.2238]\); \(\ln T = [0.9400, 0.8286, 0.6366, 0.5933, 0.4187]\).
2. Means: \(\overline{\ln k}=0.6951\), \(\overline{\ln T}=0.6834\).
3. Slope: \(\alpha = \dfrac{\sum(\ln k_i-\overline{\ln k})(\ln T_i-\overline{\ln T})}{\sum(\ln k_i-\overline{\ln k})^2} = \dfrac{-0.3342}{0.6676} = -0.5006\).
4. Cross-check with the two extreme points: \(\alpha = \ln(1.52/2.56)/\ln(3.4/1.2) = -0.5210/1.0415 = -0.5003\).
5. **Official answer: \(\alpha = -0.50\), option E** (the option list runs from −0.10 to −1.0 in steps of 0.10).
6. Interpretation: \(T \propto 1/\sqrt{k}\), exactly the mass–spring law with \(m\) held fixed.

**Solution steps (worked example — mass–spring period).** \(m = 0.50\ \mathrm{kg}\), \(k = 10\ \mathrm{N/m}\) (the course's own Lecture-7 parameters):
\(\omega_0 = \sqrt{10/0.5} = \sqrt{20} = 4.472\ \mathrm{rad/s}\); \(T = 2\pi/4.472 = 1.405\ \mathrm{s}\); \(f = 0.712\ \mathrm{Hz}\). (The deck's slide 47 quotes exactly \(\omega_0 = \sqrt{20}\approx 4.47\).)

**Verification.** Dimensional check: \([m/k]=\mathrm{kg/(kg\,s^{-2})}=\mathrm{s^2}\), so \(\sqrt{m/k}\) is a time. Limiting case: \(k\to\infty\) gives \(T\to0\) (infinitely stiff spring), \(k\to0\) gives \(T\to\infty\) (no restoring force, no oscillation). Plausibility: doubling \(m\) multiplies \(T\) by \(\sqrt2 = 1.41\), not by 2.

**Common mistakes.** Using \(T = 2\pi\sqrt{k/m}\) (inverted); using \(f = \omega/2\pi\) incorrectly; forgetting that the *slope* of the log–log plot, not the intercept, is \(\alpha\); reading a negative \(\alpha\) as "not physical".

**Exam link.** June-2025 **Q3** (the scaling version). Lecture 7 slide 47 (the natural frequency for the course's parameters).

---

### 5.2 Velocity of an SHM body from its displacement (energy method)

**Recognition.** The stem gives the mass, the spring constants, the amplitude (or an initial displacement) and asks for the **velocity as a function of the displacement** \(v(x)\), or asks for the speed at a given displacement. Trigger phrases: *"released from rest at x = A"*, *"what is the velocity as a function of displacement x"*.

**Method.** Conservation of energy: \(E = \tfrac12 k_{\rm eff}A^2 = \tfrac12 mv^2 + \tfrac12 k_{\rm eff}x^2\), so \(v = \pm\sqrt{(k_{\rm eff}/m)(A^2-x^2)}\). Determine \(k_{\rm eff}\) first (parallel ⇒ sum, series ⇒ product over sum). Analytic.

**Solution steps (worked example — 2019 Q10).** A mass \(m\) between two springs of constants \(k_1, k_2\), each attached to a fixed wall; displaced to \(x=A\) and released.
1. A displacement \(x\) changes *each* spring's extension by \(x\), so both forces add: \(F = -(k_1+k_2)x\). Hence \(k_{\rm eff}=k_1+k_2\).
2. Released from rest at \(x=A\): \(v=0\), so \(E = \tfrac12 (k_1+k_2)A^2\).
3. At a general displacement \(x\): \(\tfrac12 mv^2 + \tfrac12 (k_1+k_2)x^2 = \tfrac12 (k_1+k_2)A^2\).
4. \(mv^2 = (k_1+k_2)(A^2-x^2)\), so \(\boxed{v = \pm\sqrt{\dfrac{k_1+k_2}{m}(A^2-x^2)}}\).
5. **Official answer: option F.** (Option C has the same \(k_1+k_2\) but a different grouping; option E has \(A^2+x^2\).)

**Verification.** At \(x=A\): \(v=0\) ✓. At \(x=0\): \(v=\pm A\sqrt{(k_1+k_2)/m} = \pm A\omega_0\) ✓ (matches \(v_{\max}=A\omega_0\)). Dimensional: \([(k/m)(A^2-x^2)] = \mathrm{s^{-2}m^2} = \mathrm{m^2s^{-2}}\) ✓.

**Common mistakes.** Treating the springs as **series** (\(k_1k_2/(k_1+k_2)\)) — wrong for the wall-mounted arrangement in the figure; dropping the square root; forgetting the \(\pm\) (two branches, one per half-cycle).

**Exam link.** 2019 **Q10**.

---

### 5.3 A mass dropped onto a vertical spring: maximum compression

**Recognition.** A weight of mass \(m\) is dropped from height \(h\) above a vertical spring of constant \(k\) (the spring's top is fixed, the weight lands on it). Asked for the maximum compression \(d\). This is an **energy** problem with a spring, not an SHM problem, but it uses the spring potential energy.

**Method.** Energy conservation between release (1) and maximum compression (2). Set the datum at the bottom of the spring. The weight falls \(h+d\) in total and ends at rest.

**Solution steps (worked example — chapter-8 Problem 5; official answer \(d = 0.12\ \mathrm m\)).** \(m = 1.20\ \mathrm{kg}\), \(h = 0.80\ \mathrm m\), \(k = 1600\ \mathrm{N/m}\), \(g = 9.81\ \mathrm{m/s^2}\).
1. At (1): \(U_g = mg(h+d)\), \(U_s = 0\), \(K = 0\).
2. At (2): \(U_g = 0\), \(U_s = \tfrac12 kd^2\), \(K = 0\) (the weight momentarily stops).
3. Conservation: \(mg(h+d) = \tfrac12 kd^2\).
4. Rearrange into a quadratic in \(d\): \(\tfrac12 kd^2 - mg\,d - mgh = 0\), i.e. \(kd^2 - 2mg\,d - 2mgh = 0\).
5. Solve: \(d = \dfrac{2mg + \sqrt{4m^2g^2 + 8kmgh}}{2k} = \dfrac{mg + \sqrt{m^2g^2 + 2kmgh}}{k}\).
6. Numbers: \(mg = 11.772\ \mathrm N\); \(m^2g^2 = 138.55\); \(2kmgh = 2(1600)(1.20)(9.81)(0.80) = 30137.7\); \(\sqrt{30302.3} = 174.08\).
7. \(d = (11.772 + 174.08)/1600 = 0.1161\ \mathrm m\).
8. **Official answer: \(d = 0.12\ \mathrm m\)** (the official solution prints 0.12 m; using \(g=9.82\) gives 0.1162 m, which rounds identically).
9. **Note the rejected root**: the quadratic also has \(d = (11.772-174.08)/1600 = -0.1014\ \mathrm m\), which is unphysical (compression cannot be negative) and must be discarded.

**Verification.** Dimension check: \([\sqrt{m^2g^2+2kmgh}]=\mathrm N\), divided by \([k]=\mathrm{N/m}\) gives m ✓. Plausibility: the static compression alone is \(mg/k = 11.772/1600 = 7.36\ \mathrm{mm}\); the extra \(0.109\ \mathrm m\) comes from the kinetic energy of the fall, and the height \(h\) matters because the weight also keeps falling while the spring compresses — a common error is to forget the extra \(d\) in the fall distance and get \(d = \sqrt{2mgh/k} = 0.1084\ \mathrm m\) (7 % low).

**Common mistakes.** Forgetting the additional drop \(d\) during compression (the most common error); omitting the static term \(mg/k\); taking the negative root; adding the kinetic energy at the bottom instead of at release.

**Exam link.** Chapter-8 **Problem 5** (course exercise sheet `Problems_in_chapter_8_Physics.pdf`, official solution `Problems_in_chapter_8_solutions_Physics.pdf`).

---

### 5.4 Simple pendulum: speed and string tension at the bottom of a swing

**Recognition.** A pendulum of length \(R\) is released from rest at angle \(\theta\). Asked for (a) the speed at the lowest point and (b) the tension there. The classic trigger: *"released from rest at an angle θ with the vertical"*.

**Method.** (a) Conservation of energy from the release point to the bottom: \(mgh = \tfrac12 mv^2\) with \(h = R(1-\cos\theta)\). (b) Newton's second law in the **radial** direction at the bottom: the tension acts up, gravity acts down, and the centripetal acceleration is up: \(T - mg = mv^2/R\).

**Solution steps (worked example — chapter-8 Problem 7, official answers \(v_2 = \sqrt{2gR(1-\cos\theta)}\) and \(T = mg(3-2\cos\theta)\)).**
1. Height drop: \(h = R - R\cos\theta = R(1-\cos\theta)\).
2. Energy (1)→(2): \(mgh + 0 = 0 + \tfrac12 mv_2^2\Rightarrow v_2 = \sqrt{2gR(1-\cos\theta)}\).
3. Radial Newton at the bottom: \(T - mg = m v_2^2/R\).
4. Substitute \(v_2^2 = 2gR(1-\cos\theta)\): \(T = mg + 2mg(1-\cos\theta) = mg(3-2\cos\theta)\).
5. Check: for a release angle of 0 (no swing) \(T = mg\) ✓; for \(\theta = 90^\circ\), \(T = 3mg\) ✓ (the classic result).

**Verification.** \(T\ge mg\) always ✓; \(v\to0\) as \(\theta\to0\) ✓. Dimensional: both \(T\) and \(mg\) are forces ✓.

**Common mistakes.** Using \(h = R\sin\theta\) instead of \(R(1-\cos\theta)\); writing the radial equation with the tension and gravity on the same side; forgetting that the centripetal acceleration is \(v^2/R\) with \(R\) the *string* length.

**Exam link.** Chapter-8 **Problem 7**. Related exam items: 2025 **Q10** (string force on a pendulum that starts with a horizontal velocity) and 2024-december **Q4** (pendulum period).

---

### 5.5 Pendulum striking a nail: the minimum nail depth for a full rotation

**Recognition.** A pendulum released from horizontal hits a nail at distance \(d\) below the pivot; afterwards it swings on a **shorter** radius \(L-d\). Asked for the minimum \(d\) that still allows a complete vertical circle.

**Method.** The condition for a string to remain taut at the top of a vertical circle is \(T = 0\) there (the bob is in free fall, only gravity acting). Combine that with energy conservation from the release point to the top of the new circle.

**Solution steps (worked example — chapter-8 Problem 8; official answer \(d = \tfrac35 L\)).**
1. Release: string horizontal, \(\theta = 90^\circ\), at rest. Datum at the nail's height.
2. The bob then swings on a circle of radius \(R = L-d\) about the nail.
3. At the top of that circle, the minimum-energy condition is \(T = 0\). Radial Newton: \(mg = m v_{\rm top}^2/R\), i.e. \(v_{\rm top}^2 = g(L-d)\).
4. Energy from release to the top of the new circle: the bob starts at the nail's height (datum) and ends at height \(L-d\) above the nail with speed \(v_{\rm top}\):
\(0 + 0 = mg(L-d) + \tfrac12 m v_{\rm top}^2\Rightarrow v_{\rm top}^2 = -2g(L-d)\).
5. Equate with step 3: \(g(L-d) = -2g(L-d)\Rightarrow L-d = -2(L-d)\Rightarrow 3(L-d) = 0\).
6. Hmm — this shows that with this datum/sign convention the *minimum-energy* condition gives a contradiction; the resolution is that the correct minimum-energy condition for a **string** (not a rod) is \(T = 0\) at the top, and the energy must be computed with the release height *above* the nail. Redoing step 4 with the datum at the nail's height: let the pivot be the origin; the nail is at depth \(d\), so the release point (string horizontal) is at the pivot's height, i.e. \(d\) **above** the nail — not at the nail's height as step 4 assumed. The **nail is the centre** of the new circle, so the top of that circle is a distance \(L-d\) **above** the nail, i.e. at depth \(d-(L-d) = 2d-L\) below the pivot. So the bob **falls** by \(d - (L-d) = 2d - L\).
7. Energy: \(mg(2d-L) = \tfrac12 m v_{\rm top}^2 \Rightarrow v_{\rm top}^2 = 2g(2d-L)\).
8. Radial condition at the top: \(v_{\rm top}^2 = g(L-d)\).
9. Equate: \(2g(2d-L) = g(L-d)\Rightarrow 4d - 2L = L - d \Rightarrow 5d = 3L\Rightarrow \boxed{d = \tfrac35 L}\).
10. **Official answer: \(d = \tfrac35 L\)**, exactly as printed in the official solution ("\(3d = 5L\)" ⇒ \(d = 3L/5\)). The official solution obtains the same result via \(v^2 = g(4d-2L)\) and \(v^2/(L-d) = g\).

**Verification.** \(d = 0.6L\) leaves a swinging radius \(L-d = 0.4L\); the bob's release height above the nail is \(d = 0.6L > 0.4L\), so there is enough energy to reach the top ✓. Dimensional: \(d\) is a length ✓.

**Common mistakes.** Using the *rod* condition (a rigid rod can push, so the minimum-energy condition is \(T = 0\) at the top **of the original** circle, i.e. \(v^2 = gL\), giving \(d = L/2\)); forgetting that the radius changes to \(L-d\); using the original length \(L\) in the centripetal term.

**Exam link.** Chapter-8 **Problem 8**.

---

### 5.6 Physical pendulum: moment of inertia, period, and the finite-amplitude correction

**Recognition.** A rigid body (rod, ruler, swing+child, compound body) swings about a horizontal axis; the question asks for \(I\) about the axis, for the period, or for the force on the bearing at the lowest point. Trigger phrases: *"physical pendulum"*, *"oscillations with a small angle around the vertical"*, *"oscillation period of the ruler"*.

**Method.** (i) Compute \(I\) about the pivot with the parallel-axis theorem. (ii) Find \(d\), the pivot-to-CoG distance. (iii) Small angle: \(T = 2\pi\sqrt{I/(mgd)}\). (iv) If the amplitude is given and is **not** small, apply the finite-amplitude factor \([1+\tfrac14\sin^2(\theta_0/2)+\tfrac{9}{64}\sin^4(\theta_0/2)+\cdots]\).

**Solution steps (worked example — 2017 Q8/Q9, official answers \(I = \tfrac{17}{12}mL^2\) and \(T = 2\pi\sqrt{\tfrac{17L}{18g}}\)).**
1. Geometry (from the figure): a **vertical** rod of mass \(m\), length \(L\), hanging from point \(A\); a **horizontal** rod of mass \(m\), length \(L\), attached at the *bottom* of the vertical rod.
2. Vertical rod about \(A\) (about its end): \(I_1 = \tfrac13 mL^2\).
3. Horizontal rod about its own centre: \(\tfrac{1}{12}mL^2\); its centre is a distance \(L\) from \(A\), so by the parallel-axis theorem \(I_2 = \tfrac{1}{12}mL^2 + mL^2 = \tfrac{13}{12}mL^2\).
4. Total: \(I = \tfrac13 mL^2 + \tfrac{13}{12}mL^2 = \tfrac{4}{12}+\tfrac{13}{12} = \boxed{\tfrac{17}{12}mL^2}\) — **official answer: option C**.
5. CoG distance: the vertical rod's CoG is \(L/2\) below \(A\), the horizontal rod's CoG is \(L\) below \(A\); both have mass \(m\), so \(d = \tfrac{m(L/2)+mL}{2m} = \tfrac{3L}{4}\).
6. Total mass \(M = 2m\), so \(T = 2\pi\sqrt{\dfrac{I}{Mgd}} = 2\pi\sqrt{\dfrac{\tfrac{17}{12}mL^2}{2m\,g\,\tfrac{3L}{4}}} = 2\pi\sqrt{\dfrac{17L}{18g}}\) — **official answer: option B**.
7. Equivalently \(L_{\rm eff} = I/(Md) = \tfrac{17}{12}mL^2/(2m\cdot\tfrac{3L}{4}) = \tfrac{17}{18}L \approx 0.944L\), and \(T = 2\pi\sqrt{L_{\rm eff}/g}\) — the same \(17L/18\) as step 6, because the total mass \(M = 2m\) is what appears in the denominator.

**Solution steps (worked example — December-2024 Q4, the 1.00 m ruler at 45°).**
1. The exam *gives* the equation of motion: \(\ddot\theta = -\frac{3g}{2\ell}\sin\theta\) — the classic rod pivoted at its end (\(I=\tfrac13 m\ell^2\), \(d = \ell/2\) ⇒ \(mgd/I = 2g/\ell\))… but the printed factor is \(3g/(2\ell)\). Check: \(mgd/I = mg(\ell/2)/(\tfrac13 m\ell^2) = \tfrac{3g}{2\ell}\) ✓ — consistent.
2. Small-angle period: \(T_0 = 2\pi\sqrt{\dfrac{2\ell}{3g}} = 2\pi\sqrt{\dfrac{2(1.00)}{3(9.82)}} = 2\pi(0.260555) = 1.6371\ \mathrm s\) → **option E (1.64 s)** if you linearise.
3. But the amplitude is **45°**, far outside the 15° validity window. Apply the finite-amplitude factor: \(\sin(22.5^\circ) = 0.382683\), \(\sin^2 = 0.146447\), \(\sin^4 = 0.021447\).
\(T = T_0\left[1 + \tfrac14(0.146447) + \tfrac{9}{64}(0.021447) + \dots\right] = T_0(1+0.036612+0.003016+\dots) = T_0(1.03994) = 1.7025\ \mathrm s\).
4. Leading-order form: \(T \approx T_0\left(1+\frac{\theta_0^2}{16}\right) = 1.6371(1+0.038553) = 1.7002\ \mathrm s\).
5. **Answer: \(T \approx 1.70\ \mathrm s\), option G** — *the intended answer; see §12 for the fact that no answer key for this paper exists in the workspace.*
6. The exam's own wording (*"Use the gravitational acceleration g = 9.82 m/s²"*, and giving the **sinθ** equation rather than the linearised one) makes the finite-amplitude treatment the point of the question; option E is the linearisation trap.

**Solution steps (worked example — August-2017 Q9, the child on a swing).** The child is modelled as a rod of length \(L/3\) parallel to the bars, with \(I_0 = \tfrac{19}{27}ML^2\) about the axis. Force on the bearing at the lowest point: the options are printed in units of \(Mg\) as A) \(M(1+\tfrac{12h}{5L})\), B) \(M(1+\tfrac{2gh}{L})\), C) \(M\), D) \(M(1+\tfrac{45h}{19L})\), E) Don't know.
1. Locate the child's CoG: \(I_0 = \tfrac{1}{12}M(\tfrac L3)^2 + Md^2 = \tfrac{ML^2}{108} + Md^2 = \tfrac{19}{27}ML^2 = \tfrac{76}{108}ML^2\) ⇒ \(Md^2 = \tfrac{75}{108}ML^2 = \tfrac{25}{36}ML^2\) ⇒ \(d = \tfrac{5L}{6}\).
2. **The child is not a point mass**, so the release energy must be booked as *rotational* energy about the bearing, not as \(\tfrac12 Mv^2\): \(Mgh = \tfrac12 I_0\omega^2 = \tfrac12\tfrac{19}{27}ML^2\omega^2\) ⇒ \(\omega^2 = \tfrac{54gh}{19L^2}\).
3. The child's CoG moves on a circle of radius \(d = \tfrac{5L}{6}\), so at the lowest point \(a_{\rm cm} = \omega^2 d = \tfrac{5L}{6}\cdot\tfrac{54gh}{19L^2} = \tfrac{45gh}{19L}\).
4. Force balance on the child at the lowest point, **upward positive**: the bearing force acts up, gravity acts down and the centripetal acceleration points up, so \(F_{\rm bearing} - Mg = Ma_{\rm cm}\Rightarrow F_{\rm bearing} = Mg\left(1+\tfrac{45h}{19L}\right)\).
5. **Answer: option D, \(Mg\left(1+\tfrac{45h}{19L}\right)\)** — this is the official key's answer (`Exams_201708_English_Answers_extra_pdf.txt`, Q9: *"The correct answer is D"*, with the same derivation). (The traps: treating the child as a point mass, which reproduces option A, and using the length of the bars rather than the CoG radius, which lands near option B.)

**Verification.** Dimensional: \(I/(mgd)\) has units of s² ✓. Limiting case: as the child's CoG approaches the pivot (\(d\to0\)), the period grows without bound (the restoring torque vanishes) — a good sanity check on the formula. Plausibility: for a rod pivoted at its end, \(T = 2\pi\sqrt{2\ell/(3g)} = 1.637\ \mathrm s\) for \(\ell = 1\ \mathrm m\), which is *shorter* than a simple pendulum of the same length (\(2\pi\sqrt{1/9.82} = 2.006\ \mathrm s\)) because \(L_{\rm eff} = 2\ell/3 < \ell\) ✓.

**Common mistakes.** Forgetting the parallel-axis theorem (using \(I_{\rm cm}\) instead of \(I\) about the pivot); using \(d\) = the CoG distance of only *one* part of the body; linearising when the amplitude is large; using the radius of the *body* instead of the radius of the *CoG's* circular path in the bearing-force question.

**Exam link.** May-2017 **Q8** and **Q9** (a shared stem); August-2017 **Q9**; December-2024 **Q4**.

---

### 5.7 Pendulum with an impulsive interaction (child jumping on the bob)

**Recognition.** A pendulum bob swings up to a given height, and then something happens to it *instantaneously* at the lowest point (a person jumps on it, a ball is bounced off it, an inelastic collision). Asked for the **new** maximum angle or the new period.

**Method.** A two-stage analysis: (i) **energy** for the swing up/down before the interaction; (ii) **momentum** conservation across the (sudden, horizontal) interaction; (iii) **energy** again for the new swing. The order matters: momentum for the impact, energy for the swings.

**Solution steps (worked example — 2019 Q9, official answer option F, 21°).** Pendulum \(L = 2.0\ \mathrm m\), bob 100 kg, swung up to 1.0 m above the lowest point; a 50 kg child jumps on the bob at the lowest point; find the change in the maximum angle from vertical.
1. Original amplitude angle: \(1.0 = L(1-\cos\theta_0) \Rightarrow \cos\theta_0 = 0.5 \Rightarrow \theta_0 = 60^\circ\).
2. Speed at the bottom: \(v = \sqrt{2g(1.0)} = \sqrt{19.64} = 4.4313\ \mathrm{m/s}\) (g = 9.82).
3. Horizontal momentum across the inelastic impact: \(100(4.4313) = (100+50)v' \Rightarrow v' = 2.9542\ \mathrm{m/s}\).
4. New swing: \(\tfrac12(150)v'^2 = (150)g\,L(1-\cos\theta_1) \Rightarrow 1-\cos\theta_1 = \dfrac{v'^2}{2gL} = \dfrac{8.7273}{39.28} = 0.22218\).
5. \(\cos\theta_1 = 0.77782 \Rightarrow \theta_1 = 38.94^\circ\).
6. **Change in angle: \(60^\circ - 38.94^\circ = 21.06^\circ \approx 21^\circ\) — official answer: option F (21°).** (Options: A no change, B 10°, C 12°, D 15°, E 19°, F 21°, G 27°, H don't know.)
7. Note that the *absolute* new angle is 38.9°, which is **not** among the options — the question asks for the **change**, and the option set is built to catch students who report the new angle (27° would be a near-miss for a wrong computation) or who forget the impact entirely (no change, option A).

**Verification.** Energy check: initial energy of the bob alone above the lowest point \(= 100(9.82)(1.0) = 982\ \mathrm J\); kinetic energy at the bottom \(= \tfrac12(100)(4.4313^2) = 982\ \mathrm J\) ✓. After the impact \(\tfrac12(150)(2.9542^2) = 654.6\ \mathrm J\) — the rest went into deformation/heat in the inelastic collision ✓ (energy is *not* conserved across the impact; momentum is).

**Common mistakes.** Conserving energy across the inelastic jump (it is not elastic — the child sticks); forgetting that the impact is at the lowest point so the *horizontal* momentum is the conserved component; reporting the new angle rather than the change; using the vertical axis for momentum (the child jumps vertically? no — the bob's velocity at the bottom is horizontal).

**Exam link.** 2019 **Q9**.

---

### 5.8 Spring-mediated two-body dynamics

**Recognition.** Two masses on a frictionless surface held together by a compressed (or stretched) spring that is **not attached** to them; they are released; questions ask about the momenta, kinetic energies or final speeds. This is a `collisions` topic problem that uses the spring's energy, so it belongs in this topic's index but is **not** an SHM problem.

**Method.** While the spring is in contact it is an internal force ⇒ total momentum conserved. The spring's stored energy \(\tfrac12 k x^2\) becomes kinetic energy of the two blocks; when the spring reaches its natural length it has zero energy and separates from the blocks.

**Solution steps (worked example — June-2025 Q11, official answer option D, 3 m/s).** Block A = 2.00 kg, block B = 6.00 kg, spring compressed between them on a smooth table, released from rest. After the spring has fully expanded and fallen away, B moves to the right at 1.00 m/s. Find A's speed immediately after the spring loses contact.
1. No external horizontal force ⇒ \(p_{\rm total}\) is conserved and equals the initial value, 0.
2. After separation: \(m_Av_A + m_Bv_B = 0 \Rightarrow 2.00\,v_A + 6.00(1.00) = 0\).
3. \(v_A = -3.00\ \mathrm{m/s}\), i.e. A moves to the **left** at **3.00 m/s**.
4. **Official answer: option D (3 m/s).**
5. Consistency: the kinetic energy gained, \(\tfrac12(2)(9) + \tfrac12(6)(1) = 9 + 3 = 12\ \mathrm J\), equals the spring's initial energy \(\tfrac12 kx_0^2\) ⇒ \(kx_0^2 = 24\ \mathrm{J}\) — a check that could be used to find the compression if it had been given.

**Solution steps (worked example — 2017 Q6, conceptual).** Two masses \(M\) and \(2M\) at rest, connected by a compressed spring, released. Which statements are correct?
- The spring exerts **equal and opposite** forces ⇒ equal and opposite impulses ⇒ **equal magnitudes of momentum** are received: option **A** is correct ("Both masses receive the same amount of momentum from the spring").
- Kinetic energies are **not** equal: \(K = p^2/(2m)\), so the **smaller** mass receives the **larger** kinetic energy: option **E** is correct.
- (Options D and F are false; the *total* momentum is zero and the total kinetic energy equals the spring energy.)

**Verification.** Momentum check: the initial total momentum is 0 and the final total is 0 ✓. Energy: the spring's energy is split as \(K_1/K_2 = m_2/m_1 = 3\) for the example above (9 J vs 3 J) ✓, matching \(p^2/2m\) with equal \(p\).

**Common mistakes.** Saying the two blocks get equal kinetic energy (they get equal *momentum*, not equal energy); forgetting that the spring is not attached, so the separation happens at the natural length with **zero** spring energy; applying energy conservation across the whole process *and* momentum conservation without checking consistency.

**Exam link.** June-2025 **Q11**; May-2017 **Q6**; August-2017 **Q8** (elastic collision via springs, where momentum *and* kinetic energy are both conserved).

---

### 5.9 Damped and driven oscillators: amplitude, decay and resonance

**Recognition.** The stem mentions a damping constant \(b\), a driving force amplitude \(F_0\), or asks for the amplitude of a *steady* oscillation, the decay rate, the resonance frequency, or the quality factor.

**Method.** Work with the three formulas of §4.6–4.8: \(\alpha = b/2m\), \(\omega_d = \sqrt{\omega_0^2-\alpha^2}\), \(A(\omega) = F_0/\sqrt{m^2(\omega^2-\omega_0^2)^2+b^2\omega^2}\). Decide first whether the question asks for the **transient** (initial conditions) or the **steady state** (forcing).

**Solution steps (worked example — the course's own parameters, Lecture 7 slide 47).** \(k = 10\), \(m = 0.5\), \(b = 0.1\).
1. \(\omega_0 = \sqrt{10/0.5} = \sqrt{20} = 4.472\ \mathrm{rad/s}\) (as printed on the slide).
2. \(\alpha = b/(2m) = 0.1/1.0 = 0.100\ \mathrm{s^{-1}}\); \(\omega_d = \sqrt{20 - 0.01} = 4.4710\ \mathrm{rad/s}\) (the damped natural frequency).
3. Amplitude envelope at \(t = 5\ \mathrm s\): \(A(5)/A(0) = e^{-0.1\times5} = 0.6065\) — 39 % of the amplitude has been lost.
4. \(Q = m\omega_0/b = 0.5(4.472)/0.1 = 22.36\); bandwidth \(\Delta\omega = b/m = 0.2\ \mathrm{rad/s}\).
5. Resonance peak (displacement): \(\omega_r = \sqrt{20 - 0.02} = 4.4699\ \mathrm{rad/s}\) — only 0.050 % below \(\omega_0 = 4.4721\ \mathrm{rad/s}\), which is why the slide shows a sharp peak; the peak height is \(A_{\max} = F_0/(b\omega_d) = 1.000/(0.1\times4.4710) = 2.2366\ \mathrm m\) for \(F_0 = 1\ \mathrm N\).
6. Repeat for \(b = 1.0\): \(\alpha = 1.0\), \(Q = 2.24\), \(\Delta\omega = 2.0\ \mathrm{rad/s}\) — a much lower, much broader peak (the second curve on the slide).

**Verification.** Units: \(Q\) dimensionless ✓. Limiting case: \(b\to0\) ⇒ \(Q\to\infty\), \(\Delta\omega\to0\), \(A_{\max}\to\infty\) ✓. Plausibility: larger damping must give a smaller, broader peak ✓.

**Common mistakes.** Quoting \(\omega_r = \omega_0\); confusing the **displacement-peak** frequency \(\omega_r = \sqrt{\omega_0^2-b^2/(2m^2)}\) with the **damped natural frequency** \(\omega_d = \sqrt{\omega_0^2-b^2/(4m^2)}\) (or with \(\omega_0\)); quoting the peak height as \(F_0/(b\omega_r)\) instead of \(F_0/(b\omega_d)\); forgetting to discard the transient when reading an amplitude off a simulated curve (the course's own slide says *"Skip transient"*); applying the amplitude formula to the *initial* motion rather than the steady state.

**Exam link.** Not directly examined in any paper read (§11). It is Lecture-7 content (slides 41–47) and the last third of the course notebook (`content/SimulatingMotion_Simulation.ipynb`: damped oscillator with `solve_ivp` events, then the forced/resonance sweep).

---

### 5.10 Numerically simulating an oscillator (integrator choice and convergence)

**Recognition.** The task says *integrate*, *simulate*, *plot the trajectory*, *find the period from the plot*, *find the maxima*. It is the Lecture-7 / notebook topic.

**Method.** Choose the integrator, then **validate against the analytic solution**: for the undamped oscillator, \(x(t) = A\cos(\omega t+\phi)\), and the conserved quantity \(x^2 + v^2/\omega^2 = A^2\). Use `solve_ivp` with `rtol = atol = 1e-8`, a dense `t_eval` grid, and `events` for maxima/minima.

**Solution steps (worked example — the course notebook's damped oscillator).**
1. Define `f(t, y)` for the state \(y = (x, v)\): `dxdt = v; dvdt = (A*np.sin(omega*t) - k*x - b*v)/m` — the course notebook's own code, with \(m=0.100\), \(b=0.050\), \(k=10.0\), \(A=0.5\), \(\omega=4.5\).
2. Define the event function `maxima(t, y) = y[1]` with `maxima.direction = -1` (the course notebook's own choice: the velocity crosses zero from positive to negative at a maximum).
3. Integrate with `solve_ivp(f, [t0, t1], [0.0, 0.0], t_eval=t, events=[maxima], rtol=1e-8, atol=1e-8)`.
4. The notebook stores the event output: maxima at \(x = 0.0817, 0.0808, 0.0681, 0.0541, 0.0619, 0.0670, 0.0650\ \mathrm m\), with the corresponding velocities numerically \(0\) (all \(|v| < 10^{-15}\)). The **decreasing then increasing** pattern of the maxima is the signature of a driven oscillator whose transient is still interfering with the steady state at early times — precisely what the lecture slide calls the transient regime.
5. The period of an oscillation is the **time between successive maxima** (the course notebook states this explicitly for the nonlinear case: *"the x symbols are the maxima, and we see that the distance (in time) between the points is the period of the oscillation"*).
6. Convergence check: halve \(\Delta t\) (or tighten `rtol`/`atol`) and confirm the period changes by less than the desired tolerance.

**Verification.** Energy: for \(b = 0\), \(E = \tfrac12 mv^2 + \tfrac12 kx^2\) must stay constant to within the solver tolerance (the course notebook's Euler-based run fails this — the amplitude grows). Analytic: \(x_{\rm num}(t)\) must overlay \(A\cos(\omega t + \phi)\) to solver precision.

**Common mistakes.** Using plain Euler for a long run (energy grows — slide 31); forgetting `t_eval` (the adaptive solver returns a coarse polygon — slide 48); using `direction = +1` for maxima (that finds minima); assuming the first two "maxima" are already a full period apart when a transient is present.

**Exam link.** Not in the exam papers, but it is **Lecture-7 examinable content** and the Vevox knowledge-check on `solve_ivp` event attributes (with-notes slide 26). The equivalent skill *is* examined: the 2025 Q3 scaling question and the phase-ellipse question from 2019 Q10 both reward an understanding of what the ODE says.

---

## 6. Common misconceptions and traps

1. **"The force on a spring is in the direction of the displacement."** *Why it is wrong:* the sign in \(F = -kx\) is the definition of a restoring force; without the minus sign the mass accelerates away and no oscillation occurs. *Correct:* the force is always opposite to the displacement **from equilibrium**, which is why the system oscillates rather than flies apart.
2. **"The amplitude is the initial displacement."** *Wrong:* \(A = \sqrt{x_0^2 + (v_0/\omega)^2}\). *Correct:* amplitude is set by the initial **energy**; a mass passing through equilibrium at high speed has a large amplitude.
3. **"The period of a pendulum depends on how hard you swing it."** *Wrong for the ideal small-angle simple pendulum* — it is independent of amplitude — *but true for a physical pendulum* (through \(I/(md)\)) *and true for any pendulum at large amplitude* (the period grows as \(\theta_0^2/16\)). *Correct statement:* the small-angle period \(2\pi\sqrt{L/g}\) is amplitude-independent only below \(\sim15^\circ\).
4. **"A longer pendulum has a proportionally longer period."** *Wrong:* \(T\propto\sqrt L\). Doubling \(L\) multiplies \(T\) by 1.41, not by 2.
5. **"The kinetic energy is maximum at the extremes of the motion."** *Wrong:* \(U\propto\cos^2\), \(K\propto\sin^2\). *Correct:* \(K\) is maximum at the equilibrium position and zero at the turning points.
6. **"The period of a mass–spring system is \(2\pi\sqrt{k/m}\)."** *Wrong:* inverted. *Correct:* \(T = 2\pi\sqrt{m/k}\) — a *stiffer* spring gives a *shorter* period.
7. **"Damping makes the oscillator oscillate faster."** *Wrong:* damping lengthens the period (\(\omega_d = \sqrt{\omega_0^2-\alpha^2} < \omega_0\)). *Correct:* damping reduces the amplitude *and* lowers the frequency.
8. **"The energy of a damped oscillator decays as \(e^{-\alpha t}\)."** *Wrong:* the **amplitude** decays as \(e^{-\alpha t}\). *Correct:* the **energy** decays as \(e^{-2\alpha t} = e^{-bt/m}\).
9. **"Resonance happens when the driving frequency equals the natural frequency."** *Only true in the undamped limit.* *Correct:* the displacement peak is at \(\omega_r = \sqrt{\omega_0^2 - b^2/(2m^2)} < \omega_0\); the *velocity* and *power* peaks are at \(\omega_0\). A second trap in the same family: \(\sqrt{\omega_0^2-b^2/(4m^2)}\) is the **damped natural frequency** \(\omega_d\), not the peak — and the peak height is \(A_{\max}=F_0/(b\omega_d)\), not \(F_0/(b\omega_r)\).
10. **"Euler's method is fine for an oscillator because the curve looks sinusoidal."** *Wrong:* slide 31 shows the amplitude growing — a secular energy gain of \(\tfrac12 m\omega_0^2\Delta t^2(\omega_0^2x^2+v^2)\) per step. *Correct:* validate the integrator with the **energy**, and use Euler–Cromer or `solve_ivp`.
11. **"The velocity is \(v = \sqrt{(k/m)(A^2-x^2)}\) everywhere."** *Wrong:* that is the **speed**; the velocity is two-valued (\(\pm\)) and the sign is fixed by the direction of motion.
12. **"Two springs between a mass and a wall add as \(k_1k_2/(k_1+k_2)\)."** *Wrong for the arrangement in the exam figure.* *Correct:* springs that share the **same** displacement act **in parallel** (\(k_1+k_2\)); springs that share the **same** tension act **in series** (\(k_1k_2/(k_1+k_2)\)).
13. **"A physical pendulum's period depends on its mass."** *Wrong:* the mass cancels, \(T = 2\pi\sqrt{I/(mgd)}\). *Correct:* the period depends on the **distribution** of mass — only through \(I/(md)\).
14. **"At the top of a vertical circle the bob's speed is zero."** *Wrong:* for a *string* the minimum-energy condition is that the **tension is zero** at the top, \(v_{\rm top}^2 = gR\); the bob can (and must) still be moving.
15. **"A long pendulum and a short pendulum have the same period if they have the same energy."** *Wrong.* *Correct:* the period is a property of the *system* (and, at finite amplitude, of the amplitude), not of the energy.
16. **"The 'harmonic law' (Kepler's third law, \(T^2 \propto a^3\)) is about harmonic motion."** *Wrong:* "harmonic" in Kepler's phrase means "proportional to"; it has nothing to do with SHM. The course's secondary booklet lists it under *Gravitation* (§ *"3. Third Law (Harmonic Law) — The square of the orbital period is proportional to the cube of the..."*). Do not link the two topics on the strength of the shared word.
17. **"The spring force is \(kx\) because 'the spring pulls with force proportional to extension'."** *Wrong:* the sign must come from the equilibrium frame; in a *vertical* spring the gravity term \(-mg\) shifts the equilibrium, and the SHM equation is about \(x\) measured **from that new equilibrium**, not from the natural length.
18. **"A mass dropped on a spring compresses it by \(\sqrt{2mgh/k}\)."** *Wrong:* it keeps falling while the spring compresses. *Correct:* \(d = \frac{mg+\sqrt{m^2g^2+2kmgh}}{k}\) (chapter-8 Problem 5; official answer 0.12 m).

---

## 7. Calculator specifications

Five calculators. All follow the `Phys.calculator(spec)` contract in `project/docs/CONVENTIONS.md` §6: `solve(v)` returns `{ result, steps, method, warning }` on success and `{ error, steps }` on failure; **every** `solve()` must validate its own inputs because the headless harness calls `solve()` directly with the **first numeric field** set to `-123456789`. Therefore the physically significant, strictly-positive quantity is the **first field** in every calculator.

### 7.1 `sho-period` — Mass–spring period, frequency and natural angular frequency

| Item | Specification |
|---|---|
| **id** | `sho-period` |
| **title** | Mass–spring oscillator — period and frequency |
| **governing equation** | \(m\ddot{x} + kx = 0,\quad \omega_0 = \sqrt{k/m},\quad T = 2\pi\sqrt{m/k},\quad f = \frac{1}{2\pi}\sqrt{k/m}\) |
| **fields** | `m` — Mass of the oscillating body — unit `kg` — default `0.500` — step `0.01` — **range \(m > 0\), \(0.001 \le m \le 10^4\)**. `k` — Spring constant — unit `N/m` — default `10.0` — step `0.5` — **range \(k > 0\), \(0.01 \le k \le 10^7\)**. `A` — Amplitude — unit `m` — default `0.100` — step `0.01` — **range \(A > 0\), \(1\times10^{-6} \le A \le 10^3\)**. `g` — not used (kept out of this calculator). |
| **unknown solved for** | \(T\) (s), \(f\) (Hz), \(\omega_0\) (rad/s) — all three reported; the primary `result` is \(T\). |
| **solve algorithm** | 1. Validate `m`, `k`, `A`. 2. Compute \(\omega_0 = \sqrt{k/m}\). 3. Compute \(T = 2\pi/\omega_0\). 4. Compute \(f = 1/T\). 5. Compute the derived check quantities \(v_{\max}=A\omega_0\) and \(a_{\max}=A\omega_0^2\). 6. Return \(T\) as the result with the other quantities in `steps`. |
| **validation rules** | If `!isFinite(m) \|\| m <= 0` → `{ error: "Mass must be a positive number." }`. If `!isFinite(k) \|\| k <= 0` → `{ error: "Spring constant must be a positive number." }`. If `!isFinite(A) \|\| A <= 0` → `{ error: "Amplitude must be a positive number." }`. Also reject `m < 1e-3` or `k < 0.01` with `{ error: "Mass and spring constant are outside the physically meaningful range for this model." }`. |
| **intermediate steps displayed** | (a) \(\omega_0 = \sqrt{k/m} = \sqrt{10.0/0.500} = 4.4721\ \mathrm{rad/s}\); (b) \(T = 2\pi/\omega_0 = 1.4050\ \mathrm{s}\); (c) \(f = 1/T = 0.7118\ \mathrm{Hz}\); (d) \(v_{\max} = A\omega_0 = 0.4472\ \mathrm{m/s}\); (e) \(a_{\max} = A\omega_0^2 = 2.000\ \mathrm{m/s^2}\); (f) dimensional check \( [m/k] = \mathrm{s^2} \Rightarrow [T] = \mathrm{s} \). |
| **method explanation** | Newton's second law with Hooke's law gives \(m\ddot x = -kx\), i.e. \(\ddot x + (k/m)x = 0\). The motion is simple harmonic with angular frequency \(\omega_0 = \sqrt{k/m}\); the period follows from \(\omega_0 = 2\pi/T\). The amplitude does **not** enter the period — that independence is the signature of the ideal linear oscillator. |
| **verification** | Dimensional: \([m/k]=\mathrm{kg/(kg\,s^{-2})}=\mathrm{s^2}\), so \(T\) is a time. Limiting case: \(k\to\infty \Rightarrow T\to0\); \(m\to\infty \Rightarrow T\to\infty\). Also verify \(v_{\max} = 2\pi A/T\), i.e. the maximum speed equals the circumference of the phase ellipse divided by the period. |
| **worked test case** | **Input:** \(m = 0.500\ \mathrm{kg}\), \(k = 10.0\ \mathrm{N/m}\), \(A = 0.100\ \mathrm m\). **Expected result:** \(T = \boxed{1.405\ \mathrm s}\) (≈ 1.4050 s), \(f = 0.7118\ \mathrm{Hz}\), \(\omega_0 = 4.4721\ \mathrm{rad/s}\), \(v_{\max} = 0.4472\ \mathrm{m/s}\). This matches the course's own Lecture-7 parameters (\(k=10,\ m=0.5\), slide 47: \(\omega_0 = \sqrt{20} \approx 4.47\)). |

### 7.2 `pendulum-period` — Simple-pendulum period, with the finite-amplitude correction

| Item | Specification |
|---|---|
| **id** | `pendulum-period` |
| **title** | Simple pendulum — period and small-angle validity |
| **governing equation** | \(\ddot\theta = -\frac{g}{L}\sin\theta\;\Rightarrow\;T_0 = 2\pi\sqrt{L/g}\), corrected by \(T = T_0\left[1+\tfrac14\sin^2\frac{\theta_0}{2}+\tfrac{9}{64}\sin^4\frac{\theta_0}{2}+\tfrac{25}{256}\sin^6\frac{\theta_0}{2}\right]\) |
| **fields** | `L` — Length from pivot to bob centre of mass — unit `m` — default `1.000` — step `0.01` — **range \(L > 0\), \(1\times10^{-3} \le L \le 10^3\)**. `theta0` — Release amplitude — unit `deg` — default `10.0` — step `1.0` — **range \(0 < \theta_0 \le 90\)**. `g` — Gravitational acceleration — unit `m/s²` — default `9.81` — step `0.01` — **range \(1 \le g \le 30\)**. |
| **unknown solved for** | The period \(T\) (s), and the ratio \(T/T_0\) (dimensionless correction factor). |
| **solve algorithm** | 1. Validate \(L>0\), \(0<\theta_0\le90\), \(g>0\). 2. Compute the small-angle period \(T_0 = 2\pi\sqrt{L/g}\). 3. Convert \(\theta_0\) to radians and compute \(s=\sin(\theta_0/2)\). 4. Compute the correction factor \(C = 1 + \tfrac14 s^2 + \tfrac{9}{64}s^4 + \tfrac{25}{256}s^6\). 5. \(T = C\,T_0\). 6. Report \(C\) and the percentage deviation \((C-1)\times100\%\). 7. Flag the regime: if \(\theta_0 \le 15^\circ\) report "small-angle approximation valid to better than 1 %"; otherwise report the correction and a warning that the small-angle formula alone is not valid. |
| **validation rules** | `!isFinite(L) \|\| L <= 0` → `{ error: "Pendulum length must be a positive number." }`. `theta0 <= 0` → `{ error: "Release amplitude must be greater than zero." }`. `theta0 > 90` → `{ error: "Release amplitude must not exceed 90 degrees (the string would be at or above the horizontal)." }`. `!isFinite(g) \|\| g <= 0` → `{ error: "Gravitational acceleration must be positive." }`. |
| **intermediate steps displayed** | (a) \(\theta_0 = 45.0^\circ = 0.78540\ \mathrm{rad}\); (b) \(s = \sin(\theta_0/2) = 0.382683\); (c) \(T_0 = 2\pi\sqrt{1.000/9.82} = 2.00505\ \mathrm s\); (d) \(C = 1 + 0.036612 + 0.003016 + 0.000307 = 1.039935\); (e) \(T = C\,T_0 = 2.08512\ \mathrm s\); (f) deviation from the small-angle value \(+3.99\,\%\) (the exact elliptic-integral value is \(2.08519\ \mathrm s\), a 0.004 % difference). |
| **method explanation** | The pendulum is **not** a linear oscillator: its exact equation contains \(\sin\theta\). Linearising is legitimate only for small amplitudes (the course's booklet sets the limit at 15°). For larger amplitudes the exact period is longer, and the expansion \(T/T_0 = 1+\tfrac14 s^2+\tfrac{9}{64}s^4+\cdots\) (with \(s=\sin(\theta_0/2)\)) gives it to better than 0.1 % up to 60°. |
| **verification** | Limiting case: \(\theta_0\to0 \Rightarrow C\to1\) and \(T\to T_0\) ✓. Dimensional: \([L/g]=\mathrm{s^2}\) ✓. Cross-check: at \(\theta_0=90^\circ\) the three-term series gives \(C = 1.1724\), while the exact elliptic-integral value is \(C = 1.1803\), the well-known 18 % lengthening of a full-amplitude pendulum; the calculator should therefore warn that the truncated series underestimates the period by about 0.7 % above 60°. |
| **worked test case** | **Input:** \(L = 1.000\ \mathrm m\), \(\theta_0 = 45.0^\circ\), \(g = 9.82\). **Expected result:** \(T = \boxed{2.0851\ \mathrm s}\); small-angle value \(T_0 = 2.0050\ \mathrm s\); correction factor \(C = 1.03993\), i.e. the period is 3.99 % longer than the small-angle value. **Comparison with the exam:** the December-2024 ruler question is a *physical* pendulum (a 1.00 m ruler pivoted at one end), so its small-angle period is \(T_0 = 2\pi\sqrt{2\ell/(3g)} = 1.6371\ \mathrm s\) and the *same* correction factor turns that into \(T = 1.7025\ \mathrm s\) — option G (\(1.70\ \mathrm s\)), while \(1.64\ \mathrm s\) (option E) is the linearisation trap. Use calculator 7.3 for that geometry. |

### 7.3 `physical-pendulum-period` — Physical (compound) pendulum period

| Item | Specification |
|---|---|
| **id** | `physical-pendulum-period` |
| **title** | Physical pendulum — period from \(I\), \(m\) and \(d\) |
| **governing equation** | \(I\ddot\theta = -mgd\sin\theta\;\Rightarrow\;T = 2\pi\sqrt{\frac{I}{mgd}}\), and \(L_{\rm eff} = I/(md)\) |
| **fields** | `m` — Total mass of the body — unit `kg` — default `2.000` — step `0.1` — **range \(m>0\), \(1\times10^{-4}\le m\le10^6\)**. `I` — Moment of inertia about the pivot — unit `kg m²` — default `1.4167` — step `0.0001` — **range \(I>0\), \(1\times10^{-8}\le I\le10^6\)**. `d` — Distance from the pivot to the centre of gravity — unit `m` — default `0.750` — step `0.01` — **range \(d>0\), \(1\times10^{-4}\le d\le10^3\)**. `theta0` — Oscillation amplitude — unit `deg` — default `5.0` — step `1.0` — **range \(0<\theta_0\le90\)**. `g` — Gravitational acceleration — unit `m/s²` — default `9.81` — step `0.01` — **range \(1\le g\le30\)**. |
| **unknown solved for** | The period \(T\) (s) and the equivalent simple-pendulum length \(L_{\rm eff}\) (m). |
| **solve algorithm** | 1. Validate \(m>0\), \(I>0\), \(d>0\), \(0<\theta_0\le90\), \(g>0\). 2. Sanity-check the geometry: if \(I > m d^2\) return `{ error: "The moment of inertia about the pivot cannot exceed m·d² for a body whose mass lies within distance d of the axis." }`. 3. Compute \(\omega_0 = \sqrt{mgd/I}\). 4. Compute the small-angle period \(T_0 = 2\pi/\omega_0\). 5. Apply the finite-amplitude factor \(C = 1+\tfrac14\sin^2(\theta_0/2)+\tfrac{9}{64}\sin^4(\theta_0/2)+\cdots\) to get \(T = C T_0\). 6. Compute \(L_{\rm eff} = I/(md)\). 7. Report \(T\), \(L_{\rm eff}\), \(\omega_0\), and the correction. |
| **validation rules** | As listed in step 1–2. `!isFinite(I) \|\| I <= 0` → `{ error: "Moment of inertia must be a positive number." }`; `d <= 0` → `{ error: "Pivot-to-centre-of-gravity distance must be positive." }`; the \(I > md^2\) check as worded above. |
| **intermediate steps displayed** | (a) \(mgd = 2.000 \times 9.81 \times 0.750 = 14.715\ \mathrm{N\,m}\); (b) \(\omega_0 = \sqrt{14.715/1.41667} = 3.22289\ \mathrm{rad/s}\); (c) \(T_0 = 2\pi/3.22289 = 1.94955\ \mathrm s\); (d) correction \(C = 1.000476\) at \(\theta_0 = 5^\circ\); (e) \(T = 1.95048\ \mathrm s\); (f) \(L_{\rm eff} = 1.41667/(2.000\times0.750) = 0.94445\ \mathrm m\). |
| **method explanation** | A physical pendulum is a rigid body on a fixed horizontal axis. Gravity provides the restoring torque \(-mgd\sin\theta\) and the body's rotational inertia \(I\) opposes the motion, so \(I\ddot\theta = -mgd\sin\theta\). In the small-angle limit this is exactly the simple-pendulum equation with an **effective length** \(L_{\rm eff}=I/(md)\); the total mass cancels, so only the *distribution* of mass matters. |
| **verification** | Dimensional: \([I/(mgd)] = \mathrm{kg\,m^2/(kg\,m\,m/s^2)} = \mathrm{s^2}\) ✓. Limiting case: as \(d\to0\) the restoring torque vanishes and \(T\to\infty\) ✓. Cross-check: for a rod of length \(\ell\) pivoted at its end, \(I=\tfrac13 m\ell^2\), \(d=\ell/2\), so \(L_{\rm eff} = \tfrac23\ell\) and \(T = 2\pi\sqrt{2\ell/(3g)}\) — reproduce the December-2024 ruler numbers (\(1.637\ \mathrm s\) at \(\ell=1.00\ \mathrm m\), \(g=9.82\)). |
| **worked test case** | **Input:** \(m = 2.000\ \mathrm{kg}\), \(I = 1.41667\ \mathrm{kg\,m^2}\) (= \(\tfrac{17}{12}m_{\rm rod}L^2\) with \(m_{\rm rod}=1.000\ \mathrm{kg}\), \(L=1.000\ \mathrm m\)), \(d = 0.750\ \mathrm m\), \(\theta_0 = 5^\circ\), \(g = 9.81\). **Expected result:** \(T \approx \boxed{1.9505\ \mathrm s}\) with \(L_{\rm eff} = 0.94445\ \mathrm m\) and \(\omega_0 = 3.22289\ \mathrm{rad/s}\) (the 5° correction is only \(+0.05\,\%\), so \(T \approx T_0\) to three figures). For the 2017 exam's own geometry (\(m\), \(L\) arbitrary) the closed form is \(T = 2\pi\sqrt{17L/(18g)}\). |

### 7.4 `shm-velocity` — Velocity from displacement, and amplitude from state

| Item | Specification |
|---|---|
| **id** | `shm-velocity` |
| **title** | SHM energy — speed at a displacement, amplitude from \(x_0,v_0\) |
| **governing equation** | \(E = \tfrac12 kx^2 + \tfrac12 mv^2 = \tfrac12 kA^2\;\Rightarrow\;v = \pm\sqrt{\frac{k}{m}(A^2-x^2)}\), and \(A = \sqrt{x_0^2 + (v_0/\omega_0)^2}\) |
| **fields** | `m` — Mass of the oscillator — unit `kg` — default `1.000` — step `0.01` — **range \(m>0\), \(1\times10^{-6}\le m\le10^6\)**. `k` — Spring constant — unit `N/m` — default `10.0` — step `0.5` — **range \(k>0\), \(0.001\le k\le10^7\)**. `x` — Current displacement — unit `m` — default `0.050` — step `0.01` — **range \(-10^3\le x\le10^3\) (sign is meaningful)**. `A` — Amplitude — unit `m` — default `0.100` — step `0.01` — **range \(A>0\), \(1\times10^{-6}\le A\le10^3\)**. `v0` — Initial velocity (optional; if `v0` is supplied, the amplitude is recomputed from the initial state instead of using the `A` field) — unit `m/s` — default `0.000` — step `0.1` — **range \(-10^4\le v_0\le10^4\)**. |
| **unknown solved for** | The **speed** \(|v|\) at displacement \(x\) (m/s), the signed velocity pair \(v = \pm|v|\), and the total energy \(E\) (J). |
| **solve algorithm** | 1. Validate \(m>0\), \(k>0\), \(A>0\), and \(|x|\le A\) (else return an error, because the stated amplitude is impossible). 2. If a non-zero `v0` was supplied, recompute \(A = \sqrt{x_0^2 + (v_0/\omega_0)^2}\) using \(x_0 = x\) and report the override. 3. Compute \(\omega_0 = \sqrt{k/m}\). 4. Compute \(E = \tfrac12 kA^2\). 5. Compute \(v^2 = \frac{k}{m}(A^2-x^2)\). 6. Return the speed \(|v|\) as the result and both signs \(v = \pm|v|\) in the steps, together with the energy and the check \(U+K=E\). |
| **validation rules** | `!isFinite(m) \|\| m <= 0` → `{ error: "Mass must be a positive number." }`; `!isFinite(k) \|\| k <= 0` → `{ error: "Spring constant must be a positive number." }`; `A <= 0` → `{ error: "Amplitude must be a positive number." }`; `Math.abs(x) > A` → `{ error: "The displacement exceeds the amplitude, so the stated state is impossible for this oscillator." }`. |
| **intermediate steps displayed** | (a) \(\omega_0 = \sqrt{k/m} = 3.16228\ \mathrm{rad/s}\); (b) \(E = \tfrac12 kA^2 = 0.05000\ \mathrm J\); (c) \(U = \tfrac12 kx^2 = 0.01250\ \mathrm J\); (d) \(K = E-U = 0.03750\ \mathrm J\); (e) \(|v| = \sqrt{2K/m} = 0.27386\ \mathrm{m/s}\); (f) the two branches \(v = \pm0.27386\ \mathrm{m/s}\); (g) dimensional check \([K/m] = \mathrm{m^2s^{-2}}\) ✓. |
| **method explanation** | The ideal oscillator conserves energy, so the total energy (fixed by the amplitude) is split between the spring potential energy \(\tfrac12 kx^2\) and the kinetic energy \(\tfrac12 mv^2\). Eliminating the energy gives the phase-plane ellipse \(x^2 + v^2/\omega_0^2 = A^2\). The *speed* is single-valued; the *velocity* is two-valued, and the physical branch is decided by the direction of travel. |
| **verification** | Limiting case: at \(x = \pm A\), \(v = 0\) ✓; at \(x = 0\), \(|v| = A\omega_0\) ✓ (equals \(v_{\max}\)). Dimensional: \((k/m)(A^2-x^2)\) has units \(\mathrm{s^{-2}m^2} = \mathrm{m^2s^{-2}}\) ✓. |
| **worked test case** | **Input:** \(m = 1.000\ \mathrm{kg}\), \(k = 10.0\ \mathrm{N/m}\), \(x = 0.050\ \mathrm m\), \(A = 0.100\ \mathrm m\), \(v_0 = 0\). **Expected result:** \(|v| = \boxed{0.27386\ \mathrm{m/s}}\) (branches \(\pm0.27386\ \mathrm{m/s}\)), \(E = 0.05000\ \mathrm J\). With \(v_0 = 0.3\ \mathrm{m/s}\) instead, the amplitude is recomputed as \(A = \sqrt{0.05^2+(0.3/3.16228)^2} = 0.10724\ \mathrm m\), and the speed at that same instant is \(0.300\ \mathrm{m/s}\) by construction — a useful self-check: the speed is reproduced exactly when the amplitude is derived from the state instead of imposed. |

### 7.5 `driven-oscillator-amplitude` — Steady-state amplitude and resonance

| Item | Specification |
|---|---|
| **id** | `driven-oscillator-amplitude` |
| **title** | Driven, damped oscillator — steady-state amplitude and resonance |
| **governing equation** | \(m\ddot x + b\dot x + kx = F_0\sin(\omega t)\;\Rightarrow\;A(\omega)=\dfrac{F_0}{\sqrt{m^2(\omega^2-\omega_0^2)^2+b^2\omega^2}},\quad \tan\phi=\dfrac{b\omega}{m(\omega_0^2-\omega^2)}\) |
| **fields** | `m` — Mass — unit `kg` — default `0.500` — step `0.01` — **range \(m>0\), \(1\times10^{-6}\le m\le10^4\)**. `k` — Spring constant — unit `N/m` — default `10.0` — step `0.5` — **range \(k>0\), \(0.001\le k\le10^6\)**. `b` — Damping constant — unit `kg/s` — default `0.100` — step `0.01` — **range \(b\ge0\), \(0\le b\le10^5\)**. `F0` — Driving-force amplitude — unit `N` — default `1.000` — step `0.1` — **range \(F_0\ge0\), \(0\le F_0\le10^6\)**. `omega` — Driving angular frequency — unit `rad/s` — default `4.472` — step `0.01` — **range \(0\le\omega\le10^5\)**. |
| **unknown solved for** | The steady-state amplitude \(A\) (m), the phase lag \(\phi\) (rad and degrees), and — as a bonus — the resonance frequency \(\omega_r\), the peak amplitude and the bandwidth. |
| **solve algorithm** | 1. Validate \(m>0\), \(k>0\), \(b\ge0\), \(F_0\ge0\), \(\omega\ge0\). 2. \(\omega_0 = \sqrt{k/m}\). 3. \(D = \sqrt{m^2(\omega^2-\omega_0^2)^2 + b^2\omega^2}\). 4. If \(D = 0\) (undamped, \(\omega=\omega_0\)) return `{ error: "With zero damping and driving exactly at the natural frequency the steady-state amplitude is unbounded (ideal resonance). Add a non-zero damping constant." }`. 5. \(A = F_0/D\). 6. \(\phi = \operatorname{atan2}(b\omega,\ m(\omega_0^2-\omega^2))\) — the two-argument form gives the correct quadrant (lag for \(\omega<\omega_0\), lead for \(\omega>\omega_0\)). 7. If \(b>0\), compute the damped natural frequency \(\omega_d = \sqrt{\omega_0^2 - b^2/(4m^2)}\) and the displacement-peak resonance frequency \(\omega_r = \sqrt{\omega_0^2 - b^2/(2m^2)}\). If the radicand of \(\omega_r\) is positive, also report the peak height \(A_{\max} = F_0/(b\omega_d)\) and the shift \((\omega_0-\omega_r)/\omega_0\); if it is zero or negative, report that **no displacement peak exists** because \(b^2 \ge 2mk\) (the damping is too strong for \(A(\omega)\) to have a maximum). 8. Report \(Q = m\omega_0/b\) and \(\Delta\omega = b/m\). |
| **validation rules** | `!isFinite(m) \|\| m <= 0` → `{ error: "Mass must be a positive number." }`; `!isFinite(k) \|\| k <= 0` → `{ error: "Spring constant must be a positive number." }`; `b < 0` → `{ error: "The damping constant cannot be negative." }`; `F0 < 0` → `{ error: "The driving-force amplitude cannot be negative." }`; `omega < 0` → `{ error: "The driving angular frequency cannot be negative." }`; the \(D = 0\) case as worded above. The resonance branch must also state that **no displacement peak exists when \(b^2 \ge 2mk\)** (and must not report a value for \(\omega_r\) in that case). |
| **intermediate steps displayed** | (a) \(\omega_0 = \sqrt{10.0/0.500} = 4.4721\ \mathrm{rad/s}\); (b) \(\omega^2 = 19.998784\ \mathrm{s^{-2}}\) and \(m^2(\omega^2-\omega_0^2)^2 = 0.25(19.998784-20)^2 = 3.70\times10^{-7}\); (c) \(b^2\omega^2 = 0.01\times19.998784 = 0.199988\); (d) \(D = \sqrt{0.199988} = 0.447200\); (e) \(A = 1.000/0.447200 = 2.2361\ \mathrm m\); (f) \(\phi = \operatorname{atan2}(0.1\times4.472,\ 0.5(20-19.998784)) = 89.92^\circ\), which is exactly \(90.0^\circ\) only when \(\omega = \omega_0\) to the digits used; (g) \(Q = 22.36\), \(\Delta\omega = 0.200\ \mathrm{rad/s}\). |
| **method explanation** | After the transient has decayed, the oscillator follows the drive at the drive frequency. The steady-state amplitude is the driving force divided by the magnitude of the complex "dynamic stiffness" \(k-m\omega^2+ib\omega\): a small denominator means a large response. The phase lag is the argument of that complex number: exactly \(90^\circ\) at \(\omega=\omega_0\) (the displacement is in quadrature with the drive), less than \(90^\circ\) below resonance and more than \(90^\circ\) above it. |
| **verification** | Limiting case: \(b\to0\) with \(\omega\ne\omega_0\) gives \(A\to F_0/(m|\omega^2-\omega_0^2|)\) ✓ and the singular case at \(\omega=\omega_0\) is caught by the validation. Weak damping: \(A(\omega_0) = F_0/(b\omega_0) = F_0 Q/(m\omega_0^2)\) — check it numerically (the form \(F_0 Q/(m\omega_0)\) equals \(F_0/b\) and is dimensionally wrong). Dimensional: the denominator has units of \(\mathrm{N/m}\); \(F_0/D\) has units of m ✓. |
| **worked test case** | **Input:** \(m = 0.500\), \(k = 10.0\), \(b = 0.100\), \(F_0 = 1.000\), \(\omega = 4.472\). **Expected result:** \(A = \boxed{2.2361\ \mathrm m}\), \(\phi = 89.92^\circ\) (\(90.0^\circ\) if the drive is set to exactly \(\omega_0 = 4.47214\ \mathrm{rad/s}\)), \(\omega_0 = 4.4721\ \mathrm{rad/s}\), \(Q = 22.36\), \(\omega_r = 4.4699\ \mathrm{rad/s}\) (a shift of about 0.050 % below \(\omega_0\)), \(\omega_d = 4.4710\ \mathrm{rad/s}\), \(\Delta\omega = 0.200\ \mathrm{rad/s}\). At the displacement peak \(\omega = \omega_r\), the peak height is \(A_{\max} = F_0/(b\omega_d) = 1.000/(0.1\times4.4710) = 2.2366\ \mathrm m\) — essentially the same as \(A(\omega_0)\) here because the damping is weak. |

**Shared implementation notes for all five calculators.** Use `Phys.num(x, "unit", digits)` for the result and `Phys.fmt(x)` inside `steps`. Re-solve on the *Solve* button and on *Enter* in any input. Never bake in an answer: every number must come from the entered values. Where a formula has multiple algebraic roots (the vertical-spring compression, the quadratic in \(d\)), compute **both**, show both, and say in a `warning` which one is physical.

---

## 8. Simulation specifications

Three canvas simulations, implemented with `Phys.canvasStage(canvas, opts)` and `Phys.animate((dt, t) => {...}, () => {...})` per `project/docs/CONVENTIONS.md` §7. All three integrate with a **fixed-timestep accumulator** and compare against the analytic solution where one exists.

### 8.1 `mass-spring-sho` — Mass on a spring: integrators against the analytic solution

| Item | Specification |
|---|---|
| **id** | `mass-spring-sho` |
| **purpose** | Show what simple harmonic motion looks like, and — the pedagogical point of Lecture 7 — show that a *plausible-looking* numerical integration can still be wrong. The same physical oscillator is integrated with explicit Euler, with Euler–Cromer and with a high-accuracy `RK45`-style step, and all three are drawn against the closed-form solution \(x(t)=A\cos(\omega_0 t)\). The energy plot is the real diagnostic. |
| **governing equations** | \(m\ddot x + kx = 0\;\Rightarrow\;\ddot x = -\frac{k}{m}x\). Analytic: \(x(t)=A\cos(\omega_0 t+\phi)\), \(v(t)=-A\omega_0\sin(\omega_0 t+\phi)\), \(\omega_0=\sqrt{k/m}\). Energy: \(E=\tfrac12 mv^2+\tfrac12 kx^2=\tfrac12 kA^2\). Phase ellipse: \(x^2+v^2/\omega_0^2=A^2\). Numerics (Lecture 7 slides 30–33): Euler \(v_{n+1}=v_n-\frac{k}{m}x_n\Delta t\), \(x_{n+1}=x_n+v_n\Delta t\); Euler–Cromer \(x_{n+1}=x_n+v_{n+1}\Delta t\). |
| **model assumptions** | Point mass, massless linear spring, frictionless table, horizontal motion (so gravity does no work and does not shift the equilibrium). No damping, no driving (these belong to simulation 8.3). |
| **adjustable parameters and ranges** | `m` (mass) 0.1–5.0 kg, default 0.5; `k` (spring constant) 1–50 N/m, default 10; `A` (initial displacement) 0.02–0.5 m, default 0.1; `Δt` (integration step) 0.001–0.05 s, default 0.005; `integrator` (select): *Euler*, *Euler–Cromer*, *RK4 (accurate)*; `showEnergy` (toggle); `showPhase` (toggle). Every slider shows its value and unit. |
| **what is drawn on the canvas** | Top panel: the mass as a filled circle on a horizontal track, with the spring drawn as a zig-zag between the left wall and the mass, its coil count/length changing with \(x\); an arrow from the mass centre showing the spring force \(-kx\) with the magnitude labelled in N; an arrow showing the velocity with its magnitude labelled in m/s; a horizontal axis line with the equilibrium point marked \(x=0\) and the turning points \(\pm A\) marked. Bottom panel (second canvas): \(x(t)\) for the selected integrator (thick) against the analytic curve (thin dashed), with the same axes; and, when *showEnergy* is on, the numerical energy \(E_n(t)\) overlaid on the constant \(E=\tfrac12 kA^2\). Right panel (second canvas): the phase portrait \((x,v)\) with the analytic ellipse drawn as a dashed guide. A legend names every curve; all axes are labelled **with units** (\(t\) [s], \(x\) [m], \(v\) [m/s], \(E\) [J]). |
| **what is graphed** | (i) \(x(t)\) for the three integrators plus the analytic solution; (ii) \(E(t)\) for the selected integrator; (iii) the phase portrait \(v\) versus \(x\). |
| **analytic comparison that must be shown** | The closed-form \(x(t)=A\cos(\omega_0 t)\) overlaid on every numerical trace, and the constant \(E=\tfrac12 kA^2\) as a horizontal reference line in the energy panel. The live readout must display the *current* numerical energy and its relative error \( (E_n-E_0)/E_0 \times 100\%\). |
| **interpretation text** | "With **Euler** the amplitude visibly grows: the explicit update injects a small amount of energy at every step, \(\Delta E_n = \tfrac12 m\omega_0^2\Delta t^2(\omega_0^2x_n^2+v_n^2) > 0\) (Lecture 7 slide 31). With **Euler–Cromer** the amplitude stays constant and the energy error oscillates about zero but does not drift (slide 33). With **RK4** the numerical curve lies on the analytic curve to within the tolerance of the step size. Reduce \(\Delta t\) and watch the Euler drift shrink linearly — the error is *first order* in \(\Delta t\)." |
| **exercises/exam questions it illustrates** | §5.1 (period from \(k\) and \(m\)); §5.2 (phase ellipse, 2019 Q10); §5.10 (integrator choice and convergence); misconceptions 10 and 2; Lecture-7 slides 29–33 and 40. |

### 8.2 `pendulum-amplitude` — Simple pendulum: where the small-angle formula breaks

| Item | Specification |
|---|---|
| **id** | `pendulum-amplitude` |
| **purpose** | Demonstrate that the simple pendulum is *not* an isochronous oscillator: the period depends on the amplitude — a fact the December-2024 exam exploits — and that the small-angle formula \(T_0=2\pi\sqrt{L/g}\) is accurate only below about 15°. The student can "swing harder" and watch the period change, and can compare the measured period with the analytic small-angle and finite-amplitude predictions. |
| **governing equations** | Exact: \(\ddot\theta = -\frac{g}{L}\sin\theta\). Small angle: \(\ddot\theta + \frac{g}{L}\theta = 0\), \(\omega_0=\sqrt{g/L}\), \(T_0=2\pi\sqrt{L/g}\). Finite amplitude: \(T = T_0\left[1+\tfrac14\sin^2\frac{\theta_0}{2}+\tfrac{9}{64}\sin^4\frac{\theta_0}{2}+\cdots\right]\). Energy: \(\tfrac12 m L^2\dot\theta^2 = mgL(1-\cos\theta)\). |
| **model assumptions** | Point-mass bob on a massless, inextensible string; rigid fixed pivot; no air resistance; small string damping **omitted** so the period is steady (a small optional damping slider may be added but must default to zero and be labelled as a non-physical idealisation). |
| **adjustable parameters and ranges** | `L` (string length) 0.2–3.0 m, default 1.0; `θ₀` (release amplitude) 1–90°, default 10°; `g` 1–30 m/s², default 9.81; `damping` 0–0.5 s⁻¹, default 0. |
| **what is drawn on the canvas** | Left panel: the pendulum as a line from the pivot to a bob circle, with the **vertical** reference line drawn dashed, the current angle \(\theta\) labelled in degrees, the arc swept since release drawn as a faint sector, and the arc length \(s=L\theta\) labelled in m. Right panel (second canvas): the **measured** period \(T_{\rm meas}\) (from the time between successive zero crossings of \(\theta\), detected by the integrator) plotted against \(\theta_0\), together with the analytic small-angle line \(T_0\) (horizontal) and the finite-amplitude curve; the ratio \(T_{\rm meas}/T_0\) on a second y-axis, with the 15° "small-angle valid" band shaded. A legend names the curves; axes labelled \(\theta_0\) [deg] and \(T\) [s]. |
| **what is graphed** | (i) \(T_{\rm meas}(\theta_0)\) versus the two analytic predictions; (ii) the ratio \(T_{\rm meas}/T_0\) versus \(\theta_0\), with the 1 % band drawn. |
| **analytic comparison that must be shown** | The horizontal small-angle line \(T_0 = 2\pi\sqrt{L/g}\) and the finite-amplitude curve \(T(\theta_0)\), with the measured values as points. The readout shows \(T_{\rm meas}\), \(T_0\), the correction factor and the relative deviation. |
| **interpretation text** | "At 10° the measured period agrees with \(T_0\) to better than 0.2 %. At 45° it is **4.0 % longer** than \(T_0\) (2.086 s versus 2.006 s for this *simple* pendulum with \(L=1\) m and \(g=9.81\ \mathrm{m/s^2}\)) — the same 4.0 % correction factor that the December-2024 ruler question exploits, where the ruler is a *physical* pendulum with \(L_{\rm eff}=2\ell/3\), so its numbers are 1.70 s versus 1.64 s and both are offered as options. At 90° the period is 18 % longer. The physical reason is that the *restoring torque* of gravity, \(-mgL\sin\theta\), is no longer proportional to the angle: for large angles the restoring torque is **weaker** than the linear model predicts, so the bob returns more slowly." |
| **exercises/exam questions it illustrates** | §4.4, §5.6 (December-2024 Q4, the 1.00 m ruler at 45°), misconceptions 3 and 15; calculator `pendulum-period`. |

### 8.3 `driven-resonance` — Driven damped oscillator and the resonance curve

| Item | Specification |
|---|---|
| **id** | `driven-resonance` |
| **purpose** | Show the two regimes the course teaches (Lecture 7 slides 42–47): a **transient** at the natural frequency that damping removes, and a **steady state** at the driving frequency; and then sweep the driving frequency to reproduce the **resonance curve** and compare it with the analytic amplitude \(A(\omega)=F_0/\sqrt{m^2(\omega^2-\omega_0^2)^2+b^2\omega^2}\). |
| **governing equations** | \(m\ddot x + b\dot x + kx = F_0\sin(\omega t)\). Steady state: \(x_{\rm ss}(t)=A\sin(\omega t-\phi)\), \(A=\frac{F_0}{\sqrt{m^2(\omega^2-\omega_0^2)^2+b^2\omega^2}}\), \(\tan\phi=\frac{b\omega}{m(\omega_0^2-\omega^2)}\), with \(\phi\) the lag of the displacement behind the drive (\(\phi=\pi/2\) at \(\omega=\omega_0\)). Natural frequency \(\omega_0=\sqrt{k/m}\); damped natural frequency \(\omega_d=\sqrt{\omega_0^2-b^2/(4m^2)}\); displacement-peak resonance \(\omega_r=\sqrt{\omega_0^2-b^2/(2m^2)}\), which exists only while \(b^2<2mk\); peak height \(A_{\max}=F_0/(b\omega_d)\); quality factor \(Q=m\omega_0/b\); bandwidth \(\Delta\omega=b/m\). |
| **model assumptions** | Linear spring, linear viscous drag \(F=-bv\), sinusoidal drive; the transient is the only memory of the initial conditions. The simulation must be run long enough (or started with the steady state) for the comparison to be fair. |
| **adjustable parameters and ranges** | `m` 0.1–5.0 kg, default 0.5; `k` 1–50 N/m, default 10; `b` 0–5 kg/s, default 0.1 (b = 0 allowed but the simulator must then warn that the response grows without bound at \(\omega=\omega_0\)); `F0` 0–10 N, default 1; `ω` (driving frequency) 0.1–15 rad/s, default 4.47, with a *sweep* mode that steps \(\omega\) over the range and records the measured steady-state amplitude; `damping on/off`. |
| **what is drawn on the canvas** | Top panel: the mass on the spring as in 8.1, plus the driving-force arrow \(F_0\sin(\omega t)\) drawn in a different colour and labelled, so the student sees the phase lag between the force and the displacement. Bottom panel (second canvas): the **amplitude-versus-frequency** curve — measured points from the sweep overlaid on the analytic curve — with the natural frequency \(\omega_0\) and the displacement-peak resonance frequency \(\omega_r = \sqrt{\omega_0^2-b^2/(2m^2)}\) marked as vertical lines (they nearly coincide for weak damping), and the half-power bandwidth \(\Delta\omega = b/m\) drawn as a horizontal bracket at \(A_{\max}/\sqrt2\), centred on \(\omega_0\) to first order (the half-power points are \(\omega_0 \pm b/(2m)\)). A third small panel shows the phase lag \(\phi(\omega)\) against the analytic \(\tan\phi\) relation. Legends on each panel; axes labelled \(x\) [m], \(t\) [s], \(A\) [m], \(\omega\) [rad/s], \(\phi\) [deg]. |
| **what is graphed** | (i) \(x(t)\) showing the transient dying away and the steady state taking over; (ii) \(A(\omega)\) measured versus analytic; (iii) \(\phi(\omega)\) measured versus analytic. |
| **analytic comparison that must be shown** | The analytic amplitude curve and the analytic phase curve must both be drawn over the measured ones; the resonance frequency and the half-power bandwidth must be drawn as annotations. |
| **interpretation text** | "Start with \(b=0.1\) and sweep \(\omega\) across \(\omega_0=4.472\ \mathrm{rad/s}\): the amplitude peaks at \(\omega_r=\sqrt{\omega_0^2-b^2/(2m^2)}=\sqrt{20-0.02}=4.4699\ \mathrm{rad/s}\), essentially at the natural frequency \(\omega_0=4.4721\ \mathrm{rad/s}\) (only 0.050 % below it), because the damping is weak (\(Q=22.36\)); the peak height is \(A_{\max}=F_0/(b\omega_d)=1.000/(0.1\times4.4710)=2.2366\ \mathrm m\), with \(\omega_d=\sqrt{\omega_0^2-b^2/(4m^2)}=4.4710\ \mathrm{rad/s}\) the damped natural frequency. Now raise the damping to \(b=1.0\): the peak drops by a factor of ten and broadens to a bandwidth \(\Delta\omega=b/m=2.0\ \mathrm{rad/s}\) — the curve becomes a low, flat hump. Increase \(b\) further and the resonance disappears altogether. Finally, watch the *transient*: when the drive is switched on, the motion initially contains the natural frequency \(\omega_0\) mixed with the drive frequency \(\omega\); damping removes the natural-frequency part and leaves a pure drive-frequency oscillation — the system has **no memory** (Lecture 7 slide 45)." |
| **exercises/exam questions it illustrates** | §4.7, §4.8, §5.9; misconceptions 7, 8 and 9; calculator `driven-oscillator-amplitude`; Lecture-7 slides 41–47 and the with-notes slide 34 ("Vary angular frequency / Compute and add amplitude / b = 0.1 / Skip transient"). |

---

## 9. Exercise index

Every course exercise that touches this topic. The table lists each item with its concept, the required equations, the method, the **official answer** (where the workspace contains an official solution or where the answer can be matched to the exam's own option set), and the source file.

| id | One-line description | Concept | Required equations | Method | Official answer | Source file |
|---|---|---|---|---|---|---|
| CH8-P5 | A 1.20 kg weight dropped from 0.80 m onto a vertical spring with \(k=1600\ \mathrm{N/m}\); find the maximum compression | 2.1, 2.3 | \(mg(h+d)=\tfrac12 kd^2\); quadratic in \(d\) | Energy conservation, then quadratic formula; keep the positive root | \(d = 0.12\ \mathrm m\) | `Exercises_and_Solutions_Problems_in_chapter_8_Physics_pdf.txt` + `..._chapter_8_solutions_Physics_pdf.txt` |
| CH8-P7 | A pendulum of length \(R\) released from rest at angle \(\theta\); find the speed at the bottom and the string tension there | 2.4 | \(v=\sqrt{2gR(1-\cos\theta)}\); \(T-mg=mv^2/R\) | Energy for (a), radial Newton for (b) | \(v=\sqrt{2gR(1-\cos\theta)}\); \(T=mg(3-2\cos\theta)\) | same two files as CH8-P5 |
| CH8-P8 | A pendulum released from horizontal hits a nail at depth \(d\); find the minimum \(d\) for a full rotation | 2.4 | \(v^2=g(4d-2L)\); \(v^2/(L-d)=g\) | Energy + radial Newton with \(T=0\) at the top | \(d = \tfrac35 L\) | same two files as CH8-P5 |
| L7-NUM-1 | Integrate \(m\ddot x+kx=0\) with Euler's method and plot \(x(t)\) | 2.7 | Euler update; \(E_n=\tfrac12 mv_n^2+\tfrac12 kx_n^2\) | Explicit Euler, \(N=1000\) steps | Amplitude **grows** (numerical energy gain) — Lecture 7 slide 31 | `content/SimulatingMotion/Simulation notebook.ipynb` (dump: `project/extracted/notebooks/content_SimulatingMotion_Simulation_notebook_ipynb.txt`) |
| L7-NUM-2 | Repeat with the Euler–Cromer (semi-implicit) update | 2.7 | \(x_{n+1}=x_n+v_{n+1}\Delta t\) | Semi-implicit Euler | Amplitude **constant** — Lecture 7 slide 33 | same as L7-NUM-1 |
| L7-NUM-3 | Integrate the damped oscillator with `solve_ivp` and locate the maxima with an event function | 2.5, 2.7 | \(m\ddot x+b\dot x+kx=F_0\sin\omega t\); event `maxima.direction=-1` | `solve_ivp` with `rtol=atol=1e-8`, `t_eval`, `events` | Maxima at \(x=0.0817, 0.0808, 0.0681, 0.0541, 0.0619, 0.0670, 0.0650\ \mathrm m\) with \(v\simeq0\) (stored notebook output) | same as L7-NUM-1 |
| L7-NUM-4 | Determine the period of a **nonlinear** spring oscillation from the positions of the maxima (\(m=0.5\ \mathrm{kg}\), \(k_1=10.0\ \mathrm{N/m}\), cubic term \(k_3=3.7\ \mathrm{N/m^3}\), \(x_0=1.0\ \mathrm m\), \(v_0=0\)) | 2.1 (limits) | nonlinear spring law \(F(x)=-k_1x+k_3x^3\); \(T = t_{\rm max,i+1}-t_{\rm max,i}\) | Numerical event detection, measure the spacing of the maxima | The period is the time between consecutive maxima; the motion is non-sinusoidal, and the notebook's own conclusion is that the phase plot is *"not a circle, and not an ellipse"* — the sharp contrast with the ideal harmonic ellipse of §4.3 | same as L7-NUM-1 |
| L7-NUM-5 | Plot the spring force against extension for the nonlinear spring (\(k_1x-k_3x^3\)) and for the linear spring (\(k_1x\)), and locate where Hooke's law fails | 2.1 (validity), 6 | \(F(x) = -k_1x+k_3x^3\) against \(F=-k_1x\) | Plot both curves on the same axes and read off the departure | Notebook answer: *"the spring force deviates from the linear Hooke's law from around \(x=0.2\)"*; with \(x_0=1.0\ \mathrm m\) the motion is *"well into the nonlinear regime"* | same as L7-NUM-1 |
| SIM-LJ-P3 | Two xenon atoms in a Lennard-Jones potential: find the equilibrium separation, the type of motion for different release distances \(r_0\), and the shape of the phase-space trajectories | 2.1, 2.2, 2.3, 2.7 | \(V(r)=4\epsilon[(\sigma/r)^{12}-(\sigma/r)^6]\), \(F=-\partial V/\partial r\); dimensionless form \(R''=\tfrac{2}{R^{13}}-\tfrac{1}{R^7}\), \(U(R)=\tfrac{1}{6R^{12}}-\tfrac{1}{6R^6}\) | Find the minimum of \(U\) (\(R_0=2^{1/6}=1.12246\)); integrate for each \(r_0\); plot the \((R,V)\) trajectories | **Official answers (from the solutions notebook):** (a) released at \(r_0=2^{1/6}\) the atom sits at equilibrium and only fluctuates slightly around \(R\approx1.1244\); (b) at \(r_0=2.0\) *"the oscillations are far from sinusoidal"*, and very fast near the minimum because the potential rises sharply there; (c) \(r_0\in[1.130,1.140]\) gives phase curves that *"look like ellipses … what you would expect for a harmonic oscillator"*; (d) \(r_0\in[1.13,1.20]\) *"begin to deviate significantly from ellipses and are now very asymmetric"*; (e) \(r_0\in[1.1,3.0]\) gives *"very nonlinear and very asymmetric"* trajectories. Harmonic check: \(U''(R_0)=6R_0^{-8}\Rightarrow\omega_{\rm dimless}=\sqrt6/R_0^4=1.54308\), \(T_{\rm dimless}=4.0718\) | `content/SimulatingMotion/Simulation Problems.ipynb` (Problem 3) + `content/SimulatingMotion/Simulation Problems Solutions.ipynb` (official answers) |
| EX-2017-Q6 | Two masses \(M\) and \(2M\) joined by a compressed spring on a smooth table are released; which statements are correct? | 2.1, 2.3 | \(p\) conservation; \(K=p^2/2m\) | Newton's 3rd law on the spring ⇒ equal and opposite impulses; equal momenta, unequal kinetic energies | **A** (equal momentum) and **E** (the smaller mass gets the larger kinetic energy) | `Exams_201705_English_Exam_pdf.txt` |
| EX-2017-Q8 | A vertical rod and a horizontal rod, each of mass \(m\) and length \(L\), hang from a point A; find the moment of inertia about A | 2.4 | \(I=\sum(I_{\rm cm}+md^2)\); parallel-axis theorem | Parallel-axis theorem about A | \(I = \tfrac{17}{12}mL^2\) — **option C** | `Exams_201705_English_Exam_pdf.txt` |
| EX-2017-Q9 | Continuation of 2017-Q8: find the period of the pendulum | 2.4 | \(T=2\pi\sqrt{I/(mgd)}\) | Compute \(d=3L/4\), total mass \(2m\), substitute | \(T = 2\pi\sqrt{\tfrac{17L}{18g}}\) — **option B** | `Exams_201705_English_Exam_pdf.txt` |
| EX-2017A-Q8 | Two blocks with a spring on each front collide elastically (\(m\) right at \(u\), \(4m\) left at \(u\)) | 2.1, 5.8 | elastic-collision formulae | Conservation of \(p\) and \(K\) | \(v_A=-\tfrac{11}{5}u,\; v_B=-\tfrac{1}{5}u\) (matches option A) | `Exams_201708_English_Exam_pdf.txt` |
| EX-2017A-Q9 | A child modelled as a rod of length \(L/3\) (\(I_0=\tfrac{19}{27}ML^2\)) on a swing; find the force on the bearing at the lowest point | 2.4 | \(I_0=\tfrac{1}{12}M(\tfrac L3)^2+Md^2\); \(Mgh=\tfrac12 I_0\omega^2\); \(F-Mg=M\omega^2 d\) | Locate the CoG, then **rotational** energy + centripetal force | \(F = Mg\left(1+\tfrac{45h}{19L}\right)\) — **option D** | `Exams_201708_English_Exam_pdf.txt` |
| EX-2019-Q9 | A 100 kg pendulum bob (2.0 m) swung to 1.0 m above the bottom; a 50 kg child jumps on it at the bottom; find the change in the maximum angle | 2.4, 5.7 | \(v=\sqrt{2gh}\); \(p\) across the inelastic impact; energy afterwards | Energy → momentum → energy | Change of **21°** (from 60° to 38.9°) — **option F** | `Exams_201905_English_Exam_pdf.txt` |
| EX-2019-Q10 | A mass between two wall-mounted springs (\(k_1,k_2\)); released from \(x=A\); find \(v(x)\) | 2.3 | \(k_{\rm eff}=k_1+k_2\); \(v=\pm\sqrt{\frac{k_{\rm eff}}{m}(A^2-x^2)}\) | Energy conservation | \(v=\pm\sqrt{\frac{k_1+k_2}{m}(A^2-x^2)}\) — **option F** | `Exams_201905_English_Exam_pdf.txt` |
| EX-2024D-Q4 | A 1.00 m ruler pivoted at one end oscillates with amplitude 45.0°; the equation \(\ddot\theta=-\tfrac{3g}{2\ell}\sin\theta\) is given; find the period (\(g=9.82\)) | 2.4 | \(T_0=2\pi\sqrt{2\ell/(3g)}\); finite-amplitude factor | Small-angle period, then the finite-amplitude correction | \(T \approx 1.70\ \mathrm s\) — **option G** (the small-angle value 1.64 s is option E). *Answer derived, not keyed — see §12.1* | `10060_..._202412_Exam_pdf.txt` (Dec 2024, 27 pp.) |
| EX-2024D-Q7 | Two people pull the ends of an initially unstretched horizontal spring by \(\Delta x_A\) and \(\Delta x_B\); what force now acts on each? | 2.1 | \(F=k\,\Delta x_{\rm spring}\) | Track the *total* extension of the spring; Newton's 3rd law | Both forces have the same magnitude \(k\,|\Delta x_{\rm spring}|\); the direction arrows in the figure could not be read, so the matching option pair is flagged in §12.2 | same as EX-2024D-Q4 |
| EX-2025-Q3 | The oscillation time \(T\) of a system depends on a parameter \(k\); measurements given; \(T\propto k^{\alpha}\); find \(\alpha\) | 2.2 | \(T=2\pi\sqrt{m/k}\); log–log fit | Linear regression of \(\ln T\) on \(\ln k\) | \(\alpha = -0.50\) — **option E** | `Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt` |
| EX-2025-Q10 | A pendulum given a horizontal speed \(v\) when vertical; find the string force when the string is horizontal | 2.4, 5.4 | energy + radial Newton | Energy to the horizontal position, then \(T = m v^2/R\) (gravity is perpendicular to the string there, so it contributes nothing) | **Not determinable from the extracted text** — the values of \(R\), \(m\) and \(v\) live in the figure; options run 0.0, 9.82, 21.7, 32.1, 44.0, 80.4, 98.2, 132 N | same as EX-2025-Q3 |
| EX-2025-Q11 | Two blocks (2.00 kg and 6.00 kg) with a compressed spring between them; after the spring separates B moves right at 1.00 m/s; find A's speed | 2.3, 5.8 | \(p\) conservation; \(E_{\rm spring}\to K\) | Momentum conservation (the spring is internal) | \(|v_A| = 3\ \mathrm{m/s}\) (to the **left**) — **option D** | same as EX-2025-Q3 |

### Worked solution guides (representative: basic / standard / hard)

**BASIC — CH8-P5: maximum compression of a vertical spring** (official answer 0.12 m)
*Given:* \(m=1.20\ \mathrm{kg}\), \(h=0.80\ \mathrm m\), \(k=1600\ \mathrm{N/m}\), \(g=9.81\ \mathrm{m/s^2}\).
1. Draw the two states: (1) the weight released, a height \(h\) above the *contact* point; (2) the weight at maximum compression \(d\), momentarily at rest.
2. The weight falls a total distance \(h+d\).
3. Energy (1)→(2): \(mg(h+d) + 0 + 0 = 0 + \tfrac12 kd^2 + 0\).
4. \(\tfrac12 kd^2 - mg\,d - mgh = 0\).
5. \(d = \dfrac{mg+\sqrt{m^2g^2+2kmgh}}{k} = \dfrac{11.772+\sqrt{138.55+30137.7}}{1600} = \dfrac{11.772+174.08}{1600} = 0.1161\ \mathrm m\).
6. **Official answer: \(d = 0.12\ \mathrm m\).** The other root, \(-0.101\ \mathrm m\), is rejected (a compression cannot be negative).
7. *Check:* the static compression alone is \(mg/k = 7.4\ \mathrm{mm}\), so the dynamic part must dominate — consistent.

**STANDARD — EX-2019-Q10: a mass between two springs** (official answer: option F)
1. The mass is displaced by \(x\) from equilibrium. Spring 1 (left wall) stretches by \(x\); spring 2 (right wall) compresses by \(x\). **Both** forces point back towards equilibrium: \(F = -(k_1+k_2)x\). ⇒ \(k_{\rm eff}=k_1+k_2\) (parallel).
2. Released from rest at \(x=A\): the total energy is \(E = \tfrac12 k_{\rm eff}A^2\).
3. At a general displacement \(x\): \(\tfrac12 mv^2 + \tfrac12 k_{\rm eff}x^2 = \tfrac12 k_{\rm eff}A^2\).
4. \(v^2 = \frac{k_1+k_2}{m}(A^2-x^2)\) ⇒ \(v = \pm\sqrt{\frac{k_1+k_2}{m}(A^2-x^2)}\).
5. **Official answer: option F.** The sign is set by the direction of travel; the *speed* is what the question asks for.
6. *Checks:* \(v(A)=0\), \(v(0)=A\sqrt{(k_1+k_2)/m}=A\omega_0\) ✓.

**HARD — EX-2024D-Q4: a 1.00 m ruler pivoted at one end, amplitude 45.0°** (answer 1.70 s, option G)
1. The exam supplies the equation of motion: \(\ddot\theta = -\frac{3g}{2\ell}\sin\theta\). (Cross-check: for a rod pivoted at its end, \(I=\tfrac13 m\ell^2\), \(d=\ell/2\), so \(mgd/I = 3g/(2\ell)\) ✓.)
2. **Small-angle period:** \(T_0 = 2\pi\sqrt{\frac{2\ell}{3g}} = 2\pi\sqrt{\frac{2(1.00)}{3(9.82)}} = 2\pi(0.260555) = 1.6371\ \mathrm s\). *This is option E — and it is the trap.*
3. **But the amplitude is 45°**, far outside the 15° validity window of the small-angle approximation. The course's own booklet: *"For small angles (less than 15 degrees), sin θ and θ differ by less than 1 %"*; at 45° the error is 10 %.
4. Apply the finite-amplitude factor: \(T = T_0\left[1+\tfrac14\sin^2\frac{\theta_0}{2}+\tfrac{9}{64}\sin^4\frac{\theta_0}{2}+\cdots\right]\).
5. \(\sin 22.5^\circ = 0.382683\); \(\sin^2 = 0.146447\); \(\sin^4 = 0.021447\).
6. \(C = 1 + 0.036612 + 0.003016 + 0.000307 + \cdots = 1.039935\).
7. \(T = 1.6371 \times 1.039935 = 1.7025\ \mathrm s \Rightarrow \boxed{1.70\ \mathrm s}\).
8. (Leading-order cross-check: \(T \approx T_0(1+\theta_0^2/16) = 1.6371\times1.038553 = 1.7002\ \mathrm s\) — the same option.)
9. *Check:* the period must be **longer** than the small-angle value, because the restoring torque \(-mgd\sin\theta\) is weaker than the linearised \(-mgd\,\theta\) for large angles ✓.
10. **Answer: option G (1.70 s).**

**HARD — EX-2019-Q9: the child who jumps on the pendulum bob** (official answer: option F, 21°)
1. Original amplitude: \(h = L(1-\cos\theta_0) \Rightarrow 1.0 = 2.0(1-\cos\theta_0) \Rightarrow \cos\theta_0 = 0.5 \Rightarrow \theta_0 = 60^\circ\).
2. Speed at the bottom: \(v = \sqrt{2gh} = \sqrt{2(9.82)(1.0)} = 4.4313\ \mathrm{m/s}\).
3. Inelastic, horizontal impact: \(100(4.4313) = 150\,v' \Rightarrow v' = 2.9542\ \mathrm{m/s}\).
4. New swing: \(\tfrac12(150)v'^2 = (150)(9.82)(2.0)(1-\cos\theta_1) \Rightarrow 1-\cos\theta_1 = \frac{v'^2}{2gL} = 0.22218\).
5. \(\theta_1 = \arccos(0.77782) = 38.94^\circ\).
6. **Change: \(60^\circ - 38.94^\circ = 21.06^\circ \approx 21^\circ\) — official answer: option F.**
7. *Checks:* energy before the impact \(= 100(9.82)(1.0) = 982\ \mathrm J = \tfrac12(100)(4.4313^2)\) ✓; energy after \(= \tfrac12(150)(2.9542^2) = 654.6\ \mathrm J < 982\ \mathrm J\) — the deficit is the inelastic loss ✓ (momentum, not energy, is conserved across the impact).

---

## 10. Notebook plan

**Directory:** `project/notebooks/Harmonic Motion/`
**Files:** `harmonic-motion_main.ipynb` (the file the website links to) and `harmonic-motion_resonance.ipynb` (optional second file: the driven oscillator and the resonance curve).

### 10.1 What `harmonic-motion_main.ipynb` must contain

Follow the mandatory section order of `CONVENTIONS.md` §8: (1) Title + Introduction, (2) Theory and mathematical background, (3) Imports and configuration, (4) **USER INPUTS**, (5) Calculations and solution, (6) Visualisations, (7) Interpretation, (8) Additional experiments, (9) Exercise applications, plus a closing **Self-check** section.

**Reuse of the existing course notebook.** The course's own notebook `content/SimulatingMotion/Simulation notebook.ipynb` (dump: `project/extracted/notebooks/content_SimulatingMotion_Simulation_notebook_ipynb.txt`) already contains exactly the right numerical experiments and must be *reused and corrected*, not re-invented:
- the explicit-Euler loop for the oscillator (`v[i+1] = v[i] + a(x[i])*h; x[i+1] = x[i] + v[i]*h`) with the stored observation that the amplitude **grows**;
- the Euler–Cromer variant with the stored observation that the amplitude **stays constant**;
- the `solve_ivp` setup with `rtol=atol=1e-8` and the `maxima` event function with `maxima.direction = -1`;
- the damped/forced `dvdt = (A*np.sin(omega*t) - k*x - b*v)/m` right-hand side;
- the nonlinear-spring period determination by measuring the spacing of the maxima, and the force-versus-extension plot that shows where Hooke's law fails;
- the two-xenon-atom experiment of `content/SimulatingMotion/Simulation Problems.ipynb` **Problem 3** (Lennard-Jones potential), with its official answers in `content/SimulatingMotion/Simulation Problems Solutions.ipynb` — the course's own demonstration that *small* oscillations about a potential minimum are elliptical in phase space (harmonic) while larger ones are not. The dimensionless numbers must be reproduced exactly: \(R_0 = 2^{1/6} = 1.12246\), \(R'' = 2/R^{13} - 1/R^7\), \(U(R) = 1/(6R^{12}) - 1/(6R^6)\), and the harmonic limit \(\omega_{\rm dimless} = \sqrt6/R_0^4 = 1.54308\).
Reuse the code patterns and the parameter choices; fix the physics that the stored notebook gets loose about (the course's Euler section does not compute the energy, so the growth is only visible by eye — the new notebook must **quantify** it).

**Imports and configuration (cell 3).** `numpy`, `matplotlib` with `matplotlib.use("Agg")` **before** `pyplot`, `scipy.integrate.solve_ivp`, `sympy`, `math`. Constants: `g = 9.81`, `G_SOURCE = 9.82` (the value the chapter-8 solutions and the Dec-2024 exam use).

**USER INPUTS block (cell 4)** — exactly this style, near the top:

```python
# ============================================================
# USER INPUTS  — edit these values and re-run this cell
# ============================================================
m        = 0.500   # oscillator mass            [kg]
k        = 10.0    # spring constant            [N/m]
A        = 0.100   # initial amplitude          [m]
b        = 0.100   # viscous damping constant   [kg/s]
F0       = 1.000   # driving-force amplitude    [N]
omega_d  = 4.472   # driving angular frequency  [rad/s]
L_p      = 1.000   # pendulum length            [m]
theta0   = 45.0    # pendulum release amplitude [deg]
g        = 9.81    # gravitational acceleration [m/s^2]
dt       = 0.005   # integration step           [s]
t_max    = 20.0    # simulation end             [s]
# ============================================================
```

**Reusable helper functions (cells 3–5).**
- `rhs_sho(t, y, m, k)` → `[y[1], -(k/m)*y[0]]` — undamped, unforced.
- `rhs_damped(t, y, m, k, b)` → `[y[1], -(k/m)*y[0] - (b/m)*y[1]]`.
- `rhs_forced(t, y, m, k, b, F0, omega)` → `[y[1], (F0*np.sin(omega*t) - k*y[0] - b*y[1])/m]`.
- `integrate_fixed(rhs, y0, t_max, dt)` — a fixed-step accumulator (Euler or Euler–Cromer, selected by a flag) returning `(t, x, v)`.
- `analytic_sho(t, A, phi, omega)` → the closed-form \(x\) and \(v\).
- `energy(x, v, m, k)` → \(\tfrac12 mv^2+\tfrac12 kx^2\) as an array.
- `find_extrema(t, x)` → indices of the local maxima (used for period measurement).
- `measured_period(t, x)` → the mean spacing between consecutive maxima.
- `pendulum_period(theta0_deg, L, g)` → the small-angle period and the finite-amplitude corrected period.
- `resonance_curve(omega_values, m, k, b, F0)` → the analytic amplitude array.

**Sympy use (required at least once).** Derive the oscillator's natural frequency and the period symbolically from \(m\ddot x+kx=0\) with `sympy.solve` on the characteristic equation, and separately differentiate the solution to obtain \(v_{\max}\) and \(a_{\max}\). Print the symbolic results next to the numerical ones.

**Plots (cell 6).**
1. \(x(t)\) for explicit Euler, Euler–Cromer and RK4/`solve_ivp`, with the analytic \(A\cos(\omega_0 t)\) overlaid as a dashed line; labelled axes "Time \(t\) (s)" / "Position \(x\) (m)", legend, grid.
2. Numerical energy \(E(t)\) for each integrator against the horizontal line \(E=\tfrac12 kA^2\); axes "Time \(t\) (s)" / "Energy \(E\) (J)".
3. Phase portrait \(v\) versus \(x\) for the accurate integrator with the analytic ellipse \(x^2+v^2/\omega_0^2=A^2\) overlaid; axes "Position \(x\) (m)" / "Velocity \(v\) (m/s)".
4. Pendulum: measured period versus \(\theta_0\) (points) against the small-angle horizontal line and the finite-amplitude curve; axes "\(\theta_0\) (deg)" / "Period \(T\) (s)".
5. (Second notebook) Driven oscillator: amplitude versus driving frequency, measured points against the analytic resonance curve, with \(\omega_0\) and \(\omega_r\) marked.

**Self-check assertions (cell: "Self-check").** Each must print PASS/FAIL with the numeric value:
1. `omega_num = sqrt(k/m)`; `assert abs(2*pi/measured_period_from_maxima - omega_num)/omega_num < 1e-3` — *"the period measured from successive maxima of the RK4 solution agrees with \(2\pi\sqrt{m/k}\) to better than 0.1 %."*
2. `assert relative_energy_drift(Euler) > 0.01` — *"explicit Euler gains more than 1 % of energy over the run."*
3. `assert relative_energy_drift(Euler_Cromer) < 0.01` — *"Euler–Cromer keeps the energy drift below 1 %."*
4. `assert max|abs(x_rk4 - x_analytic)| / A < 1e-6` — *"the RK4 trajectory agrees with the analytic solution to within \(10^{-6}\) of the amplitude."*
5. `assert max|abs(x_euler_cromer - x_analytic)| / A < 5e-3` — *"the Euler–Cromer trajectory agrees with the analytic solution to within 0.5 % of the amplitude."*
6. `assert abs(pendulum_period_measured(45 deg) - 2*pi*sqrt(L/g)*1.039935)/T0 < 0.01` — *"the simulated 45° pendulum period is within 1 % of the finite-amplitude prediction and is **longer** than the small-angle value."*
7. `assert pendulum_period_measured(45 deg) > 2*pi*sqrt(L/g)` — *"the large-amplitude period exceeds the small-angle period."*
8. `assert abs(omega_r_measured - sqrt(omega0**2 - b**2/(2*m**2)))/omega0 < 0.02` — *"the resonance peak found by sweeping the drive frequency is within 2 % of the displacement-peak frequency \(\omega_r=\sqrt{\omega_0^2-b^2/(2m^2)}\), which is **not** the damped natural frequency \(\sqrt{\omega_0^2-b^2/(4m^2)}\); check as well that the peak height equals \(F_0/(b\,\omega_d)\)."* (second notebook)
9. `assert E_conserved(solve_ivp, b=0)` — *"with \(b=0\) the `solve_ivp` energy is constant to within \(10^{-8}\) relative."*

**Exercise applications (cell 9).** Work through CH8-P5, CH8-P7, EX-2019-Q10 and EX-2025-Q3 in code, each with a link back to the website section and to the relevant calculator (`shm-velocity`, `pendulum-period`, `physical-pendulum-period`, `sho-period`).

### 10.2 What `harmonic-motion_resonance.ipynb` must contain (optional second notebook)

Sections: the same mandatory order; USER INPUTS for \(m, k, b, F_0\), the frequency sweep range and the sweep step; the forced-oscillator right-hand side; a transient-then-steady-state demonstration; the amplitude sweep (measured by running the steady state at each frequency and measuring the peak-to-peak amplitude); the analytic resonance curve overlaid; the phase-lag curve; the bandwidth and \(Q\) read off the curve; and self-checks 8 and 9 above plus a check that *"the amplitude at \(\omega=\omega_0\) equals \(F_0/(b\omega_0) = F_0 Q/(m\omega_0^2)\) to within 1 %"*.

---

## 11. Examination relevance

### 11.1 What the course overview says about the exam format

The autumn course overview deck (`allSlides_E26_00_kursusoversigt_10060_alec_pdf.txt`, slide "Eksamen") states, in Danish:

> "4 timers eksamen"
> "Multiple choice spørgsmål i stof fra hele kurset (både forår og efterår)"

and `CONVENTIONS.md` §3 adds: **multiple-choice questions, 14–26 items depending on the paper**, answered in an online task module (CampusNet in the two 2017 papers, the DTU Inside task module in 2019 and 2020), with **negative marking** ("wrong answers lower the assessment") and a **neutral "Do not know" option** only in the papers up to and including Summer 2024 — the later papers (Summer 2025, December 2024, December 2025) are unpenalised, carry no "Do not know" option and can award credit for a partially correct combination of options; duration 2–4 hours, all aids allowed except the internet. The exam covers the **whole course in one paper** — mechanics, thermodynamics and electromagnetism coexist — so an oscillator question can appear next to a magnetic-field question, and several papers use a **shared stem** for two consecutive questions (2017 Q8→Q9 is exactly such a pair for this topic). `CONVENTIONS.md` also warns that options frequently differ only in **sign, uncertainty format or rounding**, and that "Do not know" / "cannot be determined" options are standard in the penalised papers.

### 11.2 Per-paper counts (derived by keyword search of the extracted exam text)

I searched the extracted text of **seven exam papers**, plus the two exam-training packs and the quiz compilation, for the keywords *spring, pendulum, oscillat\*, harmon\*, resonan\*, damp\*, frequenc\*, amplitude, swing*. "Questions touching this topic" counts every question whose solution requires an oscillator, a pendulum or a spring — including questions that are formally about momentum or energy but whose spring is the physical device.

| Paper (extracted file) | Format | Question labels in the paper | Questions touching this topic | Which |
|---|---|---|---|---|
| **201705 English Exam** (`Exams_201705_English_Exam_pdf.txt`) — Physics 1 (10018), 4 h, 20 May 2017 | 15 MCQ | 1–15 | **3** | Q6 (spring between two masses), **Q8 + Q9** (physical pendulum: \(I\), then period — a shared stem) |
| **201708 English Exam** (`Exams_201708_English_Exam_pdf.txt`) — retake, Aug 2017 | 15 MCQ | 1–15 | **2** | Q8 (elastic collision via springs), Q9 (child on a swing = physical pendulum, force on the bearing) |
| **201905 English Exam** (`Exams_201905_English_Exam_pdf.txt`) — May 2019 | 15 stems (continuation labels to 19) | 1–19 | **2** | Q9 (child jumps on the pendulum bob), Q10 (mass between two springs → \(v(x)\)) |
| **202005 English Exam** (`Exams_202005_English_Exam_pdf.txt`) | MCQ | 1–18 | **0** | none found |
| **Summer 2024** (`Exams_Exam_Physics_PF_Summer_2024_pdf.txt`) | MCQ | 1–14 | **0** | none found (the only "period" hit is "after a short period of time", two colliding disks) |
| **December 2024** (`10060_..._202412_Exam_pdf.txt`) — *Written examination, Saturday, December 14, 2024; Duration: 4 hours* | MCQ, 27 pp. | 1–26 | **2** | **Q4** (ruler physical pendulum, amplitude 45°), Q7 (two people pulling a spring) |
| **2 June 2025** (`Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt`) | MCQ, 16 pp. | 1–15 | **3** | Q3 (oscillation time \(T\propto k^\alpha\)), Q10 (pendulum string force when horizontal), Q11 (spring between two blocks) |
| **Exam-training packs 2024 & 2025** (`examTraining_*.txt`, `fallContent_eksamentr_ning_10060_2024_pdf.txt`) | training papers with worked solutions | — | **0 oscillator questions**; 1 *elastic-cord bungee-jump* problem (energy of an elastic rope, not SHM) | — |
| **Quiz compilation** (`Exams_all_quizzes_pdf.txt`) | quizzes | — | **0** | none found |

**Total: 12 questions across 5 of the 7 papers read.** The topic is absent from two full papers (2020 and Summer 2024) — this is a *synthesis* topic rather than a per-lecture topic, so its exam presence is lumpy: it appears in bursts around the years in which the pendulum and spring questions were set.

### 11.3 Recurring question types

1. **Physical-pendulum period** (May-2017 Q8/Q9, August-2017 Q9, Dec 2024 Q4) — *three papers, four questions*. Always: compute \(I\) about the pivot with the parallel-axis theorem, find the pivot-to-CoG distance \(d\), then \(T = 2\pi\sqrt{I/(mgd)}\). The 2017 pair is a **shared stem**; the Dec-2024 item adds the finite-amplitude twist.
2. **Pendulum kinematics: speed and/or tension at a stated position** (August-2017 Q9, 2025 Q10, chapter-8 P7) — energy for the speed, radial Newton for the tension.
3. **Pendulum with a sudden interaction** (2019 Q9) — energy → momentum → energy, with the *change* in the extreme angle asked for.
4. **Spring as a stored-energy device between two bodies** (May-2017 Q6, 2025 Q11, August-2017 Q8) — momentum conservation for the velocities, energy for the split of the spring's energy; the *unequal kinetic energies* of unequal masses is the classic trap.
5. **Period/frequency of a mass–spring system, including power-law scaling** (2025 Q3) — either directly from \(\omega_0=\sqrt{k/m}\), or by a log–log fit when the stem gives data.
6. **Phase-plane / energy relation for an SHM body** (2019 Q10) — \(v = \pm\sqrt{(k_{\rm eff}/m)(A^2-x^2)}\).

### 11.4 The traps the exam actually uses

- **Spring constant vs mass inverted** in \(T = 2\pi\sqrt{m/k}\).
- **\(k_{\rm eff}\) for the wall-mounted pair**: parallel (\(k_1+k_2\)), not series. 2019 Q10 offers both structures as distractors.
- **Mass cancels in a physical pendulum**: \(T = 2\pi\sqrt{I/(mgd)}\) depends on the *distribution*, not the amount of mass. 2017 Q8→Q9 tests \(I\) first and then \(d\), so a wrong \(d\) kills Q9.
- **The child is not a point mass** in the bearing-force question (August-2017 Q9): the release energy is *rotational*, \(Mgh=\tfrac12 I_0\omega^2\) with \(I_0=\tfrac{19}{27}ML^2\), so \(\omega^2=\tfrac{54gh}{19L^2}\), and the CoG radius is \(5L/6\), not \(L\). Booking the energy as \(\tfrac12 Mv^2\) reproduces option A; the official answer is **option D**, \(Mg\left(1+\tfrac{45h}{19L}\right)\).
- **Energy vs momentum across an inelastic impact** (2019 Q9): energy is *not* conserved across the jump.
- **Small-angle validity** (Dec 2024 Q4): the amplitude is given as 45°, and the answer list contains *both* the small-angle value (1.64 s) and the corrected value (1.70 s).
- **"The change in the angle" vs "the new angle"** (2019 Q9): the options are built around the *change* (21°).
- **Sign of the velocity** in \(v(x)\): the exam asks for the velocity but the formula gives two branches.
- **Uniform-motion options**: several papers include "the two blocks receive the same momentum/energy" style options that are exactly the misconception in §6.

### 11.5 What to revise first

1. **The physical pendulum end to end** — parallel-axis theorem → \(I\), find \(d\), \(T = 2\pi\sqrt{I/(mgd)}\), and the finite-amplitude correction. It appears in three of the five papers that contain this topic.
2. **The energy route for pendulums and springs** — \(h = L(1-\cos\theta)\), \(v^2 = 2gh\), \(T-mg = mv^2/R\), and the vertical-spring compression \(d = \frac{mg+\sqrt{m^2g^2+2kmgh}}{k}\).
3. **The two-body spring problems** — momentum conservation plus the energy split \(\tfrac12 kx^2 \to K_1+K_2\), and the fact that equal momenta mean *unequal* kinetic energies.
4. **The SHM algebra** — \(\omega_0=\sqrt{k/m}\), \(T=2\pi\sqrt{m/k}\), \(A=\sqrt{x_0^2+(v_0/\omega)^2}\), \(v=\pm\sqrt{(k/m)(A^2-x^2)}\), \(E=\tfrac12 kA^2\).
5. **Log–log fitting** for power-law stems (2025 Q3): one slide of method, since the option list is a ladder of exponents.
6. **Least** worth revising: the formal machinery of damping and resonance (never examined in the papers read) — know the *ideas* (transient vs steady state; resonance when the drive is near the natural frequency; damping broadens and lowers the peak) but do not spend time memorising \(\omega_r\).

### 11.6 Not found in the exams — stated explicitly

**Damped oscillations, forced oscillations, the resonance curve, the quality factor and the finite-amplitude correction to the *simple* pendulum are not directly examined in any of the seven papers read.** The finite-amplitude correction *is* examined for a **physical** pendulum (Dec 2024 Q4). The phase-plane ellipse is examined only implicitly (2019 Q10 is its energy equivalent). Numerical-integration questions are not examined either — but the *content* of Lecture 7 (Euler vs Euler–Cromer vs `solve_ivp`) is examinable in principle, and the course tests `solve_ivp` event attributes in the Lecture-7 Vevox knowledge check. The two **nonlinear** course items — the nonlinear spring of `Simulation notebook.ipynb` and the Lennard-Jones two-atom problem of `Simulation Problems.ipynb` (SIM-LJ-P3) — are **not in any exam paper**; they are the course's extension material and should be presented as such.

---

## 12. Uncertainties and open questions

1. **The December-2024 answer key is not in the workspace.** The only answer file (`Exams_Exam_Physics_PF_Summer_2024_Answers_pdf.txt`, 20 lines) belongs to the **Summer 2024** paper, whose question 4 is a different question. The **1.70 s** answer for the Dec-2024 ruler question was therefore *derived* (finite-amplitude factor) and matched to the paper's own option list, and it is consistent with the paper's deliberate use of the **non-linearised** equation \(\ddot\theta = -\frac{3g}{2\ell}\sin\theta\) and the explicit amplitude of 45°. The derivation is shown in §4.4 and §5.6; if an official key later shows 1.64 s (option E), the exam intends the small-angle answer and §5.6 must be amended. **Flagged as uncertain.**
2. **The December-2024 Q7 figure could not be read.** The text says "Person A now moves a distance \(\Delta x_A > 0\), and simultaneously person B moves a distance \(\Delta x_B > 0\)" but the *direction* arrows are in the figure. The physical statement is unambiguous (both ends feel the same magnitude \(k\,|\Delta x_{\rm spring}|\), and \(|\Delta x_{\rm spring}|\) depends on the directions), but the matching option letter cannot be asserted. **Flagged as uncertain.**
3. **The 2017 exam's physical-pendulum figure was reconstructed from text.** `pdftotext` reduced the sketch to a few stray labels; the geometry used here (a vertical rod hanging from A with a horizontal rod of the same mass and length attached at its lower end) was inferred from (a) the answer options, which contain both \(\tfrac{17}{12}mL^2\) and \(\sqrt{\tfrac{17L}{18g}}\), and (b) the fact that these two are *mutually consistent* only for that geometry. It should be checked against the rendered figure.
4. **The May-2017 and August-2017 papers have "Answers extra" files, but they do not contain the pendulum questions** (the May-2017 file's only pendulum remark is about a *conical* pendulum). The May-2017/August-2017 answers quoted here were **derived and matched to the option sets**, not read from a key.
5. **The 2 June 2025 Q10 pendulum question cannot be answered from the text.** The values of \(R\), \(m\) and \(v\) are in the figure; the option list (0.0, 9.82, 21.7, 32.1, 44.0, 80.4, 98.2, 132 N) cannot be matched to a specific answer without it. The *method* (energy to the horizontal position, then \(T_{\rm string} = mv^2/R\), since gravity is perpendicular to the string there) is given in §5.4.
6. **Textbook attribution is partly inferred.** No course deck cites a chapter number for oscillations. The claim "*University Physics Vol. 1*, Ch. 15 'Oscillations'" is inferred from the forces brief's statement that the F2026 course overview names that textbook, plus the standard chapter order of that book; the course's own **Formula Booklet ch. 9** is the authoritative internal reference and is what this brief quotes. **Flagged as uncertain.**
7. **The chapter-8 official solution's intermediate expression is mangled.** It prints the spring-compression discriminant in a form that has lost the \(k\) ("\(m^2g^2 + 2mgh\)"); the reconstruction \(m^2g^2 + 2kmgh\) is the one that reproduces the printed answer \(d = 0.12\ \mathrm m\) (0.1161 m with \(g=9.81\)). The two forms differ by 8 %, so this is worth a second look against the rendered page.
8. **The secondary booklet's physical-pendulum symbols** (\(I_T\), \(L_C\), \(m_T\)) survive extraction only as fragments; they have been rewritten here with the standard \(I\), \(d\), \(m\). The *structure* of the derivation is faithful, but the original symbols should be restored on the website.
9. **The chapter-8 sheet uses \(R\) for the string length in Problem 7 and \(L\) in Problem 8.** Both conventions are kept as printed; do not "harmonise" them silently in the exercise index.
10. **Lecture 13 (exam prep, 01/12/2026) and `E26__13` (repetition) are figure-based recaps** with no extractable oscillator text, so any harmonic-motion coverage in them is **unverified**.
11. **The exercise index is representative, not exhaustive.** There is no dedicated SHM exercise sheet: the entries are the spring/pendulum items of the chapter-8 energy sheet, the Lecture-7 notebook experiments and the exam items. If the orchestrator later transcribes the handwritten weekly problem sets (§3.6 of `CURRICULUM.md`), more items may appear.
12. **The source notebook path has been confirmed** by listing `content/SimulatingMotion/`, which contains `Lecture7_Eq of Motion_after.pdf`, `Simulation notebook.ipynb`, `Simulation Problems.ipynb` and `Simulation Problems Solutions.ipynb`. The sanitised dump `content_SimulatingMotion_Simulation_notebook_ipynb.txt` corresponds to **`content/SimulatingMotion/Simulation notebook.ipynb`**, and the entries L7-NUM-1…5 in §9 are taken from it.
13. **2019 Q9 assumes a perfectly inelastic, purely horizontal impact** (the child sticks to the bob, no vertical impulse). The exam wording ("jumps on the ball") supports this; if the child pushes off, the result changes. The 21° answer depends on this reading.
14. **Exam question counts** in §11.2 are *numbered question labels* extracted from the text files; several papers use continuation numbering (2019 runs to label 19 for 15 stems) and the December-2024 paper runs to label 26, so "questions touching this topic" (12) should be read against the label counts, not against the per-paper item counts (14–26 across the eight graded sittings).
15. **The value of \(g\).** This brief uses **9.81 m/s²** by default. The chapter-8 official solutions and the December-2024 exam use **9.82 m/s²**. Every quoted numerical answer was recomputed with the source's own value where one is printed, and the two agree to the printed precision.
16. **The lecture attribution of the "Simulation Problems" notebooks is inferred.** They sit in the same `content/SimulatingMotion/` folder as the Lecture-7 slides and the Lecture-7 notebook, and their Problem 3 (Lennard-Jones) is a direct harmonic-motion exercise, but neither file names a lecture inside it; the Earth-tunnel and air-resistance problems in the same files belong to other parts of the simulation topic. If a lecture association is needed on the website, write *"simulation exercise notebook (Problems for the simulation topic)"* rather than naming a lecture. **Flagged as uncertain.**
