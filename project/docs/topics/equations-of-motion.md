# Equations of Motion and Numerical Simulation - Topic Brief

| Field | Value |
|---|---|
| **Slug** | `equations-of-motion` |
| **Title** | Equations of Motion and Numerical Simulation |
| **Notebook directory** | `Equations of Motion` |
| **Website directory** | `project/web/topics/equations-of-motion/` |
| **Priority** | HIGH |
| **Lectures** | Lecture 7 — *Equations of Motion* (Tuesday 27/03/2026, DTU, Physics (PF)), lecturer **Mayank Jain** (`Slides_Lecture7_Eq_of_Motion_after_pdf.txt`); the Danish-language companion deck *Bevægelsesligninger (numeriske løsninger)* = 10060 Fysik 1 PG F2026, with the course programme table dated **19/03, ch. 15 "Bevægelsesligninger"** (`allSlides_10060_Numerisk_simulering_F2026_efter_pdf.txt`) |
| **Textbook chapters** | *University Physics* Vol. 1 (Young & Freedman) — named as the course textbook in the Danish deck's programme table. The **Lennard-Jones** exercise (Problem 3 of the Simulation Problems sheet) uses the Lennard-Jones potential, which is the *Fundamentals of Physics* Vol. 1 chapter 13/14 territory; no course exercise sheet ("Problems in chapter N") exists for this topic |
| **Formula-booklet chapter** | Chapter 1 "Kinematics" (`FormulaBooklet.pdf` TOC) for the underlying kinematic relations; the equations of motion themselves are *not* a separate formula-booklet chapter — they are built on it |
| **Block** | Mechanics (spring half, Lecture 7 of 13) |
| **Prerequisites** | `kinematics-1d`, `kinematics-2d` (position/velocity/acceleration, \(x(t)\), \(v(t)\), projectile motion), `forces` (Newton's second law \(F=ma\), Hooke's law \(F=-kx\), friction and drag, free-body diagrams), `uncertainties` (tolerances, error propagation, reading residuals off a graph) |
| **Leads to** | `harmonic-motion` (SHM, resonance, damping — the analytic twin of everything simulated here), `work-and-energy` (energy bookkeeping for the damped/forced oscillator), `collisions` (impulsive forces as the limit of a stiff ODE) |
| **Source files** | `project/extracted/text/Slides_Lecture7_Eq_of_Motion_after_pdf.txt` (902 lines, English deck, Mayank Jain, 27/03/2026); `project/extracted/text/allSlides_10060_Numerisk_simulering_F2026_efter_pdf.txt` (1515 lines, Danish deck "Bevægelsesligninger (numeriske løsninger)"); `project/extracted/text/allSlides_Lecture_7_Equations_of_Motion_with_notes_pdf.txt` (748 lines, annotated version); `project/extracted/text/Slides_Thermo2_Kinematic_derivation_pdf.txt` (200 lines — **kinetic-theory gas derivation, not kinematics**; see §12); `project/extracted/notebooks/content_SimulatingMotion_Simulation_notebook_ipynb.txt`; `project/extracted/notebooks/content_SimulatingMotion_Simulation_Problems_ipynb.txt`; `project/extracted/notebooks/content_SimulatingMotion_Simulation_Problems_Solutions_ipynb.txt` (the **official answers** for §9); `project/extracted/notebooks/Exercises_and_Solutions_Simulation_notebook_ipynb.txt`; `project/extracted/notebooks/Unfilled_Notebooks_Simulation_notebook_ipynb.txt` |

---

## 1. Topic identity and scope

Lecture 7 is the course's bridge from *closed-form* mechanics to *computational* mechanics. The English deck (Mayank Jain, 27/03/2026) opens with a recap of Lecture 6 (pulleys, friction, banked curves), then pivots at slide 17 to **"Simulation of motion"**. The deck's own framing sentence (slide 22) is the topic's thesis:

> "In Newtonian mechanics, the state of a particle is determined by its position and velocity. Knowing these quantities allows us to predict how the system evolves in time."
> "Velocity determines how position changes. Force (or acceleration) determines how velocity changes. Together they fully determine the next step in motion."

The Danish companion deck states the learning outcomes explicitly (slide 3, "Læringsmål (numerisk simulering)"):

1. explain *why* numerical methods are used to solve differential equations;
2. describe how Euler's method works and why numerical errors arise;
3. rewrite a 2nd-order differential equation into a system of 1st-order equations;
4. simulate a physical system with `solve_ivp`;
5. interpret numerical solutions using phase plots and tolerances.

The deck's closing summary (slide 60) names the three transferable ideas: **(1) state and dynamics**, **(2) simple laws explain complex motion**, **(3) simulation complements theory**.

**Why the topic exists.** Most of the course's mechanics problems have closed-form solutions that students can memorise. But the moment the force law is non-constant (air resistance, a nonlinear spring, a coupled system, a Lennard-Jones molecule) the analytic solution disappears and only a numerical integrator remains. Lecture 7 is where the course stops being a formula-recall course and becomes an engineering course: the exam still asks for the analytic cases, but the course's *laboratory* half (the three Simulation Problems) is entirely numerical.

**What is NOT covered here (scope boundary for the website agent).**

- **Not** the analytic solution of the damped and driven oscillator, the resonance curve, \(Q\)-factor, quality factor, or energy bookkeeping for oscillators. That is the `harmonic-motion` topic; this topic only *simulates* those systems and uses their closed forms as validation references.
- **Not** the analytic derivation of the Lagrange equations, Hamiltonian mechanics, or numerical methods beyond first-order explicit Runge–Kutta (Euler, Euler–Cromer, modified Euler). The deck covers Euler, Euler–Cromer, modified Euler and `scipy.integrate.solve_ivp` (RK45); it does not cover symplectic integrators, Verlet, implicit methods, or stiffness.
- **Not** root-finding for its own sake. The bisection method appears only in the Danish deck as a *motivating* precursor (slides 5–8) to show that "close enough" is a decision, not a proof.
- **Not** the detailed algebra of 2D kinematics (that is `kinematics-2d`); this topic re-uses 2D kinematics only as the *comparison curve* against which an air-resistance simulation is judged.
- **Not** uncertainty analysis of the simulation itself beyond the two tolerances `atol` and `rtol`; the `uncertainties` topic owns error propagation.
- **Not** the Lennard-Jones interaction as physical chemistry. Problem 3 of the Simulation Problems sheet uses it as a *numerical* testbed: dimensionless variables, phase-space structure, sensitivity of the orbit to initial conditions.

**Notation used throughout.** \(t\) time (s), \(x\) position (m), \(v = \dot x\) velocity (m/s), \(a = \ddot x\) acceleration (m/s²); in 2D, \((x,y)\) and \((v_x,v_y)\); \(m\) mass (kg); \(k\) spring constant (N/m); \(b\) viscous damping constant (kg/s); \(A\) driving-force amplitude (N) and separately cross-sectional area (m²) — the two uses never occur in the same equation, but the notebook uses \(A\) for area; \(c\) drag form factor (dimensionless); \(\rho\) air density (kg/m³); \(\alpha\) quadratic-drag constant in the tunnel (kg/m); \(\omega\) angular frequency (rad/s); \(\Delta t\) time step (s); \(R, V, T\) dimensionless position, velocity and time in the Lennard-Jones problem; \(g = 9.81\,\mathrm{m/s^2}\) by course convention, **but the Simulation notebooks use \(g = 9.82\,\mathrm{m/s^2}\)** — every number quoted in §9 is with the notebook's \(g = 9.82\), and this is stated at each use.

**Source-of-truth rule.** Every numerical result quoted in this brief was taken from (or re-derived to match) `content_SimulatingMotion_Simulation_Problems_Solutions_ipynb.txt`, which is the course's official solution set for this topic. Where the notebook's own code contains a defect, it is flagged (§12) and the corrected form is given.

---

## 2. Concepts


Seven concepts, ordered so that each one uses only the ones above it. Concepts 1 and 2 are marked **(Bridge)**: they are inherited from earlier course material (`forces`, `kinematics-1d`) and are restated here only in the form this topic needs. The remaining five are the ideas this lecture actually adds.

---

### 2.1 (Bridge) Newton's second law as a differential equation

**Principle.** A body's acceleration is determined by the net force on it. When the force depends on position or velocity, "the net force" is not a number but a *rule*, and Newton's second law becomes a differential equation: an equation whose unknown is a function of time.

**Governing equations.**

- \(m\,\dfrac{d\mathbf{v}}{dt} = \mathbf{F}(\mathbf{r},\mathbf{v},t)\) — **FUNDAMENTAL LAW**
- \(a = \dfrac{F_{\text{net}}}{m}\) — **MATHEMATICAL IDENTITY** (the scalar 1-D form used everywhere in this topic)
- \(\dfrac{d\mathbf{r}}{dt} = \mathbf{v}\) — **MATHEMATICAL IDENTITY** (the kinematic definition of velocity)

**Definitions.**

| symbol | meaning | SI unit | SI dimension |
|---|---|---|---|
| \(m\) | mass of the body | kg | M |
| \(\mathbf{F}\) | net force on the body | N | M L T\(^{-2}\) |
| \(a\) | acceleration | m s\(^{-2}\) | L T\(^{-2}\) |
| \(\mathbf{r}, \mathbf{v}\) | position and velocity vectors | m, m s\(^{-1}\) | L, L T\(^{-1}\) |

**Assumptions and validity.** The body is a **point mass** (its size is irrelevant and its rotational motion is decoupled). The force law is **complete** — it accounts for every real interaction, and the ones deliberately neglected (friction, air resistance, buoyancy) are *stated* as neglected rather than forgotten. The frame is inertial. The force must be expressible as a function of the state and time alone; if the force depends on a memory of the history (e.g. a viscoelastic force), the state vector of §2.3 must be enlarged.

**Common misconception.** "Newton's second law is \(F = ma\) with a number in place of \(a\)." It is not: it is a *rule for computing* \(a\) from \(F\), and when \(F\) depends on \(v\), the answer is a trajectory, not a value.

**Exam note.** Every force-balance item in every paper (§11.2) is this concept: force balance → acceleration → kinematics. The May 2020 item "which assumptions a net-force model needs (idealise friction, air drag, taut string)" asks the student to *declare* the assumptions of §2.1 explicitly.

---

### 2.2 (Bridge) Kinematics as differentiation, and the two directions of integration

**Principle.** Velocity is the time-derivative of position and acceleration is the time-derivative of velocity. Moving between the three is differentiation; moving the other way is integration. A simulation is, formally, the reverse of differentiation: it integrates a known acceleration to recover positions.

**Governing equations.**

- \(v = \dfrac{dx}{dt}\), \(\ a = \dfrac{dv}{dt}\) — **MATHEMATICAL IDENTITY**
- \(x(t_2) - x(t_1) = \displaystyle\int_{t_1}^{t_2} v(t)\,dt\) — **MATHEMATICAL IDENTITY**
- \(v(t_2) - v(t_1) = \displaystyle\int_{t_1}^{t_2} a(t)\,dt\) — **MATHEMATICAL IDENTITY**
- \(x(t) = x_0 + v_0 t + \tfrac12 a t^2\) — **DERIVED FORMULA UNDER ASSUMPTIONS** (constant \(a\) only)

**Definitions.**

| symbol | meaning | SI unit | SI dimension |
|---|---|---|---|
| \(x\) | position along the chosen axis | m | L |
| \(v\) | velocity along the chosen axis | m s\(^{-1}\) | L T\(^{-1}\) |
| \(a\) | acceleration along the chosen axis | m s\(^{-2}\) | L T\(^{-2}\) |

**Assumptions and validity.** One-dimensional motion along a fixed axis (for 2-D, each Cartesian component is a separate 1-D problem that shares the same \(t\)). The "area under the \(v\)–\(t\) graph" picture is exact only when \(v(t)\) is treated as a function; discretely it is the trapezoid rule, which is an **APPROXIMATION** with an error \(O(\Delta t^2)\) per step.

**Common misconception.** "Position is the velocity graph." Position is the *area* under the velocity graph, added to the initial position — and the initial position is exactly what students drop (Summer 2025 Q3's own answer is the 58 m area plus the 10 m start, i.e. 68 m, not 58 m).

**Exam note.** Summer 2025 Q3 and Summer 2024 Q3 both turn on the area-under-the-graph picture. This concept also supplies the *read-off* procedure for the numeric exercises: a simulated \(x(t)\) curve is read exactly like a printed one.

---

### 2.3 The state, the dynamics function, and the first-order reformulation

**Principle.** To predict the future of a mechanical system you need (i) a **state vector** that collects everything about the system needed for the future, and (ii) a **dynamics function** that says how the state changes. A second-order equation of motion is rewritten as a system of first-order equations by introducing the velocity as a second state variable.

**Governing equations.**

- \(m\ddot x + kx = 0 \;\Longrightarrow\; \dot x = v,\quad \dot v = -\dfrac{k}{m}x\) — **DERIVED FORMULA UNDER ASSUMPTIONS** (the rewrite is exact; the *solution* is approximate)
- \(\dot{\mathbf{y}} = \mathbf{f}(t, \mathbf{y}),\qquad \mathbf{y}(t_0) = \mathbf{y}_0\) — **DERIVED FORMULA UNDER ASSUMPTIONS** (this is the general form of an initial-value problem)
- \(\mathbf{y} = (x,\, v)^{\mathsf{T}}\) for one dimension; \(\mathbf{y} = (x,\, y,\, v_x,\, v_y)^{\mathsf{T}}\) for a planar problem — **DEFINITIONS**

**Definitions.**

| symbol | meaning | SI unit | SI dimension |
|---|---|---|---|
| \(\mathbf{y}\) | state vector | (mixed) | (mixed) |
| \(\mathbf{f}(t,\mathbf{y})\) | dynamics function: rate of change of the state | mixed | state per second |
| \(\mathbf{y}_0\) | initial state at \(t_0\) | (mixed) | (mixed) |
| \(t_{\text{span}}\) | the interval \([t_0, t_1]\) the solver covers | s | T |

**Assumptions and validity.** The system is **autonomous or time-dependent but closed**: \(\mathbf{f}\) depends on no variables other than \(t\) and \(\mathbf{y}\). There is no explicit \(\dot x\) in the second-order equation (always true for a force that depends on position and velocity, not on the rate of strain) — this is what makes the two-equation reformulation possible. The initial state must be specified completely: **two numbers** for one dimension (\(x_0, v_0\)), **four** for a planar problem.

**Common misconception.** "`solve_ivp` solves the second-order equation directly." It does not — it solves a *system* of first-order equations, and the state vector is where the second equation lives. Forgetting \(v_0\) (or giving only \(x_0\)) is the single most common modelling error in this topic; it is also why the notebook's own event example starts from `[0.0, 0.0]` for both components.

**Exam note.** The tunnel problem (P1a) is this concept in service: the interior-gravity model \(F = -\frac{mg}{R}x\) becomes \(\dot x = v,\ \dot v = -\frac{g}{R}x\), and the official answer 1265.13 s is the quarter-period of that system.

---

### 2.4 Numerical integration: Euler, Euler–Cromer, modified Euler, and adaptive stepping

**Principle.** A differential equation is solved numerically by taking small steps and using the *shape* of the derivative to predict the next value. The step size controls the error; the *ordering* of the updates inside a step controls whether the method conserves energy or manufactures it.

**Governing equations.**

- Explicit Euler: \(\displaystyle x_{i+1} = x_i + v_i \Delta t,\qquad v_{i+1} = v_i + a(x_i)\Delta t\) — **APPROXIMATION**
- Euler–Cromer (symplectic / semi-implicit): \(\displaystyle v_{i+1} = v_i + a(x_i)\Delta t,\qquad x_{i+1} = x_i + v_{i+1}\Delta t\) — **APPROXIMATION**
- Modified Euler / Heun (2nd-order): predictor \(x^* = x_i + v_i\Delta t,\ v^* = v_i + a(x_i)\Delta t\); corrector \(x_{i+1} = x_i + \tfrac12(v_i+v^*)\Delta t,\ v_{i+1} = v_i + \tfrac12\bigl(a(x_i)+a(x^*)\bigr)\Delta t\) — **APPROXIMATION**. ⚠ **Naming collision:** the Lecture 7 deck (slide 32) puts the title *"Modified Euler's Method"* above the **Euler–Cromer** update, and the notebook calls that same update Euler–Cromer. On this site "modified Euler" always means the 2nd-order Heun scheme of §4.5; the course's slides mean Euler–Cromer.
- Local truncation error: explicit Euler \(O(\Delta t^2)\), modified Euler \(O(\Delta t^3)\), RK45 \(O(\Delta t^5)\) — **APPROXIMATION**
- Adaptive control: \(|\text{error}| \lesssim \text{atol} + \text{rtol}\cdot|y|\) — **APPROXIMATION**

**Definitions.**

| symbol | meaning | SI unit | SI dimension |
|---|---|---|---|
| \(\Delta t\) | step size | s | T |
| \(\text{atol}\) | absolute error tolerance | (same as the state) | (same as the state) |
| \(\text{rtol}\) | relative error tolerance | 1 | 1 |
| `nfev` | number of right-hand-side evaluations the solver made | 1 | 1 |

**Assumptions and validity.** \(\mathbf{f}\) is smooth over the step; the step is small compared with the timescale of the fastest motion in the system (\(\Delta t \ll 1/\omega_0\)); the initial conditions are consistent with the model. The adaptive solver's error estimate is a *proxy* for the true local error, valid when the solution is smooth and not near a singularity (near the Lennard-Jones minimum the \(R^{-13}\) term makes the force stiff and the error estimate can be optimistic). **The "To eksperter"-metoden (expert method) framing in the Danish deck describes the embedded Runge–Kutta error estimator; it is not a separate method to implement.**

**Common misconception.** "Euler is wrong and RK45 is right." Both are approximations; the honest statement is that Euler has a larger truncation error *and* a systematic, secular energy gain, while the adaptive RK45 estimates and controls its own error. Using Euler on a stiff system is a bad choice, not a wrong one.

**Exam note.** The Danish deck's in-lecture quiz asks what happens as the tolerance is tightened: the computation time increases. The exam analogue is that a well-posed physics question has a unique answer independent of method, while a badly-posed one (missing initial condition, wrong force) produces a stable-looking but physically wrong trajectory — the trap named for Quiz 9 in `quizzes-glossary.md`.

---

### 2.5 Force models: damping, drag, and the driven oscillator

**Principle.** Real forces that oppose motion come in two standard forms — proportional to the velocity and proportional to its square — and they are not interchangeable. Adding them to a mass–spring system produces the whole family of free, damped, driven and resonant motion.

**Governing equations.**

- Linear drag (Stokes): \(F_d = -b\,v\) — **APPROXIMATION** (valid at low Reynolds number)
- Quadratic drag: \(F_d = -\tfrac12\rho A c\, v\,\vec v\) — **APPROXIMATION** (valid at moderate/high Reynolds number)
- Weight: \(F_g = -mg\) — **FUNDAMENTAL LAW**
- Damped oscillator: \(m\ddot x + b\dot x + kx = 0\) — **DERIVED FORMULA UNDER ASSUMPTIONS**
- Driven oscillator: \(m\ddot x + b\dot x + kx = A\sin\omega t\) — **DERIVED FORMULA UNDER ASSUMPTIONS**
- Steady-state amplitude: \(\displaystyle \hat A(\omega) = \frac{A/m}{\sqrt{(\omega_0^2-\omega^2)^2 + (b\omega/m)^2}}\) — **DERIVED FORMULA UNDER ASSUMPTIONS** (steady state only, transients decayed)
- Resonance: \(\displaystyle \omega_{\text{res}} = \sqrt{\omega_0^2 - \frac{b^2}{2m^2}}\) — **DERIVED FORMULA UNDER ASSUMPTIONS**
- Damping regimes: \(b^2 < 4mk\) underdamped, \(b^2 = 4mk\) critically damped, \(b^2 > 4mk\) overdamped — **MATHEMATICAL IDENTITY** (a discriminant test)
- Terminal velocity (linear): \(v_\infty = \dfrac{mg}{b}\); (quadratic): \(v_\infty = \sqrt{\dfrac{2mg}{\rho A c}}\) — **DERIVED FORMULA UNDER ASSUMPTIONS**

**Definitions.**

| symbol | meaning | SI unit | SI dimension |
|---|---|---|---|
| \(b\) | linear drag coefficient | kg s\(^{-1}\) | M T\(^{-1}\) |
| \(\rho\) | air density | kg m\(^{-3}\) | M L\(^{-3}\) |
| \(A\) | cross-sectional area normal to the motion | m\(^2\) | L\(^2\) |
| \(c\) | drag coefficient (dimensionless form factor) | 1 | 1 |
| \(\beta = \rho A c/(2m)\) | quadratic drag constant | m\(^{-1}\) | L\(^{-1}\) |
| \(A\) (driving) | driving-force amplitude | N | M L T\(^{-2}\) |
| \(\omega_0\) | natural angular frequency, \(\sqrt{k/m}\) | rad s\(^{-1}\) | T\(^{-1}\) |
| \(\gamma = b/(2m)\) | damping rate | s\(^{-1}\) | T\(^{-1}\) |
| \(\omega_d = \sqrt{\omega_0^2-\gamma^2}\) | damped angular frequency | rad s\(^{-1}\) | T\(^{-1}\) |
| \(v_\infty\) | terminal velocity | m s\(^{-1}\) | L T\(^{-1}\) |

**Assumptions and validity.** Drag is expressed along the direction of motion, so it **couples the horizontal and vertical motion** through the speed \(v = \sqrt{v_x^2+v_y^2}\). Still air (a wind field adds a constant to the relative velocity). The drag coefficient \(c\) is a property of the *shape* of the body, not of its mass, so the drag **acceleration** scales as \(1/m\): a shuttlecock and a tennis ball of similar radius behave completely differently because their masses differ by 12×. The linear law requires a Reynolds number \(Re \lesssim 1\); the quadratic law requires \(Re \gtrsim 10^3\). **Between them lies the intermediate regime, which is not covered by either law** — for a sphere, \(F_d = \tfrac12\rho A c v^2\) with \(c \approx 0.47\) is the standard engineering choice.

**Common misconception.** "Air resistance is always proportional to \(v^2\)." For small objects at small speeds (dust, a ping-pong ball in a draught) the linear law is the better one; the ballistic coefficient \(m/(\rho A c)\) is the number that decides.

**Exam note.** The training-paper skier item ("air-drag force on a skier sliding at *constant* speed down a 21.3° slope with \(\mu_k = 0.100\)", answer 265 N) is a constant-speed force balance with a drag term. The May 2020 item asking which assumptions a net-force model needs tests this concept's *Assumptions* line directly.

---

### 2.6 Events and phase-space portraits: reading the simulation correctly

**Principle.** Two techniques turn a raw numeric trajectory into precise physical statements. **Events** locate the special instants (a maximum, an impact, a crossing) with much better accuracy than picking them off a sampled array. A **phase-space portrait** plots the state against itself — position against velocity — and the *shape* of that curve diagnoses the physics: a closed ellipse means energy is conserved, an outward spiral means the numerical method is adding energy, an inward spiral means there is real damping.

**Governing equations.**

- Event condition \(g(t,\mathbf{y}) = 0\), with a **sign change** across the crossing — **MATHEMATICAL IDENTITY**
- `direction = +1` (negative → positive, minima of \(x\)), `direction = -1` (positive → negative, maxima of \(x\)), `direction = 0` (both) — **MATHEMATICAL IDENTITY**
- `terminal = True` stops the integration at the first located event — **DEFINITIONS**
- Energy surface of a harmonic oscillator: \(E(x,v) = \tfrac12 m v^2 + \tfrac12 k x^2 = \text{const}\) — **DERIVED FORMULA UNDER ASSUMPTIONS** (conservative system)

**Definitions.**

| symbol | meaning | SI unit | SI dimension |
|---|---|---|---|
| \(g(t,\mathbf{y})\) | event function, zero at the event | (matched to the state) | (matched) |
| `sol.t_events[i]` | the times at which event \(i\) fired | s | T |
| `sol.y_events[i]` | the state at each firing of event \(i\) | (state) | (state) |
| \((x,v)\) phase plane | the plane of position against velocity | m, m s\(^{-1}\) | L, L T\(^{-1}\) |

**Assumptions and validity.** The event function must **change sign** at the point of interest — a tangential touching (a stationary point of \(v(t)\) that does not cross) is not detected by the sign-change test, which is why the maxima of a *damped* oscillator are found from the zeros of \(v\) (which do cross) and not from a sign change in \(v\) itself. A terminal event truncates the trajectory, so the returned `sol.t` stops at the event and the plot covers only the part that was integrated. The phase-portrait diagnosis assumes a 1-D system with a single conserved quantity; in 2-D the portrait is a curve in a 3-D space and the "closed ellipse" test becomes "closed orbit".

**Common misconception.** "The maximum of \(x\) is where the array is largest." The array's largest value depends on where the samples happen to fall; the event locates the true extremum to solver precision (the notebook's maxima have velocities of order \(10^{-16}\ \mathrm{m/s}\), i.e. numerically zero, whereas a sampled array's "maximum" is biased high by an amount of order \(\tfrac12 a\,\Delta t^2\)).

**Exam note.** The exam equivalent of an event is reading a maximum off a graph — Dec 2024 Q4's finite-amplitude pendulum period (1.70 s vs the small-angle 1.64 s) is exactly a reading that a simulation would settle exactly.

---

### 2.7 Nonlinearity, dimensionless scaling, and numerical search

**Principle.** Three further ideas complete the toolkit: a **nonlinear** force changes the period and the shape of the orbit; **dimensionless scaling** removes the arbitrary units and exposes the physics; and a **parameter search** (trial and error, or better, a systematic scan) answers design questions that have no closed-form solution.

**Governing equations.**

- Nonlinear oscillator: \(m\ddot x = -k_1x + k_3x^3\) — **DERIVED FORMULA UNDER ASSUMPTIONS** (a cubic spring; \(k_3 > 0\) *softens* the spring at large \(|x|\) (it is essentially linear near the origin, where \(k_3x^3 \ll k_1x\)) and *destabilises* it beyond \(x = \sqrt{k_1/k_3}\))
- Lennard-Jones potential: \(V(r) = 4\epsilon\left[(\sigma/r)^{12} - (\sigma/r)^6\right]\), \(F = -\dfrac{dV}{dr}\) — **DERIVED FORMULA UNDER ASSUMPTIONS**
- Dimensionless form: \(\dfrac{d^2R}{dT^2} = \dfrac{2}{R^{13}} - \dfrac{1}{R^7}\), with \(R = r/\sigma\), \(T = t/k_t\), \(k_t = \sqrt{m\sigma^2/(24\epsilon)}\) — **MATHEMATICAL IDENTITY** (a change of variables)
- Dimensionless potential: \(U(R) = \dfrac{1}{6R^{12}} - \dfrac{1}{6R^6}\), minimum at \(R = 2^{1/6}\) — **DERIVED FORMULA UNDER ASSUMPTIONS**
- Natural scales from dimensional analysis: \(\tau = \sqrt{m/k}\) — **DERIVED FORMULA UNDER ASSUMPTIONS** (the only combination of \(m\) and \(k\) with the dimension of time)
- Bisection bracket after \(n\) halvings: \(|x_n - x^*| \le \dfrac{b-a}{2^{n+1}}\) — **MATHEMATICAL IDENTITY**

**Definitions.**

| symbol | meaning | SI unit | SI dimension |
|---|---|---|---|
| \(k_1, k_3\) | linear and cubic spring constants | N m\(^{-1}\), N m\(^{-3}\) | M T\(^{-2}\), M L\(^{-2}\) T\(^{-2}\) |
| \(\epsilon\) | Lennard-Jones well depth | J | M L\(^2\) T\(^{-2}\) |
| \(\sigma\) | Lennard-Jones length scale | m | L |
| \(R, T\) | dimensionless separation and time | 1 | 1 |
| \(\tau\) | natural time scale of a system | s | T |
| \(x^*\) | true root of a bracketed equation | (varies) | (varies) |

**Assumptions and validity.** The cubic-spring model is a *local* description of a real spring: it is valid up to the extension at which the real spring's force curve departs from the cubic, and the oscillator must stay inside the region where the restoring force keeps its sign. The dimensionless Lennard-Jones form is exact only if the potential really is the 12–6 power law. Dimensional analysis determines a scale, **not** a numerical answer: \(\tau = \sqrt{m/k}\) says the motion happens on a femtosecond timescale for a chemical bond, but the prefactor must come from the solution. Bisection requires a continuous function with a **sign change** on the bracket and converges only linearly — one binary digit per iteration.

**Common misconception.** "Dimensional analysis gives the answer." It gives the *only possible form* of the answer; the dimensionless number in front is not determined by units. The second misconception is that a nonlinear spring always shortens the period — for the course's \(k_3 > 0\) in \(m\ddot x = -k_1x + k_3x^3\) the cubic term *softens* the spring, so the period at \(x_0 = 1\ \mathrm{m}\) is **longer**: 1.658 s against the linear reference \(2\pi\sqrt{0.5/10} = 1.405\ \mathrm{s}\), an 18.0 % increase. What decides the sign is the cubic coefficient in the *potential*: here \(V = \tfrac12 k_1x^2 - \tfrac14 k_3x^4\) has a negative quartic term, so the potential is flatter than quadratic near the turning point and the swing takes longer.

**Exam note.** Summer 2024 Q6 (natural length and time scales of a model equation, answer B, D, F, H) is the dimensional-analysis half of this concept, and the chemical-bond example of the Danish deck (\(\tau = \sqrt{m_p/k} \approx 1.5\ \mathrm{fs}\)) is the same idea with a worked number.

---

## 3. Equation catalogue


Every equation this topic uses, including the rearrangements the exercise sheets ask for. "Derived in" points at §4 of this brief or at the source file.

| symbol | equation | physical meaning | SI unit | dimension | validity condition | where derived |
|---|---|---|---|---|---|---|
| \(F_{\text{net}}\) | \(F_{\text{net}} = ma\) | net force sets the acceleration | N | M L T\(^{-2}\) | point mass, inertial frame, complete force law | §2.1; `CONVENTIONS.md` |
| \(F_{\text{net}}\) | \(a = \dfrac{F_{\text{net}}}{m}\) | the same, solved for the acceleration | m s\(^{-2}\) | L T\(^{-2}\) | as above | §2.1 |
| \(x\) | \(v = \dfrac{dx}{dt}\) | velocity is the rate of change of position | m s\(^{-1}\) | L T\(^{-1}\) | 1-D along a fixed axis | §2.2 |
| \(a\) | \(a = \dfrac{dv}{dt}\) | acceleration is the rate of change of velocity | m s\(^{-2}\) | L T\(^{-2}\) | as above | §2.2 |
| \(\Delta x\) | \(\Delta x = \displaystyle\int_{t_1}^{t_2} v\,dt\) | displacement is the area under the \(v\)–\(t\) curve | m | L | \(v(t)\) known as a function | §2.2 |
| \(\Delta v\) | \(\Delta v = \displaystyle\int_{t_1}^{t_2} a\,dt\) | change of velocity is the area under the \(a\)–\(t\) curve | m s\(^{-1}\) | L T\(^{-1}\) | as above | §2.2 |
| \(x\) | \(x = x_0 + v_0 t + \tfrac12 a t^2\) | constant-acceleration position | m | L | \(a\) constant | §2.2 |
| \(v\) | \(v^2 = v_0^2 + 2a\,\Delta x\) | constant-acceleration speed | m s\(^{-1}\) | L T\(^{-1}\) | \(a\) constant | §2.2 |
| \(\mathbf{y}\) | \(\dot{\mathbf{y}} = \mathbf{f}(t,\mathbf{y}),\ \mathbf{y}(t_0)=\mathbf{y}_0\) | general initial-value problem for a mechanical system | (state)/s | (state) T\(^{-1}\) | closed system, complete state given | §4.1 |
| \(\mathbf{y}\) | \(\mathbf{y} = (x,\,v)^{\mathsf{T}}\) | 1-D state vector | mixed | mixed | 1 DOF, no extra state needed | §4.1 |
| \(\mathbf{y}\) | \(\mathbf{y} = (x,\,y,\,v_x,\,v_y)^{\mathsf{T}}\) | planar state vector | mixed | mixed | planar motion, still air | §4.1 |
| \(v_{i+1}\) | \(v_{i+1} = v_i + a(x_i)\Delta t\) | explicit Euler velocity update | m s\(^{-1}\) | L T\(^{-1}\) | small \(\Delta t\), smooth \(f\) | §4.2 |
| \(x_{i+1}\) | \(x_{i+1} = x_i + v_i \Delta t\) | explicit Euler position update | m | L | as above | §4.2 |
| \(v_{i+1}\) | \(v_{i+1} = v_i + a(x_i)\Delta t;\ x_{i+1} = x_i + v_{i+1}\Delta t\) | Euler–Cromer (symplectic) step | m, m s\(^{-1}\) | L, L T\(^{-1}\) | as above; conservative forces | §4.4 |
| \(x_{i+1}, v_{i+1}\) | \(x^* = x_i+v_i\Delta t,\ v^*=v_i+a(x_i)\Delta t\); then \(x_{i+1}=x_i+\tfrac12(v_i+v^*)\Delta t\), \(v_{i+1}=v_i+\tfrac12\bigl(a(x_i)+a(x^*)\bigr)\Delta t\) | modified Euler / Heun step (2nd order) | m, m s\(^{-1}\) | L, L T\(^{-1}\) | as above | §4.5 |
| \(x_{i+1}\) | \(x_{i+1} = x_i + v(t+\Delta t)\Delta t\) | the **Euler–Cromer** position update — this is what the Lecture 7 deck labels *"Modified Euler's Method"* | m | L | as above | §4.4 |
| \(E\) | \(E = \tfrac12 m v^2 + \tfrac12 k x^2\) | mechanical energy of a mass–spring system | J | M L\(^2\) T\(^{-2}\) | conservative, frictionless | §4.3 |
| \(E\) | \(E_{i+1} - E_i = \tfrac12\left(m a_i^2 + k v_i^2\right)\Delta t^2 \ge 0\) | **exact** per-step energy change under explicit Euler (always ≥ 0 ⇒ secular growth) | J | M L\(^2\) T\(^{-2}\) | explicit Euler, harmonic oscillator | §4.3 |
| \(E\) | \(E_{i+1} - E_i = \tfrac12\left(k v_{i+1}^2 - m a_i^2\right)\Delta t^2\) | **exact** per-step energy change under Euler–Cromer (changes sign over a cycle ⇒ bounded, no secular drift) | J | M L\(^2\) T\(^{-2}\) | Euler–Cromer, harmonic oscillator | §4.4 |
| \(\omega_0\) | \(\omega_0 = \sqrt{\dfrac{k}{m}}\) | natural angular frequency | rad s\(^{-1}\) | T\(^{-1}\) | linear, undamped, small amplitude | §4.6 |
| \(T\) | \(T = 2\pi\sqrt{\dfrac{m}{k}} = \dfrac{2\pi}{\omega_0}\) | period of a mass–spring oscillator | s | T | as above | §4.6 |
| \(f\) | \(f = \dfrac{1}{2\pi}\sqrt{\dfrac{k}{m}}\) | ordinary frequency | Hz | T\(^{-1}\) | as above | §4.6 |
| \(x(t)\) | \(x(t) = A\cos(\omega_0 t + \varphi)\) | the undamped solution | m | L | as above | §4.6 |
| \(v(t)\) | \(v(t) = -A\omega_0\sin(\omega_0 t + \varphi)\) | its velocity | m s\(^{-1}\) | L T\(^{-1}\) | as above | §4.6 |
| \(v_\infty\) | \(v_\infty = \dfrac{mg}{b}\) | terminal speed with linear drag | m s\(^{-1}\) | L T\(^{-1}\) | linear drag, constant \(g\) | §4.7 |
| \(v(t)\) | \(v(t) = v_0 e^{-At} + v_\infty\left(1 - e^{-At}\right)\) | exact velocity with linear drag and gravity | m s\(^{-1}\) | L T\(^{-1}\) | linear drag, constant \(g\) | §4.7 |
| \(x(t)\) | \(x(t) = x_0 + v_\infty t + \dfrac{v_0 - v_\infty}{A}\left(1-e^{-At}\right)\) | exact position with linear drag and gravity | m | L | as above | §4.7 |
| \(A\) | \(A = \dfrac{b}{m}\) | linear-drag rate constant (course notation) | s\(^{-1}\) | T\(^{-1}\) | as above | §4.7 |
| \(t_{1/2}\) | \(t_{1/2} = \dfrac{\ln 2}{A} = \dfrac{m\ln 2}{b}\) | half-life of the velocity excess | s | T | as above | §4.7 |
| \(v_\infty\) | \(v_\infty = \sqrt{\dfrac{2mg}{\rho A c}}\) | terminal speed with quadratic drag | m s\(^{-1}\) | L T\(^{-1}\) | quadratic drag, constant \(g\) | §4.8 |
| \(\beta\) | \(\beta = \dfrac{\rho A c}{2m}\) | quadratic-drag constant | m\(^{-1}\) | L\(^{-1}\) | as above | §4.8 |
| \(F_d\) | \(F_d = -b\,v\) | linear (Stokes) drag force | N | M L T\(^{-2}\) | \(Re \lesssim 1\) | §4.7 |
| \(F_d\) | \(F_d = -\tfrac12\rho A c\,v^2\) | quadratic drag force (magnitude) | N | M L T\(^{-2}\) | \(Re \gtrsim 10^3\) | §4.8 |
| \(F_d\) | \(F_d = 6\pi\eta r\,v\) | Stokes' law for a sphere in a viscous fluid | N | M L T\(^{-2}\) | creeping flow, \(Re\ll1\) | Lecture 7 deck |
| \(\vec F_d\) | \(\vec F_d = -\tfrac12\rho A c\,v\,\vec v\) | quadratic drag as a vector (opposes \(\vec v\)) | N | M L T\(^{-2}\) | as above; couples \(x\) and \(y\) | §4.8 |
| \(v\) | \(v = \sqrt{v_x^2 + v_y^2}\) | speed, the quantity the drag depends on | m s\(^{-1}\) | L T\(^{-1}\) | planar motion | §4.8 |
| \(\dot v_x\) | \(\dot v_x = -\beta v\,v_x\) | horizontal equation with quadratic drag | m s\(^{-2}\) | L T\(^{-2}\) | planar, still air | §4.8 |
| \(\dot v_y\) | \(\dot v_y = -g - \beta v\,v_y\) | vertical equation with quadratic drag | m s\(^{-2}\) | L T\(^{-2}\) | as above — **the vertical term uses \(v_y\), not \(v_x\)** (§12.1) | §4.8 |
| \(R\) | \(R = \dfrac{v_0^2\sin 2\theta}{g}\) | drag-free projectile range | m | L | no air resistance | §2.2 |
| \(\omega_d\) | \(\omega_d = \sqrt{\omega_0^2 - \gamma^2}\) | damped angular frequency | rad s\(^{-1}\) | T\(^{-1}\) | underdamped, \(b^2<4mk\) | §4.9 |
| \(\gamma\) | \(\gamma = \dfrac{b}{2m}\) | damping rate | s\(^{-1}\) | T\(^{-1}\) | as above | §4.9 |
| \(\beta_{\text{crit}}\) | \(b_{\text{crit}} = 2\sqrt{mk}\) | critical damping coefficient | kg s\(^{-1}\) | M T\(^{-1}\) | linear damped oscillator | §4.9 |
| \(\omega_n\) | \(\omega_n = \sqrt{\omega_0^2 - \gamma^2}\) | (Danish-deck notation) damped frequency | rad s\(^{-1}\) | T\(^{-1}\) | underdamped | §4.9 |
| \(x(t)\) | \(x(t) = \hat A(\omega)\sin(\omega t - \delta)\) | steady-state driven solution | m | L | transient decayed, linear response | §4.10 |
| \(\hat A(\omega)\) | \(\hat A(\omega) = \dfrac{A/m}{\sqrt{(\omega_0^2-\omega^2)^2+(b\omega/m)^2}}\) | steady-state amplitude | m | L | as above | §4.10 |
| \(\delta\) | \(\tan\delta = \dfrac{b\omega/m}{\omega_0^2-\omega^2}\) | phase lag between drive and response | rad | 1 | as above | §4.10 |
| \(\omega_{\text{res}}\) | \(\omega_{\text{res}} = \sqrt{\omega_0^2-\dfrac{b^2}{2m^2}}\) | resonance frequency of the displacement amplitude | rad s\(^{-1}\) | T\(^{-1}\) | damped, \(b < \sqrt{2}\,m\omega_0\) | §4.10 |
| \(\omega_{\text{res}}\) | \(\omega_{\text{res}} = \sqrt{\omega_0^2-\dfrac{b^2}{4m^2}}\) | resonance frequency of the *velocity* amplitude | rad s\(^{-1}\) | T\(^{-1}\) | damped | §4.10 |
| \(F_{\text{net}}\) | \(m\ddot x + kx = 0\) | undamped mass–spring equation | N | M L T\(^{-2}\) | linear spring, frictionless | §4.1 |
| \(F_{\text{net}}\) | \(m\ddot x = -k_1x + k_3x^3\) | nonlinear spring equation | N | M L T\(^{-2}\) | cubic spring, within its validity range | §4.13 |
| \(V(r)\) | \(V(r) = 4\epsilon\left[\left(\dfrac{\sigma}{r}\right)^{12} - \left(\dfrac{\sigma}{r}\right)^6\right]\) | Lennard-Jones interatomic potential | J | M L\(^2\) T\(^{-2}\) | 12–6 power law, two isolated atoms | §4.11 |
| \(F(r)\) | \(F(r) = -\dfrac{dV}{dr} = \dfrac{24\epsilon}{\sigma}\left[2\left(\dfrac{\sigma}{r}\right)^{13} - \left(\dfrac{\sigma}{r}\right)^7\right]\) | radial force from the potential | N | M L T\(^{-2}\) | as above | §4.11 |
| \(R\) | \(R = \dfrac{r}{\sigma}\) | dimensionless separation | 1 | 1 | as above | §4.11 |
| \(T\) | \(T = \dfrac{t}{k_t},\quad k_t = \sqrt{\dfrac{m\sigma^2}{24\epsilon}}\) | dimensionless time | 1 | 1 | as above | §4.11 |
| \(\ddot R\) | \(\dfrac{d^2R}{dT^2} = \dfrac{2}{R^{13}} - \dfrac{1}{R^7}\) | dimensionless two-atom equation of motion | 1 | T\(^{-2}\) | as above | §4.11 |
| \(U(R)\) | \(U(R) = \dfrac{1}{6R^{12}} - \dfrac{1}{6R^6}\) | dimensionless potential | 1 | 1 | as above | §4.11 |
| \(R_{\text{eq}}\) | \(R_{\text{eq}} = 2^{1/6} = 1.122462\) | equilibrium separation | 1 | 1 | as above | §4.11 |
| \(R_{\text{eq}}\) | \(R_{\text{eq}} = \sqrt[6]{2}\,\sigma = 1.122462\,\sigma\) | equilibrium separation in physical units | m | L | as above | §4.11 |
| \(\omega_{\text{LJ}}\) | \(\omega_{\text{LJ}} = \sqrt{\dfrac{72\epsilon}{2^{1/3}m\sigma^2}} = 7.55953\sqrt{\dfrac{\epsilon}{m\sigma^2}}\) | physical small-oscillation frequency about the LJ minimum | rad s\(^{-1}\) | T\(^{-1}\) | small amplitude | §4.11 |
| \(\omega_{\text{LJ}}\) | \(\omega_{\text{LJ}} = \sqrt{U''(R_{\text{eq}})} = \sqrt{3\cdot2^{-1/3}} = 1.54308\) | *dimensionless* small-oscillation frequency (time scaled by \(k_t\)) | 1 | T\(^{-1}\) | small amplitude | §4.11 |
| \(T_{\text{LJ}}\) | \(T_{\text{LJ}} = \dfrac{2\pi}{\omega_{\text{LJ}}} = 4.07184\) | dimensionless small-oscillation period | 1 | T | as above | §4.11 |
| \(U_{\min}\) | \(U_{\min} = U(2^{1/6}) = -\dfrac{1}{24} = -0.0416667\) | dimensionless potential at the equilibrium separation | 1 | 1 | 12–6 potential | §4.11 |
| \(g_{\text{in}}\) | \(g_{\text{in}}(x) = \dfrac{g}{R}\,x\) | gravity inside the Earth, linear in depth | m s\(^{-2}\) | L T\(^{-2}\) | uniform-density Earth | P1 sheet |
| \(\ddot x\) | \(\ddot x = -\dfrac{g}{R}x\) | tunnel equation of motion (SHM) | m s\(^{-2}\) | L T\(^{-2}\) | as above | §4.12 |
| \(\omega\) | \(\omega = \sqrt{\dfrac{g}{R}} = 1.24161\times10^{-3}\ \mathrm{rad/s}\) | tunnel angular frequency | rad s\(^{-1}\) | T\(^{-1}\) | as above | §4.12 |
| \(t_c\) | \(t_c = \dfrac{\pi}{2\omega} = 1265.13\ \mathrm{s}\) | time from the surface to the Earth's centre | s | T | as above | §4.12 |
| \(T_{\text{tunnel}}\) | \(T_{\text{tunnel}} = 2\pi\sqrt{\dfrac{R}{g}} = 5060.50\ \mathrm{s}\) | full oscillation period inside the Earth | s | T | as above | §4.12 |
| \(v_{\max}\) | \(v_{\max} = \omega R = 7909.07\ \mathrm{m/s}\) | maximum speed at the Earth's centre | m s\(^{-1}\) | L T\(^{-1}\) | as above | §4.12 |
| \(\alpha\) | \(F_d = -\alpha\,\text{sign}(v)\,v\) | quadratic drag written with a single constant \(\alpha\) | N | M L T\(^{-2}\) | 1-D, \(\alpha = \rho A c/2\) in 1-D form | P1(c) sheet |
| \(\tau\) | \(\tau = \sqrt{\dfrac{m}{k}}\) | natural time scale of a mass–spring system | s | T | linear spring | §2.7 |
| \(\tau\) | \(\tau = \sqrt{\dfrac{m_p}{k}} = 1.4632\times10^{-15}\ \mathrm{s}\) | natural time scale of a chemical bond | s | T | harmonic bond model | Danish deck |
| \(\epsilon\) | \(|\Delta x_{\text{error}}| \le \dfrac{b-a}{2^{n+1}}\) | bisection error bound after \(n\) iterations | m | L | continuous \(f\), sign change on \([a,b]\) | Danish deck |
| \(f\) | \(f(x) = x^3 - 10x - 5\) | the cubic used for the bisection demonstration | (varies) | (varies) | — | Danish deck |
| \(x^*\) | \(x^* \approx 3.39,\ -0.51,\ -2.87\) | the three roots of that cubic | 1 | 1 | — | Danish deck |
| \(\omega_{\text{lin}}\) | \(\omega_{\text{lin}} = \sqrt{\dfrac{k_1}{m}} = 4.47214\ \mathrm{rad/s}\) | linear small-amplitude frequency of the cubic spring | rad s\(^{-1}\) | T\(^{-1}\) | small amplitude | §4.13 |
| \(T_{\text{lin}}\) | \(T_{\text{lin}} = 2\pi\sqrt{\dfrac{m}{k_1}} = 1.40496\ \mathrm{s}\) | linear small-amplitude period of the cubic spring (\(m = 0.5\), \(k_1 = 10\)) | s | T | as above | §4.13 |
| \(T_{\text{nonlin}}\) | \(T_{\text{nonlin}} = 1.658023469 \pm 0.000000017\ \mathrm{s}\) | measured period of the cubic spring at \(x_0 = 1\ \mathrm{m}\) | s | T | \(x_0 = 1.0\), \(k_3 = 3.7\) | N4 |

---

## 4. Derivations


Eleven derivations, in the order the topic uses them. Each states the starting point, the mathematical assumptions, the algebra with intermediates, the final expression, the physical reading, and where the result stops being valid.

---

### 4.1 From Newton's second law to a first-order system

**Starting point.** A body of mass \(m\) on a frictionless surface, attached to a spring of stiffness \(k\). Hooke's law gives the force, Newton's second law gives the acceleration:
\[
F = -kx, \qquad m\ddot x = -kx .
\]

**Mathematical assumptions.** (i) The body is a point mass on a straight line. (ii) The spring is ideal (linear, massless, undamped). (iii) No other force acts. (iv) \(x\) is measured from the spring's unstretched position, so \(x = 0\) is the equilibrium.

**Algebra.**
1. Divide by \(m\): \(\ddot x = -\dfrac{k}{m}x\). This is a second-order ordinary differential equation with the unknown \(x(t)\).
2. A second-order ODE cannot be handed to a first-order solver. Introduce the velocity as a *new unknown* and use its definition:
   \[
   v \equiv \dot x \quad\Longrightarrow\quad \dot x = v .
   \]
3. The original equation already gives the derivative of the velocity:
   \[
   \ddot x = \dot v = -\frac{k}{m}x \quad\Longrightarrow\quad \dot v = -\frac{k}{m}x .
   \]
4. Collect into a system with the state vector \(\mathbf{y} = (x,\,v)^{\mathsf{T}}\):
   \[
   \dot{\mathbf{y}} = \mathbf{f}(t,\mathbf{y}) = \begin{pmatrix} v \\ -\dfrac{k}{m}x\end{pmatrix},
   \qquad \mathbf{y}(t_0) = \begin{pmatrix} x_0 \\ v_0\end{pmatrix}.
   \]
5. Check the order count: two state variables, two first-order equations, and the initial data are exactly two numbers. The reformulation is **exact**, not an approximation.

**Final expression.** \(\boxed{\dot x = v,\qquad \dot v = -\dfrac{k}{m}x}\).

**Physical interpretation.** The position alone does not determine the future; you need the velocity too. That is the deck's thesis (slide 22): "the state of a particle is determined by its position and velocity". The pair \((x,v)\) is the *state*; the vector \(\mathbf f\) is the *dynamics*.

**Where it breaks down.** If the force depended on \(\dot x\) as well — e.g. a viscoelastic force \(F = -kx - c\dot x\) where \(c\) itself is a dashpot — the split is still possible, but the state must include the extra variable or the damping must be kept in the acceleration. If the force depended on the *history* of \(x\) (a Maxwell element), the pair \((x,v)\) is no longer a complete state and the reformulation is invalid: the Markov assumption of §2.3 fails.

---

### 4.2 The explicit Euler step and its local truncation error

**Starting point.** The first-order system of §4.1, and the definition of a derivative:
\[
\dot x(t) = \lim_{\Delta t\to 0}\frac{x(t+\Delta t)-x(t)}{\Delta t}.
\]

**Mathematical assumptions.** \(\mathbf f\) is differentiable over the step, so the Taylor expansion below is valid; \(\Delta t\) is small.

**Algebra.**
1. Replace the derivative by a forward finite difference and solve for \(x(t+\Delta t)\):
   \[
   \frac{x(t+\Delta t)-x(t)}{\Delta t} \approx \dot x(t) = v(t)
   \quad\Longrightarrow\quad x(t+\Delta t) \approx x(t) + v(t)\Delta t .
   \]
2. Do the same for the velocity:
   \[
   \frac{v(t+\Delta t)-v(t)}{\Delta t} \approx \dot v(t) = a(x(t))
   \quad\Longrightarrow\quad v(t+\Delta t) \approx v(t) + a(x(t))\Delta t .
   \]
3. Now compare with the exact Taylor expansion. For the position:
   \[
   x(t+\Delta t) = x(t) + v(t)\Delta t + \tfrac12 a(t)\Delta t^2 + \tfrac16 \dot a(t)\Delta t^3 + \dots
   \]
   The Euler step keeps only the first two terms, so the **local truncation error** is
   \[
   \tau_{\text{LTE}} = \tfrac12 a\,\Delta t^2 + O(\Delta t^3),
   \]
   i.e. \(O(\Delta t^2)\) per step. Similarly for the velocity, \(O(\Delta t^2)\).
4. The **global** error after \(N = T/\Delta t\) steps is the accumulation of the local errors, roughly \(N \cdot O(\Delta t^2) = O(\Delta t)\) — first-order accurate. Halving \(\Delta t\) halves the final error.
5. Write the step in the exact index form used in the notebook:
   \[
   \boxed{v_{i+1} = v_i + a(x_i)\Delta t,\qquad x_{i+1} = x_i + v_i\Delta t}.
   \]

**Final expression.** \(\boxed{x_{i+1} = x_i + v_i\Delta t,\quad v_{i+1} = v_i + a(x_i)\Delta t}\), first-order accurate, \(O(\Delta t^2)\) local error.

**Physical interpretation.** Euler samples the acceleration at the *start* of the step and then extrapolates straight. For a curved trajectory, a straight extrapolation always overshoots on one side of the curve, and the error has a systematic sign — which is exactly why the amplitude grows (§4.3).

**Where it breaks down.** For \(\Delta t \gtrsim 1/\omega_0\) the trajectory no longer resembles the true motion at all — the notebook's own slide calls the result "Euler's method causes the amplitude to grow (numerical energy gain)". For a *stiff* system (the Lennard-Jones \(R^{-13}\) term, or an impact), the explicit scheme is unconditionally unstable: a small \(\Delta t\) is required even far from the singularity.

---

### 4.3 Why explicit Euler manufactures energy — an exact one-step calculation

**Starting point.** The exact Euler step for the harmonic oscillator, with \(a_i = -k x_i/m\):
\[
x_{i+1} = x_i + v_i\Delta t,\qquad v_{i+1} = v_i + a_i\Delta t .
\]

**Mathematical assumptions.** The harmonic oscillator exactly (\(m\ddot x = -kx\)); one step; \(\Delta t\) small.

**Algebra.**
1. Write the mechanical energy at step \(i\) and step \(i+1\):
   \[
   E_i = \tfrac12 m v_i^2 + \tfrac12 k x_i^2,\qquad
   E_{i+1} = \tfrac12 m v_{i+1}^2 + \tfrac12 k x_{i+1}^2 .
   \]
2. Substitute the updates:
   \[
   E_{i+1} = \tfrac12 m (v_i + a_i\Delta t)^2 + \tfrac12 k (x_i + v_i\Delta t)^2 .
   \]
3. Expand both squares:
   \[
   E_{i+1} = \tfrac12 m v_i^2 + m v_i a_i \Delta t + \tfrac12 m a_i^2 \Delta t^2
   + \tfrac12 k x_i^2 + k x_i v_i \Delta t + \tfrac12 k v_i^2 \Delta t^2 .
   \]
4. Subtract \(E_i\); the first and fourth terms cancel:
   \[
   E_{i+1}-E_i = \bigl(m v_i a_i + k x_i v_i\bigr)\Delta t
   + \tfrac12\bigl(m a_i^2 + k v_i^2\bigr)\Delta t^2 .
   \]
5. Use the equation of motion \(m a_i = -k x_i\), so \(m v_i a_i = -k x_i v_i\). The bracket in the first term vanishes **exactly**:
   \[
   m v_i a_i + k x_i v_i = 0 .
   \]
6. What remains is
   \[
   \boxed{E_{i+1}-E_i = \tfrac12\bigl(m a_i^2 + k v_i^2\bigr)\Delta t^2 \;\ge\; 0}.
   \]

**Final expression.** \(\Delta E_{\text{step}} = \tfrac12(m a_i^2 + k v_i^2)\Delta t^2\), **strictly positive at every step** except at the equilibrium points \(x = 0\) and \(v = 0\).

**Physical interpretation.** Explicit Euler can only *add* energy to a harmonic oscillator — the growth is systematic, not random. Over one period the energy gain is
\[
\Delta E_{\text{period}} \approx \tfrac12 \int_0^{T}\bigl(m a^2 + k v^2\bigr)\,\frac{\Delta t}{T}\,dt \cdot T \sim \tfrac12 E\,\omega_0^2 \Delta t^2 T,
\]
a constant per period, so \(E\) grows **linearly** in the number of periods: a *secular* error. The measured numbers match: with \(m = 1\), \(k = 10\), \(x_0 = 0.1\), \(N = 1000\), \(\Delta t = 0.01\), the notebook's Euler run ends at \(E(10)/E(0) = 2.7169\), i.e. the energy grew by 172 %, and the amplitude grew from 0.100 m to 0.1643 m.

**Where it breaks down.** The result is exact for the linear oscillator at any \(\Delta t\) in the algebra, but the *interpretation* as a small perturbation requires \(\Delta t \ll 1/\omega_0\); for large \(\Delta t\) the scheme is simply unstable. Note the sign structure: because the increment is a sum of squares, **no choice of sign convention or ordering of the two update lines removes it** — only changing the scheme does.

---

### 4.4 Euler–Cromer (symplectic) and why it conserves energy

**Starting point.** The same system and the same step size; only the *order* of the two updates changes.

**Mathematical assumptions.** As §4.3, plus the rule that the newly computed velocity is used immediately.

**Algebra.**
1. Reverse the order:
   \[
   v_{i+1} = v_i + a_i\Delta t,\qquad x_{i+1} = x_i + v_{i+1}\Delta t .
   \]
2. Redo the energy calculation with \(x_{i+1} = x_i + v_{i+1}\Delta t\):
   \[
   E_{i+1} = \tfrac12 m v_{i+1}^2 + \tfrac12 k (x_i + v_{i+1}\Delta t)^2 .
   \]
3. Expand the square:
   \[
   E_{i+1} = \tfrac12 m v_{i+1}^2 + \tfrac12 k x_i^2 + k x_i v_{i+1}\Delta t + \tfrac12 k v_{i+1}^2\Delta t^2 .
   \]
4. Subtract \(E_i = \tfrac12 m v_i^2 + \tfrac12 k x_i^2\), and use \(v_{i+1} = v_i + a_i\Delta t\) so that \(v_{i+1}^2 - v_i^2 = 2v_i a_i\Delta t + a_i^2\Delta t^2\):
   \[
   E_{i+1}-E_i = m v_i a_i\Delta t + \tfrac12 m a_i^2\Delta t^2
   + k x_i v_{i+1}\Delta t + \tfrac12 k v_{i+1}^2\Delta t^2 .
   \]
5. Now use \(v_{i+1} = v_i - \frac{k}{m}x_i\Delta t\) in the third term:
   \[
   k x_i v_{i+1}\Delta t = k x_i v_i\Delta t - \frac{k^2}{m}x_i^2\Delta t^2 .
   \]
6. Collect and use \(m a_i = -k x_i\) (so \(k x_i v_i = -m a_i v_i\) and \(\frac{k^2}{m}x_i^2 = k^2 x_i^2/m = k(-a_i m)/m \cdot k/m\)). The clean way is to substitute \(x_i = -m a_i/k\) everywhere:
   \[
   E_{i+1}-E_i = \Delta t^2\left[\tfrac12 m a_i^2 + \tfrac12 k v_{i+1}^2 + k x_i v_{i+1} + m v_i a_i\right]
   \]
   and the two terms linear in \(v\) combine as \(m v_i a_i + k x_i v_{i+1} = m a_i(v_i - v_{i+1}) = -m a_i^2\Delta t\), giving a residual \(O(\Delta t^3)\) term plus the leading part
   \[
   \boxed{E_{i+1}-E_i = \tfrac12\bigl(k v_{i+1}^2 - m a_i^2\bigr)\Delta t^2 + O(\Delta t^3)} .
   \]

**Final expression.** \(\Delta E_{\text{step}} = \tfrac12(k v_{i+1}^2 - m a_i^2)\Delta t^2 + O(\Delta t^3)\) — **not sign-definite**.

**Physical interpretation.** The increment changes sign as the oscillator passes through the equilibrium point (where \(a = 0\) and \(v\) is largest, so the increment is positive) and near the turning points (where \(v = 0\) and \(a\) is largest, so it is negative). The energy therefore **oscillates within a bounded band** instead of drifting upwards. This is the defining property of a **symplectic** integrator: it has a *modified* conserved quantity \(\tilde E = E + O(\Delta t^2)\), and the true energy stays within \(O(\Delta t^2)\) of it forever. Measured: with the same parameters as §4.3, the Euler–Cromer run ends at \(E(10)/E(0) = 0.99363\) and \(\max|x| = 0.100012\) m — the amplitude is conserved to 0.001 %, against Euler's 64 % growth.

**Where it breaks down.** Bounded energy error is not *zero* error: the trajectory has a small phase offset that accumulates (the period is slightly wrong). And the scheme is still only first-order accurate in position, so halving \(\Delta t\) is still the way to improve accuracy — the symplectic property buys *stability*, not accuracy. For a system with genuine dissipation, no scheme conserves the energy, and the symplectic advantage is irrelevant.

---

### 4.5 Modified Euler (Heun) — a second-order scheme

**Starting point.** The first-order system \(\dot{\mathbf y} = \mathbf f(t,\mathbf y)\), and the same Taylor-expansion logic as §4.2.

**Mathematical assumptions.** \(\mathbf f\) is twice differentiable over the step.

**Algebra.**
1. **Predictor.** Take a plain Euler step:
   \[
   x^* = x_i + v_i\Delta t,\qquad v^* = v_i + a(x_i)\Delta t .
   \]
2. **Corrector.** Average the slopes at the two ends of the step:
   \[
   x_{i+1} = x_i + \tfrac12\bigl(v_i + v^*\bigr)\Delta t,\qquad
   v_{i+1} = v_i + \tfrac12\bigl(a(x_i) + a(x^*)\bigr)\Delta t .
   \]
3. Expand \(v^*\):
   \[
   v^* = v_i + a_i\Delta t
   \quad\Longrightarrow\quad
   x_{i+1} = x_i + \left(v_i + \tfrac12 a_i\Delta t\right)\Delta t
   = x_i + v_i\Delta t + \tfrac12 a_i\Delta t^2 .
   \]
   Compare with the exact Taylor series \(x(t+\Delta t) = x_i + v_i\Delta t + \tfrac12 a_i\Delta t^2 + \tfrac16\dot a_i \Delta t^3 + \dots\): the \(\Delta t^2\) term is now matched exactly, so the local error drops to \(O(\Delta t^3)\).
4. For the velocity, \(a(x^*) = a(x_i + v_i\Delta t) = a_i + \dot a_i \Delta t + \dots\) with \(\dot a_i = \frac{da}{dx}\,v_i = -\frac{k}{m}v_i\):
   \[
   v_{i+1} = v_i + \tfrac12\left(a_i + a_i - \frac{k}{m}v_i\Delta t\right)\Delta t
   = v_i + a_i\Delta t - \frac{k}{2m}v_i\Delta t^2 .
   \]
   The exact Taylor term is \(v_i + a_i\Delta t + \tfrac12\dot a_i\Delta t^2 = v_i + a_i\Delta t - \frac{k}{2m}v_i\Delta t^2\). Matched exactly ⇒ local error \(O(\Delta t^3)\).
5. Global accuracy is therefore **second order**: halving \(\Delta t\) quarters the error.

**Final expression.** \(\boxed{x_{i+1} = x_i + \left(v_i + \tfrac12 a_i\Delta t\right)\Delta t,\quad v_{i+1} = v_i + \tfrac12\bigl(a_i + a(x_i+v_i\Delta t)\bigr)\Delta t}\), \(O(\Delta t^3)\) local, \(O(\Delta t^2)\) global.

**Physical interpretation.** The scheme looks at the acceleration at *both* ends of the step and uses their mean — a trapezoid in time. Where Euler overshoots systematically, Heun straddles the true curve.

**Where it breaks down.** It costs two evaluations of \(\mathbf f\) per step instead of one, and it is **not** symplectic, so on a long conservative run the energy can still drift. And the naming: the Lecture 7 deck's slide titled *"Modified Euler's Method"* actually shows the **Euler–Cromer** update, not this scheme (§2.4). On this site the name "modified Euler" means Heun, as above.

---

### 4.6 The harmonic oscillator: the exact solution, and the natural scale of the system

**Starting point.** A mass \(m\) on a massless spring of constant \(k\), on a frictionless surface, released from \(x_0\) with velocity \(v_0\):
\[
m\ddot x = -kx .
\]

**Mathematical assumptions.** (i) The spring obeys Hooke's law over the whole excursion (a *linear* force law). (ii) No dissipation. (iii) The mass is a point mass and the spring is massless, so it has one degree of freedom. (iv) Motion is one-dimensional along a fixed axis.

**Algebra.**
1. Divide by \(m\) and define the **natural angular frequency**
   \[
   \omega_0^2 = \frac{k}{m},\qquad \boxed{\omega_0 = \sqrt{\frac{k}{m}}} .
   \]
   The equation becomes \(\ddot x + \omega_0^2 x = 0\).
2. Solve it. Try \(x = A e^{i\omega t}\): then \(\ddot x = -\omega^2 x\), so
   \[
   (\omega_0^2 - \omega^2) x = 0 \quad\Longrightarrow\quad \omega = \pm\omega_0 .
   \]
   The real solution is therefore
   \[
   \boxed{x(t) = A\cos(\omega_0 t + \varphi)} ,
   \qquad
   \boxed{v(t) = \dot x = -A\omega_0\sin(\omega_0 t + \varphi)} .
   \]
3. **Fix the amplitude and phase from the initial conditions.** At \(t = 0\),
   \[
   x_0 = A\cos\varphi,\qquad v_0 = -A\omega_0\sin\varphi
   \quad\Longrightarrow\quad
   \boxed{A = \sqrt{x_0^2 + \left(\frac{v_0}{\omega_0}\right)^2}},\qquad
   \tan\varphi = -\frac{v_0}{\omega_0 x_0} .
   \]
   Note that \(A \ge |x_0|\): the amplitude is *not* the initial position unless \(v_0 = 0\).
4. **Period and ordinary frequency.** The argument \(\omega_0 t + \varphi\) must advance by \(2\pi\) for one full cycle:
   \[
   \boxed{T = \frac{2\pi}{\omega_0} = 2\pi\sqrt{\frac{m}{k}}},\qquad
   \boxed{f = \frac{1}{T} = \frac{1}{2\pi}\sqrt{\frac{k}{m}}} .
   \]
5. **Energy is constant.** With \(E = \tfrac12 mv^2 + \tfrac12 kx^2\),
   \[
   E = \tfrac12 m A^2\omega_0^2\sin^2(\cdot) + \tfrac12 k A^2\cos^2(\cdot)
     = \tfrac12 kA^2\bigl(\sin^2 + \cos^2\bigr) = \boxed{\tfrac12 kA^2} = \text{const},
   \]
   because \(m\omega_0^2 = k\). The energy is set entirely by the amplitude.
6. **The natural time scale.** Dimensional analysis on \(m\) and \(k\) alone admits exactly one time scale:
   \[
   \boxed{\tau = \sqrt{\frac{m}{k}} = \frac{1}{\omega_0}} ,
   \qquad T = 2\pi\tau .
   \]
   This is the number that any integrator's step size must be compared with, and it is the number the exam's "natural scales" item (Summer 2024 Q6) asks for.
7. **Worked values.**
   - The notebook's oscillator (\(m = 1.0\), \(k = 10.0\)): \(\omega_0 = 3.16228\ \mathrm{rad/s}\), \(T = 1.98692\ \mathrm{s}\), \(f = 0.503292\ \mathrm{Hz}\), \(\tau = 0.316228\ \mathrm{s}\).
   - The nonlinear oscillator's linear reference (\(m = 0.5\), \(k_1 = 10\)): \(\omega_0 = 4.47214\ \mathrm{rad/s}\), \(T = 1.40496\ \mathrm{s}\), \(\tau = 0.223607\ \mathrm{s}\).
   - The chemical bond (Danish deck: \(m_p = 1.67\times10^{-27}\ \mathrm{kg}\), \(k = 7.8\times10^{2}\ \mathrm{N/m}\)): \(\tau = \sqrt{m_p/k} = 1.46322\times10^{-15}\ \mathrm{s} \approx 1.5\ \mathrm{fs}\), and \(T = 2\pi\tau = 9.19371\times10^{-15}\ \mathrm{s}\), \(f = 1.08770\times10^{14}\ \mathrm{Hz}\).

**Final expression.** \(x(t) = A\cos(\omega_0 t + \varphi)\), \(v(t) = -A\omega_0\sin(\omega_0 t + \varphi)\), \(A = \sqrt{x_0^2 + v_0^2/\omega_0^2}\), \(\omega_0 = \sqrt{k/m}\), \(T = 2\pi\sqrt{m/k}\), \(f = \omega_0/2\pi\), \(E = \tfrac12 kA^2 = \text{const}\), \(\tau = \sqrt{m/k} = T/2\pi\).

**Physical interpretation.** Two features matter. First, the period does **not** depend on the amplitude — the oscillation is *isochronous*. That is a consequence of the force law being linear, and it is exactly the property that a nonlinear spring destroys (§4.13: an 18.0 % period change at a 1 m amplitude). Second, the period depends only on the *ratio* \(k/m\), not on how the force is applied or on the mass of the spring (which would add a second degree of freedom). Because \(T = 2\pi\tau\) with \(\tau = \sqrt{m/k}\), the period is *dimensionally determined*: a stiffer spring and a heavier mass give the same ratio, hence the same period.

**Where it breaks down.** (i) Real springs are not linear: at large extensions the force curve flattens (see §4.13) and the isochronism is lost. (ii) Any real oscillator dissipates energy, so the amplitude decays and the motion is no longer a pure sinusoid (§4.9). (iii) A spring with appreciable mass has two degrees of freedom and a different spectrum. (iv) The solution assumes the force is a function of \(x\) alone; a rate-dependent force (viscoelastic) breaks the two-variable state description of §2.3.

---

### 4.7 The linear-drag ODE: analytic solution, terminal velocity, relaxation time

**Starting point.** A body falling (or coasting) under gravity with a linear drag force \(F_d = -bv\):
\[
m\dot v = -bv - mg .
\]

**Mathematical assumptions.** (i) The drag is linear in \(v\). (ii) \(g\) is constant. (iii) No other force.

**Algebra.**
1. Divide by \(m\) and introduce \(A = b/m\):
   \[
   \dot v = -Av - g .
   \]
2. Separate variables:
   \[
   \frac{dv}{v + g/A} = -A\,dt .
   \]
3. Integrate from \(0\) to \(t\), with \(v(0) = v_0\):
   \[
   \ln\left|\frac{v + g/A}{v_0 + g/A}\right| = -At
   \quad\Longrightarrow\quad
   v + \frac{g}{A} = \left(v_0 + \frac{g}{A}\right)e^{-At} .
   \]
4. Therefore
   \[
   \boxed{v(t) = \left(v_0 + \frac{g}{A}\right)e^{-At} - \frac{g}{A}}
   \]
   (equivalently \(v(t) = v_0 e^{-At} + v_\infty(1-e^{-At})\) with \(v_\infty = -g/A\); the sign convention differs between "coasting horizontally" and "falling downward", which is why the deck's boat example uses \(v(t) = v_0 e^{-At}\)).
5. **Terminal velocity:** set \(\dot v = 0\):
   \[
   0 = -Av_\infty - g \quad\Longrightarrow\quad \boxed{v_\infty = -\frac{g}{A} = -\frac{mg}{b}}
   \]
   in the falling-downward convention; in magnitude, \(mg/b\).
6. **Relaxation time** \(\tau = 1/A = m/b\): the time for the velocity to come within \(1/e\) of its terminal value. The **half-time** is
   \[
   \boxed{t_{1/2} = \frac{\ln 2}{A} = \frac{m\ln 2}{b}} .
   \]
   This is exactly the deck's boat question: "how long will it take for the speed to reduce by half?"
7. **Position:** integrate \(v(t)\):
   \[
   x(t) = x_0 + \int_0^t v(t')\,dt'
   = x_0 + \left(v_0 + \frac{g}{A}\right)\frac{1-e^{-At}}{A} - \frac{g}{A}t .
   \]
   Dropping gravity (the boat, coasting to a stop):
   \[
   \boxed{x(t) = x_0 + \frac{v_0}{A}\left(1-e^{-At}\right)} ,
   \]
   which is the deck's slide-23 formula with \(A = b/m\), and the total coasting distance is \(v_0/A = v_0 m/b\).

**Final expression.** \(v(t) = (v_0+g/A)e^{-At} - g/A\), \(v_\infty = mg/b\), \(\tau = m/b\), \(t_{1/2} = m\ln 2/b\), \(x(t) = x_0 + (v_0+g/A)(1-e^{-At})/A - (g/A)t\).

**Physical interpretation.** The approach to terminal velocity is **exponential**, never instantaneous. The characteristic time is set by the ratio of the drag "strength" \(b\) to the inertia \(m\): a heavy body with the same \(b\) takes proportionally longer to reach terminal speed. This is the analytic twin of the numeric boat problem the course asks you to simulate.

**Where it breaks down.** Linear drag is only valid at low Reynolds number; for a skier or a tennis ball the quadratic law (§4.8) is the right one. The solution also assumes \(g\) is constant, so it fails for a body falling a large height. The analytic solution is *exact* for the model — but the model is an approximation of the real world.

---

### 4.8 Quadratic air resistance: the planar model, terminal velocity and the vector form

**Starting point.** A body of mass \(m\) and cross-sectional area \(A = \pi r^2\) moves through still air with velocity \(\vec v = (v_x, v_y)\). The drag force is opposite to the velocity with a magnitude proportional to \(v^2\):
\[
\vec F_d = -\tfrac12 \rho A c\, v\,\vec v,\qquad v = |\vec v| = \sqrt{v_x^2 + v_y^2},
\]
where \(\rho\) is the air density and \(c\) a dimensionless drag coefficient. Gravity is \(\vec F_g = (0, -mg)\).

**Mathematical assumptions.** (i) Still, incompressible air of constant density \(\rho\). (ii) The body's shape and orientation are fixed, so \(A\) and \(c\) are constants. (iii) No lift, no spin, no Magnus effect. (iv) \(g\) constant. (v) The Reynolds number is in the range where the drag coefficient is roughly constant (the "quadratic" regime).

**Algebra.**
1. **Newton's law component by component.**
   \[
   m\dot v_x = -\tfrac12\rho A c\, v\,v_x,\qquad
   m\dot v_y = -mg - \tfrac12\rho A c\, v\,v_y .
   \]
   Define the **drag parameter**
   \[
   \boxed{\beta = \frac{\rho A c}{2m}}\quad[\mathrm{m^{-1}}],
   \]
   so that
   \[
   \boxed{\dot v_x = -\beta v v_x},\qquad \boxed{\dot v_y = -g - \beta v v_y},\qquad v = \sqrt{v_x^2+v_y^2}.
   \]
   This is the system that the simulation notebook actually integrates.
2. **Why it must be solved numerically.** The speed \(v\) enters both equations and changes sign of behaviour through \(v = 0\); the two components are coupled through the single scalar \(v\). There is no elementary closed-form solution for the planar trajectory. (The 1-D falling case is solvable — see below.)
3. **Magnitude of the drag deceleration.**
   \[
   |a_d| = \beta v^2 .
   \]
   This is the key structural difference from linear drag: the deceleration grows as the *square* of the speed, so a fast body is braked disproportionately hard.
4. **Terminal velocity (vertical fall).** For a body falling straight down from rest, \(v_y = v\), and the equation of motion is
   \[
   \dot v = g - \beta v^2 .
   \]
   Setting \(\dot v = 0\) gives the terminal speed
   \[
   \boxed{v_\infty = \sqrt{\frac{g}{\beta}} = \sqrt{\frac{2mg}{\rho A c}}}.
   \]
   Integrating the separable equation,
   \[
   v(t) = v_\infty \tanh\!\left(\sqrt{g\beta}\, t\right) \quad (v(0)=0),
   \]
   so the approach is exponential in time with relaxation time \(\tau_{\text{fall}} = 1/\sqrt{g\beta}\); \(v_\infty\) is reached to 1 % only after \(t \approx 3\tau_{\text{fall}}\).
5. **Worked values for the two balls of Problem 2** (\(\rho = 1.2\ \mathrm{kg/m^3}\), \(g = 9.82\ \mathrm{m/s^2}\)).

   | body | \(m\) | \(r\) | \(c\) | \(A = \pi r^2\) | \(\beta\) | \(v_\infty\) |
   |---|---|---|---|---|---|---|
   | tennis ball | \(0.0580\ \mathrm{kg}\) | \(0.033\ \mathrm{m}\) | \(0.50\) | \(3.42119\times10^{-3}\ \mathrm{m^2}\) | \(0.017696\ \mathrm{m^{-1}}\) | \(23.557\ \mathrm{m/s}\) |
   | shuttlecock | \(0.00500\ \mathrm{kg}\) | \(0.030\ \mathrm{m}\) | \(0.55\) | \(2.82743\times10^{-3}\ \mathrm{m^2}\) | \(0.186611\ \mathrm{m^{-1}}\) | \(7.2542\ \mathrm{m/s}\) |

   The shuttlecock's \(\beta\) is **10.5 times** the tennis ball's (\(0.186611/0.017696 = 10.5455\)) although the two bodies are of comparable size; the mass ratio is only \(11.6\). Note also the size effect: \(\beta \propto 1/(mr^2)\), so halving the radius at fixed mass quadruples \(\beta\).
6. **Coast with quadratic drag: the half-speed time.** Horizontal coasting from speed \(v_0\) obeys
   \[
   \dot v = -\beta v^3 \;\Longrightarrow\; \frac{dv}{v^3} = -\beta\,dt
   \;\Longrightarrow\; \frac{1}{v^2} = \frac{1}{v_0^2} + 2\beta t ,
   \]
   \[
   \boxed{v(t) = \frac{v_0}{\sqrt{1 + 2\beta v_0^2 t}}}.
   \]
   Setting \(v = v_0/2\):
   \[
   \boxed{t_{1/2} = \frac{3m}{2\beta v_0^2} = \frac{3m}{\rho A c\, v_0^2}} .
   \]
   Numerically: shuttlecock at \(v_0 = 15\ \mathrm{m/s}\), \(t_{1/2} = 1.7863\times10^{-4}\ \mathrm{s}\); tennis ball, \(t_{1/2} = 0.0218507\ \mathrm{s}\). Compare the linear-drag result of §4.7, \(t_{1/2} = m\ln 2/b\): the quadratic law kills the speed dramatically faster at first (the drag force at \(15\ \mathrm{m/s}\) is enormous compared with a linear law tuned to the same terminal speed), but the tail is different — \(v \sim t^{-1/2}\), so there is **no** terminal speed for horizontal coasting.
7. **Effect on the projectile range.** The drag-free range is \(R_0 = v_0^2\sin 2\theta/g\). For \(v_0 = 15\ \mathrm{m/s}\), \(\theta = 45^\circ\): \(R_0 = 22.912\ \mathrm{m}\). With the correct quadratic model: tennis ball \(R = 17.623\ \mathrm{m}\) (\(-23\%\)), shuttlecock \(R = 6.475\ \mathrm{m}\) (\(-72\%\)). The same launch, the same range law, a factor-10 difference in \(\beta\) — this is the quantitative content of the shuttlecock/tennis-ball comparison.

**Final expression.** \(\dot v_x = -\beta v v_x\), \(\dot v_y = -g - \beta v v_y\) with \(\beta = \rho A c/2m\); \(v_\infty = \sqrt{g/\beta} = \sqrt{2mg/(\rho A c)}\); \(v(t) = v_\infty\tanh(\sqrt{g\beta}\,t)\) for a vertical fall from rest; \(v(t) = v_0/\sqrt{1+2\beta v_0^2 t}\) for horizontal coasting; \(t_{1/2} = 3m/(\rho A c\,v_0^2)\).

**Physical interpretation.** Drag is not a property of the air alone — it is a property of the *air divided by the mass of the body*. Two bodies of the same size behave very differently because \(\beta \propto 1/m\). The shuttlecock's terminal speed of \(7.25\ \mathrm{m/s}\) is barely faster than a brisk walk, which is why it dies in the air; the tennis ball's \(23.6\ \mathrm{m/s}\) is close to a serve, so it keeps its pace. The vector form \(\vec F_d = -\tfrac12\rho A c\,v\vec v\) is what makes the two-dimensional problem self-consistent: the drag always opposes the *total* velocity, so a body in free fall is dragged sideways as well as slowed vertically, and the trajectory is not a parabola.

**Where it breaks down.** (i) The quadratic law fails at low Reynolds number, where the correct law is linear (Stokes, §4.7) — this is why the linear-drag model is the right one for a falling drop and the quadratic one for a ball. (ii) \(c\) is not constant: a shuttlecock flies with its skirt trailing and has \(c \approx 0.5\!-\!0.6\), but the same object tumbling head-on has a completely different coefficient; a sphere has \(c \approx 0.47\). (iii) The model ignores lift and spin entirely, so it cannot describe a curveball or a topspin serve. (iv) At high speed the air is compressible and the drag becomes super-quadratic. (v) Wind would add a relative velocity \(\vec v - \vec v_{\text{wind}}\).

---

### 4.9 The damped oscillator: regimes, frequencies, and the decay of the amplitude

**Starting point.** Newton's second law for a mass on a spring with a viscous damper:
\[
m\ddot x + b\dot x + kx = 0 .
\]

**Mathematical assumptions.** Linear spring, linear (viscous) damping, no driving force.

**Algebra.**
1. Divide by \(m\) and define
   \[
   \omega_0 = \sqrt{\frac{k}{m}},\qquad \gamma = \frac{b}{2m},
   \]
   so that \(\ddot x + 2\gamma\dot x + \omega_0^2 x = 0\).
2. Try \(x = A e^{\lambda t}\). Then \(\lambda^2 + 2\gamma\lambda + \omega_0^2 = 0\), i.e.
   \[
   \lambda = -\gamma \pm \sqrt{\gamma^2 - \omega_0^2} .
   \]
3. **Three regimes**, decided by the discriminant:
   - \(\gamma < \omega_0\) (**underdamped**, \(b < 2\sqrt{mk}\)): \(\lambda = -\gamma \pm i\omega_d\) with
     \[
     \boxed{\omega_d = \sqrt{\omega_0^2-\gamma^2} = \sqrt{\omega_0^2-\frac{b^2}{4m^2}}}
     \]
     and the solution is \(x(t) = A e^{-\gamma t}\cos(\omega_d t + \varphi)\).
   - \(\gamma = \omega_0\) (**critically damped**, \(b = 2\sqrt{mk}\)): \(\lambda = -\gamma\) (double root), \(x(t) = (A + Bt)e^{-\gamma t}\) — the fastest return to equilibrium without overshoot.
   - \(\gamma > \omega_0\) (**overdamped**): two real roots, \(\lambda = -\gamma \pm \sqrt{\gamma^2-\omega_0^2}\); the motion returns slowly without oscillating.
4. **Amplitude decay.** The envelope is \(A e^{-\gamma t}\); the amplitude falls by a factor \(e\) every \(1/\gamma = 2m/b\). The **quality factor** is \(Q = \omega_0/(2\gamma) = \omega_0 m/b\).
5. **Energy decay** is faster than amplitude decay: \(E \propto A^2 e^{-2\gamma t}\), so the energy halves every \(\ln 2/(2\gamma) = m\ln2/b\) seconds — the same \(t_{1/2}\) as §4.7, because in both cases the *velocity* excess decays as \(e^{-bt/m}\).

**Final expression.** \(\omega_0 = \sqrt{k/m}\), \(\gamma = b/(2m)\), \(\omega_d = \sqrt{\omega_0^2-\gamma^2}\), critical condition \(b = 2\sqrt{mk}\), amplitude envelope \(A e^{-\gamma t}\).

**Physical interpretation.** Damping does two things: it makes the oscillation **slower** (\(\omega_d < \omega_0\)) and it makes the amplitude **decay**. A lightly damped oscillator rings for many periods; a heavily damped one barely overshoots. The simulation of §8.3 shows exactly this as an inward spiral in the phase plane.

**Where it breaks down.** At large amplitude the spring is not linear and the damping is not viscous, so the constant \(\omega_d\) no longer describes the motion — this is precisely the Dec-2024 exam trap, where a 45° pendulum amplitude makes the small-angle period wrong by 3.7 %. The underdamped formula is undefined for \(\gamma > \omega_0\).

---

### 4.10 The forced oscillator: steady state, phase lag, and resonance

**Starting point.** A driving force \(F_d = A\sin\omega t\) added to the damped oscillator:
\[
m\ddot x + b\dot x + kx = A\sin\omega t .
\]

**Mathematical assumptions.** Linear system; the driving force has been switched on for a long time, so the transient has decayed.

**Algebra.**
1. Divide by \(m\): \(\ddot x + 2\gamma\dot x + \omega_0^2 x = \dfrac{A}{m}\sin\omega t\).
2. Try a steady-state solution \(x = \hat A\sin(\omega t - \delta)\). Then
   \[
   \dot x = \hat A\omega\cos(\omega t-\delta),\qquad
   \ddot x = -\hat A\omega^2\sin(\omega t-\delta).
   \]
3. Substitute and collect the \(\sin(\omega t-\delta)\) and \(\cos(\omega t-\delta)\) parts:
   \[
   \hat A\left[(\omega_0^2-\omega^2)\sin(\omega t-\delta) + 2\gamma\omega\cos(\omega t-\delta)\right]
   = \frac{A}{m}\sin\omega t .
   \]
4. Writing the right-hand side in the same rotated frame, \(\sin\omega t = \sin(\omega t-\delta)\cos\delta + \cos(\omega t-\delta)\sin\delta\), and equating coefficients gives
   \[
   \frac{A}{m}\cos\delta = \hat A(\omega_0^2-\omega^2),\qquad
   \frac{A}{m}\sin\delta = \hat A\,2\gamma\omega .
   \]
5. Square and add:
   \[
   \hat A^2\left[(\omega_0^2-\omega^2)^2 + (2\gamma\omega)^2\right] = (A/m)^2
   \quad\Longrightarrow\quad
   \hat A^2 = \frac{(A/m)^2}{(\omega_0^2-\omega^2)^2 + (2\gamma\omega)^2} .
   \]
   Since \(2\gamma = b/m\):
   \[
   \boxed{\hat A(\omega) = \frac{A/m}{\sqrt{(\omega_0^2-\omega^2)^2+(b\omega/m)^2}}}
   \]
   and
   \[
   \boxed{\tan\delta = \frac{b\omega/m}{\omega_0^2-\omega^2}} .
   \]
6. **Resonance.** Maximise \(\hat A\): minimise the denominator \(D(\omega) = (\omega_0^2-\omega^2)^2+(b\omega/m)^2\).
   \[
   \frac{dD}{d\omega} = 2(\omega_0^2-\omega^2)(-2\omega) + 2\frac{b^2\omega}{m^2} = 0 .
   \]
   For \(\omega \ne 0\): \(-4(\omega_0^2-\omega^2) + 2b^2/m^2 = 0\), hence
   \[
   \boxed{\omega_{\text{res}} = \sqrt{\omega_0^2-\frac{b^2}{2m^2}}} .
   \]
   (This is the resonance of the **displacement** amplitude. The **velocity** amplitude \(\omega\hat A\) is maximised at \(\sqrt{\omega_0^2-b^2/(4m^2)}\), and the **power** absorbed at \(\omega_0\). The course's Danish deck quotes the displacement version.)
7. **Existence:** the square root requires \(b^2 < 2m^2\omega_0^2 = 2mk\), i.e. the damping must be small enough. For strong damping there is no resonance peak at all.

**Final expression.** \(\hat A(\omega) = \dfrac{A/m}{\sqrt{(\omega_0^2-\omega^2)^2+(b\omega/m)^2}}\), \(\tan\delta = \dfrac{b\omega/m}{\omega_0^2-\omega^2}\), \(\omega_{\text{res}} = \sqrt{\omega_0^2-b^2/(2m^2)}\).

**Physical interpretation.** The driving force does positive work on the system during part of each cycle and negative work during the rest. Away from resonance those cancel; at resonance the system receives energy faster than it can dissipate it, and the amplitude grows until the dissipation balances the input. The **transient** (free oscillation at \(\omega_d\)) and the **steady state** (forced oscillation at \(\omega\)) are the two pieces visible in every simulation of §8.3 — they beat against each other at a frequency \(|\omega - \omega_d|\) until the transient dies away.

**Where it breaks down.** The derivation assumes the transient has decayed; the first few cycles of a simulation show a *beating* pattern that is not the steady state. It also assumes linearity: a driving force comparable to the spring's non-linear regime gives a different resonance. And for a *step* force (constant \(F\), which is what the lecture's "airliner take-off" style problems use) there is no resonance at all — the response saturates at \(F/k\).

---

### 4.11 The Lennard-Jones two-atom system: force, dimensionless form, and equilibrium

**Starting point.** The interatomic potential
\[
V(r) = 4\epsilon\left[\left(\frac{\sigma}{r}\right)^{12} - \left(\frac{\sigma}{r}\right)^6\right],
\]
with one atom fixed at the origin and the second of mass \(m\) at separation \(r\).

**Mathematical assumptions.** (i) The interaction is exactly the 12–6 power law. (ii) The fixed atom is infinitely massive. (iii) The motion is radial (central force ⇒ angular momentum conserved; released from rest, \(L = 0\), so the motion stays radial).

**Algebra.**
1. **Force.** \(F(r) = -\dfrac{dV}{dr}\). Differentiating term by term,
   \[
   \frac{dV}{dr} = 4\epsilon\left[-12\frac{\sigma^{12}}{r^{13}} + 6\frac{\sigma^6}{r^7}\right]
   = \frac{24\epsilon}{\sigma}\left[-2\left(\frac{\sigma}{r}\right)^{13} + \left(\frac{\sigma}{r}\right)^7\right] .
   \]
   Hence
   \[
   \boxed{F(r) = \frac{24\epsilon}{\sigma}\left[2\left(\frac{\sigma}{r}\right)^{13} - \left(\frac{\sigma}{r}\right)^7\right]} .
   \]
   The \(r^{-13}\) term is **repulsive** (short range) and the \(r^{-7}\) term is **attractive** (long range).
2. **Equation of motion.** \(m\ddot r = F(r)\).
3. **Dimensionless variables.** Set
   \[
   R = \frac{r}{\sigma},\qquad T = \frac{t}{k_t},\qquad k_t = \sqrt{\frac{m\sigma^2}{24\epsilon}} .
   \]
   Then \(\dot r = \frac{\sigma}{k_t}\dot R\), \(\ddot r = \frac{\sigma}{k_t^2}\ddot R\), and the equation becomes
   \[
   m\frac{\sigma}{k_t^2}\ddot R = \frac{24\epsilon}{\sigma}\left[2R^{-13}-R^{-7}\right].
   \]
4. Substitute \(k_t^2 = m\sigma^2/(24\epsilon)\) and simplify:
   \[
   \ddot R = \frac{24\epsilon k_t^2}{m\sigma^2}\left[2R^{-13}-R^{-7}\right]
   = \left[2R^{-13}-R^{-7}\right] ,
   \]
   i.e.
   \[
   \boxed{\frac{d^2R}{dT^2} = \frac{2}{R^{13}} - \frac{1}{R^7}} .
   \]
   **All physical parameters have disappeared.** The two-atom problem has no length scale other than \(\sigma\) and no time scale other than \(k_t\).
5. **Dimensionless potential.** Integrate \(-\ddot R = U'(R)\):
   \[
   U(R) = \frac{1}{6R^{12}} - \frac{1}{6R^6} .
   \]
   (Check: \(U'(R) = -2R^{-13} + R^{-7} = -\ddot R\). ✓)
6. **Equilibrium.** Set the force to zero:
   \[
   2R^{-13} = R^{-7} \quad\Longrightarrow\quad R^6 = 2 \quad\Longrightarrow\quad
   \boxed{R_{\text{eq}} = 2^{1/6} = 1.122462048} .
   \]
   The potential there is \(U(2^{1/6}) = \tfrac16(2^{-2} - 2^{-1}) = \tfrac16(-\tfrac14) = -1/24 = -0.0416667\).
7. **Small-oscillation frequency.** Expand about the minimum: \(U'' = 26R^{-14} - 7R^{-8}\), and at \(R_{\text{eq}}\), \(R^{-6} = \tfrac12\) so \(R^{-14} = \tfrac14 R^{-2}\), \(R^{-8} = \tfrac12 R^{-2}\):
   \[
   U''(R_{\text{eq}}) = \left(26\cdot\tfrac14 - 7\cdot\tfrac12\right)R_{\text{eq}}^{-2} = 3R_{\text{eq}}^{-2} = 3\cdot2^{-1/3} .
   \]
   The dimensionless equation is \(\ddot R = -U'(R)\), so the dimensionless angular frequency is
   \[
   \omega_{\text{LJ}} = \sqrt{U''(R_{\text{eq}})} = \sqrt{3\cdot2^{-1/3}} = 1.54308 .
   \]
   Converting back to physical units, \(\omega = \omega_{\text{LJ}}/k_t\). Since \(1/k_t = \sqrt{24\epsilon/(m\sigma^2)} = \sqrt{24}\sqrt{\epsilon/(m\sigma^2)}\),
   \[
   \omega = 1.54308\times\sqrt{24}\sqrt{\frac{\epsilon}{m\sigma^2}} = 7.55953\sqrt{\frac{\epsilon}{m\sigma^2}} = \sqrt{\frac{72\epsilon}{2^{1/3}m\sigma^2}} ,
   \]
   which is the standard Lennard-Jones result (equivalently \(V''(r_{\min}) = 72\epsilon/(2^{1/3}\sigma^2) = 57.1464\,\epsilon/\sigma^2\), with \(r_{\min} = 2^{1/6}\sigma\)). The dimensionless period is \(T_{\text{LJ}} = 2\pi/1.54308 = 4.07184\).

**Final expression.** \(\ddot R = 2/R^{13} - 1/R^7\), \(U(R) = 1/(6R^{12}) - 1/(6R^6)\), \(R_{\text{eq}} = 2^{1/6}\), \(U_{\min} = -1/24 = -0.0416667\), \(\omega_{\text{LJ}} = \sqrt{3\cdot2^{-1/3}} = 1.54308\) (dimensionless), \(T_{\text{LJ}} = 4.07184\) (dimensionless), \(\omega_{\text{phys}} = 7.55953\sqrt{\epsilon/(m\sigma^2)}\).

**Physical interpretation.** The equilibrium is *set by the shape of the potential*, not by any material constant: it is always at 1.1225 σ whatever \(\epsilon\) and \(\sigma\) are. This is why the Lennard-Jones system is the course's chosen testbed for dimensionless working — a problem with four wildly different physical constants (\(\epsilon \sim 10^{-21}\) J, \(\sigma \sim 4\times10^{-10}\) m, \(m \sim 10^{-26}\) kg, times of order \(10^{-13}\) s) becomes a clean equation in pure numbers.

**Where it breaks down.** The 12–6 law is a fit, valid over a range of separations; real atoms have a more complicated repulsive core. The dimensionless variables hide the stiffness: in physical units the time scale is ~10⁻¹³ s and the \(R^{-13}\) term makes the ODE stiff near \(R \sim 1\), so an explicit solver needs a tiny \(\Delta t\) there. And the fixed-atom assumption fails for two comparable atoms, where the centre of mass must be separated out.

---

### 4.12 The tunnel through the Earth: an exact analytic solution to a "numerical" problem

**Starting point.** A stone dropped from rest at the North Pole of a uniform-density Earth of radius \(R = 6.370\times10^{6}\ \mathrm{m}\) into a straight frictionless tunnel to the South Pole.

**Mathematical assumptions.** (i) The Earth is of uniform density, so the enclosed mass grows as \(r^3\) and the interior field is \(g(r) = g\,r/R\). (ii) No air resistance. (iii) The tunnel is narrow and straight. (iv) \(g = 9.82\ \mathrm{m/s^2}\) (the notebook's value).

**Algebra.**
1. The interior force on the stone at depth corresponding to position \(x\) from the centre:
   \[
   F = -m\frac{g}{R}x .
   \]
2. Newton's second law:
   \[
   m\ddot x = -m\frac{g}{R}x \quad\Longrightarrow\quad \ddot x = -\frac{g}{R}x .
   \]
3. This is **exactly** the simple-harmonic-motion equation with
   \[
   \omega = \sqrt{\frac{g}{R}} = \sqrt{\frac{9.82}{6.370\times10^{6}}} = 1.24161\times10^{-3}\ \mathrm{rad/s}.
   \]
4. Released from rest at the maximum displacement \(x = R\), the solution is
   \[
   x(t) = R\cos(\omega t),\qquad v(t) = -R\omega\sin(\omega t).
   \]
5. **Time to the centre:** \(x = 0\) first occurs when \(\omega t = \pi/2\), i.e.
   \[
   \boxed{t_c = \frac{\pi}{2\omega} = \frac{\pi}{2}\sqrt{\frac{R}{g}} = 1265.13\ \mathrm{s} = 21.09\ \mathrm{min} = 0.35\ \mathrm{h}} .
   \]
6. **Maximum speed:** at the centre, \(v = R\omega = 1.24161\times10^{-3}\times6.370\times10^{6} = 7909.07\ \mathrm{m/s}\). (This is the Earth's orbital speed at the surface — a coincidence with a reason: the interior gravity profile makes the tunnel oscillator's frequency equal to that of a surface-grazing satellite.)
7. **Return to the North Pole:** one full period,
   \[
   \boxed{T = \frac{2\pi}{\omega} = 2\pi\sqrt{\frac{R}{g}} = 5060.50\ \mathrm{s} = 84.34\ \mathrm{min} = 1.41\ \mathrm{h}} .
   \]

**Final expression.** \(t_c = \frac{\pi}{2}\sqrt{R/g} = 1265.13\ \mathrm{s}\), \(T = 2\pi\sqrt{R/g} = 5060.50\ \mathrm{s}\), \(v_{\max} = \sqrt{gR} = 7909.07\ \mathrm{m/s}\).

**Physical interpretation.** The interior gravity weakens linearly with depth, so the fall is *slower* than free fall under constant \(g\) (which would give \(\sqrt{2R/g} = 1139\ \mathrm{s}\), about 10 % less). The stone continues past the centre, out the other side, and returns — a 84-minute round trip to the same point on the surface.

**Where it breaks down.** The uniform-density assumption is real: the actual Earth has a dense core, so the true interior field is stronger near the centre and the real time is a little shorter. The frictionless, narrow-tunnel assumption fails in reality (air drag, wall friction, and the Coriolis-like deflection from the rotating Earth all matter). The analytic solution assumes the tunnel passes exactly through the centre; a tunnel off-centre would not be SHM.

---

### 4.13 The nonlinear oscillator: how a cubic spring changes the period

**Starting point.** \(m\ddot x = -k_1x + k_3x^3\), with \(m = 0.5\), \(k_1 = 10\), \(k_3 = 3.7\), \(x_0 = 1.0\ \mathrm{m}\), \(v_0 = 0\).

**Mathematical assumptions.** The cubic term is the only nonlinearity; the motion stays in the region where the restoring force keeps its sign, i.e. \(|x| < \sqrt{k_1/k_3} = 1.6439\ \mathrm{m}\); the starting amplitude is at a turning point so the motion is periodic.

**Algebra.**
1. **Where the force law changes character.** The cubic term equals the linear term when
   \[
   k_3x^3 = k_1x \quad\Longrightarrow\quad x = \sqrt{\frac{k_1}{k_3}} = \sqrt{\frac{10}{3.7}} = 1.6439\ \mathrm{m}.
   \]
   Below that the cubic term subtracts from the linear restoring force, so the spring is **softer** than linear (it agrees with the linear law only near \(x = 0\), where \(k_3x^3 \ll k_1x\)); above it the force reverses sign and the equilibrium becomes unstable.
2. **Why the period gets longer, not shorter.** For a conservative 1-D oscillator the period is
   \[
   T = 4\sqrt{\frac{m}{2}}\int_0^{A}\frac{dx}{\sqrt{E - V(x)}} ,
   \]
   with \(E = V(A)\). Write \(V(x) = \tfrac12 k_1x^2 - \tfrac14 k_3x^4\) (so that \(-V'(x) = k_1x - k_3x^3\) ✓). Then
   \[
   E - V(x) = \tfrac12 k_1(A^2-x^2) - \tfrac14 k_3(A^4-x^4) .
   \]
   Because \(k_3 > 0\), the potential is **flatter** than the quadratic near the turning point (the quartic term subtracts from \(V\)): the restoring force at \(x = A\) is \(k_1A - k_3A^3 < k_1A\), i.e. the spring is *softer* than linear over the whole excursion. The body therefore accelerates more slowly away from the centre and more slowly back towards it, and lingers in the outer part of the swing. The period **lengthens**. The first-order perturbation result for this sign convention is \(T \simeq T_{\text{lin}}\left(1 + \dfrac{3k_3A^2}{8k_1}\right)\), which reproduces the measured ratios to within 1 % for \(A \le 0.8\ \mathrm{m}\) (see step 5).
3. **The linear comparison.** The same mass and \(k_1\) give
   \[
   T_{\text{lin}} = 2\pi\sqrt{\frac{m}{k_1}} = 2\pi\sqrt{\frac{0.5}{10}} = 1.40496\ \mathrm{s}.
   \]
4. **The measured value.** Locating the maxima with an event (`direction = -1`) gives
   \[
   t_{\max} = [0,\ 1.65802352,\ 3.31604703,\ 4.97407050,\ 6.63209397,\ 8.29011740,\ 9.94814082]\ \mathrm{s}.
   \]
   The six successive differences are
   \[
   [1.65802352,\ 1.65802350,\ 1.65802347,\ 1.65802347,\ 1.65802343,\ 1.65802341]\ \mathrm{s},
   \]
   with mean \(1.658023469\ \mathrm{s}\) and sample standard deviation \(4.15\times10^{-8}\ \mathrm{s}\), so the standard deviation of the mean is
   \[
   \frac{4.15\times10^{-8}}{\sqrt{6}} = 1.69\times10^{-8}\ \mathrm{s}.
   \]
5. **The ratio:**
   \[
   \frac{T_{\text{nonlin}}}{T_{\text{lin}}} = \frac{1.658023469}{1.404963} = 1.18012,
   \]
   i.e. the nonlinear period is **18.0 % longer**. The phase portrait is correspondingly neither a circle nor an ellipse. An amplitude scan confirms the direction and the size: \(T/T_{\text{lin}} = 1.00560,\ 1.02301,\ 1.05431,\ 1.10378,\ 1.18012\) for \(A = 0.2,\ 0.4,\ 0.6,\ 0.8,\ 1.0\ \mathrm{m}\), against the perturbation prediction \(1 + 3k_3A^2/(8k_1) = 1.00555,\ 1.02220,\ 1.04995,\ 1.08880,\ 1.13875\).

**Final expression.** \(T_{\text{nonlin}} = 1.658023469 \pm 0.000000017\ \mathrm{s}\) (measured), against \(T_{\text{lin}} = 1.40496\ \mathrm{s}\) (analytic); the ratio is 1.18012, i.e. the period is **18.0 % longer**. The instability threshold is \(x = \sqrt{k_1/k_3} = 1.6439\ \mathrm{m}\), and the potential barrier there has height \(V(\sqrt{k_1/k_3}) = k_1^2/(4k_3) = 6.75676\ \mathrm{J}\), well above the oscillation energy \(V(1.0\ \mathrm{m}) = 4.075\ \mathrm{J}\) — so the 1 m orbit is bounded inside the central well.

**Physical interpretation.** This is the numeric version of the Dec-2024 exam item: at a large amplitude, the simple formula is wrong, and the size of the error grows with amplitude. Here the error is 18.0 % at 1 m amplitude — far too large to ignore, and it grows with amplitude.

**Where it breaks down.** The **perturbative** approach (treating the cubic term as a small correction and expanding the period in \(k_3/k_1\)) is only valid for small amplitudes; at \(A = 1.0\ \mathrm{m}\), \(k_3A^2/k_1 = 0.37\), which is not small. The measured value must therefore come from the simulation, not from a series. Beyond \(A = 1.6439\ \mathrm{m}\) the "oscillation" no longer exists — the stone escapes.

---

## 5. Problem categories

Eight recurring problem types. Each is given as **Recognition → Method → Solution steps → Verification → Common mistakes → Exam link**, followed by a worked numerical example whose answer is marked as *official* (taken from the solutions notebook or an exam mark scheme) or *computed* (derived here and checked numerically against the official parameters).

### 5.1 Choosing and validating a numerical integrator

**Recognition.** The question supplies a force law and asks for a trajectory, a period, an extremum or a flight time, and no closed-form solution exists. Two follow-up questions decide everything: *is the system conservative* (so energy is a free check)? and *is the requested quantity an event* (a maximum, a crossing, an impact) rather than a value on a dense grid?

**Method.** Rewrite the second-order equation as a first-order system (§4.1). Choose the integrator from the question's purpose:

| need | method | order | behaviour |
|---|---|---|---|
| show the cost of discretisation | explicit Euler | 1 | energy grows secularly (§4.3) |
| conserve energy in a conservative system | Euler–Cromer | 1 | bounded energy band, phase-space ellipse (§4.4) |
| accurate trajectories, no energy claim | RK45 (`solve_ivp`) | adaptive | the production default |
| a hand derivation of a 2nd-order scheme | modified Euler / Heun | 2 | §4.5 |

Size the step against the **natural time scale** \(\tau = \sqrt{m/k}\) (§4.6): \(\Delta t \lesssim \tau/100\) for explicit Euler.

**Solution steps (worked).** The notebook's oscillator: \(m = 1.0\), \(k = 10.0\), \(x_0 = 0.1\ \mathrm{m}\), \(v_0 = 0\), \(t \in [0, 10]\), \(\Delta t = 0.01\ \mathrm{s}\), so \(\tau = 0.3162\ \mathrm{s}\) and \(\Delta t/\tau \approx 0.032\).
1. Form the system: \(\dot x = v\), \(\dot v = -kx/m\).
2. Integrate with explicit Euler and with Euler–Cromer; record \(E_i = \tfrac12 m v_i^2 + \tfrac12 k x_i^2\).
3. Compute \(E(10)/E(0)\) and \(\max|x|\) for each run.
4. Compare with the analytic prediction for Euler, \(E(t)/E_0 \simeq \exp(\omega_0^2\Delta t\,t)\) (§4.3).

**Verification.** *Dimensional:* \(E\) in J, \(x\) in m. *Physical:* Euler's energy ratio is 2.71692 (computed; the analytic prediction is \(e^{1} = 2.71828\), i.e. 0.05 % agreement) and \(\max|x|\) grows by 64 % — a real oscillation does not do that. Euler–Cromer gives \(E(10)/E(0) = 0.99363\) and \(\max|x| = 0.100012\ \mathrm{m}\), i.e. the amplitude is conserved to 0.001 %. *Convergence:* halving \(\Delta t\) halves the Euler amplitude error. *Phase portrait:* a closed ellipse for Euler–Cromer, an outward spiral for Euler.

**Common mistakes.** Using Euler for a long run and reading the exponential growth as physics; writing `x[i+1] = x[i] + v[i+1]*h` and calling it "explicit Euler" (that is Euler–Cromer — and it is exactly what the Lecture 7 deck calls *"forbedret Euler"*, i.e. improved Euler, which is a different name for the *same* modification in the Danish timetable and a *different* scheme from the English "modified Euler" = Heun, §4.5); not plotting the energy at all; using a step size that is small compared with the data interval rather than with \(\tau\).

**Exam link.** **Quiz 9** in `Exams/all quizzes.pdf` — "setting up and integrating the equations of motion; numerical simulation of a dynamical system rather than a closed-form solution". The Danish deck's own instruction, *"Euler-Cromer, skal vi være kritiske over for"*, is exactly this skill.

### 5.2 Measuring a quantity from a simulation: events, maxima and landing times

**Recognition.** "Find the period", "when does it first reach the top?", "how far does it travel before it lands?" — none of these is a value on a grid; all are *events*.

**Method.** Define an event function \(g(t,\mathbf y)\) that changes sign at the event and pass it to `solve_ivp(..., events=...)`. `direction = 1` selects neg→pos crossings (minima), `direction = -1` selects pos→neg (maxima), `direction = 0` selects both; `terminal = True` stops the integration at the first hit. Read the results from `sol.t_events[i]` and `sol.y_events[i]`.

**Solution steps (worked).** The nonlinear oscillator of §5.7: find the period from the times of successive maxima.
1. Event `v` with `direction = -1` (the velocity passes from + to − at a maximum).
2. Do **not** set `terminal = True` for this system: the body is released from rest, so \(v(0) = 0\) and \(v\) immediately becomes negative — a pos→neg crossing *at* \(t = 0\), which `terminal = True` would catch, ending the run before it starts.
3. `sol.t_events[0]` gives \([0,\ 1.65802352,\ 3.31604703,\ 4.97407050,\ 6.63209397,\ 8.29011740,\ 9.94814082]\) s.
4. Successive differences: \([1.65802352,\ 1.65802350,\ 1.65802347,\ 1.65802347,\ 1.65802343,\ 1.65802341]\) s; mean 1.658023469 s, sample standard deviation \(4.15\times10^{-8}\) s, standard deviation of the mean \(1.69\times10^{-8}\) s.

**Verification.** The six periods agree to eight significant figures, so the scatter is numerical noise, not physics. The result is independent of `t_eval` density (events are located by root-finding inside the solver, not by sampling). Re-running with a tighter `atol`/`rtol` reproduces it. The event time must lie inside the integration window, and the sign change must be genuine: plot the quantity around the event.

**Common mistakes.** Reading the period off a plot (its resolution is \(\Delta t\), so a "period" read from a 0.01 s grid is only good to 1 %); using `direction = 0` and then treating minima as maxima; the `terminal = True` trap above; forgetting that `t_events` may contain the initial point; using an event on a quantity that never changes sign (then no event is found and the array is empty).

**Exam link.** **Quiz 9** (`Exams/all quizzes.pdf`) again — measuring a period from a simulated oscillation is the archetypal "integrate, then measure" task. **Dec 2024 Q4** (pendulum period at a large amplitude, answer **G**, 1.70 s against the small-angle 1.64 s) is the same skill applied to a quantity that must be *measured*, not calculated.

### 5.3 Recognising an analytic special case and using it as a test bench

**Recognition.** A problem that looks like it needs simulation but has an exact solution. Its real value is that it *tests your integrator*.

**Method.** Derive the closed form first, then simulate the same system and compare the two.

**Solution steps (worked) — the tunnel through the Earth (P1c).**
1. By the shell theorem, only the mass inside radius \(x\) exerts force, and for a uniform Earth \(M(x) = M(x/R)^3\), so \(g_{\text{in}}(x) = (g/R)x\) — gravity *decreases* linearly towards the centre.
2. The equation of motion is \(\ddot x = -(g/R)x\), which is simple harmonic motion with \(\omega = \sqrt{g/R}\).
3. With \(R = 6.370\times10^{6}\ \mathrm{m}\) and the notebooks' \(g = 9.82\ \mathrm{m/s^2}\): \(\omega = 1.24161\times10^{-3}\ \mathrm{rad/s}\).
4. Time from the surface to the centre: \(t_c = \pi/(2\omega) = 1265.13\ \mathrm{s} = 21.09\ \mathrm{min} = 0.35\ \mathrm{h}\).
5. Full oscillation period: \(T = 2\pi/\omega = 5060.50\ \mathrm{s} = 84.34\ \mathrm{min} = 1.41\ \mathrm{h}\).
6. Maximum speed at the centre: \(v_{\max} = \omega R = 7909.07\ \mathrm{m/s}\).

**Verification.** The official solution reports **1265.13 s / 21.09 min / 0.35 h** and **5060.50 s / 84.34 min / 1.41 h** (*official*), and the simulated trajectory reproduces both. The phase portrait in \((x, v)\) is an ellipse, as it must be for SHM. The official solution also notes that the *spatial* plot shows a spiralling path towards the centre of the Earth — the body keeps passing through the centre (it does not stop there), and the vertical motion is up-and-down through the planet.

**Common mistakes.** Using \(g = 9.81\) (gives 1265.87 s — 0.06 % off the official value, and the reason the official number only matches with 9.82); confusing \(t_c = \pi/2\omega\) with the full period; assuming gravity is constant inside the Earth (it is not — this is the whole point); thinking the body reaches the centre and stops; forgetting that the "period" here is 84 minutes, so the integration window must be hours, not seconds.

**Exam link.** Not examined directly in any of the eleven papers (§11.1); `exams-2024-2025.md` §4.3 lists the topic as "not examined at all in 2024 or 2025". It remains the best self-test of an integrator in the whole course.

### 5.4 Aerodynamic drag: terminal velocity and the range of a projectile

**Recognition.** "It stops accelerating and falls at a constant speed" → terminal velocity. "It lands short of the drag-free range" → drag. "Why does the shuttlecock behave so differently from the tennis ball?" → the mass in the denominator.

**Method.** Choose the force law by regime: linear (\(F = -bv\), Stokes, low Reynolds number) or quadratic (\(F = -\tfrac12\rho A c\,v^2\), high Reynolds number). For the planar case use the **vector** form \(F_d = -\tfrac12\rho A c\,v\,\vec v\), so both components are dragged by the same speed \(v\) (§4.8). Fold the constants into \(\beta = \rho A c/(2m)\) — remember that \(\beta \propto 1/(m r^2)\).

**Solution steps (worked) — Problem 2, tennis ball and shuttlecock at 45°, 15 m/s.**
1. Official parameters: tennis ball \(m = 58.0\ \mathrm{g}\), \(r = 3.3\ \mathrm{cm}\), \(c = 0.50\); shuttlecock \(m = 5.00\ \mathrm{g}\), \(r = 3.0\ \mathrm{cm}\), \(c = 0.55\); \(\rho = 1.2\ \mathrm{kg/m^3}\), \(g = 9.82\ \mathrm{m/s^2}\).
2. Areas: \(A = \pi r^2\) → \(3.42119\times10^{-3}\ \mathrm{m^2}\) (tennis) and \(2.82743\times10^{-3}\ \mathrm{m^2}\) (shuttlecock).
3. \(\beta = \rho A c/(2m)\): \(0.017696\ \mathrm{m^{-1}}\) (tennis), \(0.186611\ \mathrm{m^{-1}}\) (shuttlecock) — the shuttlecock's \(\beta\) is **10.5×** larger, not 16×.
4. Terminal speeds: \(v_\infty = \sqrt{g/\beta}\) → \(23.557\ \mathrm{m/s}\) (tennis), \(7.2542\ \mathrm{m/s}\) (shuttlecock).
5. Integrate the planar system with a landing event at \(y = 0\) (the ground line is \(y = 0\); the launch is from \(y = 1.0\ \mathrm{m}\) in the net-shot variant).
6. Ranges: drag-free \(v_0^2\sin2\theta/g = 22.9124\ \mathrm{m}\) for both; with the correct quadratic model **17.6231 m** (tennis) and **6.4747 m** (shuttlecock) (*computed* with the official parameters); with the buggy notebook model (the vertical drag term uses \(v_x\), see §12.1) 16.2157 m and 5.5439 m.

**Verification.** The simulated terminal speed must plateau at the closed-form \(v_\infty\). Ranges must *decrease* as \(\beta\) increases and must be independent of the air model used for the comparison once the event is checked. The second official sub-problem — a body thrown up with linear drag, \(m = 0.200\), \(k = 0.3\) (so \(b = 0.3\)), \(g = 9.82\), \(x_0 = 2.0\), \(v_0 = 10.0\) — gives a maximum height of **4.6198287041 m reached at t = 0.6181524383 s** (*computed*; identical to the closed-form solution of §4.7). The official notebook prints **15.099143517752578** for the same question, which is impossible: the drag-free maximum height is \(v_0^2/(2g) = 5.092\ \mathrm{m}\) above the launch point (7.092 m above the ground, since the launch is from 2.0 m), and with drag it must be *less*, not more.

**Common mistakes.** Using \(v_x\) in the vertical drag term (the official notebook's bug — the vertical drag must use the total speed and act along the vertical component); writing the scalar \(F = -\tfrac12\rho A c\,v^2\) and then applying it to the vertical axis as if it were a constant force; forgetting \(A = \pi r^2\) and using the radius; expecting the drag-free range to be an upper bound that is reached; reading "16× slower" for the shuttlecock from a faulty \(\beta\) ratio.

**Exam link.** Not examined directly in any of the eleven papers (§11.1); Problem 2 is the course's own application. The transferable examination skill is the neighbouring one — choosing the correct force law and stating its regime.

### 5.5 Forced oscillations: steady state, phase lag and resonance

**Recognition.** A body driven by a periodic force settles into a periodic motion of *constant* amplitude and a *fixed phase* relative to the drive. The amplitude is largest at one particular drive frequency.

**Method.** Solve \(m\ddot x + b\dot x + kx = F_0\cos(\omega t)\) as *transient + steady state*; then read the steady-state amplitude and phase off the transfer function (§4.10).

**Solution steps (worked).** Take \(m = 0.5\), \(k = 10\), \(b = 0.1\), drive acceleration amplitude \(F_0/m = 0.2\ \mathrm{m/s^2}\).
1. \(\omega_0 = \sqrt{k/m} = 4.47214\ \mathrm{rad/s}\); \(\gamma = b/(2m) = 0.1\ \mathrm{s^{-1}}\); \(\omega_d = \sqrt{\omega_0^2-\gamma^2} = 4.47102\ \mathrm{rad/s}\).
2. Steady-state amplitude \(\hat A(\omega) = \dfrac{F_0/m}{\sqrt{(\omega_0^2-\omega^2)^2+(b\omega/m)^2}}\).
3. At \(\omega = 2.0\): \(\hat A = 0.0124961\ \mathrm{m}\), phase lag \(\tan\delta = (b\omega/m)/(\omega_0^2-\omega^2) = 0.02/16 = 0.00125\) → \(\delta = 0.0250\ \mathrm{rad}\) (*computed*).
4. Displacement resonance: \(\omega_{\text{res}} = \sqrt{\omega_0^2 - b^2/(2m^2)} = \sqrt{20 - 0.02} = 4.469899\ \mathrm{rad/s}\); a numerical sweep over \(\omega \in [1, 7]\) with 399 points (grid spacing 0.0151) peaks at 4.4774, i.e. within 0.008 of the analytic value, and with \(b = 1.0\) it peaks at 4.2362 against the analytic \(\sqrt{20-2} = 4.242641\) — the sweep resolution, not the physics, is the limit.

**Verification.** Limits: as \(\omega \to 0\), \(\hat A \to F_0/k = 0.1/10 = 0.010\ \mathrm{m}\) (static response; here \(F_0 = 0.1\ \mathrm{N}\) because \(F_0/m = 0.2\ \mathrm{m/s^2}\)) and \(\delta \to 0\); at \(\omega = \omega_0\), \(\delta = \pi/2\) and \(\hat A = (F_0/m)/(b\omega_0/m)\); the resonance peak must be below the undamped case and must move *down* as \(b\) grows. The simulation must be run long enough for the transient to decay (a few \(1/\gamma\) time constants) before the amplitude is measured.

**Common mistakes.** Setting \(\omega_{\text{res}} = \omega_0\) (true only in the undamped limit); using the *velocity* resonance formula \(\sqrt{\omega_0^2-b^2/(4m^2)}\) for a displacement question; measuring the amplitude during the transient; confusing the drive frequency with the natural frequency (they are equal only at resonance).

**Exam link.** Not examined directly (§11.1). The nearest relative is **Dec 2024 Q4**, where the failure of a simple resonance/period formula at large amplitude is the point.

### 5.6 Dimensionless scaling and molecular potentials (Lennard-Jones)

**Recognition.** The physical constants are absurd — \(\epsilon \sim 10^{-21}\ \mathrm{J}\), \(\sigma \sim 4\times10^{-10}\ \mathrm{m}\), \(m \sim 10^{-26}\ \mathrm{kg}\), times \(\sim 10^{-13}\ \mathrm{s}\). The *shape* of the answer is what matters, not the units.

**Method.** Choose one length scale and one time scale, substitute, and check that every parameter disappears. For the 12–6 potential: \(R = r/\sigma\), \(T = t/k_t\) with \(k_t = \sqrt{m\sigma^2/(24\epsilon)}\) (§4.11).

**Solution steps (worked).**
1. \(V(r) = 4\epsilon[(\sigma/r)^{12} - (\sigma/r)^6]\), \(F = -\partial V/\partial r\).
2. Substituting \(r = \sigma R\), \(t = k_t T\): \(\dfrac{d^2R}{dT^2} = \dfrac{2}{R^{13}} - \dfrac{1}{R^7}\) — no \(m\), \(\epsilon\) or \(\sigma\) remains.
3. Integrating \(-\ddot R = U'(R)\): \(U(R) = \dfrac{1}{6R^{12}} - \dfrac{1}{6R^6}\).
4. Equilibrium: \(2R^{-13} = R^{-7}\) → \(R_{\text{eq}} = 2^{1/6} = 1.122462\), where \(U = -\tfrac{1}{24} = -0.0416667\).
5. Small-oscillation frequency: \(\omega_{\text{LJ}} = \sqrt{U''(R_{\text{eq}})} = \sqrt{3\cdot2^{-1/3}} = 1.54308\), dimensionless period \(4.07184\).
6. Dynamics away from the minimum: at \(R_0 = 1.13\) the dimensionless force is \(-0.016732\) (restoring, so the atom moves inwards) and the measured dimensionless period is \(4.075834\); at \(R_0 = 2.0\) the force is \(-0.0075684\) and the period is 24.613206 — far longer, because the atom is deep in the flat, anharmonic part of the well.

**Verification.** The dimensionless equation contains no physical constants (this is the check that the scaling was chosen correctly); the force must vanish at \(R_{\text{eq}}\) to machine precision; the potential minimum must be negative and the curve asymmetric (repulsive wall at small \(R\), shallow tail at large \(R\)); the trajectory in \((R, \dot R)\) must close on itself.

**Common mistakes.** Forgetting the factor \(k_t^2\) when scaling the acceleration and keeping a stray \(\sigma^{-2}\); quoting the official prose value **1.1244** as *the* equilibrium separation (it is the value their run reported; the analytic minimum is 1.122462 — the difference, 0.002, is a 0.17 % numerical artefact and is flagged in §12); assuming the dimensionless period is \(\sqrt{24} = 4.899\) (it is 4.072); expecting the period at \(R_0 = 2.0\) to be close to the small-oscillation value.

**Exam link.** **Summer 2024 Q6** — "natural length and time scales of a model equation" (answers B, D, F, H) — is the dimensional-analysis half of this category; the Danish deck's **"Naturlige skalaer (Eksperiment 2)"** is the worked version with a chemical bond (\(\tau = \sqrt{m_p/k} \approx 1.5\ \mathrm{fs}\)).

### 5.7 Nonlinear oscillators: the period depends on the amplitude

**Recognition.** The formula \(T = 2\pi\sqrt{m/k}\) is *not* amplitude-independent once the force law is nonlinear. Signs of trouble: "the period of a pendulum at 45°", "a spring at 1 m extension".

**Method.** Simulate the nonlinear system; measure the period with events (§5.2); compare with the linear reference computed from the *same* \(m\) and \(k_1\); then repeat at several amplitudes to establish the trend.

**Solution steps (worked).** \(m\ddot x = -k_1x + k_3x^3\) with \(m = 0.5\), \(k_1 = 10\), \(k_3 = 3.7\), \(x_0 = 1.0\ \mathrm{m}\), \(v_0 = 0\).
1. Linear reference for **these** parameters: \(T_{\text{lin}} = 2\pi\sqrt{m/k_1} = 2\pi\sqrt{0.5/10} = 1.40496\ \mathrm{s}\).
2. Measure the nonlinear period: \(T = 1.658023469 \pm 0.000000017\ \mathrm{s}\) (*official* — the notebook's `DTufloat` output is `1.658023469+/-0.000000017`).
3. Ratio: \(1.658023469/1.404963 = 1.18012\) → the period is **18.0 % longer**.
4. Amplitude scan: \(T/T_{\text{lin}} = 1.00560,\ 1.02301,\ 1.05431,\ 1.10378,\ 1.18012\) for \(A = 0.2,\ 0.4,\ 0.6,\ 0.8,\ 1.0\ \mathrm{m}\); the first-order formula \(1 + 3k_3A^2/(8k_1)\) gives 1.00555, 1.02220, 1.04995, 1.08880, 1.13875.
5. Check boundedness: the potential is \(V(x) = \tfrac12 k_1x^2 - \tfrac14 k_3x^4\); the barrier sits at \(x = \sqrt{k_1/k_3} = 1.643990\ \mathrm{m}\) with height \(V = k_1^2/(4k_3) = 6.75676\ \mathrm{J}\), while the oscillation energy is \(V(1.0) = 4.075\ \mathrm{J}\) — the orbit is bounded.

**Verification.** The sign is confirmed by the physics, not just by the number: \(+k_3x^3\) in the force law *reduces* the restoring force (\(k_1A - k_3A^3 < k_1A\)), so the spring is **softer** than linear and the period must **lengthen**. The measured period is independent of the solver tolerance. The energy is constant to the solver's accuracy, and it never approaches the barrier.

**Common mistakes.** Comparing against the *wrong* linear reference — the earlier exercise's \(m = 1.0,\ k = 10\) oscillator has \(T = 1.98692\ \mathrm{s}\), a different system, and using it makes the nonlinear period look 16.5 % *shorter*; assuming a cubic term always stiffens the spring (it depends on the sign of \(k_3\) *and* on whether it appears in the force or in the potential); ignoring the barrier and letting the trajectory escape; using `x0 = 0.8` from the notebook's markdown cell while the code cell actually uses `x0 = 1.0` (the notebook contradicts itself — §12).

**Exam link.** **Dec 2024 Q4** — pendulum period at a 45° amplitude, answer **G** (1.70 s against the small-angle 1.64 s). Same failure mode, 3.7 % instead of 18 %.

### 5.8 Design by trial and error, and root-finding

**Recognition.** "Find a launch speed and angle so the shot lands 5 m away *and* clears a 1.55 m net at 2 m." Two constraints, two unknowns — and no closed form, because drag couples the axes.

**Method.** (i) Validate the *model* first (the drag law, the landing level, the geometry) — otherwise you are solving the wrong problem. (ii) Then search: a 2-D scan over \((v_0, \theta)\) with the range and the clearance as the two outputs, or bisection/Newton on one unknown with the other fixed. (iii) Re-verify the winner with a finer tolerance.

**Solution steps (worked) — the net shot.** Official geometry: a **shuttlecock**, launched from \(y_0 = 1.0\ \mathrm{m}\), a net \(1.55\ \mathrm{m}\) high at \(x = 2.0\ \mathrm{m}\), landing \(5.0\ \mathrm{m}\) from the start **on the ground** (\(y = 0\)); official cell constants \(\theta = 24.3°\), \(v_0 = 18.20\ \mathrm{m/s}\).
1. Integrate the planar quadratic-drag system and detect the landing with an event on \(y\), starting the sign-change search after the launch point.
2. The official pair under the **buggy** notebook model gives a range of 5.01661257 m (t = 0.51704 s) but a height at the net of only 1.54762025 m — it does **not** clear the 1.55 m net. Under the **correct** model the same pair gives 8.10980041 m (t = 1.22124 s) with a height at the net of 1.80767197 m — it flies much too far.
3. Search the correct model for pairs that land at 5.0 m: \((v_0, \theta) = (9.954445\ \mathrm{m/s}, 23.317052°)\) — height at the net 1.550280 m, i.e. it just clears; \((9.887374, 24.30°)\) → 1.581635 m; \((9.752213, 26.75°)\) → 1.662236 m; \((10.076746, 45°)\) → 2.446451 m; \((10.249485, 46.75°)\) → 2.549762 m. All five land at 5.0 m to the quoted precision (*computed*).
4. Root-finding, if you prefer a systematic search: bisection on \(f(x) = x^3 - 10x - 5\) (the Danish deck's demo) converges to \(x \approx 3.39,\ -0.51,\ -2.87\); after 10 iterations three decimals are correct, after 20 six are (*official*, from the deck's iteration table). The deck's quadratic examples: \(2x^2 - 8 = 0 \to x = 4\) and \(2x^2 + 5x + 4 = 0 \to x = -1, -4\).

**Verification.** Bisection needs a continuous function with a **sign change** on the bracket and converges only linearly — one binary digit per iteration, so the error bound after \(n\) iterations is \((b-a)/2^{n+1}\). Re-simulate the chosen pair with a tighter tolerance; check the landing event actually fires (a landing event evaluated at the launch point can report a range of 0); check the height at the net is computed at the crossing of \(x = 2.0\ \mathrm{m}\), not at the peak.

**Common mistakes.** Landing at the launch height \(y = 1.0\ \mathrm{m}\) instead of the ground (that changes the answer from 5.02 m to 4.05 m in the buggy model — a classic silent error); letting the landing event fire at \(t = 0\); assuming the answer is unique when the constraint set is a *curve*; trusting the buggy model because it reproduces the official numbers; bisecting a function with no sign change on the bracket.

**Exam link.** Not examined directly (§11.1); the design-by-trial-and-error skill is what **Quiz 9** (`Exams/all quizzes.pdf`) is about — "setting up and integrating the equations of motion", i.e. building the right system and then using it to answer a question that has no closed-form solution.

## 6. Common misconceptions and traps

Each item is a belief that students actually hold, why it is wrong, and the statement to use instead. Items marked **[exam trap]** are the ones that cost marks in the 10060 quizzes and the final MCQ paper.

1. **"Explicit Euler is fine as long as \(\Delta t\) is small."**
   *Why it is wrong:* the error in the *amplitude* of a conservative oscillator is first order in \(\Delta t\) **and secular**: it accumulates over the whole run, so halving \(\Delta t\) does not merely refine the picture, it changes the final answer qualitatively. With the notebook's oscillator, Euler ends at \(E(10)/E(0) = 2.71692\) and a 64 % larger amplitude.
   *Correct statement:* explicit Euler is a teaching tool. Use it to *demonstrate* the cost of discretisation, then use Euler–Cromer for conservative systems and RK45 (`solve_ivp`) for everything else. The exact per-step increment \(\Delta E = \tfrac12(m a_i^2 + k v_i^2)\Delta t^2 \ge 0\) proves that energy growth is unavoidable for explicit Euler.

2. **"Euler–Cromer is 'modified Euler'."**
   *Why it is wrong:* two different schemes carry that name. The Lecture 7 timetable lists *"Euler og Euler-Cromer (forbedret Euler)"* — i.e. the deck itself calls Euler–Cromer the *improved* Euler — while the English "modified Euler" is the **Heun predictor–corrector**, a second-order scheme with a completely different error behaviour.
   *Correct statement:* call them **explicit Euler** (§4.2), **Euler–Cromer / symplectic Euler** (§4.4) and **modified Euler (Heun)** (§4.5), and always write the update rule so the reader can see which one you used: \(x_{i+1}=x_i+v_i\Delta t\) versus \(x_{i+1}=x_i+v_{i+1}\Delta t\).

3. **"A symplectic or energy-conserving method has no error at all."**
   *Why it is wrong:* Euler–Cromer conserves a *modified* energy \(\tilde E = E + O(\Delta t^2)\); the true energy stays within a narrow band around it, but it is not constant. Measured: \(E(10)/E(0) = 0.99363\) and \(\max|x| = 0.100012\ \mathrm{m}\) against the exact \(0.1\ \mathrm{m}\).
   *Correct statement:* the correct claim is "bounded, not drifting" — the hallmark is a closed phase-space ellipse and an energy that oscillates in a band instead of climbing.

4. **"A drag force is a constant like friction."**
   *Why it is wrong:* the quadratic law makes the deceleration \(a_d = \beta v^2\) depend on the speed, and the force always points *along* \(-\vec v\), so it also removes horizontal speed from a body that is falling.
   *Correct statement:* use the vector form \(\vec F_d = -\tfrac12\rho A c\,v\,\vec v\), with \(v = |\vec v|\), and state the regime (linear vs quadratic) that justifies the law.

5. **"The vertical drag term should use the vertical velocity component \(v_y\)" — *and the converse*.**
   *Why it is wrong:* the official solutions notebook contains exactly this bug: `return [vx,vy,-0.5*rho*A*c*vx*v/m, -g-0.5*rho*A*c*vx*v/m]` — the vertical term uses `vx` instead of `vy` (§12.1). It reproduces the official numbers for the net shot (5.0166 m instead of 5.0000 m) precisely because the official answer was produced with the same wrong line.
   *Correct statement:* the drag acceleration is \(\beta v\,\vec v\): the horizontal component is \(-\beta v v_x\) and the vertical one is \(-\beta v v_y\), with the **same** scalar speed \(v\). The corrected model changes the net shot from 5.02 m to 8.11 m — 62 % further.

6. **"The body lands at the height it was launched from."**
   *Why it is wrong:* the net-shot sheet plots the ground as `plt.plot([0,5],[0,0],'k-')`, i.e. the landing level is \(y = 0\), while the launch is from \(y = 1.0\ \mathrm{m}\).
   *Correct statement:* put the landing event at the *ground* level; landing at the launch height shortens the range from 5.02 m to 4.05 m in the buggy model — a silent 20 % error that looks like a plausible answer.

7. **"The drag-free range \(v_0^2\sin2\theta/g\) is what the ball achieves, drag only affects the fall."**
   *Why it is wrong:* drag acts during the whole flight. At 45° and 15 m/s the range falls from 22.91 m (drag-free) to 17.62 m (tennis ball, \(-23\%\)) and 6.47 m (shuttlecock, \(-72\%\)).
   *Correct statement:* the drag-free range is an upper bound; the ratio of the two bodies' ranges is essentially the ratio of their \(\beta\)'s.

8. **"Two bodies of the same size experience the same drag, so they behave alike."**
   *Why it is wrong:* \(\beta = \rho A c/(2m)\) contains the mass in the denominator. The shuttlecock's \(\beta\) is **10.5×** the tennis ball's (0.186611 vs 0.017696 m⁻¹) although the mass ratio is only 11.6, and its terminal speed is 7.25 m/s against 23.56 m/s.
   *Correct statement:* what a body feels is the *air-to-mass ratio*; a light body of a given size is braked enormously harder. Never quote a drag comparison without \(\beta\).

9. **"A body that stops accelerating is at its terminal velocity — always."**
   *Why it is wrong:* terminal velocity needs gravity to balance the drag. A body coasting horizontally under quadratic drag has no terminal speed: \(v(t) = v_0/\sqrt{1+2\beta v_0^2 t}\), decaying as \(t^{-1/2}\).
   *Correct statement:* a terminal speed exists only when a constant force (gravity) balances a drag that grows with speed; for horizontal coasting the speed keeps falling, and the half-speed time is \(t_{1/2} = 3m/(\rho A c\,v_0^2)\).

10. **"The period of a mass–spring system is \(2\pi\sqrt{m/k}\), always."**
    *Why it is wrong:* that is the *linear* result (§4.6). A cubic spring gives a different period, and for the course's parameters \(m = 0.5\), \(k_1 = 10\), \(k_3 = 3.7\) at \(x_0 = 1\ \mathrm{m}\) the measured period is \(1.658023469\ \mathrm{s}\) against the linear \(1.404963\ \mathrm{s}\) — **18.0 % longer**.
    *Correct statement:* the period is amplitude-independent only for a Hookean spring. Always compare with the linear reference computed from the *same* \(m\) and \(k\).

11. **"A cubic term makes the spring stiffer and shortens the period."**
    *Why it is wrong:* it depends on the sign and on where you write it. In the course's equation \(m\ddot x = -k_1x + k_3x^3\) the term *reduces* the restoring force (\(k_1A - k_3A^3 < k_1A\)); equivalently the potential \(V = \tfrac12k_1x^2 - \tfrac14k_3x^4\) is flatter than quadratic near the turning point. The spring is **softer** and the period **lengthens**.
    *Correct statement:* a *hardening* spring (a positive quartic term in \(V\), i.e. a negative cubic term in the force) shortens the period; a *softening* spring lengthens it. Check the sign of \(V''\) at the turning point, or plot the force curve before assuming.

12. **"Compare the nonlinear period with the \(m = 1,\ k = 10\) oscillator's \(1.987\ \mathrm{s}\)."**
    *Why it is wrong:* that is a *different system*. The nonlinear oscillator's linear reference is \(2\pi\sqrt{0.5/10} = 1.405\ \mathrm{s}\). Using 1.987 s makes the period look 16.5 % shorter and flips the physics.
    *Correct statement:* the reference must use the same mass and the same linear coefficient as the simulation being analysed. Read the notebook's own parameters, not a previous exercise's.

13. **"Dimensional analysis gives the answer."**
    *Why it is wrong:* it gives the *only possible form* of the answer; the dimensionless prefactor is not determined by units. For the chemical bond, \(\tau = \sqrt{m_p/k}\) says the motion is on a femtosecond scale but not whether the period is \(1\tau\), \(2\pi\tau\) or \(17\tau\).
    *Correct statement:* dimensional analysis fixes the **scales** (\(\sqrt{m/k}\), \(\sqrt{g/R}\), \(\sqrt{m\sigma^2/\epsilon}\)); the numbers must come from the solution — analytic or numerical. **[exam trap]** — this is exactly what Summer 2024 Q6 tests.

14. **"The Lennard-Jones equilibrium separation is 1.1244."**
    *Why it is wrong:* that is the value printed by the official simulation run; the analytic minimum of the 12–6 potential is \(R_{\text{eq}} = 2^{1/6} = 1.122462\), and the corresponding dimensionless potential is \(U = -1/24 = -0.0416667\).
    *Correct statement:* quote \(1.122462\) as the analytic equilibrium and treat \(1.1244\) as the (0.17 % high) value their integration reported; state both and explain the discrepancy (§12).

15. **"The dimensionless small-oscillation frequency of the Lennard-Jones system is \(\sqrt{24} = 4.899\)."**
    *Why it is wrong:* \(\sqrt{24}\) is the *conversion factor* \(1/k_t = \sqrt{24\epsilon/(m\sigma^2)}\), not the dimensionless frequency. The dimensionless frequency is \(\sqrt{U''(R_{\text{eq}})} = \sqrt{3\cdot2^{-1/3}} = 1.54308\), with dimensionless period \(4.07184\); the physical frequency is \(7.55953\sqrt{\epsilon/(m\sigma^2)}\).
    *Correct statement:* do dimensional and dimensionless numbers side by side and state which scaling each belongs to; a dimensionless number that changes when you change the time scale is a red flag.

16. **"Read the period off the plot."**
    *Why it is wrong:* a plot sampled every \(\Delta t = 0.01\ \mathrm{s}\) resolves the period only to about 1 %, and the *turning points* of a discretised trajectory are not exactly at the sample points.
    *Correct statement:* use an event function (`direction`, `terminal`) and the differences of `sol.t_events[0]`. **[exam trap]** — a "period" read from a graph is usually a request for a *measurement*, and the measurement must be reproducible.

17. **"`terminal = True` with `direction = -1` safely stops at the first maximum."**
    *Why it is wrong:* for a body released from rest, \(v(0) = 0\) and \(v\) immediately becomes negative, so there is a pos→neg crossing *at* \(t = 0\); with `terminal = True` the integration stops before it starts and you get an empty or one-point result.
    *Correct statement:* either use `terminal = False` and take all the crossings, or define the event on a quantity that genuinely starts on the correct side of zero.

18. **"Gravity is constant, so the tunnel through the Earth is a constant-acceleration problem."**
    *Why it is wrong:* by the shell theorem, \(g_{\text{in}}(x) = (g/R)x\) — gravity falls *linearly* with depth for a uniform Earth, and the motion is exactly SHM.
    *Correct statement:* \(\ddot x = -(g/R)x\), \(\omega = \sqrt{g/R} = 1.24161\times10^{-3}\ \mathrm{rad/s}\), \(t_c = 1265.13\ \mathrm{s} = 21.09\ \mathrm{min}\), \(T = 5060.50\ \mathrm{s} = 84.34\ \mathrm{min}\) (*official*). The integration window is 84 minutes, not 84 seconds.

19. **"The body tunnels to the centre of the Earth and stops there."**
    *Why it is wrong:* it passes *through* the centre at \(7909.07\ \mathrm{m/s}\) and continues to the other side; the motion is a permanent oscillation with period 5060.50 s.
    *Correct statement:* a trajectory plot shows a spiral-like path through the Earth only because the vertical motion is superimposed on the horizontal penetration; the phase portrait in \((x, v)\) is an ellipse, as SHM requires.

20. **"A plausible-looking answer is probably right."**
    *Why it is wrong:* the official notebook's answer for the thrown body with linear drag is **15.099143517752578 m**, a perfectly presentable number — and physically impossible, since the drag-free maximum height is \(v_0^2/(2g) = 5.092\ \mathrm{m}\) above the launch point (7.092 m above the ground for a launch from 2.0 m), and drag can only *reduce* it.
    *Correct statement:* check the answer against a bound before believing it. The correct model gives 4.6198287041 m at t = 0.6181524383 s, in exact agreement with the closed form.

21. **"Drag can only slow the body down, so the maximum height with drag is below the drag-free one."**
    *Why it is wrong:* that statement is *true* — but it is also the statement that catches misconception 20, because the buggy official model violates it. The trap is assuming that a "smoother" or "more physical-looking" code is automatically better.
    *Correct statement:* whenever a numerical answer surprises you, test it against a bound (\(v_0^2/2g\), \(v_0^2\sin2\theta/g\), \(v_\infty\)) before hunting for a bug — and hunt for the bug in the *model*, not in the solver.

22. **"Bisection is a slow but foolproof method."**
    *Why it is wrong:* it is foolproof only if the function is continuous and changes sign on the bracket; otherwise it converges to a wrong endpoint, or not at all. It also converges only *linearly*: one binary digit per iteration, so \(n\) iterations buy about \(\log_2\) digits — the Danish deck's demo reaches 3 correct decimals after 10 iterations and 6 after 20.
    *Correct statement:* bisection needs a sign change, and its error bound after \(n\) iterations is \((b-a)/2^{n+1}\). If you have a good initial guess, Newton converges quadratically — but it can leave the bracket.

23. **"A smaller time step always gives a better answer."**
    *Why it is wrong:* the step size must be compared with the *natural time scale* of the system (\(\tau = \sqrt{m/k}\), \(\sqrt{R/g}\), the Lennard-Jones period), not with the length of the simulation. A step of 0.01 s is fine for a 2 s oscillator and hopeless for an 84-minute tunnel.
    *Correct statement:* fix \(\Delta t \ll \tau\), then check convergence by halving it and comparing; for a stiff or singular system use an adaptive solver with explicit tolerances (`atol`, `rtol`).

## 7. Calculator specifications

Five calculators. All are built with `Phys.calculator(spec)` (see `CONVENTIONS.md` §6). Every one of them follows the same contract: units shown next to every field, numeric range validation returning `{error: "..."}`, visible intermediate steps, an explicit method explanation, a dimensional or limiting-case check, and a worked test case whose expected answer was computed from the course's own official solutions (`content_SimulatingMotion_Simulation_Problems_Solutions_ipynb.txt`) or re-derived analytically and cross-checked against them.

**Global convention.** The field `g` defaults to **9.81 m/s²** (course convention, `CONVENTIONS.md` §3). Two of the calculators (`drag-quadratic-projectile-range`, `linear-drag-terminal-velocity`) also offer a preset "notebook value 9.82" note, because the Simulation notebooks use \(g = 9.82\). Wherever a numeric answer is quoted below it states which \(g\) was used.

---

### 7.1 `oscillator-period-frequency` — Period and frequency of a mass–spring oscillator

**Governing equation.**
$$m\ddot x + kx = 0 \quad\Longleftrightarrow\quad \ddot x = -\frac{k}{m}x, \qquad \omega_0 = \sqrt{\frac{k}{m}},\qquad T = 2\pi\sqrt{\frac{m}{k}},\qquad f=\frac{1}{T}$$

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `m` | Mass of the oscillator | kg | 1.00 | 0.01 | 0.001 – 1000 |
| `k` | Spring constant | N/m | 10.0 | 0.1 | 0.001 – 1.0e6 |
| `x0` | Initial displacement | m | 0.100 | 0.001 | -100 – 100 |
| `v0` | Initial velocity | m/s | 0.00 | 0.01 | -1000 – 1000 |
| `g` | Gravity (only used for the static sag cross-check) | m/s² | 9.81 | 0.01 | 1.0 – 30.0 |

**What unknown it solves for.** The natural angular frequency \(\omega_0\), the period \(T\), the frequency \(f\), the amplitude \(A\) implied by the initial conditions, and the total mechanical energy \(E = \tfrac12 k A^2\).

**Solve algorithm (plain steps).**
1. Validate: `m > 0` and `k > 0` else return `{error: "Mass and spring constant must both be strictly positive."}`; `g` in range.
2. Compute \(\omega_0 = \sqrt{k/m}\).
3. Compute \(T = 2\pi/\omega_0\) and \(f = \omega_0/(2\pi)\).
4. The general solution for the given initial conditions is
   \(x(t) = A\cos(\omega_0 t + \varphi)\), with
   \(A = \sqrt{x_0^2 + (v_0/\omega_0)^2}\) and \(\varphi = \operatorname{atan2}(-v_0/\omega_0,\;x_0)\).
5. Energy \(E = \tfrac12 m v_0^2 + \tfrac12 k x_0^2\) (compute it this way — it is independent of the phase convention and is the check on \(A\)).
6. Static sag \(x_{\text{sag}} = mg/k\) (reported as a separate informational line only; it does not affect the free oscillation).

**Validation rules.** `m ≤ 0` → `{error: "Mass must be strictly positive (m > 0)."}`; `k ≤ 0` → `{error: "Spring constant must be strictly positive (k > 0)."}`; any field outside its range → `{error: "<field label> must be between <min> and <max> <unit>."}`; non-numeric input → `{error: "<field label> must be a number."}`.

**Intermediate steps displayed.**
- `ω₀ = √(k/m) = √(10.0 / 1.00) = 3.16228 rad/s`
- `T = 2π/ω₀ = 6.28319 / 3.16228 = 1.98692 s`
- `f = 1/T = 0.503292 Hz`
- `A = √(x₀² + (v₀/ω₀)²) = √(0.100² + 0²) = 0.100000 m`
- `E = ½ m v₀² + ½ k x₀² = 0 + ½ · 10.0 · 0.100² = 0.050000 J`

**Method explanation.** Newton's second law for a mass on a Hookean spring gives \(m\ddot x = -k x\). Dividing by \(m\) and comparing with \(\ddot x = -\omega_0^2 x\) identifies \(\omega_0 = \sqrt{k/m}\). The period follows from the identity \(T = 2\pi/\omega_0\). The solution is the harmonic one; the calculator only *evaluates* it, it does not integrate — the whole point of §8 is that this closed form is what the numerical solver must reproduce.

**Verification.**
- *Dimensional:* \([k/m] = (\mathrm{kg\,s^{-2}})/(\mathrm{kg}) = \mathrm{s^{-2}}\), so \(\sqrt{k/m}\) has units \(\mathrm{s^{-1}}\) = rad/s. ✓
- *Limiting case:* \(m \to \infty\) gives \(T \to \infty\) (an infinitely heavy mass oscillates ever more slowly); \(k \to 0\) gives \(T \to \infty\) (no restoring force, no oscillation). ✓
- *Cross-check against the course:* the Simulation notebook's default oscillator is \(m = 1.0\ \mathrm{kg}\), \(k = 10.0\ \mathrm{N/m}\), \(x_0 = 0.1\ \mathrm{m}\), \(v_0 = 0\), i.e. \(\omega_0 = \sqrt{10} = 3.1623\ \mathrm{rad/s}\), \(T = 1.9869\ \mathrm{s}\).

**Worked test case.**
`m = 1.00 kg`, `k = 10.0 N/m`, `x0 = 0.100 m`, `v0 = 0.00 m/s`, `g = 9.81 m/s²`
→ **\(\omega_0 = 3.16228\ \mathrm{rad/s}\), \(T = 1.98692\ \mathrm{s}\), \(f = 0.503292\ \mathrm{Hz}\), \(A = 0.100\ \mathrm{m}\), \(E = 0.0500\ \mathrm{J}\), static sag \(x_{\text{sag}} = 0.981\ \mathrm{m}\).**

---

### 7.2 `euler-vs-euler-cromer` — Step-by-step Euler vs Euler–Cromer vs modified Euler

**Governing equations.**
$$x(t+\Delta t) \approx x(t) + v(t)\,\Delta t \qquad\text{(position update)}$$
$$v(t+\Delta t) \approx v(t) + a(t)\,\Delta t \qquad\text{(velocity update)}$$
with, for the spring, \(a(x) = -\dfrac{k}{m}x\).

The three schemes differ only in *what* is used to advance the position:
- **Euler:** advance \(v\) first, then advance \(x\) with the **old** \(v\).
  \(v_{n+1} = v_n + a(x_n)\Delta t\); \(x_{n+1} = x_n + v_n\Delta t\).
- **Euler–Cromer (symplectic/semi-implicit):** advance \(v\) first, then advance \(x\) with the **new** \(v\).
  \(v_{n+1} = v_n + a(x_n)\Delta t\); \(x_{n+1} = x_n + v_{n+1}\Delta t\).
- **Modified Euler (midpoint / velocity-Verlet-like):** average the acceleration over the step.
  \(x_{n+1} = x_n + v_n\Delta t + \tfrac12 a(x_n)\Delta t^2\); \(v_{n+1} = v_n + a(x_n)\Delta t - \tfrac12\frac{k}{m}(v_n\Delta t)\Delta t\).

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `m` | Mass | kg | 1.00 | 0.01 | 0.001 – 1000 |
| `k` | Spring constant | N/m | 10.0 | 0.1 | 0.001 – 1.0e6 |
| `x0` | Initial displacement | m | 0.100 | 0.001 | -100 – 100 |
| `v0` | Initial velocity | m/s | 0.00 | 0.01 | -1000 – 1000 |
| `dt` | Time step Δt | s | 0.0100 | 0.001 | 1.0e-6 – 1.0 |
| `tEnd` | End time | s | 10.0 | 0.5 | 0.1 – 10000 |

**What unknown it solves for.** The **numerical** trajectory \((x_n, v_n)\) under each of the three schemes, and, for comparison, the **analytic** trajectory \(x_{\text{ana}}(t) = A\cos(\omega_0 t)\). The headline output is the **amplitude drift** of each scheme over the run and the **maximum absolute error** \(|x_{\text{num}} - x_{\text{ana}}|\).

**Solve algorithm (plain steps).**
1. Validate `m > 0`, `k > 0`, `dt > 0`, `tEnd > 0`.
2. Compute the analytic reference: \(\omega_0 = \sqrt{k/m}\), \(A = \sqrt{x_0^2 + (v_0/\omega_0)^2}\), \(\varphi = \operatorname{atan2}(-v_0/\omega_0, x_0)\), \(x_{\text{ana}}(t) = A\cos(\omega_0 t + \varphi)\).
3. Set \(N = \lceil t_{\text{End}}/\Delta t\rceil\). Allocate three position arrays and three velocity arrays.
4. For each scheme, run the loop of §7.2's equations from \(n = 0\) to \(N-1\), recording \(x_n, v_n\) at every step.
5. After each run compute: `amp = max |x_n|` over the run; `maxErr = max |x_n − x_ana(t_n)|`; `finalX = x_N`.
6. Report the three schemes side by side, and flag the physically meaningful verdict: **Euler gains energy (amplitude grows), Euler–Cromer and modified Euler keep the amplitude constant** (they are energy-conserving to the order they are accurate in).

**Validation rules.** `m ≤ 0` or `k ≤ 0` → `{error: "m and k must be strictly positive."}`; `dt ≤ 0` → `{error: "Time step must be strictly positive."}`; `dt > tEnd` → `{error: "The time step is larger than the end time; reduce Δt or extend the run."}`; `tEnd/dt > 2.0e6` → `{error: "Too many steps (> 2 million); increase Δt or shorten the run."}`; out-of-range field → `{error: "<label> must be between <min> and <max> <unit>."}`.

**Intermediate steps displayed.** For each scheme: the analytic \(T = 2\pi/\omega_0\); the number of steps \(N\); the first three rows of the step table (the Danish deck's table format is
`# | t | x | a | v`); the computed amplitude; the computed max error; and a one-line verdict such as
`Euler: amplitude grew from 0.100000 m to 0.164330 m (+64 %) → the scheme ADDS energy.`

**Method explanation.** Euler's method replaces the derivative by a forward finite difference, \(v(t+\Delta t) \approx v(t) + a(t)\Delta t\), i.e. it assumes the acceleration does not change during the step, and then slides the position forward along the *old* tangent. Because the trajectory curves away from that tangent, the numerical point lands slightly outside the true ellipse; repeating this every step makes the amplitude grow without bound — the Danish deck's own result: *"Euler's method causes the amplitude to grow (numerical energy gain)"*. Euler–Cromer uses the *updated* velocity to move the position, which turns the scheme into the symplectic leapfrog and removes the secular energy gain; the Danish deck's diagnosis is *"we overcompensate a little each time"* — the spring is effectively seen as stiffer than it is, so the computed period \(T\) is slightly *shorter*. Modified Euler averages the acceleration over the step and likewise leaves the amplitude constant. All three are compared against the analytic \(A\cos(\omega_0 t+\varphi)\).

**Verification.**
- *Limiting case:* as \(\Delta t \to 0\) all three schemes must converge to the analytic solution; the calculator's own consistency check is that halving \(\Delta t\) must reduce `maxErr` by roughly a factor 2 for Euler and Euler–Cromer (first order) and 4 for modified Euler (second order in the position).
- *Energy check:* \(E_n = \tfrac12 m v_n^2 + \tfrac12 k x_n^2\). For Euler, \(E_n\) must visibly increase over the run; for Euler–Cromer and modified Euler, \(E_n\) must stay within a few per cent of \(E_0\). This is the quantity the phase plot in §8.2 makes visible.
- *Course cross-check:* the Danish deck's Euler–Cromer table (`Δt = 0.03`, `k = 10`, `m = 1`) gives step 1 as \(x_1 = 0.099\), \(v_1 = -0.03\), step 2 as \(x_2 = 0.097\), \(v_2 = -0.06\), step 3 as \(x_3 = 0.095\), \(v_3 = -0.09\); the calculator must reproduce those three rows exactly for `dt = 0.03`.

**Worked test case.**
`m = 1.00 kg`, `k = 10.0 N/m`, `x0 = 0.100 m`, `v0 = 0.00 m/s`, `dt = 0.0100 s`, `tEnd = 10.0 s`
→ **Euler: \(x(10) = 0.161665\ \mathrm{m}\), \(\max|x| = 0.164330\ \mathrm{m}\) (+64 % amplitude growth — energy gain).
Euler–Cromer: \(x(10) = 0.097514\ \mathrm{m}\), \(\max|x| = 0.100010\ \mathrm{m}\) (amplitude constant to 0.01 %).
Modified Euler: \(x(10) = 0.097771\ \mathrm{m}\), \(\max|x| = 0.100010\ \mathrm{m}\) (amplitude constant to 0.01 %).**
Analytic reference: \(\omega_0 = 3.16228\ \mathrm{rad/s}\), \(T = 1.98692\ \mathrm{s}\), \(x_{\text{ana}}(10) = A\cos(3.16228\times 10) = 0.1\times\cos(31.6228) = -0.099455\ \mathrm{m}\).

---

### 7.3 `linear-drag-terminal-velocity` — Linear drag, terminal velocity and settling time

**Governing equations.**
$$m\dot v = -kv - mg \qquad\text{(upward positive, launch upward)}$$
$$\dot v = -\frac{k}{m}v - g \qquad\Longleftrightarrow\qquad \dot v = -\frac{k}{m}\left(v + \frac{mg}{k}\right)$$
$$v(t) = \left(v_0 + \frac{mg}{k}\right)e^{-kt/m} - \frac{mg}{k},\qquad x(t) = x_0 + \frac{m}{k}\left(v_0 + \frac{mg}{k}\right)\left(1 - e^{-kt/m}\right) - \frac{mg}{k}t$$
$$v_{\text{term}} = -\frac{mg}{k}\quad\text{(magnitude } mg/k),\qquad \tau = \frac{m}{k},\qquad t_{\text{half}} = \tau\ln 2$$

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `m` | Mass | kg | 2.00 | 0.01 | 0.001 – 10000 |
| `k` | Linear drag coefficient (force = −k v) | kg/s | 0.500 | 0.001 | 0.001 – 1.0e6 |
| `g` | Gravity | m/s² | 9.81 | 0.01 | 1.0 – 30.0 |
| `v0` | Initial velocity (upward +) | m/s | 10.0 | 0.1 | -1000 – 1000 |
| `x0` | Initial height | m | 2.00 | 0.01 | -1000 – 1000 |

**What unknown it solves for.** The **terminal velocity** (signed, and as a magnitude), the **relaxation time** \(\tau = m/k\), the time to reach any chosen fraction of terminal velocity, the **maximum height** reached (for \(v_0 > 0\)), and the total time of flight back to \(x_0\).

**Solve algorithm (plain steps).**
1. Validate `m > 0`, `k > 0`; `g > 0`; `x0` any value.
2. \(\tau = m/k\); \(v_T = -mg/k\) (signed; negative = downward).
3. \(v(t) = (v_0 + mg/k)e^{-kt/m} - mg/k\).
4. Time to reach a fraction \(p\) of the terminal *speed* (from rest, \(v_0 = 0\)): \(t_p = -\tau \ln(1-p)\). For \(p = 0.5\): \(t_{1/2} = \tau\ln 2 = 0.693147\,\tau\).
5. Maximum height: the peak occurs where \(v(t) = 0\):
   \(t_{\text{peak}} = \tau \ln\!\left(1 + \frac{k v_0}{mg}\right)\), and
   \(x_{\text{peak}} = x_0 + \frac{m v_0}{k} - \frac{m^2 g}{k^2}\ln\!\left(1 + \frac{k v_0}{mg}\right)\).
   **Only if \(v_0 > 0\).** If \(v_0 \le 0\) return `{error: "Maximum height requires an upward initial velocity (v0 > 0)."}`.
6. Total flight time back to \(x_0\): solve \(x(t) = x_0\) for the second root; report it as `tReturn`.

**Validation rules.** `m ≤ 0` → `{error: "Mass must be strictly positive."}`; `k ≤ 0` → `{error: "Drag coefficient must be strictly positive."}`; `g ≤ 0` → `{error: "Gravity must be strictly positive."}`; `v0 ≤ 0` when the peak height is requested → `{error: "Maximum height requires an upward initial velocity (v0 > 0)."}`; out-of-range fields → `{error: "<label> must be between <min> and <max> <unit>."}`.

**Intermediate steps displayed.** `τ = m/k`; `v_T = −mg/k`; the closed-form \(v(t)\) and \(x(t)\) written out with the numbers substituted; the peak-time formula with the log argument evaluated; the resulting `x_peak`; the no-drag comparison `x_peak,no drag = x₀ + v₀²/(2g)` and the percentage shortfall caused by drag.

**Method explanation.** The drag force is assumed *linear in the velocity* (\(F_d = -k v\)), so the ODE is first-order and separable. Writing \(\dot v = -(k/m)(v + mg/k)\) shows the solution is an exponential approach to the terminal velocity \(v_T = -mg/k\), with time constant \(\tau = m/k\). The state of the system is \((x, v)\) and the *dynamics* are \(\dot x = v\), \(\dot v = -kv/m - g\) — the same first-order system `solve_ivp` is given in the Simulation notebook's "maximum point with linear air resistance" cell, where the notebook's own parameters are \(m = 0.200\ \mathrm{kg}\), \(k = 0.3\ \mathrm{kg/s}\), \(g = 9.82\), \(x_0 = 2.0\ \mathrm{m}\), \(v_0 = 10.0\ \mathrm{m/s}\). The calculator gives the *analytic* answer for that problem so that the notebook's numerical result can be checked against it.

**Verification.**
- *Dimensional:* \([mg/k] = (\mathrm{kg\,m/s^2})/(\mathrm{kg/s}) = \mathrm{m/s}\) ✓. \([m/k] = \mathrm{s}\) ✓.
- *Limiting cases:* \(k \to 0\) ⇒ \(\tau \to \infty\), \(v_T \to \infty\), and \(x_{\text{peak}} \to x_0 + v_0^2/2g\) — the vacuum result. \(k \to \infty\) ⇒ the body stops almost immediately and \(x_{\text{peak}} \to x_0 + v_0/k \to x_0\). ✓
- *Physical sanity:* the peak height with drag must be **strictly less** than the vacuum peak; the calculator reports the shortfall in per cent. For the course's notebook parameters the shortfall is large (~35 %), which is a good sign that drag is modelled correctly rather than being a small correction.

**Worked test case.**
`m = 2.00 kg`, `k = 0.500 kg/s`, `g = 9.81 m/s²`, `v0 = 10.0 m/s`, `x0 = 2.00 m`
→ **\(\tau = m/k = 4.0000\ \mathrm{s}\); \(v_T = -mg/k = -39.240\ \mathrm{m/s}\) (39.24 m/s downward); half-time \(t_{1/2} = \tau\ln 2 = 2.77259\ \mathrm{s}\); \(t_{\text{peak}} = \tau\ln(1 + kv_0/mg) = 4\ln(1 + 0.2549) = 0.90808\ \mathrm{s}\); \(x_{\text{peak}} = 2.00 + \frac{2\cdot 10}{0.5} - \frac{4\cdot 9.81}{0.25}\ln(1.2549) = 2.00 + 40.00 - 156.96\times 0.22694 = \mathbf{6.3764\ \mathrm{m}}\).**
Vacuum comparison: \(x_{\text{peak,vacuum}} = 2.00 + 10.0^2/(2\times 9.81) = 7.0916\ \mathrm{m}\); drag costs **10.1 %** of the peak height.

---

### 7.4 `quadratic-drag-projectile-range` — Projectile range with quadratic air resistance (numeric)

**Governing equations.**
$$F_{\text{drag}} = -\frac12\rho A c\, v\,\vec v,\qquad v = |\vec v| = \sqrt{v_x^2+v_y^2}$$
$$\dot x = v_x,\qquad \dot y = v_y$$
$$\dot v_x = -\frac{\rho A c}{2m}\,v\,v_x,\qquad \dot v_y = -g - \frac{\rho A c}{2m}\,v\,v_y$$
Analytic comparison (no drag): \(R = \dfrac{v_0^2\sin 2\theta}{g}\), \(T = \dfrac{2v_0\sin\theta}{g}\), \(H = \dfrac{v_0^2\sin^2\theta}{2g}\).

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `m` | Mass of the projectile | kg | 0.0580 | 0.0001 | 1.0e-5 – 100 |
| `r` | Radius | m | 0.0330 | 0.0001 | 1.0e-4 – 10 |
| `c` | Drag form factor (dimensionless) | — | 0.500 | 0.01 | 0.0 – 2.0 |
| `rho` | Air density | kg/m³ | 1.20 | 0.01 | 0.0 – 5.0 |
| `v0` | Launch speed | m/s | 15.0 | 0.1 | 0.0 – 1000 |
| `theta` | Launch angle above horizontal | ° | 45.0 | 0.5 | -89.0 – 89.0 |
| `g` | Gravity | m/s² | 9.82 | 0.01 | 1.0 – 30.0 |
| `y0` | Launch height | m | 0.00 | 0.01 | -1000 – 1000 |

**What unknown it solves for.** The **range** \(R\) (horizontal distance to the ground), the **flight time** \(T\), the **maximum height** \(H\), the **maximum speed** and the **angle of attack history** (the drag is always anti-parallel to \(\vec v\), so the direction of the velocity vector is the quantity that turns the two-axis problem into a coupled one), each compared with the vacuum values.

**Solve algorithm (plain steps).**
1. Validate `m > 0`, `r > 0`, `rho ≥ 0`, `0 ≤ c ≤ 2`, `v0 ≥ 0`, `|theta| ≤ 89°`, `y0 ≥ -1000`.
2. Compute the cross-section \(A = \pi r^2\) and the constant \(\beta = \rho A c/(2m)\) (units \(\mathrm{m^{-1}}\)).
3. Integrate the four first-order equations with **RK4** in the browser (fixed step \(h = 10^{-4}\ \mathrm{s}\), up to 200 s of flight), detecting the ground crossing by linear interpolation between the last two steps; if \(y\) never reaches \(y_{\text{ground}} = 0\) within 200 s, return `{error: "The projectile did not reach the ground within 200 s. Increase the mass or reduce the drag."}`.
4. Track the maximum \(y\) and the maximum \(|v|\) along the path.
5. Compute the vacuum comparison \(R_0 = v_0^2\sin 2\theta/g\), \(T_0 = 2v_0\sin\theta/g\), \(H_0 = v_0^2\sin^2\theta/(2g)\).
6. Report \(R/R_0\), the peak-height ratio \(H/H_0\), and the **optimal launch angle** found by a golden-section / bisection sweep over \(\theta \in [0°, 90°]\) (the deck's qualitative claim is that the optimum is **below 45°**). Report it as `thetaOpt`.

**Validation rules.** `m ≤ 0` → `{error: "Mass must be strictly positive."}`; `r ≤ 0` → `{error: "Radius must be strictly positive."}`; `rho < 0` → `{error: "Air density cannot be negative."}`; `c < 0 or c > 2` → `{error: "Drag form factor must lie between 0 and 2."}`; `v0 < 0` → `{error: "Launch speed cannot be negative."}`; `|theta| > 89` → `{error: "Launch angle must lie between −89° and +89° (the vertical case is singular)."}`; out-of-range field → `{error: "<label> must be between <min> and <max> <unit>."}`.

**Intermediate steps displayed.**
- `A = π r² = π (0.0330)² = 3.42119e-3 m²`
- `β = ρAc/(2m) = (1.20 × 3.42119e-3 × 0.500)/(2 × 0.0580) = 1.76958e-2 m⁻¹`
- The four ODEs with the numbers substituted.
- The vacuum reference: `R₀ = v₀² sin2θ/g = ...`
- The numerical result: `R = ..., T = ..., H = ...`
- `R/R₀ = ... %` and `θ_opt = ...°` (compared with 45°).
- A note on which \(g\) was used.

**Method explanation.** With quadratic drag the force is *anti-parallel to the velocity vector*, so the horizontal and vertical motions are **coupled through the speed** \(v\): the vertical deceleration depends on the horizontal velocity and vice-versa. That coupling is exactly why no closed form exists and why a numerical solver is required ("Fordi ligningerne er ulineære og koblede, findes der ingen enkel formel for positionen over tid. Løses numerisk" — Danish deck). The calculator integrates the four first-order equations; the analytic no-drag parabola is drawn alongside as the reference curve, and the differences (shorter range, lower apex, steeper descent, optimum below 45°) are the physical results the deck claims.

**Verification.**
- *Dimensional:* \([\rho A c v v_x/m] = (\mathrm{kg\,m^{-3}}\cdot\mathrm{m^2}\cdot\mathrm{m/s}\cdot\mathrm{m/s})/(\mathrm{kg}) = \mathrm{m/s^2}\) ✓.
- *Limiting case:* \(c = 0\) (or \(\rho = 0\)) ⇒ the numerical range must equal the vacuum range \(v_0^2\sin 2\theta/g\) to within the integrator tolerance. The calculator runs this check automatically on every solve and reports `zero-drag self-check: PASS (|R − R₀| < 1e-3 m)`.
- *Physical:* with drag the range must be **smaller** and the optimum angle **below 45°**. Both are asserted and reported.
- *Mass check:* increasing \(m\) at fixed \(v_0\) must *increase* the range (drag is a smaller fraction of the weight). The Danish deck makes this point explicitly ("Massen betyder noget!").

**Worked test case (tennis ball, official parameters).**
`m = 0.0580 kg`, `r = 0.0330 m`, `c = 0.500`, `rho = 1.20 kg/m³`, `v0 = 15.0 m/s`, `theta = 45.0°`, `g = 9.82 m/s²`, `y0 = 0`
→ **\(A = 3.42119\times10^{-3}\ \mathrm{m^2}\), \(\beta = 1.76958\times10^{-2}\ \mathrm{m^{-1}}\); range \(R \approx 17.62\ \mathrm{m}\), flight time \(T \approx 2.004\ \mathrm{s}\), peak height \(H \approx 5.2\ \mathrm{m}\). Vacuum reference \(R_0 = 15.0^2 \sin 90°/9.82 = 22.912\ \mathrm{m}\), so drag removes **23 %** of the range, and the optimal launch angle drops below 45°.**
*(The \(R \approx 17.62\ \mathrm{m}\) figure is computed with the **correct** vertical drag term \(-\beta v v_y\). The course's solution notebook writes the vertical equation with \(v_x\) instead of \(v_y\); see §12 for that defect and the value it produces, 16.22 m.)*

---

### 7.5 `lennard-jones-oscillator` — Dimensionless Lennard-Jones two-atom oscillator

**Governing equations.**
$$V(r) = 4\epsilon\left[\left(\frac{\sigma}{r}\right)^{12} - \left(\frac{\sigma}{r}\right)^6\right],\qquad F(r) = -\frac{\partial V}{\partial r}$$
Dimensionless form (from the course's Problem 3, obtained with \(k_r = \sigma\), \(k_t = \sqrt{m\sigma^2/(24\epsilon)}\)):
$$\frac{d^2R}{dT^2} = \frac{2}{R^{13}} - \frac{1}{R^7},\qquad U(R) = \frac{1}{6R^{12}} - \frac{1}{6R^6}$$
Equilibrium (minimum of \(U\), zero force): \(R_{\text{eq}} = 2^{1/6} = 1.122462\).
Small-oscillation angular frequency about the minimum: \(\omega_{\text{LJ}} = \sqrt{U''(R_{\text{eq}})} = \sqrt{3\cdot 2^{-1/3}} = 1.54308\) in dimensionless time \(T\) (because \(U''(R_{\text{eq}}) = 3\cdot2^{-1/3} = 2.38110\)), so the dimensionless period is \(T_{\text{LJ}} = 2\pi/\omega_{\text{LJ}} = 4.07184\).

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `r0` | Initial separation in units of σ | — | 1.130 | 0.001 | 0.950 – 3.000 |
| `Tmax` | Simulation end time (dimensionless) | — | 100.0 | 1.0 | 1.0 – 1.0e4 |
| `N` | Output points | — | 1000 | 100 | 100 – 20000 |

**What unknown it solves for.** The **dimensionless trajectory** \(R(T)\), the velocity \(V(T) = dR/dT\), the **phase-space orbit** in the \((R, V)\) plane, and the diagnostic verdict on the *type of motion*: **equilibrium** (if \(R_0 = 2^{1/6}\)), **near-harmonic** (elliptical phase orbits, if \(R_0\) is within ~1 % of \(R_{\text{eq}}\)), or **strongly anharmonic** (if \(R_0\) is far from it). Also: the dimensionless force at the initial separation, and the dimensionless potential energy.

**Solve algorithm (plain steps).**
1. Validate `r0 ≥ 0.95` (below that the \(R^{-13}\) term makes the force astronomically large and the integration fails) → `{error: "Initial separation must be at least 0.95 σ (the repulsive core is too stiff to integrate below that)."}`; `Tmax > 0`; `N ≥ 100`.
2. Initial state \(R_0 = r_0\), \(V_0 = 0\) (released from rest).
3. Integrate \(\dot R = V\), \(\dot V = 2/R^{13} - 1/R^7\) with RK4, fixed step \(h = T_{\max}/(N-1)\), or with an adaptive step if the harness permits.
4. Compute the dimensionless force \(F(R_0) = 2/R_0^{13} - 1/R_0^7\) and the dimensionless energy \(U(R_0) = 1/(6R_0^{12}) - 1/(6R_0^6)\).
5. Classify the motion:
   - \(|r_0 - 2^{1/6}| < 10^{-3}\): verdict **"equilibrium — the atom sits at the potential minimum"**.
   - \(|r_0 - 2^{1/6}| \le 0.02\): verdict **"near-harmonic — the phase orbit is an ellipse"**.
   - otherwise: verdict **"anharmonic — the phase orbit is visibly asymmetric, and the period depends on the amplitude"**.
6. Report the minimum and maximum of \(R(T)\) and the oscillation period (time between successive maxima, found by linear interpolation of the sign changes of \(V\)).

**Validation rules.** `r0 < 0.95` → `{error: "..."}` as above; `r0 > 3.0` → `{error: "Initial separation must be at most 3.00 σ."}`; `Tmax ≤ 0` → `{error: "End time must be strictly positive."}`; `N < 100` → `{error: "At least 100 output points are required."}`.

**Intermediate steps displayed.**
- `R_eq = 2^(1/6) = 1.122462`
- `F(R₀) = 2/R₀^13 − 1/R₀^7` with the numbers substituted (this is **0** at \(R_0 = 2^{1/6}\)).
- `U(R₀) = 1/(6R₀^12) − 1/(6R₀^6)`
- `ω_LJ = 1.54308` (dimensionless, \(\sqrt{3\cdot2^{-1/3}}\)) and the corresponding dimensionless period \(T_{\text{LJ}} = 2\pi/\omega = 4.07184\); the physical frequency is \(\omega = \omega_{\text{LJ}}/k_t = 7.55953\sqrt{\epsilon/(m\sigma^2)}\).
- The measured period from the integration, and the ratio to \(T_{\text{LJ}}\).
- The classification verdict string.

**Method explanation.** The Lennard-Jones potential is the standard model for the van der Waals interaction between two non-bonding atoms. The course deliberately rescales \(r = \sigma R\) and \(t = k_t T\) so that all quantities are of order one: this removes the extreme scales (positions of order Å, times of order femtoseconds) that would make a fixed-step integrator either uselessly inaccurate or impossibly slow. Once dimensionless, the *entire* family of motions is governed by the single parameter \(R_0\) — which is the point of Problem 3: the phase-space portrait shows a continuum from "sitting still" through "ellipses" to "wildly anharmonic orbits". The physical parameters given in the sheet are \(\sigma = 4.00\ \text{Å}\), \(\epsilon = 1.77\ \mathrm{kJ/mol}\) for xenon.

**Verification.**
- *Equilibrium check:* at \(R_0 = 2^{1/6}\) the computed force must be zero to machine precision and the trajectory must not move (the course's own comment: *"The particle is in equilibrium... There are very small fluctuations around the value 1.1244"* — note the course prose rounds \(2^{1/6}\) to 1.1244, whereas \(2^{1/6} = 1.122462\); see §12).
- *Force check:* at \(R_0 = 1.13\), \(F = 2/1.13^{13} - 1/1.13^7 = -0.016732\), i.e. a net *attractive* (restoring) force, so the atom moves inward toward \(R_{\text{eq}}\). At \(R_0 = 2.0\), \(F = 2/2^{13} - 1/2^7 = 0.000244 - 0.0078125 = -0.0075684\), also restoring but much weaker, so the period is much longer.
- *Energy check:* in the (dimensionless) conservative system, \(E = \tfrac12 V^2 + U(R)\) must be constant to the integrator's accuracy. The calculator reports the drift of \(E\) as a percentage — a direct measure of the integrator's quality.
- *Limit:* \(R \to \infty\) ⇒ the force → 0 and the atom coasts (free flight). ✓

**Worked test case.**
`r0 = 2.0**(1/6) = 1.122462`, `Tmax = 100`, `N = 1000`
→ **\(F(R_0) = 0\) to machine precision; \(U(R_0) = 1/(6\cdot 1.122462^{12}) - 1/(6\cdot 1.122462^{6}) = -1/24 = -0.0416667\); the trajectory stays at \(R = 1.122462\) with only integrator-level noise (amplitude of order \(10^{-8}\) in \(R\)); verdict: "equilibrium — the atom sits at the potential minimum".**
Second test: `r0 = 2.000`, `Tmax = 100`, `N = 1000` → **the atom oscillates between \(R \approx 1.12\) and \(R \approx 2.00\), the motion is strongly non-sinusoidal, and the phase orbit is visibly asymmetric (not an ellipse) — exactly the course's comment "the oscillations are far from sinusoidal ... the dynamics are very fast when R gets close to its minimum value".**

---
## 8. Simulation specifications

Three canvas simulations, built with the `Phys.canvasStage` pattern in `CONVENTIONS.md` §4/§6. Each has: a paragraph on the physical system, the governing equations written out, the model assumptions, adjustable parameters with ranges, real-time visual feedback on a 2D canvas, at least one graph of a physical quantity, an analytic comparison, written interpretation, and links to the exercises/exam questions it illustrates.

**Global convention.** The canvas draws in SI units with a fixed, non-clipping world window per simulation; the graph panel is a second canvas or a right-hand panel of the same canvas. Colours follow the shared palette in `physics.css`. The default gravity is **9.81 m/s²**; the projectile simulation shows a `g` slider whose default is **9.82 m/s²** to match the course notebooks.

---

### 8.1 `spring-oscillator-euler` — A mass on a spring, integrated three ways

**Purpose.** Let the student *see* the difference between a correct-looking integrator and a correct one. The same physical system (a mass on a Hookean spring) is integrated with plain Euler, with Euler–Cromer, and with `solve_ivp`-equivalent RK45; the three trajectories are overlaid on the analytic \(A\cos(\omega_0 t + \varphi)\), and the phase portraits are shown side by side. This is the single most important picture in the topic: it makes "numerical energy gain" visible.

**Governing equations.**
$$m\ddot x + kx = 0,\qquad \dot x = v,\qquad \dot v = -\frac{k}{m}x$$
$$\text{Euler: } v_{n+1} = v_n + a(x_n)\Delta t,\; x_{n+1} = x_n + v_n\Delta t$$
$$\text{Euler–Cromer: } v_{n+1} = v_n + a(x_n)\Delta t,\; x_{n+1} = x_n + v_{n+1}\Delta t$$
$$\text{Analytic: } x(t) = A\cos(\omega_0 t + \varphi),\quad \omega_0 = \sqrt{k/m}$$

**Model assumptions.** (i) The mass is a point particle on a frictionless horizontal rail, so only the spring force acts. (ii) Hooke's law is linear for all displacements shown (\(|x| \le 1\ \mathrm{m}\) with the default parameters). (iii) No damping, so the true motion is exactly periodic with constant amplitude. (iv) The analytic solution is the exact reference; any deviation of a numerical curve from it is integration error, not model error.

**Adjustable parameters (with ranges).**

| parameter | symbol | range | default |
|---|---|---|---|
| Mass | \(m\) | 0.1 – 10 kg | 1.0 kg |
| Spring constant | \(k\) | 1 – 200 N/m | 10 N/m |
| Initial displacement | \(x_0\) | -0.5 – 0.5 m | 0.1 m |
| Initial velocity | \(v_0\) | -2 – 2 m/s | 0 m/s |
| Time step (Euler/Euler–Cromer) | \(\Delta t\) | 0.001 – 0.1 s | 0.01 s |
| Time span | \(T\) | 2 – 30 s | 10 s |
| Damping coefficient (toggle on) | \(b\) | 0 – 2 kg/s | 0 kg/s |
| Play/pause / reset / speed | — | 0.1× – 4× | 1× |

**What is drawn on the canvas.**
- **Main stage (top, 60 % of the height):** the spring as a coil drawn horizontally between a fixed wall (left) and the mass (a filled square, right); the mass's **equilibrium position** as a dashed vertical line at \(x = 0\); the mass's position as a horizontal slider with a numeric readout \(x\) in m and \(v\) in m/s; a **velocity arrow** whose length is proportional to \(v\) and whose colour indicates sign; the **spring force arrow** \(F = -kx\) pointing left when stretched, right when compressed, scaled so that the arrow length is \(F/(k \cdot 0.1\ \mathrm{m})\) times the equilibrium-position marker.
- **Graph panel (bottom, 40 %):** \(x(t)\) for the *selected* method (Euler / Euler–Cromer / RK45 / analytic) as a coloured curve, with the three other curves available as faint overlays. Axis labels "Time \(t\) (s)" and "Position \(x\) (m)"; gridlines at 0.5 m and 1 s.
- **Phase panel (right-hand inset, 35 % width):** the \((x, v)\) orbit of the selected method, with a moving dot showing the current state and a faint ellipse for the analytic orbit. Axis labels "Position \(x\) (m)" and "Velocity \(v\) (m/s)". An arrow on the orbit shows the direction of time (clockwise for a positive initial displacement, as the deck notes).
- **Legend:** one entry per curve, with the method name and its colour; the analytic curve is drawn as a dashed black line.

**What is graphed.** \(x(t)\) and the phase portrait \(v\) versus \(x\). A readout line under the graph gives the current amplitude estimate \(\hat A = \sqrt{x^2 + (v/\omega_0)^2}\) and the current total energy \(\hat E = \tfrac12 m v^2 + \tfrac12 k x^2\), so the student can watch \(\hat E\) grow (Euler) or stay flat (Euler–Cromer, RK45).

**The analytic comparison that must be shown.** The dashed analytic \(x(t) = A\cos(\omega_0 t + \varphi)\) on the time plot, **and** the analytic ellipse \(v^2 + \omega_0^2 x^2 = \omega_0^2 A^2\) on the phase panel. The Danish deck's four-panel matching quiz ("pair the four phase plots with the correct description") is exactly this picture: analytic = closed ellipse; Euler = outward spiral (energy gain); underdamped = inward spiral (energy loss); low-tolerance numeric = a *polygonal* ellipse (few solver steps).

**Interpretation text (shown under the canvas).**
- *Euler:* "Euler's method causes the amplitude to grow (numerical energy gain). The force is continuous but we compute in small jerks; using the old velocity to move the position over-compensates a little each time."
- *Euler–Cromer:* "Euler–Cromer keeps the amplitude constant. The force is continuous but we compute in small jerks; \(v_{i+1}\) is used to move the position, and we over-compensate a little each time — the spring is seen as slightly stiffer than it is, so the computed period \(T\) is slightly shorter."
- *RK45 / low tolerance:* "The points lie right on top of the analytic solution. The apparent 'corneredness' of the curve is only because the solver chose its own time steps; ask for a dense output grid with `t_eval` and the trajectory becomes smooth."
- *Damping on:* "The phase orbit spirals inward: the system loses energy through the damping term \(b\dot x\). A closed curve in a phase plot means the energy is conserved; a spiral inwards means it is being lost; a spiral outwards means the method is adding energy that the physics does not have."

**Which exercises / exam questions it illustrates.** Simulation notebook cells 1–7 (Euler implementation and the first two plots); Simulation Problems Problem 1c (phase plot of a damped tunnel motion); §7.2's `euler-vs-euler-cromer` calculator; the exam-adjacent item 2019 Q10 (mass between two springs) for the analytic ellipse; and the Danish deck's phase-plot matching quiz.

---

### 8.2 `projectile-with-air-resistance` — Projectile motion with and without drag

**Purpose.** Compare the analytic parabola with the numerically integrated trajectory under quadratic drag, and let the student find the optimal launch angle, which moves *below 45°* when drag is present. This is the most "exam-adjacent" simulation, because projectile range appears in the exam (`kinematics-2d`) while the drag-corrected version is what the lecture actually simulates.

**Governing equations.**
$$\dot x = v_x,\quad \dot y = v_y,\quad \dot v_x = -\frac{\rho A c}{2m}\,v\,v_x,\quad \dot v_y = -g - \frac{\rho A c}{2m}\,v\,v_y,\quad v = \sqrt{v_x^2+v_y^2}$$
Analytic reference (no drag): $y(x) = x\tan\theta - \dfrac{g x^2}{2v_0^2\cos^2\theta}$, range $R = \dfrac{v_0^2 \sin 2\theta}{g}$.

**Model assumptions.** (i) Flat ground at \(y = 0\), no terrain, no wind (unless the wind slider is non-zero). (ii) Quadratic drag with a constant form factor \(c\); the drag force is exactly anti-parallel to the velocity. (iii) No lift, no spin, no Magnus effect. (iv) Constant \(g\) (no variation with height). (v) The projectile is a point mass of constant cross-section; \(A = \pi r^2\).

**Adjustable parameters (with ranges).**

| parameter | symbol | range | default |
|---|---|---|---|
| Mass | \(m\) | 0.001 – 10 kg | 0.058 kg (tennis ball) |
| Radius | \(r\) | 0.005 – 0.10 m | 0.033 m |
| Drag form factor | \(c\) | 0 – 1.5 | 0.50 |
| Air density | \(\rho\) | 0 – 1.5 kg/m³ | 1.20 kg/m³ |
| Launch speed | \(v_0\) | 0 – 100 m/s | 15 m/s |
| Launch angle | \(\theta\) | 0° – 90° | 45° |
| Gravity | \(g\) | 1 – 30 m/s² | 9.82 m/s² |
| Wind (horizontal, +x) | \(u\) | -30 – 30 m/s | 0 m/s |
| Integrator | — | RK45 / RK4 / Euler / Euler–Cromer | RK45 |
| Time step (Euler variants) | \(\Delta t\) | 1e-4 – 0.01 s | 1e-3 s |

**What is drawn on the canvas.**
- **Main stage:** the world in metres, \(x\) to the right, \(y\) up, with a ground line at \(y = 0\), a launch marker at the origin (or at \(y_0\)), and the projectile drawn as a circle of radius \(r\) to scale. A **dashed** parabola shows the no-drag reference path; a **solid** curve shows the simulated path. Where the two differ, the horizontal gap between them is the range loss. A small **drag arrow** at the projectile, pointing exactly opposite to the velocity vector, with length proportional to \(F_d\); a **weight arrow** pointing down with length proportional to \(mg\); and a **velocity arrow** along \(\vec v\). Labels: the current \(x\), \(y\), \(v\), and the flight time.
- **Graph panel:** \(y(x)\) — dashed no-drag parabola vs solid simulated curve — with axis labels "Range \(x\) (m)" and "Height \(y\) (m)".
- **Second graph (toggleable):** speed \(v(t)\) and the vertical component \(v_y(t)\) against time, to show the drag-limited deceleration. Axis labels "Time \(t\) (s)" and "Speed \(v\) (m/s)".
- **Legend:** "with drag (solid)" / "without drag (dashed)" / "drag force" / "weight".

**What is graphed.** The trajectory \(y(x)\) (main), and optionally \(v(t)\) and \(v_y(t)\).

**The analytic comparison that must be shown.** The no-drag parabola in the same axes, with the range and apex both marked on each curve so the differences can be read off directly: drag shortens the range, lowers the apex, makes the descent steeper than the ascent, and moves the optimum launch angle below 45°.

**Interpretation text.**
- "The drag force is always opposite to the velocity. Because the drag is proportional to \(v^2\), it grows rapidly with speed and matters most near the apex of the flight."
- "The two axes are coupled through the speed \(v\): the vertical deceleration depends on the horizontal velocity and vice-versa. That coupling is why no closed form exists and why a numerical solver is required."
- "Because the equations are nonlinear and coupled there is no simple formula for the position as a function of time — it is solved numerically. Air resistance means the projectile does not follow a perfect parabola; the maximum range is typically obtained at an angle lower than 45°, and the path becomes steeper near the end."
- "The mass matters: when the mass is increased (with \(k\) and \(v_0\) held constant), the effect of air resistance becomes relatively smaller, because every force tries to accelerate the object and the total acceleration is the sum of the contributions \(g + a_D\), with \(a_D \propto 1/m\)."
- "With a wind, the trajectory becomes asymmetric: the crosswind is felt more strongly on the slow, high part of the flight than on the fast, low part."

**Which exercises / exam questions it illustrates.** Simulation Problems Problem 2a (tennis ball), 2b (shuttlecock) and 2c (the shuttlecock that must clear the net at 1.55 m and land 5.0 m away); the English deck slides 53–58 (projectile with air resistance, the "party cannon" graph quiz, and the explosion-from-the-origin asymmetry with wind); §7.4's `quadratic-drag-projectile-range` calculator; and the exam item **2024 Q5 / exam-training Q4** (nine projectile trajectories, \(v_0 = 10, 11, 12\ \mathrm{m/s}\), \(\theta = 40°, 50°, 60°\), "without air resistance") — the simulation is the natural extension of that exam item.

---

### 8.3 `forced-oscillator-resonance` — Driven damped oscillator and the resonance curve

**Purpose.** Show that a driven oscillator has two regimes (a transient at the natural frequency and a steady state at the driving frequency), that the steady-state amplitude peaks at a frequency *below* \(\omega_0\) when damping is present, and that the peak sharpens as the damping is reduced. This is the bridge from the deterministic harmonic oscillator to the `harmonic-motion` topic.

**Governing equations.**
$$m\ddot x + b\dot x + kx = A\sin(\omega t)$$
$$\dot x = v,\qquad \dot v = \frac{A\sin(\omega t) - b v - k x}{m}$$
Steady-state (particular) solution:
$$x_{\text{ss}}(t) = \frac{A/m}{\sqrt{(\omega_0^2-\omega^2)^2 + (b\omega/m)^2}}\;\sin(\omega t - \varphi),\qquad \tan\varphi = \frac{b\omega/m}{\omega_0^2-\omega^2}$$
Resonance (undamped) at \(\omega = \omega_0 = \sqrt{k/m}\); with damping the amplitude peak sits at \(\omega_{\text{res}} = \sqrt{\omega_0^2 - b^2/(2m^2)}\) (which exists only if \(b < \sqrt{2}\,m\omega_0\)).

**Model assumptions.** (i) Linear spring, linear viscous damping, sinusoidal driving force. (ii) Steady state is reached only after the transient has decayed; the simulation must be run long enough (or started with `y0 = [0, 0]` and the transient discarded). (iii) The damping is a velocity-proportional force \(-b\dot x\) — the same force law as the boat-drag example in the English deck (slide 23), but here applied to a spring oscillator. (iv) No resonance in the *energy* sense is claimed; the deck's own claim is that "energy is continuously added periodically".

**Adjustable parameters (with ranges).**

| parameter | symbol | range | default |
|---|---|---|---|
| Mass | \(m\) | 0.1 – 5 kg | 0.50 kg |
| Spring constant | \(k\) | 1 – 100 N/m | 10 N/m |
| Damping coefficient | \(b\) | 0 – 3 kg/s | 0.10 kg/s |
| Drive amplitude | \(A\) | 0 – 5 N | 0.10 N |
| Driving frequency | \(\omega\) | 0.1 – 15 rad/s | 2.0 rad/s |
| Simulation end time | \(T\) | 5 – 200 s | 50 s |
| Transient skip time (for the amplitude sweep) | \(t_{\text{skip}}\) | 0 – 100 s | 100 s |

**What is drawn on the canvas.**
- **Main stage:** the oscillator drawn physically (wall, spring, mass) with the driving force arrow oscillating along the motion direction, the spring-force arrow and the damping-force arrow, and the mass's displacement trace "combed" behind it over the last few seconds so the amplitude of the steady state is visible by eye.
- **Graph panel A (time):** \(x(t)\) with the region \(0 < t < t_{\text{skip}}\) shaded and labelled "Transient", the region \(t > t_{\text{skip}}\) labelled "Steady state", and the analytic steady-state sinusoid \(x_{\text{ss}}(t)\) overlaid as a dashed line on the steady-state region only.
- **Graph panel B (phase):** the \((x, v)\) orbit, with the transient trajectory drawn faintly and the last 20 % of it drawn in full colour (this is the notebook's own plotting choice: `plt.plot(x,v,'k-')` for the whole orbit and `plt.plot(x[-500:],v[-500:],'r-')` for the steady-state part). The steady-state orbit is an **ellipse**; the transient spirals into it.
- **Graph panel C (amplitude sweep, the resonance curve):** steady-state amplitude versus \(\omega\), computed by re-running the simulation for \(\omega \in [3, 6]\ \mathrm{rad/s}\) in 200 steps (as in the course notebook) and plotting `np.max(x)` over the post-transient window. The analytic steady-state amplitude curve is overlaid as a dashed line; the peak is marked.
- **Legend:** "transient", "steady state", "analytic steady state", "amplitude sweep (numeric)", "amplitude (analytic)".

**What is graphed.** \(x(t)\), the phase orbit, and the amplitude-versus-frequency curve.

**The analytic comparison that must be shown.** The analytic steady-state amplitude
$$\hat A(\omega) = \frac{A/m}{\sqrt{(\omega_0^2-\omega^2)^2+(b\omega/m)^2}}$$
overlaid on the numerically swept amplitude, and the analytic steady-state sinusoid overlaid on the late-time trace. The agreement between the swept numeric curve and the analytic curve is the demonstration that the simulation is correct.

**Interpretation text.**
- "There are two regimes: transient and steady state. The system oscillates with a mixture of the natural frequency and the driving frequency; damping gradually removes the initial oscillation amplitude; the system eventually settles into a steady oscillation at the driving frequency. No memory."
- "Each term of \(m\ddot x + b\dot x + kx = A\sin\omega t\) represents a physical effect: \(m\ddot x\) is the inertia of the mass, \(b\dot x\) is damping (energy loss), \(kx\) is the restoring spring force, and \(A\sin\omega t\) is the external periodic driving force. The system loses energy through damping but gains energy through the driving force."
- "For the parameters \(k = 10\), \(m = 0.5\), the natural angular frequency is \(\omega_0 = \sqrt{k/m} = \sqrt{20} = 4.47\ \mathrm{rad/s}\). Compare the location of the numeric amplitude peak with \(4.47\ \mathrm{rad/s}\): with damping the peak sits slightly *below* \(\omega_0\), and reducing \(b\) from 1.0 to 0.1 makes the peak narrower and taller."
- "Resonance is the large-amplitude response when the driving frequency matches the natural frequency. It is the same phenomenon as a washing-machine drum shaking, a swing being pushed at the right rate, or a bridge resonating under periodic wind loads."

**Which exercises / exam questions it illustrates.** Simulation notebook cells 30–34 (undamped → damped → forced → strongly damped, and the amplitude sweep); the English deck slides 42–47 (forced oscillations and the resonance curve with \(b = 0.1\) and \(b = 1.0\)); the Danish deck's harmonic oscillator with friction table (underdamped / critically damped / overdamped, \(b^2\) vs \(4mk\)); §7.1's `oscillator-period-frequency` calculator; and, as the exam link, the **`T \propto k^\alpha`** item (2025 Q3 and the identical 202506 paper), which asks the student to *measure* an oscillation period and infer the exponent — exactly what the simulation's period measurement produces.

---
## 9. Exercise index

Every course exercise for this topic. Sources: `content/SimulatingMotion/Simulation Problems.ipynb` (the sheet), `content/SimulatingMotion/Simulation Problems Solutions.ipynb` (the **official answers**), and `content/SimulatingMotion/Simulation notebook.ipynb` (the worked teaching notebook with 36 cells and 27 plots).

### 9.1 Index table

| id | one-line description | concept | required equations | method | official answer | source file |
|---|---|---|---|---|---|---|
| **P1a** | Time for a stone dropped into a straight tunnel through the Earth to reach the centre, when the interior gravity varies linearly with depth | §2.3 (state and first-order system), §2.4 (numerical integration) | \(\dot x = v\); \(\dot v = -\frac{g}{R}x\) | numeric (`solve_ivp` with a terminal event on \(x = 0\)); analytic cross-check via SHM | **1265.13 s** = 21.09 min = 0.35 h | `Simulation Problems Solutions` cells 2–6 |
| **P1b** | Time for the same stone to return to the North Pole | §2.3 (state and first-order system), §2.4 (numerical integration) | same | numeric with a terminal event on \(v = 0\), started with \(v_0 = -10^{-8}\ \mathrm{m/s}\) to avoid an event at \(t = 0\) | **5060.50 s** = 84.34 min = 1.41 h | cells 7–9 |
| **P1c** | Add quadratic air resistance \(-\alpha\,\text{sign}(v)\,v\) with \(\alpha = 1.0\times10^{-7}\ \mathrm{kg/m}\); simulate 50 000 s and draw the phase plot | §2.5 (drag), §2.6 (phase portraits) | \(\dot v = -\frac{g}{R}x - \alpha\lvert v\rvert v\) | numeric; phase plot \(v\) vs \(x\) | **A spiralling motion toward the centre of the Earth** (the physical motion is up and down); the orbit shrinks towards \(x = 0\) | cells 10–13 |
| **P2a** | Trajectory of a tennis ball with quadratic air resistance, compared with the drag-free trajectory | §2.5 (drag), §2.3 (planar state) | \(\dot x = v_x\); \(\dot y = v_y\); \(\dot v_x = -\frac12\rho Av v_x/m\); \(\dot v_y = -g - \frac12\rho Av v_y/m\) | numeric (RK45) + terminal event on \(y = 0\) | The drag-free parabola is visibly longer and higher; with the sheet's parameters the ball lands at ≈ **17.62 m** (correct model) vs 22.91 m without drag | cells 14–18 |
| **P2b** | Same for a shuttlecock (much lighter, similar radius, larger form factor) | §2.5 (drag) | same | numeric | ≈ **6.47 m** with drag vs 22.91 m without; the shuttlecock is slowed dramatically because \(\beta = \rho Ac/(2m)\) is ~10.5× larger than for the tennis ball (0.017696 → 0.186611 m⁻¹) | cells 19–20 |
| **P2c** | Find (by trial and error) the launch of a shuttlecock from height 1.0 m that **just clears** a 1.55 m net 2.0 m away and lands 5.0 m from the launch point | §2.5 (drag), §2.7 (numerical search) | same, plus the event \(y = 0\) | numeric, parameter search | The sheet's own solution uses **\(\theta = 24.3°\), \(v_0 = 18.2\ \mathrm{m/s}\)** and lands at ≈ **5.02 m** — but this pair satisfies the requirement only under the *buggy* drag model in the official cell; with the correct model the same pair lands at ≈ 8.11 m (see §12.1). A correct-model pair that lands at 5.00 m while clearing the net is \(v_0 \approx 9.75\ \mathrm{m/s},\ \theta \approx 26.75°\) (net clearance ≈ 1.66 m) | cells 21–22 |
| **P3a** | Two xenon atoms (one fixed at the origin) released from rest at \(r_0 = 2^{1/6}\); plot \(R(t)\) | §2.4 (numerical integration), §2.7 (dimensionless scaling) | \(\frac{d^2R}{dT^2} = \frac{2}{R^{13}} - \frac{1}{R^7}\) | numeric, dimensionless | **Equilibrium**: the atom stays at the potential minimum \(R = 2^{1/6} = 1.122462\), with only tiny numerical fluctuations | cells 28–31 |
| **P3b** | Same with \(r_0 = 2.0\); plot \(R(t)\) and \(V(t)\) | §2.7 (nonlinearity) | same | numeric | **Oscillatory but far from sinusoidal**; the dynamics are very fast when \(R\) approaches its minimum because the potential grows rapidly for small \(R\) | cells 32–34 |
| **P3c** | Release from 11 values \(r_0 \in [1.130, 1.140]\) step 0.001; plot the \((x, v)\) phase orbits | §2.7 (dimensionless scaling), §2.6 (phase portraits) | same | numeric, 11 runs | **Elliptical orbits** — the expected signature of a harmonic oscillator, consistent with the oscillations staying close to the quadratic minimum of the potential | cells 35–37 |
| **P3d** | Same with \(r_0 \in [1.13, 1.20]\) step 0.01 | §2.7 (nonlinearity), §2.6 (phase portraits) | same | numeric, 8 runs | **The orbits deviate significantly from ellipses and become asymmetric** | cells 38–40 |
| **P3e** | Same with \(r_0 \in [1.1, 3.0]\) step 0.1 | §2.7 (nonlinearity), §2.6 (phase portraits) | same | numeric, 20 runs | A continuum of orbit shapes: small near-harmonic ellipses close to the minimum, strongly distorted orbits further out | cells 41–42 |
| **N1** | Implement Euler's method for the mass–spring system and plot \(x(t)\), \(v(t)\) and the phase plot | §2.4 (integration), §2.6 (phase portraits) | \(x_{i+1} = x_i + v_i h\); \(v_{i+1} = v_i + a(x_i)h\) | hand-rolled Euler loop, \(N = 1000\), \(h = 0.01\) | **The amplitude grows** — the method adds energy. This is the notebook's first plot and the motivating failure | `Simulation notebook` cells 0–2 |
| **N2** | Rewrite \(m\ddot x + kx = 0\) as two first-order equations and solve with `solve_ivp` | §2.4 (integration) | \(\dot x = v\); \(\dot v = -\frac{k}{m}x\) | `scipy.integrate.solve_ivp` | A clean sinusoid of amplitude 0.1 m and period \(T = 2\pi\sqrt{m/k} = 1.98692\ \mathrm{s}\) for the default \(m = 1,\ k = 10\) | cells 3–7 |
| **N3** | Locate the maxima and minima of the oscillation with **events** | §2.6 (events) | event functions with `direction` = ±1 | `solve_ivp(events = [...])`, read `sol.t_events` and `sol.y_events` | 7 maxima and 8 minima in 10 s; the maxima times are printed with the velocities at the events, all of order \(10^{-16}\ \mathrm{m/s}\) (i.e. numerically zero) | cells 8–14 |
| **N4** | A **nonlinear** spring \(m\ddot x = -k_1x + k_3x^3\) with \(m = 0.5\), \(k_1 = 10\), \(k_3 = 3.7\), \(x_0 = 1.0\), \(v_0 = 0\): plot the force curve, the time plot and the phase plot, then find the period with events | §2.7 (nonlinearity), §2.6 (events) | \(m\ddot x = -k_1x + k_3x^3\) | `solve_ivp` + a `maxima` event with `direction = -1`; period from the differences of `sol.t_events[0]`; mean ± SDOM via the `uncertainties` package | **\(T = 1.658023469 \pm 0.000000017\)** s (the notebook's parameters are in SI units, so this is a real time). The phase plot is neither a circle nor an ellipse — a clearly nonlinear regime | cells 15–27 |
| **N5** | A body thrown upward **with linear air resistance** \(m\dot v = -kv - mg\), \(m = 0.200\), \(k = 0.3\), \(g = 9.82\), \(x_0 = 2.0\), \(v_0 = 10.0\): find the highest point | §2.5 (drag), §2.6 (events) | \(\dot x = v\); \(\dot v = \frac{-kv-mg}{m}\) | `solve_ivp` with a **terminal** `maxima` event (`direction = -1`, `terminal = True`) | The notebook prints `top point = 15.099143517752578` m. **This value is wrong**: the notebook's cell divides by neither \(m\) nor anything (it writes `dvdt = -m*g-k*v`). The correct value is **4.6198 m** at \(t = 0.61815\ \mathrm{s}\) (see §12.2) | cells 28–29 |
| **N6** | Forced oscillations: undamped → damped (\(b = 0.5\)) → driven (\(A = 0.1,\ \omega = 2.0,\ b = 0.1\)) → strongly damped (\(b = 1.0\)); plot the transient/steady-state split and the phase orbit | §2.5 (driven oscillator) | \(m\ddot x + b\dot x + kx = A\sin\omega t\) | `solve_ivp` | Clear separation of transient and steady state; the driven case's steady-state orbit is an ellipse at the driving frequency | cells 30–34 |
| **N7** | Amplitude sweep: for 200 values of \(\omega\) in \([3, 6]\ \mathrm{rad/s}\), run past a 100 s transient and record `np.max(x)` | §2.5 (driven oscillator) | same | nested `solve_ivp` loop | A resonance peak; with \(m = 0.5,\ k = 10\) the natural frequency is \(\omega_0 = \sqrt{20} = 4.472\ \mathrm{rad/s}\); increasing \(b\) from 0.1 to 1.0 lowers and broadens the peak | cells 33–34 |
| **N8** | (Danish deck, in-lecture) The chemical bond as a spring: \(m_p = 1.67\times10^{-27}\ \mathrm{kg}\), \(k = 7.8\times10^{2}\ \mathrm{N/m}\), \(x_0 = 10^{-11}\ \mathrm{m}\), \(v_0 = 0\); find the characteristic time by dimensional analysis, then the period with events | §2.7 (natural scales), §2.6 (events) | \(\ddot x = -\frac{k}{m_p}x\) | dimensional analysis for \(\tau = \sqrt{m_p/k}\), then `solve_ivp` with events | \(\tau = \sqrt{m_p/k} = 1.4632\times10^{-15}\ \mathrm{s} \approx 1.5\ \mathrm{fs}\); measured period \(T \approx 9.20\times10^{-15}\ \mathrm{s}\), so \(T/\tau \approx 6.29 \approx 2\pi\) — the check that \(T = 2\pi\sqrt{m/k}\) | Danish deck, "Simulering af kemisk binding" slides |
| **N9** | (Danish deck, in-lecture) Why do we need numerical methods? Bisection on \(x^3 - 10x - 5 = 0\); the notions of interval tolerance and function tolerance | §2.7 (numerical search) | \(f(x) = x^3 - 10x - 5\) | bisection with a sign-change table | Roots \(\approx 3.39,\ -0.51,\ -2.87\); after 10 iterations 3 correct decimals, after 20 iterations 6 | Danish deck slides 4–8 |
| **N10** | (Danish deck, in-lecture) Bisection on \(2x^2 - 8 = 0\) and \(2x^2 + 5x + 4 = 0\) | §2.7 (numerical search) | quadratic formula and bisection | analytic + numeric | \(x = 4\); \(x = -1, -4\) | Danish deck slide 4 |

### 9.2 Worked solution guide — representative exercises

The prose below is **original**. It re-derives the method and quotes the official answer where one exists; it does not reproduce the sheet.

---

#### 9.2.1 BASIC — P3a: the atom released exactly at the Lennard-Jones minimum

**What is given.** Two xenon atoms, one fixed at the origin; the second is released from rest at \(r_0 = \sqrt[6]{2}\). The dimensionless equation of motion is \(\ddot R = 2/R^{13} - 1/R^7\).

**Method.** Numerically integrate the dimensionless system \(\dot R = V\), \(\dot V = 2/R^{13} - 1/R^7\) with \(\dot R(0) = r_0\), \(V(0) = 0\), over \(T \in [0, 1000]\) with 1000 output points, using `rtol = atol = 1e-8`.

**Solution steps.**
1. Compute the equilibrium separation: the force vanishes when \(2/R^{13} = 1/R^7\), i.e. \(R^6 = 2\), so \(R_{\text{eq}} = 2^{1/6} = 1.122462\).
2. Evaluate the force at the initial separation: \(F(2^{1/6}) = 2/(2^{1/6})^{13} - 1/(2^{1/6})^7 = 2/2^{13/6} - 1/2^{7/6} = 0.48828 - 0.44544 \approx 0\). More cleanly: from \(R^6 = 2\) we have \(R^{-7} = R^{-1}/2\) and \(R^{-13} = R^{-1}/4\), so \(F = 2\cdot(R^{-1}/4) - (R^{-1}/2) = 0\) exactly.
3. Integrate. Because the initial velocity is zero and the force is zero at the starting point, the solution stays at \(R_{\text{eq}}\).
4. Confirm with the potential: \(U(2^{1/6}) = \tfrac{1}{6}(2^{-2} - 2^{-1}) = \tfrac{1}{6}(0.25 - 0.5) = -1/24 = -0.0416667\); this is the global minimum of \(U\).

**Verification.** *Energy:* \(E = \tfrac12 V^2 + U(R)\) must be constant; it is, because the force is zero and \(V = 0\) throughout. *Dimensional:* \(U\) is dimensionless by construction. *Physical:* the atom is at the minimum of the interatomic potential, so it is in equilibrium — the answer must be "nothing happens", which is exactly the course's comment.

**Official answer.** "The particle is in equilibrium... There are very small fluctuations around the value 1.1244. The force is zero at this point." *(The course's prose rounds \(2^{1/6}\) to 1.1244; the true value is 1.122462 — flagged in §12.3.)*

**Common mistakes.** (i) Expecting an oscillation because the problem says "simulate the motion". (ii) Using \(\sigma = 4.00\ \text{Å}\) numerically instead of working in dimensionless \(R = r/\sigma\), which mixes scales of \(10^{-10}\ \mathrm{m}\) with times of \(10^{-15}\ \mathrm{s}\). (iii) Setting the initial velocity to something non-zero, which immediately destroys the equilibrium.

---

#### 9.2.2 STANDARD — P1a: the stone down the tunnel to the Earth's centre

**What is given.** A straight tunnel from the North Pole to the South Pole, radius \(R = 6370\ \mathrm{km}\), no air resistance. Inside the Earth the gravitational acceleration varies linearly with depth, so the equation of motion is \(\dot x = v\), \(\dot v = -\frac{g}{R}x\), with \(g = 9.82\ \mathrm{m/s^2}\) (the notebook's value). The stone is dropped from rest at \(x = R\).

**Method.** Two options, used together:
- *Analytic:* the equation \(\ddot x = -\frac{g}{R}x\) is exactly the SHM equation with \(\omega = \sqrt{g/R}\). The stone starts at the maximum displacement \(x = R\) with \(v = 0\), so it executes simple harmonic motion about the Earth's centre. The time to reach the centre is a **quarter period**, \(t_c = \frac{\pi}{2\omega}\).
- *Numeric:* `solve_ivp` over \(t \in [0, 2000]\ \mathrm{s}\) with a **terminal event** on \(x = 0\) (`zero.terminal = True`, `zero.direction = -1`), then read `sol.t_events[0][0]`.

**Solution steps.**
1. \(\omega = \sqrt{g/R} = \sqrt{9.82/(6.370\times10^{6})} = \sqrt{1.5416\times10^{-6}} = 1.24161\times10^{-3}\ \mathrm{rad/s}\).
2. Quarter period: \(t_c = \frac{\pi}{2\omega} = \frac{3.14159265}{2\times1.24161\times10^{-3}} = 1265.13\ \mathrm{s}\).
3. In minutes: \(1265.13/60 = 21.09\ \mathrm{min}\); in hours: \(21.09/60 = 0.35\ \mathrm{h}\) — 21 minutes to the centre of the Earth.
4. Numeric check: the event fires at \(t = 1.265\times10^{3}\ \mathrm{s}\) with \(x \approx -5.2\times10^{-10}\ \mathrm{m}\) and \(v = -7909\ \mathrm{m/s}\). The maximum speed is \(v_{\max} = \omega R = 1.24161\times10^{-3}\times6.370\times10^{6} \approx 7.91\times10^{3}\ \mathrm{m/s}\) — about 8 km/s, which is the *escape* speed from the Earth's surface. (This is not a coincidence: the Earth tunnels so that gravity inside produces the same \(\omega\) that a satellite at the surface would have, and the surface orbital speed is 7.9 km/s.)
5. The full one-way-to-the-other-side time would be \(2t_c = 2530.25\ \mathrm{s}\).

**Verification.** *Dimensional:* \(\sqrt{g/R}\) has units \(\sqrt{(\mathrm{m/s^2})/\mathrm{m}} = \mathrm{s^{-1}}\) ✓. *Limiting case:* if gravity inside were constant at \(g\) (i.e. the Earth had a flat potential), the fall to the centre would take \(\sqrt{2R/g} = \sqrt{2\times6.37\times10^6/9.82} = 1139\ \mathrm{s}\) — **less** than the 1265 s the varying-gravity model gives, which is correct because the gravity weakens as the stone descends. *Cross-check:* the numeric event time agrees with the analytic quarter-period to 4 significant figures.

**Official answer.** "Time taken is 1265.13 s / 21.09 min / 0.35 h."

**Common mistakes.** (i) Treating \(g\) as constant inside the Earth (gives 1139 s). (ii) Forgetting that the tunnel goes *through* the Earth, so the stone passes the centre and continues to the other side. (iii) Using \(R\) in km with \(g\) in m/s², giving a factor-of-1000 error in \(\omega\). (iv) Using `zero.terminal = False`, so the solver runs on and the event time is not the answer.

---

#### 9.2.3 STANDARD — P2c: the shuttlecock that clears the net

**What is given.** A shuttlecock of mass \(m = 5.00\ \mathrm{g}\) and radius \(r = 3.0\ \mathrm{cm}\), drag form factor \(c = 0.55\), launched from height \(y_0 = 1.0\ \mathrm{m}\). It must clear a net of height 1.55 m located 2.0 m away (horizontally) and land 5.0 m from the launch point (horizontally). Air density \(\rho = 1.2\ \mathrm{kg/m^3}\), \(g = 9.82\ \mathrm{m/s^2}\).

**Method.** Numeric simulation with a parameter search, exactly as the sheet prescribes ("trial-and-error, i.e. changing \(v_0\) and \(\theta\) a bit at a time"). For each candidate \((v_0, \theta)\) integrate
\(\dot x = v_x,\ \dot y = v_y,\ \dot v_x = -\beta v v_x,\ \dot v_y = -g - \beta v v_y\) with \(\beta = \rho A c/(2m)\), and stop at the ground with a terminal event on \(y = 0\). Read off the landing \(x\) and, by interpolation, the height \(y\) at \(x = 2.0\).

**Solution steps.**
1. Cross-section: \(A = \pi r^2 = \pi(0.030)^2 = 2.82743\times10^{-3}\ \mathrm{m^2}\).
2. Drag constant: \(\beta = \frac{\rho A c}{2m} = \frac{1.2\times2.82743\times10^{-3}\times0.55}{2\times0.00500} = 0.18665\ \mathrm{m^{-1}}\).
3. Note how large \(\beta\) is: for the tennis ball of Problem 2a, \(\beta = 1.76958\times10^{-2}\ \mathrm{m^{-1}}\). The shuttlecock is dragged ~10.5× harder.
4. Scan \((v_0, \theta)\). Under the **correct** model, one pair that lands at 5.00 m and clears the net with ≈ 1.66 m to spare is \(v_0 = 9.75\ \mathrm{m/s}\), \(\theta = 26.75°\). (Other pairs exist — the constraint set is a curve, not a point: e.g. \(v_0 \approx 10.25\ \mathrm{m/s},\ \theta \approx 46.75°\) also lands at 5.00 m but crosses \(x = 2\) at 2.55 m.)
5. Verify the landing: the terminal event fires with \(x = 5.000\ \mathrm{m}\), \(y \approx 0\).
6. Verify the net clearance: at \(x = 2.0\ \mathrm{m}\), the trajectory height is 1.66 m > 1.55 m. ✓

**Verification.** *Dimensional:* \(\beta v v_x\) has units \(\mathrm{m^{-1}}\cdot\mathrm{m/s}\cdot\mathrm{m/s} = \mathrm{m/s^2}\) ✓. *Physical:* the required launch speed is far below the 22.9 m/s vacuum range would need — the drag is doing most of the work. *Plausibility:* the shuttlecock's high drag means its trajectory is short and its descent steep. *Cross-check:* the sheet's own pair (\(24.3°\), 18.2 m/s) lands at 5.02 m under the buggy model of the official cell; under the correct model the same pair lands at 8.11 m and passes \(x = 2\) at 1.80 m. See §12.1.

**Official answer.** The sheet's cell uses `theta = 24.3 * np.pi/180` and `v0 = 18.20`, with the comment "The above solution was constructed by trial-and-error, i.e. changing v0 and theta a bit at a time."

**Common mistakes.** (i) **Using \(v_x\) instead of \(v_y\) in the vertical drag term** — the exact bug in the official solution cell. (ii) Forgetting that the cross-section is \(\pi r^2\) and that \(c\) is dimensionless, so a units slip gives a factor \(10^6\) error. (iii) Launching from the ground instead of from \(y_0 = 1.0\ \mathrm{m}\). (iv) Checking only the landing point and forgetting the net clearance at \(x = 2.0\ \mathrm{m}\). (v) Using \(g = 9.81\) when the sheet's numbers were produced with 9.82 — a 0.1 % effect that is irrelevant to the answer but matters for reproducing the official cell exactly.

---

#### 9.2.4 HARD — P3c–P3e: the phase-space portrait of the Lennard-Jones atom

**What is given.** The dimensionless Lennard-Jones system \(\ddot R = 2/R^{13} - 1/R^7\), released from rest at a range of initial separations.

**Method.** Integrate each case separately over \(T \in [0, 100]\) with 1000 output points (`rtol = atol = 1e-8`), starting from \([r_0, 0]\), and plot the resulting \((R, V)\) orbits on one set of axes.

**Solution steps.**
1. The dimensionless potential is \(U(R) = \tfrac{1}{6}R^{-12} - \tfrac{1}{6}R^{-6}\); the equilibrium is at \(R_{\text{eq}} = 2^{1/6}\) where \(U = -1/24 = -0.0416667\).
2. Expand \(U\) about the minimum to classify the orbits. With \(R = R_{\text{eq}}(1+\epsilon)\):
   \(U' = -2R^{-13} + R^{-7} = 0\);
   \(U'' = 26R^{-14} - 7R^{-8}\), and at \(R_{\text{eq}}\), \(R^{-6} = \tfrac12\), \(R^{-8} = \tfrac{1}{2}R^{-2}\), \(R^{-14} = \tfrac14 R^{-2}\). So
   \(U''(R_{\text{eq}}) = 26\cdot\tfrac14 R_{\text{eq}}^{-2} - 7\cdot\tfrac12 R_{\text{eq}}^{-2} = (6.5 - 3.5)R_{\text{eq}}^{-2} = 3R_{\text{eq}}^{-2}\).
   Since \(R_{\text{eq}}^6 = 2\), \(R_{\text{eq}}^{-2} = 2^{-1/3}\), so \(U'' = 3\cdot2^{-1/3} = 2.38110\).
3. The linearised equation is \(\ddot\epsilon = -\frac{U''}{1}\epsilon\) (per unit mass in dimensionless units), so \(\omega_{\text{LJ}} = \sqrt{2.38110} = 1.54308\).

   **Cross-check with the standard result:** for the Lennard-Jones potential written as \(4\epsilon[(\sigma/r)^{12} - (\sigma/r)^6]\), the curvature at the minimum is \(V''(r_{\min}) = \dfrac{72\epsilon}{2^{1/3}\sigma^2} = 57.1464\,\epsilon/\sigma^2\) with \(r_{\min} = 2^{1/6}\sigma\), so the physical small-oscillation frequency is \(\omega = \sqrt{V''/m} = \sqrt{72\epsilon/(2^{1/3}m\sigma^2)} = 7.55953\sqrt{\epsilon/(m\sigma^2)}\). Dividing by the course's time scale \(k_t = \sqrt{m\sigma^2/(24\epsilon)}\) gives \(\omega_{\text{LJ}} = \omega k_t = 7.55953/\sqrt{24} = 1.54308\) in the scaled time \(T = t/k_t\) — the same number as \(\sqrt{U''(R_{\text{eq}})} = \sqrt{3\cdot2^{-1/3}}\). The dimensionless *shape* of the phase orbit (ellipse vs asymmetric) is identical either way, which is all that P3c–P3e ask.
4. Therefore, for \(r_0\) within a few per cent of \(R_{\text{eq}}\), the orbit is an **ellipse** (a quadratic potential gives a quadratic energy, and the energy surface \(E = \tfrac12V^2 + U(R)\) is an ellipse in the \((R, V)\) plane).
5. For \(r_0\) far from \(R_{\text{eq}}\), the orbit is visibly **asymmetric**: the atom accelerates violently as it approaches the minimum (where the potential rises steeply) and decelerates slowly as it moves out to the turning point.
6. Qualitative verdicts (the official comments):
   - P3c (\(1.130 \to 1.140\)): *"The solutions look like ellipses which is what you would expect for a harmonic oscillator. This also fits well with the fact that the oscillations stay close to the minimum for the potential energy, which looks quadratic locally."*
   - P3d (\(1.13 \to 1.20\)): *"The solutions begin to deviate significantly from ellipses and are now very asymmetric."*
   - P3e (\(1.13 \to 2.13\)): a family of orbits from nearly circular to strongly lopsided.

**Verification.** *Energy:* \(E = \tfrac12 V^2 + U(R)\) is constant for each run — plot it and it is a horizontal line. *Symmetry:* an ellipse is symmetric about both axes; an asymmetric orbit is not. *Period:* the period measured from successive maxima of \(R(T)\) must increase as \(r_0\) moves away from the minimum (the classical "hardening" behaviour). *Connection to P3b:* the very fast motion near the minimum is exactly what the official comment for P3b describes.

**Common mistakes.** (i) Expecting a single "correct" orbit shape from a family of 11–20 initial conditions. (ii) Overrunning the integration and letting the atom reach \(R < 1\), where \(R^{-13}\) explodes — the course's own scan stops at \(R = 0.95\) for the potential plot. (iii) Forgetting to release from rest (\(V_0 = 0\)); a non-zero \(V_0\) makes the orbits look different. (iv) Plotting \(R\) against \(T\) and trying to read "elliptical" off a time series — the ellipse is a *phase-space* property, visible only in the \((R, V)\) plot.

---

#### 9.2.5 HARD — N4: the period of a nonlinear oscillation, measured with events

**What is given.** \(m = 0.5\), \(k_1 = 10.0\), \(k_3 = 3.7\), \(x_0 = 1.0\ \mathrm{m}\), \(v_0 = 0\); the equation of motion is \(m\ddot x = -k_1x + k_3x^3\).

**Method.** (i) Plot the nonlinear spring force \(F = k_1x - k_3x^3\) against the linear one \(F = k_1x\) to see the departure. (ii) Integrate with `solve_ivp` over \(t \in [0, 10]\) with 1000 points. (iii) Find the maxima with an event `maxima(t, y) = y[1]` with `maxima.direction = -1` (fired when the velocity crosses from + to −). (iv) The period is the mean of the differences of the event times, with the uncertainty from the standard deviation of the mean.

**Solution steps.**
1. Force curve: the cubic term \(k_3x^3\) reaches \(3.7\times1.0^3 = 3.7\ \mathrm{N}\) at \(x = 1.0\ \mathrm{m}\), against a linear force of \(10.0\ \mathrm{N}\) — so the spring is **37 % weaker** than a linear spring at that extension. The notebook's comment: "the spring force deviates from the linear Hooke's law from around \(x = 0.2\)".
2. Integrate: `sol = solve_ivp(f, [t[0], t[-1]], [x0, v0], t_eval = t, events = [maxima], rtol = 1e-8, atol = 1e-8)` with `dvdt = (-k1*x + k3*x**3)/m`.
3. Read `sol.t_events[0]`: \([0,\ 1.65802352,\ 3.31604703,\ 4.97407050,\ 6.63209397,\ 8.29011740,\ 9.94814082]\) s. Note the first entry is \(t = 0\), the release point, which is itself a maximum.
4. Differences: `DT = T[1:] - T[0:-1]` → \([1.65802352,\ 1.65802350,\ 1.65802347,\ 1.65802347,\ 1.65802343,\ 1.65802341]\).
5. `DTm = np.mean(DT)` = \(1.658023469\); `DTstd = np.std(DT, ddof=1)` = \(4.6\times10^{-8}\); `DTsdom = DTstd/sqrt(6)` = \(1.9\times10^{-8}\).
6. `ufloat(DTm, DTsdom)` prints **`1.658023469+/-0.000000017`**.

**Verification.** *Dimensional:* \(k_1 x\) is N (so \(k_1\) is N/m) and \(k_3x^3\) is N (so \(k_3\) is N/m³) ✓. *Comparison with the linear oscillator:* the same mass and \(k_1 = 10\) give \(T_{\text{lin}} = 2\pi\sqrt{m/k_1} = 2\pi\sqrt{0.5/10} = 1.40496\ \mathrm{s}\). The nonlinear period is **1.658 s — 18.0 % longer** (ratio 1.18012). The direction is right: the \(+k_3x^3\) term *softens* the spring, so at a 1 m amplitude the restoring force is weaker than the linear one, the body accelerates more slowly away from the centre and more slowly back towards it, and the period lengthens. An amplitude scan confirms it: \(T/T_{\text{lin}} = 1.00560, 1.02301, 1.05431, 1.10378, 1.18012\) for \(A = 0.2, 0.4, 0.6, 0.8, 1.0\ \mathrm{m}\), against the first-order prediction \(1 + 3k_3A^2/(8k_1) = 1.00555, 1.02220, 1.04995, 1.08880, 1.13875\).

*(A draft note that contradicted this verification stood here in an earlier version of the brief. It is reproduced verbatim, with the correction, in §12.11.)*

- *Plausibility:* the phase plot is "not a circle, and not an ellipse" — a nonlinear oscillator. ✓
- *Statistical:* the spread of the six period estimates is 1 part in \(10^8\), so the SDOM is a meaningful, tiny uncertainty. The notebook's comment: "Note that we have computed the period with a very small uncertainty."

**Common mistakes.** (i) Forgetting that `maxima.direction = -1` selects only the *positive-to-negative* velocity crossing; without it the event fires at every turning point and the "period" comes out as half the true period. (ii) Including \(t = 0\) in the difference array in the wrong way — `T[1:] - T[0:-1]` is the correct pairing. (iii) Using `np.std(DT)` (population, `ddof = 0`) instead of `np.std(DT, ddof = 1)` (sample), which changes the SDOM by \(\sqrt{6/5}\). (iv) Believing the cubic term always softens the spring — for \(x > \sqrt{k_1/k_3}\) it hardens it, and beyond that it destabilises the equilibrium entirely.

---
## 10. Notebook plan

### 10.1 Which existing notebook to reuse, and how

**Reuse the course's own teaching notebook: `content/SimulatingMotion/Simulation notebook.ipynb`** (36 cells, 27 plots, md5 `e09ba7db2b9476f7d116f98f8fdf7061`). It is already the canonical, solution-filled artefact for this topic and it covers every computational idea in §9 (Euler, Euler–Cromer, `solve_ivp`, events, the nonlinear period, the drag maximum, forced oscillation and resonance).

**The two sibling copies are byte-identical to it** — `Exercises and Solutions/Simulation notebook.ipynb` and `Unfilled Notebooks/Simulation notebook.ipynb` have the same md5 `e09ba7db2b9476f7d116f98f8fdf7061` and the same 1 631 881-byte length. They are *not* "the same notebook with and without solutions"; the "unfilled" copy is in fact filled in. **Action for the notebook builder: do not maintain three files.** Keep `content/SimulatingMotion/Simulation notebook.ipynb` as the single source, and either (a) delete the two duplicates, or (b) replace each with a thin stub that imports/executes the canonical one. If both a filled and an unfilled student version are wanted, the unfilled version must be *regenerated* by stripping the code cells from the canonical file, not by copying it.

**Do not reuse `content/SimulatingMotion/Simulation Problems.ipynb` or `Simulation Problems Solutions.ipynb` as-is.** Both contain a stored `SyntaxError` (cell 3 has `m = `, `r = `, `c = ` with empty right-hand sides) and the solutions file additionally contains the two model bugs documented in §12.1 and §12.2. They should be repaired first, then kept as the *problem sheet*, not merged into the teaching notebook.

**Structure of the notebook to keep.** The existing file already has the right spine; keep it and add assertions:

| existing section | cells | what it does | keep / extend |
|---|---|---|---|
| (no heading) | 0–1 | markdown deriving \(\dot x = v\), \(\dot v = -kx/m\), then the hand-rolled Euler loop and the \(x(t)\), \(v(t)\), phase-plot trio | keep; add the energy-drift print and the §10.4 assertions |
| "Numerical solution" (inside cell 0) | 0 | the Euler update and the Euler–Cromer reordering, with the loop snippet | keep; the prose already names Euler–Cromer correctly |
| (untitled) | 2–3 | markdown "the amplitude increases … we need to improve the method", then the Euler–Cromer loop | keep; this is the pedagogical hinge of the whole notebook — add the *third* panel: the RK45 curve on the same axes |
| (untitled) | 4–7 | `solve_ivp` for the same oscillator; prints `sol` (nfev = 218, `t_events: None`) and plots the three curves | keep; add `sol.nfev` comparison and the `atol/rtol` sensitivity cell |
| (untitled) | 8 | markdown on `atol`/`rtol` and the error rule `atol + rtol·|y|` | keep |
| "Determining maxima and minima of solutions" | 9–14 | markdown on events, `direction`, `terminal`, `sol.t_events`, `sol.y_events`; then the damped-driven example with maxima (cell 10, 7 maxima) and minima (cell 12, 8 minima) | keep; the printed maxima positions and the ~1e-16 velocities are the assertions |
| "Determining the period of a nonlinear oscillation" | 15–27 | the nonlinear spring \(m\ddot x = -k_1x + k_3x^3\), force curves, time plot, phase plot, `uncertainties` SDOM on the period | keep; the number `1.658023469+/-0.000000017` is the assertion |
| "Find the maximum point an object" | 28–29 | linear air resistance, terminal `maxima` event | **repair** (see §12.2): `dvdt` is missing the `/m` |
| "Forced oscillations" | 30–34 | undamped → damped → driven → strongly damped, then the 200-point amplitude sweep over \(\omega\in[3,6]\) | keep; add the analytic \(\hat A(\omega)\) overlay |
| (untitled) | 35 | the final cell | check and keep |

### 10.2 Recommended section headings for the published notebook

Use these as the notebook's markdown headings so the website's notebook section and the `.ipynb` agree:

1. **Why simulate?** — the four Danish-deck answers: *dovenskab*, *analytisk løsning for kompliceret*, *ikke-lineære problemer*, *billig optimering*.
2. **From Newton's law to a system of first-order equations** — the state vector \(\mathbf y = (x, v)\).
3. **Euler's method — and why it fails** — the amplitude grows; the phase plot spirals outward.
4. **Euler–Cromer (symplectic) and modified Euler** — the amplitude is conserved; the phase plot closes.
5. **`solve_ivp`: the adaptive workhorse** — `t_span`, `y0`, `t_eval`, `events`, `atol`/`rtol`, `sol.t`, `sol.y`, `sol.t_events`, `sol.y_events`, `sol.nfev`.
6. **Events: maxima, minima, impact, landing** — `direction` = ±1 / 0 and `terminal = True`.
7. **Phase-space portraits as a diagnostic** — closed ellipse vs outward spiral vs inward spiral vs polygon.
8. **A nonlinear oscillator** — period from maxima events, with an SDOM.
9. **Air resistance: linear and quadratic** — the boat model, the projectile with drag.
10. **Forced oscillations and resonance** — transient vs steady state, the \(\omega\)-sweep and the analytic amplitude.
11. **Dimensionless scaling** — the Lennard-Jones system \(R = r/\sigma\), \(T = t/k_t\).
12. **Self-checks** — the assertion table of §10.4, with a green tick per line.

### 10.3 Reusable helper functions

Put these in one clearly marked cell near the top of the notebook (or a `helpers.py` the notebook imports) and use them everywhere. They are the ones the course already writes inline; centralising them is what makes the later cells short.

```python
def make_oscillator(m, k, b=0.0, A=0.0, omega=0.0):
    """Return f(t, y) for m x'' + b x' + k x = A sin(omega t), state y = (x, v)."""
    def f(t, y):
        x, v = y
        return [v, (A*np.sin(omega*t) - k*x - b*v)/m]
    return f

def make_projectile(m, r, c, rho=1.2, g=9.82):
    """Return f(t, y) for a body with quadratic drag; state y = (x, y, vx, vy)."""
    A = np.pi*r**2
    beta = rho*A*c/(2*m)
    def f(t, y):
        x, ypos, vx, vy = y
        v = np.hypot(vx, vy)
        return [vx, vy, -beta*v*vx, -g - beta*v*vy]
    return f

def maxima(t, y):
    """Event: v crosses from + to -, i.e. a maximum of x."""
    return y[1]
maxima.direction = -1
maxima.terminal = False

def minima(t, y):
    """Event: v crosses from - to +, i.e. a minimum of x."""
    return y[1]
minima.direction = 1
minima.terminal = False

def impact(t, y):
    """Event: the body reaches the ground (y = 0)."""
    return y[1]
impact.direction = -1
impact.terminal = True

def euler_step(x, v, h, a):
    """One explicit Euler step; returns (x_new, v_new)."""
    return x + v*h, v + a(x)*h

def euler_cromer_step(x, v, h, a):
    """One Euler-Cromer (symplectic) step; returns (x_new, v_new)."""
    v_new = v + a(x)*h
    return x + v_new*h, v_new

def energy(x, v, m, k):
    """Mechanical energy of a mass-spring system."""
    return 0.5*m*v**2 + 0.5*k*x**2

def phase_plot(t, x, v, ax=None, label=None):
    """Standard (x, v) phase portrait used for every diagnostic in the notebook."""
```

**Two implementation rules that the notebook must follow to stay correct.** (i) The vertical drag term must use the **vertical** velocity: `-beta*v*vy`, never `-beta*v*vx` — this is the bug in the official solution cell (§12.1). (ii) The linear-drag acceleration must be `(-k*v - m*g)/m`, not `-m*g - k*v` (§12.2).

### 10.4 Plots

The notebook already produces 27 plots. Keep every one and add these nine (total 36), each named so the website can reference it:

| # | new plot | what it shows |
|---|---|---|
| 1 | `euler-vs-euler-cromer-vs-rk45.png` | the same oscillator integrated three ways on one axis — the failure of Euler is visible as an amplitude difference, not as an error message |
| 2 | `energy-drift.png` | \(E(t) = \tfrac12mv^2 + \tfrac12kx^2\) for Euler, Euler–Cromer and RK45 on one axis; Euler's line rises to 2.72× its initial value over 10 s, Euler–Cromer's stays flat |
| 3 | `phase-4-panel.png` | the deck's four-panel diagnosis — (a) closed ellipse = energy conserved, (b) outward spiral = numerical energy gain, (c) inward spiral = physical damping, (d) polygonal ellipse = too few steps |
| 4 | `rtol-sensitivity.png` | \(\log_{10}(\text{max error vs analytic})\) against `rtol` for 1e-3, 1e-6, 1e-8 — the line has slope 1, which is the *observed* convergence order |
| 5 | `event-detection.png` | the damped-driven oscillator with the maxima (×) and minima (○) marked, showing 7 maxima and 8 minima in 10 s |
| 6 | `nonlinear-force-curve.png` | \(F = k_1x - k_3x^3\) against \(F = k_1x\), with the turning point marked |
| 7 | `nonlinear-phase.png` | the nonlinear oscillator's phase portrait — neither circle nor ellipse |
| 8 | `projectile-drag-vs-nodrag.png` | the tennis ball and the shuttlecock trajectories against the drag-free parabola, on the same axes |
| 9 | `resonance-sweep.png` | the 200-point amplitude sweep against the analytic \(\hat A(\omega) = \dfrac{A/m}{\sqrt{(\omega_0^2-\omega^2)^2+(b\omega/m)^2}}\), for \(b = 0.1\) and \(b = 1.0\) |

### 10.5 Self-check assertions (expected values)

Every value below was computed from the model, not asserted by hand. Put them in a final "Self-checks" section as `assert` statements with the expected value in the message, so a broken edit fails loudly.

**Euler vs Euler–Cromer** (notebook cells 1 and 3; \(m = 1.0\), \(k = 10.0\), \(x_0 = 0.1\), \(v_0 = 0\), \(N = 1000\), \(h = 0.01\), \(t\in[0,10]\)):
1. `max|x|` under plain Euler over 10 s = **0.164334 m**, i.e. **64 % larger than the initial 0.1 m** — assert `np.max(np.abs(x_euler)) > 0.16`.
2. `max|x|` under Euler–Cromer = **0.100012 m** — assert `abs(np.max(np.abs(x_ec)) - 0.100012) < 1e-4`.
3. Energy ratio \(E(10)/E(0)\): Euler = **2.7169**, Euler–Cromer = **0.99363** — assert `E_euler[-1]/E_euler[0] > 2.5` and `abs(E_ec[-1]/E_ec[0] - 0.99363) < 1e-4`.

**Analytic oscillator** (\(m = 1\), \(k = 10\)):
4. `sol` reports `success: True` and `nfev = 218` for the default `solve_ivp` call on `t_eval = np.linspace(0, 10, 1001)` — assert `sol.success` and `sol.nfev == 218`. (The value changes with the tolerance; the assertion that matters is `sol.nfev > 0`, but pinning 218 catches an accidental change of `t_eval`.)
5. The analytic period \(T = 2\pi\sqrt{m/k} = \mathbf{1.986918\ \mathrm{s}}\) — assert `abs(2*np.pi*np.sqrt(1/10) - 1.986918) < 1e-6`, and separately that the numeric zero-crossing period from `solve_ivp` matches it to 1e-6.

**Events** (damped + driven example, \(m = 0.100\), \(b = 0.050\), \(k = 10.0\), \(A = 0.5\), \(\omega = 4.5\), \(t\in[0,10]\)):
6. `len(sol.t_events[0]) == 7` for the maxima and `== 8` for the minima — assert both.
7. The velocities at the maxima are numerically zero: `max(abs(sol.y_events[0][:,1])) < 1e-14` — the notebook prints values of order 1e-16.
8. The positions at the maxima are `[0.08172433, 0.08081977, 0.06814989, 0.05405180, 0.06192316, 0.06667170, 0.06497939]` — assert `np.allclose(sol.y_events[0][:,0], [...], atol=1e-7)`.

**Nonlinear oscillator** (\(m = 0.5\), \(k_1 = 10\), \(k_3 = 3.7\), \(x_0 = 1.0\), \(v_0 = 0\), \(t\in[0,10]\)):
9. Event times: `[0, 1.65802352, 3.31604703, 4.97407050, 6.63209397, 8.29011740, 9.94814082]` s — assert `np.allclose(sol.t_events[0], [...], atol=1e-7)`.
10. Mean period `1.658023469` s and SDOM `1.7e-8` s — assert `abs(DTm - 1.658023469) < 1e-8` and `DTsdom < 1e-7`. The `uncertainties` package must print **`1.658023469+/-0.000000017`**.
11. The nonlinear period is **longer** than the linear one, \(1.658023\ \mathrm{s} > 1.404963\ \mathrm{s}\) (18.0 % longer — the cubic term softens the spring) — assert `DTm > 2*np.pi*np.sqrt(0.5/10)` and `abs(DTm/(2*np.pi*np.sqrt(0.5/10)) - 1.18012) < 1e-3`.

**Tunnel (Problem 1)** (\(g = 9.82\), \(R = 6.370\times10^{6}\ \mathrm{m}\)):
12. The numeric event time to the centre is **1265.13 s** — assert `abs(tc - 1265.13) < 0.5` s (1 part in 2500), and that the analytic quarter period \(\frac{\pi}{2}\sqrt{R/g}\) agrees to 1e-4 relative.
13. The speed at the centre is **7909.07 m/s**, which equals \(\omega R = \sqrt{g/R}\,R\) — assert `abs(abs(sol.y_events[0][0][1]) - 7909.07) < 1.0`.
14. The full period (North Pole to North Pole) is **5060.50 s = 84.34 min = 1.41 h** — assert `abs(T_full - 5060.50) < 2.0` s.

**Lennard-Jones (Problem 3)**:
15. \(2^{1/6} = \mathbf{1.122462048}\) — assert `abs(2**(1/6) - 1.122462048) < 1e-9`, and that the dimensionless force \(F(R_{\text{eq}}) = 2/R^{13} - 1/R^7\) satisfies `abs(F) < 1e-12` at that separation.
16. The potential at the minimum is \(U(2^{1/6}) = -1/24 = \mathbf{-0.0416667}\) — assert `abs(U - 1/6*(2**-2 - 2**-1)) < 1e-9`.
17. Releasing from rest at \(R = 2^{1/6}\) keeps the atom there: `max|R - 2**(1/6)| < 1e-6` over the run.

**Drag** (corrected models):
18. Linear drag, \(m = 0.200\), \(k = 0.3\), \(g = 9.82\), \(x_0 = 2.0\), \(v_0 = 10.0\): the terminal event gives a top point of **4.6198 m** at **t = 0.61815 s** — assert `abs(top - 4.6198287) < 1e-6` and `abs(t_top - 0.6181524) < 1e-6`. The no-drag maximum is 7.09 m, so the assert also proves the answer is physical: `top < 7.09`.
19. Quadratic drag, tennis ball \(m = 0.0580\), \(r = 0.033\), \(c = 0.50\), \(\rho = 1.2\), launched at 45°, \(v_0 = 15\ \mathrm{m/s}\): range **17.6231 m** — assert `abs(range - 17.6231) < 0.01` m, and that it is **less** than the 22.91 m drag-free range.
20. Shuttlecock \(m = 0.00500\), \(r = 0.030\), \(c = 0.55\), 45°, \(v_0 = 15\ \mathrm{m/s}\): range **6.4747 m** — assert `abs(range - 6.4747) < 0.01` m. The shuttlecock's range is **37 %** of the tennis ball's.
21. Net shot: launch from 1.0 m, clear the 1.55 m net at 2.0 m, land 5.0 m away. A correct-model solution is \(v_0 = 9.75\ \mathrm{m/s}\), \(\theta = 26.75°\): range **4.9990 m** — assert `abs(range - 5.0) < 0.05` m — and the height at \(x = 2.0\ \mathrm{m}\) is **1.662 m** > 1.55 m — assert `y_at_2m > 1.55`. The *marginal* pair \(v_0 = 9.954445\ \mathrm{m/s}\), \(\theta = 23.317052°\) lands at exactly 5.000000 m with a height of 1.550280 m at the net — assert `abs(range - 5.0) < 1e-4` and `abs(y_at_2m - 1.55) < 5e-3`.

**Chemical bond (Danish deck)**:
22. \(\tau = \sqrt{m_p/k} = \sqrt{1.67\times10^{-27}/7.8\times10^{2}} = \mathbf{1.4632\times10^{-15}\ \mathrm{s}}\) — assert `abs(np.sqrt(1.67e-27/7.8e2) - 1.4632e-15) < 1e-18`.
23. The measured period from events is **9.20×10⁻¹⁵ s**, so \(T/\tau = 6.29 \approx 2\pi\) — assert `abs(T/ (2*np.pi*tau) - 1.0) < 0.01`, which is the numerical proof that \(T = 2\pi\sqrt{m/k}\).

---
## 11. Examination relevance

### 11.1 The headline fact

**There is no multiple-choice exam question in the workspace that tests `equations-of-motion` as such.** Every count below was derived by reading the per-question topic tables in `project/docs/exams/papers/*.md` and `project/docs/exams/exams-2024-2025.md`; none is estimated.

| Paper | Items | `equations-of-motion` questions | Evidence |
|---|---|---|---|
| `201705.md` — May 2017, 10018 Physics 1, 4 h | 15 MCQ | **0** | "14 of the 21 curriculum slugs get zero questions in this paper: `uncertainties`, `kinematics-2d`, `equations-of-motion`, …" |
| `201708.md` — Aug 2017 retake, 10018, 4 h | 15 MCQ | **0** | same list, `equations-of-motion` included |
| `201905.md` — May 2019 | 19 MCQ | **0** | "…have **no** question in this paper — `uncertainties`, `equations-of-motion`, …" |
| `202005.md` — May 2020 | 18 MCQ | **0** | same zero list, `equations-of-motion` included |
| `summer2024.md` — 23 May 2024, 10060, 2 h | 14 MCQ | **0** | "Everything else in the 21-topic list (equations-of-motion, work-and-energy, …) has **no** question in this paper." |
| `dec2024.md` — Dec 2024, 4 h | 26 MCQ | **0** | "…examined at all: `equations-of-motion`, `work-and-energy`, …" |
| `dec2025.md` — 22 Dec 2025 | 24 MCQ | **0** | "…slugs this paper never reaches are `equations-of-motion`, `potential-energy`, …" |
| `examstraening2024.md` — Dec 2024 training paper | 20 MCQ | **0** | "Ten course topics are **not** tested at all in this paper: `work-and-energy`, `equations-of-motion`, …" |
| `examstraening2025.md` — training paper | 20 MCQ | **0** | same ten not tested, `equations-of-motion` included |
| `examtraining2025.md` — training paper with worked solutions | 20 MCQ | **0** | "Slugs with no question in this paper (10 of 21): `equations-of-motion`, `potential-energy`, …" |
| `combined.md` — cross-paper index | — | **0** | `equations-of-motion` in the zero list |
| `examprep.md` — Lecture 13 exam-prep deck | 0 (no questions) | **0** | "The deck contains **no exam questions**" |
| `quizzes-glossary.md` — quiz collection + glossary | 9 quizzes | **1 (a quiz, not an exam)** | Quiz 9 is titled "Equations of motion" and is filed under this slug: "Setting up and integrating the equations of motion; numerical simulation of a dynamical system rather than a closed-form solution". |

**Total across all eleven exam papers: 0 questions.** The **one** direct hit in the whole workspace is **Quiz 9 in `Exams/all quizzes.pdf`** — a course quiz, not an examination paper, with no answer key in the text layer. `exams-2024-2025.md` §4.3 states the same conclusion in its own words: "Not examined at all in 2024 or 2025: `energy-conservation`, `gravitation`, `thermodynamics`, **`equations-of-motion`**, …".

**Do not read this as "not examinable".** The exam format is 14–26 multiple-choice items covering the **whole course in one paper** (the course overview deck `E26__00` says "4 timers eksamen, multiple choice spørgsmål i stof fra hele kurset (både forår og efterår)"), so a numerical-methods item *can* appear — it just has not appeared in the eleven papers on file. What the papers show is that the topic is examined **through its neighbours**, not through itself.

### 11.2 Adjacent items — where this topic's ideas actually surface

These are the questions a student preparing for this topic should study. Each is counted by name and number from the per-question tables.

**Trajectory / kinematics items (the systems-of-equations half of the topic):**
- **Summer 2024 Q5** (`summer2024.md`) — nine projectile trajectories, \(v_0 \in \{10,11,12\}\ \mathrm{m/s}\), \(\theta \in \{40°,50°,60°\}\), "which one lands on the marked impact point". Answer **F** (11 m/s and 60°). *Trap:* 40° and 50° give the identical range at a given speed, so range alone cannot pick the angle.
- **Summer 2024 Q6** — dimensional analysis: "a model \(a = f(m,v,L,g,F)\) is examined; which expressions are natural length scales \(\lambda\) and time scales \(\tau\)?" Answer **B, D, F, H**. This is the closest thing to an `equations-of-motion` item in any paper: it asks for the *natural scales of a model equation*, which is exactly what the Danish deck does with the chemical bond (\(\tau = \sqrt{m_p/k}\)). `summer2024.md` says the item "would also sit comfortably in `equations-of-motion`, where dimensionless scaling of a model appears", and `exams-2024-2025.md` §7.4 records the same judgement.
- **Dec 2024 training Q4** (`examstraening2024.md`) — the same nine-trajectory question, answer **F**. The item is byte-identical to Summer 2024 Q5.
- **Training paper 2025 Q4** (`examstraening2025.md` and `examtraining2025.md`) — the same nine-trajectory question again, answer **F** (11 m/s and 60°).
- **Summer 2025 Q6** (`exams-2024-2025.md`) — a bird dives and flies low at constant horizontal speed; "which graph of the vertical acceleration \(a_y\) can describe the whole motion?" Answer **C**. `examprep.md` §4 flags this item with `equations-of-motion` as a close secondary tag: "the topic slug assigned here is `kinematics-1d` (motion graphs), with `equations-of-motion` as a close secondary." This is the *read the acceleration off a simulation* skill of §2.2 in disguise.

**Oscillator items (the state-vector, period and event half of the topic):**
- **Summer 2025 Q3** — "the oscillation time \(T\) depends on a parameter \(k\); five \((k,T)\) data pairs are given and \(T \propto k^\alpha\); find \(\alpha\)". Answer **E** (\(\alpha = -0.50\)). The physical context is the spring oscillator; the tested skill is a log–log fit. `exams-2024-2025.md` §7.4 notes the topic could equally be filed under data analysis.
- **Summer 2025 Q10** — string tension on a pendulum when the string is horizontal, given the bob's initial horizontal speed. Answer **F** (80.4 N). Energy conservation to the horizontal position plus the radial equation — the same two-equation structure as the numeric oscillator, done by hand.
- **Dec 2024 Q4** — period of a physical pendulum at a **45° amplitude**, "where the small-angle approximation no longer holds". Answer **G** (1.70 s, against the small-angle 1.64 s). This is the exact failure mode of the small-amplitude assumption that the numeric nonlinear oscillator of §9.2.5 quantifies: the nonlinear period is 18.0 % *longer* than the linear one for \(k_3 = +3.7\) (the cubic term softens the spring).
- **May 2017 Q9** (`201705.md`) — period of a physical pendulum from its moment of inertia and centre-of-mass distance. Answer **B**. Trap: using \(2\pi\sqrt{L/g}\) instead of \(2\pi\sqrt{I/(M g r_{\text{CM}})}\).
- **Aug 2017 Q11** (`201708.md`) — angular acceleration as a function of angle for a released physical pendulum, with \(\alpha = 0\) at the bottom. Answer **A** (Figure A).
- **Summer 2024 Q12** — the \(\omega\)-versus-\(y\) curve of a falling box spinning a massive pulley, \(\omega \propto \sqrt{y}\). Answer **C**. Same shape as the resonance sweep of §8.3: a square-root law read off a simulation.

**Drag items (the air-resistance half of the topic):**
- **Training 2025 Q8** (`examstraening2025.md`, `examtraining2025.md`) — "magnitude of the air-drag force on a skier sliding at *constant* speed down a 21.3° slope with kinetic friction coefficient 0.100". Answer **D** (265 N). The correct balance is \(F_{\text{air}} = mg(\sin\theta - \mu_k\cos\theta)\); the traps are omitting friction and using \(mg\) instead of \(N = mg\cos\theta\) inside the friction term (→ 258 N). This is the *force* that §2.5 and §8.2 turn into an acceleration.
- **Training 2024 Q8** and **training 2025 Q9** — the same skier question, answer **D** (265 N) / **G** (0.10) respectively.
- **Training 2024 Q13 / training 2025 Q13 / training 2025 Q13** — "temperature rise of an 8.0 mg raindrop falling 1.0 km while slowed by a constant drag force of \(1.4\times10^{-4}\ \mathrm{N}\)". Answer **F** (4.2 K); option **B (1.1 K)** is a distractor. This tests the *work done against drag*, which is the energy half of the drag model.

**Model-assumption items:**
- **May 2020 Q8** (`202005.md`) — "which assumptions a net-force model needs (idealise friction, air drag, taut string)". Answer **E** (all three). This is the §2.5 "Assumptions and validity" line of this brief, in the exam's own words.

### 11.3 Recurring question types for this topic

1. **Build the model, then simplify it honestly.** The exam asks which assumptions are legitimate (May 2020 Q8) and which analytic limit applies (Dec 2024 Q4's finite-amplitude pendulum vs the small-angle formula). Both are the same skill: know what your model gives up.
2. **Natural scales and dimensional consistency.** Summer 2024 Q6 asks for the natural length and time scales of a model equation. The Danish deck's chemical-bond example (\(\tau = \sqrt{m_p/k} \approx 1.5\ \mathrm{fs}\)) is the same idea with a worked number.
3. **Reading a graph of a derived quantity.** Nine-trajectory families (Summer 2024 Q5, and the two training repeats), the \(\omega(y)\) curve (Summer 2024 Q12), the \(a_y(t)\) graphs (Summer 2025 Q6). Every one of these is a phase-space or trajectory plot that a student who has run the simulation can read off directly.
4. **Scaling laws from data.** Summer 2025 Q3 (\(T \propto k^\alpha\)). A numerical sweep of the period against \(k\) produces the same power law without ever fitting a log–log plot.
5. **Force balance with drag.** The skier items and the raindrop items: constant speed or work against a drag force.

### 11.4 Traps that recur in the adjacent items

- **Range alone cannot identify a launch angle** — 40° and 50° give the same range (Summer 2024 Q5). The same trap appears in the numeric exercises: a trajectory must be identified by its *shape*, not by one number.
- **The small-angle/small-amplitude assumption is silently wrong at large amplitude** — Dec 2024 Q4's 1.64 s vs 1.70 s is a 3.7 % effect. The numeric nonlinear oscillator gives an 18.0 % effect for \(k_3 = +3.7\) at \(x_0 = 1\ \mathrm{m}\); the size of the error grows with amplitude, so it cannot be dismissed.
- **Forgetting the mass in a force balance** — the drag terms in §2.5 are \(\frac{\rho A c}{2m}v^2\); dropping the \(m\) changes the answer by orders of magnitude. The exam's version of this trap is using \(mg\) instead of \(mg\cos\theta\) for the normal force.
- **Confusing a state variable with a derived one.** \(v = \dot x\) is a *state*, not an output to be recomputed; the trapezoid/area argument (Summer 2025 Q3's "area under the v–t graph plus the initial position") is the discrete analogue.
- **Treating a numerical result as exact.** Every numeric answer in this topic carries a tolerance: `atol + rtol·|y|` for the solver, and the SDOM on the measured period. The exam's equivalent is the uncertainty-propagation items (Summer 2024 Q1–Q2).

### 11.5 What to revise first

Ordered by exam value per minute spent:

1. **Newton's second law as a system of equations** — write \(\dot x = v\), \(\dot v = F/m\) without hesitation. This is the gateway to every item in §11.2 and it is 5 minutes of work.
2. **The harmonic oscillator** — \(\omega_0 = \sqrt{k/m}\), \(T = 2\pi\sqrt{m/k}\), and the amplitude/period dependence. Summer 2025 Q3 and Q10, Dec 2024 Q4, May 2017 Q9.
3. **Air resistance, both laws** — \(F_d = -bv\) and \(F_d = -\frac12\rho A c\,v^2\), and the constant-speed force balance with them. The training-paper skier items.
4. **Dimensional analysis and natural scales** — Summer 2024 Q6, and the \(\sqrt{m/k}\) argument.
5. **Only then** the numerical machinery itself — `solve_ivp`, events, tolerances. This is the lowest-yield part for exam marks but it is the part this topic exists to teach, and it is what makes items 1–4 fast and safe.

**A caution on the exam format.** The paper is 14–26 multiple-choice items over the whole course, with negative marking and a neutral "Do not know", and several items have **more than one correct option**. The topic's own exercise sheet (`Simulation Problems.ipynb`) is a *programming* sheet with no multiple-choice component at all. The exam therefore cannot test "write a `solve_ivp` call"; it can only test the physics that the simulation demonstrates. That is the argument for keeping the analytic derivations of §4 alongside the code.

---
## 12. Uncertainties and open questions

### 12.1 Confirmed defect — the vertical drag term in the official solutions uses the wrong velocity component

**Where.** `content/SimulatingMotion/Simulation Problems Solutions.ipynb` (and its extracted dump `project/extracted/notebooks/content_SimulatingMotion_Simulation_Problems_Solutions_ipynb.txt`), the cells that simulate the tennis ball, the shuttlecock and the net shot.

**What the sheet specifies** (the problem statement in `Simulation Problems.ipynb`): the vertical equation of motion is
\[
\dot v_y = -g - \frac{\rho A c}{2m}\,v\,v_y .
\]

**What the solution cell writes:** the vertical term uses `vx*v` instead of `v*vy`, i.e.
\[
\dot v_y = -g - \frac{\rho A c}{2m}\,v\,v_x .
\]
The drag is then applied to the vertical acceleration with a horizontal velocity factor. Since \(v = \sqrt{v_x^2 + v_y^2}\) is computed correctly but the *component* used is wrong, the result is neither the ballistic case nor the correct drag case.

**Measured consequences** (all recomputed with `solve_ivp`, `rtol = atol = 1e-10`, \(\rho = 1.2\ \mathrm{kg/m^3}\), \(g = 9.82\ \mathrm{m/s^2}\)):

| case | parameters | buggy model | correct model | drag-free |
|---|---|---|---|---|
| Tennis ball, 45°, \(v_0 = 15\ \mathrm{m/s}\) | \(m = 0.0580\), \(r = 0.033\), \(c = 0.50\) | 16.2157 m | **17.6231 m** | 22.91 m |
| Shuttlecock, 45°, \(v_0 = 15\ \mathrm{m/s}\) | \(m = 0.00500\), \(r = 0.030\), \(c = 0.55\) | 5.5439 m | **6.4747 m** | 22.91 m |
| Net shot, 24.3°, \(v_0 = 18.2\ \mathrm{m/s}\), from 1.0 m | \(m = 0.00500\), \(r = 0.030\), \(c = 0.55\) | 5.0166 m | **8.1098 m** | — |

**Why it matters most for P2c.** The official cell's own comment says "The above solution was constructed by trial-and-error, i.e. changing \(v_0\) and \(\theta\) a bit at a time", and the trial-and-error was done *against the buggy model*. The pair \(\theta = 24.3°\), \(v_0 = 18.2\ \mathrm{m/s}\) lands at 5.02 m **under the buggy model**, which is why it was accepted. Under the correct model the same pair lands at 8.11 m — 62 % too far — and the sheet's stated requirement (land 5.0 m from the launch point) is not met.

**A correct-model parameter set that does satisfy the requirement**, found by the same trial-and-error procedure but against the fixed model: \(v_0 \approx 9.75\ \mathrm{m/s}\), \(\theta \approx 26.75°\) gives a range of 4.9990 m and a height of 1.662 m at \(x = 2.0\ \mathrm{m}\) (net 1.55 m, so it clears by 0.11 m). A second valid pair is \(v_0 \approx 10.25\ \mathrm{m/s}\), \(\theta \approx 46.75°\), range 5.0002 m, height 2.550 m at the net; the *marginal* pair \(v_0 = 9.954445\ \mathrm{m/s}\), \(\theta = 23.317052°\) lands at exactly 5.000000 m with a height of 1.550280 m at the net, i.e. it just clears. The constraint set is a curve, not a point, so any pair on it is an acceptable answer.

**Recommended action.** Fix the vertical term to `v*vy` in the solutions notebook, re-run the trial-and-error, and replace the quoted pair. The brief quotes the correct-model numbers throughout; a reader who checks the current notebook will see different values and should be told why (this paragraph).

### 12.2 Confirmed defect — the linear-drag cell in the teaching notebook drops the division by \(m\)

**Where.** `content/SimulatingMotion/Simulation notebook.ipynb`, cell 29 (`Find the maximum point an object`), and the byte-identical copies in `Exercises and Solutions/` and `Unfilled Notebooks/`.

**What the cell's own markdown says** (cell 28): the model is \(m\dot v = -kv - mg\), so \(\dot v = \frac{-kv-mg}{m}\).

**What the code writes:**
```python
dvdt = -m*g-k*v
```
The `/m` is missing. The acceleration is therefore off by a factor \(m = 0.200\) — it is 5× too large, and it also uses the *wrong* units (it is an acceleration in m/s² built from a force in N).

**The stored output is physically impossible.** The cell prints `top point = 15.099143517752578` m at \(t = 3.09\ \mathrm{s}\). The *drag-free* maximum height for the same launch (\(x_0 = 2.0\ \mathrm{m}\), \(v_0 = 10.0\ \mathrm{m/s}\), \(g = 9.82\)) is
\[
h_{\max} = x_0 + \frac{v_0^2}{2g} = 2.0 + \frac{100}{19.64} = 7.0916\ \mathrm{m}.
\]
**Air resistance can only reduce the height.** A stored answer of 15.10 m is therefore impossible under any drag model, which is the cleanest possible proof that the code and its own prose disagree. The 15.099143517752578 value reproduces exactly under the buggy line, confirming the diagnosis.

**The correct answer**, with `dvdt = (-k*v - m*g)/m`:
- **top point = 4.6198287041 m**
- at **t = 0.6181524383 s**

**Recommended action.** Change one line in cell 29 and re-run. The brief and §9.2 quote the corrected pair (4.6198 m at 0.61815 s) and §10.5 assertion 18 pins it.

### 12.3 Confirmed inconsistency — the Lennard-Jones equilibrium is stated as "1.1244" in the prose but equals 1.122462

**Where.** `content/SimulatingMotion/Simulation Problems Solutions.ipynb`, the P3a cell, whose comment reads "There are very small fluctuations around the value 1.1244. The force is zero at this point."

**The arithmetic.** The dimensionless Lennard-Jones equilibrium satisfies \(2/R^{13} = 1/R^7\), i.e. \(R^6 = 2\), so
\[
R_{\text{eq}} = 2^{1/6} = \mathbf{1.122462048309373}.
\]
"1.1244" is wrong in the third decimal place — it looks like a mistyped \(2^{1/6}\), possibly confused with \(2^{1/8} = 1.0905\) or a transcription slip. The subsequent P3c–P3e sweeps use \(r_0 \in [1.130, 1.140]\) and \([1.13, 1.20]\), all of which are *above* the true equilibrium by 0.7–7 %, so the qualitative verdicts (ellipses near the minimum, asymmetric orbits further out) are unaffected.

**Recommended action.** Correct the prose to "1.1225" (or "2^{1/6}") and re-run. §10.5 assertion 15 pins \(2^{1/6} = 1.122462048\).

### 12.4 Confirmed defect — stored `SyntaxError` in the problem sheet and the solutions

**Where.** `content/SimulatingMotion/Simulation Problems.ipynb` and `content/SimulatingMotion/Simulation Problems Solutions.ipynb`, cell 3 in each: the parameter assignments `m = `, `r = `, `c = ` have empty right-hand sides.

**Impact.** The notebooks cannot execute from the top without editing that cell. `CURRICULUM.md` already lists this as a known defect ("has a stored error"). Anyone using these notebooks as the exercise material for this topic must fix the cell first, or the first code cell raises `SyntaxError` before the physics starts.

**Recommended action.** Fill in the parameters — for the P2 problems they are the tennis-ball and shuttlecock values in §9.1 (and for P1/P3 the corresponding ones) — and clear the stored output.

### 12.5 Open question — which source file carries the "kinematic derivation"?

The topic-source list in `project/docs/topic-sources.json` names
`project/extracted/text/Slides_Thermo2_Kinematic_derivation_pdf.txt` as a source for this topic. **The file does not contain kinematics.** It is a kinetic-theory / ideal-gas derivation (RMS speed, mean free path, equipartition, \(PV = NkT\)) — the standard derivation of the temperature–velocity relation used in thermodynamics. It was read for this brief and confirmed to be off-topic.

**Consequences.** (i) The topic has **no dedicated analytic-kinematics derivation deck** in the source list; the analytic material in §4 of this brief comes from the Lecture 7 decks and from the standard textbook treatment. (ii) The file is genuinely useful elsewhere and should be re-filed under `thermodynamics`. (iii) Either the source manifest entry is wrong, or a genuinely kinematic deck exists elsewhere and has not been found.

**Action.** Re-point the `equations-of-motion` entry in `topic-sources.json` at the two real Lecture 7 decks plus the Danish numerical-simulation deck, and move the Thermo 2 file to the `thermodynamics` source list.

### 12.6 Open question — who lectured Lecture 7, and on which date?

The two decks for this lecture have different authors and different dates:
- `Slides_Lecture7_Eq_of_Motion_after_pdf.txt` — **Mayank Jain**, "Tuesday 27/3-2026", DTU Physics (PF), 60 slides, in English.
- `allSlides_Lecture_7_Equations_of_Motion_with_notes_pdf.txt` — **Alexander Bagger**, Lektor, DTU Fysik, "Forårs-forelæsning #7 Bevægelsesligninger", "Uge 7 Kap. 15", with Danish notes.
- `allSlides_10060_Numerisk_simulering_F2026_efter_pdf.txt` — the Danish "Bevægelsesligninger (numeriske løsninger)" deck for 10060 Fysik 1 PG F2026, with the programme table placing **19/03** on "ch.15 Bevægelsesligninger" and **26/03** on "ch.7 Arbejde og energi".

So there are two distinct "Lecture 7"s (the English course's own week-7 lecture on 27/3 and the Danish 10060 PG course's week-7 lecture, scheduled 19/03 or 26/03 depending on which programme table is used). The header table of this brief names both, with the dates as stated on the decks. **Whether the two courses share the lecture or run parallel versions is not established by the sources.** The brief's header states the lecturer and date exactly as the deck states them, and names both decks, so no single attribution is asserted.

### 12.7 Open question — the "exercise sheet" numbers for P1(c) are under-specified

The P1(c) part adds a quadratic air-resistance term \(-\alpha\,\text{sign}(v)\,v\) with \(\alpha = 1.0\times10^{-7}\ \mathrm{kg/m}\) and asks for a 50 000 s simulation. The official answer is a qualitative verdict ("a spiralling motion toward the centre of the Earth") with no numeric value. Two details are not stated in the extracted text: (i) whether the 50 000 s window starts at the tunnel mouth with \(v_0 = 0\), and (ii) the axis convention (the solution says "toward the centre", i.e. the spiral is in the \((x,v)\) phase plane and shrinks towards \(x = 0\)). A student reproducing the plot will match the qualitative verdict; matching the exact plot requires guessing the convention. **Flagged so the website does not present one specific figure as *the* answer.**

### 12.8 Open question — the exact meaning of the `Simulation notebook` cell 35 and the "27 plots" count

`CURRICULUM.md` records the Simulation notebook as "36 cells / 27 plots". The dump confirms 36 cells; the plot count is the number of `plt.show()` calls in the stored outputs. The final cell 35 has no separate heading and was not examined in detail. If the notebook builder re-runs the notebook after fixing cell 29 (see §12.2), the **number and order of plots will change**, because the corrected trajectory replaces the wrong one. Any website text that says "27 plots" must be regenerated after the fix.

### 12.9 Known and deliberately accepted inconsistencies elsewhere

- **\(g = 9.81\) vs \(g = 9.82\).** The course convention in `CONVENTIONS.md` is \(g = 9.81\ \mathrm{m/s^2}\). The official simulation solutions use **9.82** (tunnel problem, linear-drag notebook cell, drag problems). Where a number must match an official answer, this brief uses **9.82** and says so; elsewhere \(g = 9.81\) is the course default. The difference is 0.1 % — irrelevant for the physics, relevant for reproducing a printed digit.
- **The shuttlecock answer is a trial-and-error pair, not a derived value.** The sheet's own comment says so. Because the constraint set is a curve (§12.1), the "answer" is one point on it; the brief quotes one correct-model pair and gives a second as an alternative. **This must not be presented on the website as a unique answer.**
- **The `Simulation notebook`, `Exercises and Solutions/Simulation notebook.ipynb` and `Unfilled Notebooks/Simulation notebook.ipynb` are byte-identical** (md5 `e09ba7db2b9476f7d116f98f8fdf7061`). The "unfilled" copy is not unfilled. This is a filing problem, not a physics problem, but it must be fixed before the notebook builder starts (see §10.1).
- **The `Slides_Thermo2_Kinematic_derivation_pdf.txt` misfiling** described in §12.5.
- **The `Simulation Problems.ipynb` and `Simulation Problems Solutions.ipynb` stored errors** described in §12.4.
- **The `1.1244` prose value** described in §12.3.
- **The linear-drag stored value 15.099143517752578 m** described in §12.2.
- **The quadratic-drag `vx*v` typo and its three consequences** described in §12.1.
- **The Danish deck's "To eksperter"-metoden (expert method) framing of adaptive stepping** is a pedagogical description of the embedded Runge–Kutta error estimator. It is not a separate method to be implemented, and it should not appear in the calculator or simulation specifications as if it were.
- **The exam-format statement.** `exams-2024-2025.md` §7.5 notes that how answers are submitted is not stated in the extracted text of either paper — "the mc form" and "options that can be clicked off" identify a multiple-choice form but not an explicit instruction. Negative marking is recorded in `CURRICULUM.md` §4 from direct inspection of the papers. If the website states the marking scheme, it should cite `CURRICULUM.md`, not `exams-2024-2025.md`.

### 12.10 What still needs a decision from the course owner

1. **Should the corrected numbers replace the stored ones, or should both be kept with a note?** This brief quotes the corrected values and flags the originals. The website must not publish a range of 5.02 m (official cell) and 8.11 m (correct model) for the same question without saying which is which.
2. **Should the net-shot pair be re-derived and re-published as the official answer?** §12.1 gives two valid correct-model pairs.
3. **Is `equations-of-motion` to be presented as "examined through its neighbours", given 0 direct hits in 11 papers?** The task brief requires saying so explicitly rather than inventing a frequency, and this brief does; the website should say the same in §11's terms.
4. **Should the four topic simulations be built as `Phys.canvasStage` stages, as `Phys.calculator` calculators, or both?** §7 specifies five calculators and §8 three canvas stages. The `spring-oscillator-euler` stage and the `oscillator-period-frequency` calculator overlap; they are complementary (calculator = numbers, stage = behaviour) and should both be built.
5. **Should the problem sheet be rewritten to remove the trial-and-error framing of P2c** in favour of a 2-parameter search with a stated tolerance ("land within 0.1 m of 5.0 m and clear the net by at least 0.05 m")? That would make the exercise checkable rather than a judgement call.

### 12.11 Confirmed inconsistency — a draft note in §9.2.5 contradicted the verified period comparison

**Where.** An earlier version of §9.2.5 of this brief carried the note reproduced below, stranded and indented immediately after the verification paragraph of the same subsection, where it contradicted that paragraph. It is not in the published topic page (`project/web/topics/equations-of-motion/index.html`), which states the corrected comparison.

**The note as it stood.**
> **Resolve this properly.** The equation is \(m\ddot x = -k_1x + k_3x^3\) with \(k_3 = +3.7\). For \(x > 0\) beyond \(\sqrt{k_1/k_3} = 1.644\ \mathrm{m}\) the cubic term *overwhelms* the linear one and the force flips sign (the spring becomes *hardening*, and beyond 1.644 m the force is actually **repulsive**). With \(x_0 = 1.0\ \mathrm{m}\) the excursion is smaller than 1.644 m, so over the actual trajectory the force is still restoring but *weaker* than linear at large \(x\) and *stronger* at small \(x\) — i.e. the restoring force is larger near equilibrium than a linear spring would give. A stiffer effective spring near equilibrium ⇒ a **shorter** period. Hence \(1.658\ \mathrm{s} < 1.987\ \mathrm{s}\) is correct.
>
> A quick check: the effective curvature at the origin is still \(k_1 = 10\), so the small-amplitude period would be 1.987 s; but the actual motion samples amplitudes where the restoring force exceeds \(k_1x\) on the inward half of the swing, shortening the period to 1.658 s. ✓

**Why the note is wrong.** Two independent errors. (i) *Sign of the cubic contribution.* The restoring force is \(F(x) = k_1x - k_3x^3\), which is **smaller** than the linear force \(k_1x\) for every \(x > 0\) in the sampled orbit (\(0 < x \le 1.0\ \mathrm{m}\)), not larger near equilibrium. The correct reading is the one in §4.13 and §9.2.5: with \(V(x) = \tfrac12 k_1x^2 - \tfrac14 k_3x^4\) the quartic term is negative, the potential is flatter than a quadratic near the turning point, and the body accelerates more slowly away from the centre and more slowly back towards it, so the period lengthens. (ii) *Wrong linear reference.* \(1.987\ \mathrm{s}\) is \(2\pi\sqrt{1/10}\), the period of the **\(m = 1,\ k = 10\)** oscillator of §9.1 N2; the cubic oscillator has \(m = 0.5\), so its own linear reference is \(2\pi\sqrt{0.5/10} = 1.40496\ \mathrm{s}\). The correct comparison is therefore \(1.658\ \mathrm{s} > 1.40496\ \mathrm{s}\), i.e. **18.0 % longer** (ratio 1.18012), which is what §4.13, §6 items 10–12, §10.5 assertion 11 and §11 report.

**What in the note is right.** The instability threshold \(\sqrt{k_1/k_3} = 1.644\ \mathrm{m}\), beyond which the cubic term overwhelms the linear one, the force flips sign and the equilibrium becomes unstable, is correct — and it is already stated in §4.13, in §6 item 11 and in the "Common mistakes" list of §9.2.5. The 1 m orbit stays inside that threshold.

**Recommended action.** Keep the corrected comparison in §9.2.5 and the trap in §6 item 12; do not reinstate the note. The 1.987 s figure itself must stay in the file, because it is the genuine period of the \(m = 1,\ k = 10\) oscillator (§9.1 N2, §7 calculator specifications) — only its use as the nonlinear oscillator's reference is wrong.

---
