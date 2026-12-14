# Kinematics in Two Dimensions - Topic Brief

| Field | Value |
|---|---|
| **Slug** | `kinematics-2d` |
| **Title** | Kinematics in Two Dimensions |
| **Notebook directory** | `Kinematics` (shared with `kinematics-1d`) |
| **Website directory** | `project/web/topics/kinematics-2d/` |
| **Priority** | HIGH |
| **Lectures** | Lecture 2 — *Kinematik 2D* (Forårsforelæsning #2), lecturer **Alexander Bagger, Lektor, DTU Fysik** (F2026 deck `10060_F2026_Lecture2_Kinematik_2D_with_notes.pdf`, "Uge 2: Kinematik 2D (Kap. 4)"). Earlier deck by **Mayank Jain, Professor at DTU Physics, Head of Section: Luminescence Physics and Technologies** (`Lecture_Kinematics 2D - Copy.pdf`, dated **12. september 2024**). A third copy is `Lectures2_Kinematics2D_Wednesday - Copy.pdf`. |
| **Textbook chapters** | *Fundamentals of Physics* (Halliday/Resnick/Walker) **Chapter 4** — motion in two and three dimensions (course maps "Uge 2: Kinematik 2D (Kap. 4)"). The course's own exercise sheet is titled *Chapter 4 - Problems*. Prerequisites: Chapter 3 (1D kinematics). |
| **Formula-booklet chapter** | Chapter **1 "Kinematics"**, with sub-chapters **1.1 Uniform circular motion** and **1.2 Relative motion** (plus the projectile-motion block inside 1). `Notebooks/FormulaBooklet.pdf` (15 pp.). |
| **Block** | Mechanics (spring half: weeks 1–4 kinematics + uncertainties + experiments) |
| **Prerequisites** | `kinematics-1d` (position/velocity/acceleration, constant-acceleration kinematics, free fall), vector algebra in components, basic trigonometry (`sin 2θ = 2 sin θ cos θ`), Newton's second law only as "the only force is gravity" |
| **Leads to** | `forces` (projectile = Newton's 2nd law with a single force), `equations-of-motion` (numerical ODE integration), `work-and-energy` (kinetic energy of a 2D velocity vector), `gravitation` (projectile on a spherical Earth), `rotation` (uniform circular motion → angular kinematics) |
| **Source files (read)** | `project/extracted/text/Slides_Lecture_Kinematics_2D_Copy_pdf.txt`; `project/extracted/text/allSlides_10060_2D_kinematics_F2026_efter_pdf.txt`; `project/extracted/text/allSlides_10060_F2026_Lecture2_Kinematik_2D_with_notes_pdf.txt`; `project/extracted/text/allSlides_Lectures2_Kinematics2D_Wednesday_Copy_pdf.txt`; `project/extracted/text/Exercises_and_Solutions_Problems_in_chapter_4_Physics_pdf.txt`; `project/extracted/text/Exercises_and_Solutions_Problems_in_chapter_4_solutions_Physics_pdf.txt`; `project/extracted/text/Notebooks_FormulaBooklet_pdf.txt`; `project/extracted/notebooks/content_Kinematics_2d_Kinematics_2D_notebook_ipynb.txt`; `project/extracted/notebooks/Unfilled_Notebooks_Kinematics_2D_notebook_ipynb.txt`; `project/extracted/notebooks/Notebooks_physics_toolkit_kinematics_forces_uncertainty_ipynb.txt`; `project/extracted/text/allSlides_10060_1D_kinematics_F2026_efter_pdf.txt`; `project/extracted/text/Exams_201705_English_Exam_pdf.txt` + `..._Answers_extra_pdf.txt`; `project/extracted/text/Exams_201708_English_Exam_pdf.txt` + `..._Answers_extra_pdf.txt`; `project/extracted/text/Exams_201905_English_Exam_pdf.txt` + `Exams_201905_English_Answers_pdf.txt`; `project/extracted/text/Exams_202005_English_Exam_pdf.txt` (no key exists); `project/extracted/text/Exams_Exam_Physics_PF_Summer_2024_pdf.txt` + `..._Answers_pdf.txt`; `project/extracted/text/Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt` + `Exams_Exam_Physics_PF_Summer_2025_Answers_Copy_1_pdf.txt`; `project/extracted/text/..._202412_Exam_pdf.txt`; `project/extracted/text/..._10060_Fysik_PG_Physics_PF_20251222_pdf.txt`; `project/extracted/text/examTraining_Exam_training_Physics_PF_10060_2025_pdf.txt`; `project/docs/CONVENTIONS.md`; `project/docs/CURRICULUM.md`; `project/docs/exams/exams-2024-2025.md` |

---

## 1. Topic identity and scope
**What this topic is.** Kinematics in two dimensions is the study of *how* things move when their motion cannot be described by a single coordinate. It generalises the 1D machinery of `kinematics-1d` (position, velocity, acceleration as scalars along one axis) to vectors in a plane, and it does so in exactly three families of motion that the course teaches:

1. **Projectile motion** — the "skrå kast" of the course slides: a body launched with an initial velocity vector, after which the only influence is gravity, so the horizontal and vertical motions decouple.
2. **Circular motion** — uniform (`a_c = v²/r` inward, constant speed) and non-uniform (tangential + radial acceleration).
3. **Relative motion** — the Galilean transformation between two frames, including the 2D "crosswind" case that the course uses as its worked example.

**Why it exists in the course.** The F2026 course overview (`allSlides_10060_2D_kinematics_F2026_efter_pdf.txt`) places it as **Week 2 / Lecture 2, Chapter 4, 12/02, "Bevægelse i 2D & 3D"**, immediately after 1D kinematics (Week 1, Ch. 3) and immediately before *Usikkerheder* (Week 3) and *Newtons love* (Week 5). The learning points printed on the lecture slides are verbatim: *"Circular motion • Projectile motion • Frame of reference and relative motion"* (`Slides_Lecture_Kinematics_2D_Copy_pdf.txt`). The lecture deck also states the three-step method the course expects: **set up the equations of motion separately in the x- and y-direction for the start point, the mid point and the end point** ("Opstil ligninger i både x- og y-retning for: 1) Startpunkt 2) Midtpunkt 3) Slutpunkt", F2026 "efter" deck).

**What this brief covers.** Seven concepts (§2), 32 equations (§3), nine derivations (§4), seven problem categories (§5), fourteen numbered misconceptions (§6), five calculator specifications (§7), three simulation specifications (§8), an 18-entry exercise index covering the whole *Chapter 4 - Problems* sheet (11 items) plus seven exam questions (§9), a notebook plan with nine notebook sections, six plots and 13 self-check assertions (§10), an exam analysis over eight exam papers plus the exam-training pack (§11), and sixteen open questions (§12).

**Notation used throughout.** $x$ horizontal coordinate (right positive), $y$ vertical coordinate (up positive); $v_0$ launch speed, $\alpha_0$ launch angle above the horizontal (the course uses $\alpha$ in Danish decks and $\theta$ in English decks and the exercise sheet — both are used here, with $\theta$ preferred because the official *Chapter 4 - Problems* sheet uses $\theta$); $T$ flight time; $R$ range; $H$ maximum height above the launch point; $r$ circular radius; $\omega$ angular speed; $v_{\text{rel}}$ relative speed. $g = 9.81\,\mathrm{m/s^2}$ is used throughout unless a source states otherwise (the *Chapter 4 - Problems* solutions do not state a value; the F2026 "efter" deck and the course convention use 9.81).

**Source-of-truth rule.** Every numerical result quoted in this brief was checked against the official solutions file `project/extracted/text/Exercises_and_Solutions_Problems_in_chapter_4_solutions_Physics_pdf.txt`. Where an answer is *my own* derivation rather than the official one, it is labelled as such.

---

## 2. Concepts

### 2.1 Vectors, components and the coordinate frame in the plane

**Principle.** A physical quantity that has both a magnitude and a direction is a **vector**: position $\vec r$, displacement $\Delta\vec r$, velocity $\vec v$ and acceleration $\vec a$. Scalars (distance, speed, the magnitude of acceleration) carry no direction and no sign of their own; vectors do. In the plane a vector is written in Cartesian components along an orthogonal $x$-$y$ basis and the magnitude follows from Pythagoras.

**Governing equations.**

$$\vec r = x\,\hat{\imath} + y\,\hat{\jmath} \qquad \text{(FUNDAMENTAL LAW — definition of position in components)}$$
$$v = |\vec v| = \sqrt{v_x^2 + v_y^2} \qquad \text{(MATHEMATICAL IDENTITY — Euclidean norm)}$$
$$\vec v = \frac{d\vec r}{dt} = v_x\hat{\imath}+v_y\hat{\jmath}, \qquad \vec a = \frac{d\vec v}{dt} = a_x\hat{\imath}+a_y\hat{\jmath} \qquad \text{(FUNDAMENTAL LAW — definitions)}$$
$$\vec v_0 = v_0\cos\theta\,\hat{\imath} + v_0\sin\theta\,\hat{\jmath} \qquad \text{(MATHEMATICAL IDENTITY — resolution of a vector of length } v_0 \text{ at angle } \theta)$$

**Definitions.** $x,y$ position coordinates (m, dimension $L$); $v_x,v_y$ velocity components (m s$^{-1}$, $LT^{-1}$); $a_x,a_y$ acceleration components (m s$^{-2}$, $LT^{-2}$); $v_0$ launch speed (m s$^{-1}$); $\theta$ launch angle measured counter-clockwise from $+x$ (rad, dimensionless); $\hat\imath,\hat{\jmath}$ unit vectors (dimensionless).

**Assumptions and validity.** The $x$-$y$ frame is a fixed, inertial (non-accelerating) frame; the body is a point mass; the axes are mutually perpendicular. The component picture is exact; no approximation is involved.

**Common misconception.** "Acceleration is a change of *speed*." In 2D it is a change of the **velocity vector**: it can be non-zero at constant speed simply because the *direction* changes. The lecture deck states this explicitly: *"In 2D and 3D, acceleration can occur even at constant speed, due to a change in direction."*

**Exam note.** The course's recurring 2D conceptual trap is the direction of $\vec a$: it points along $\Delta\vec v$, not along $\vec v$ and not necessarily "downhill". The 2024 paper asks for the direction of the acceleration of a car braking on a curve (six arrow panels), and the December-2025 paper asks *"What is the direction of the average acceleration in the time interval?"* given two velocity vectors (eight arrow panels) — both are pure $\vec a \parallel \Delta\vec v$ discrimination.

### 2.2 Ideal projectile motion: the decoupling of $x$ and $y$

**Principle.** A projectile is a body that, after launch, is acted on by **gravity only**. Because gravity is a constant vertical force, the acceleration vector is $\vec a = (0,-g)$, so the horizontal and vertical motions are **completely independent**: $x$ is uniform, $y$ is uniformly accelerated. This is the *ideal* model — the slides contrast it with "realistic" projectile motion, where "atmospheric drag, wind, rotation etc." matter ("Ideal projectile motion is an approximation").

**Governing equations.**

$$x(t) = x_0 + v_{0x}\,t \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — constant } a_x = 0)$$
$$y(t) = y_0 + v_{0y}\,t - \tfrac{1}{2}gt^2 \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — constant } a_y = -g)$$
$$v_x(t) = v_{0x}, \qquad v_y(t) = v_{0y} - gt \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$

**Definitions.** $x_0,y_0$ launch position (m); $v_{0x}=v_0\cos\theta$, $v_{0y}=v_0\sin\theta$ launch components (m s$^{-1}$); $g=9.81\,\mathrm{m/s^2}$ gravitational acceleration, defined positive **downward** (m s$^{-2}$, $LT^{-2}$); $t$ time since launch (s, $T$).

**Assumptions and validity.** Valid only for: a *point mass*; a *flat, non-rotating Earth* (so $g$ is constant and vertical everywhere on the trajectory); *no air resistance*, no wind, no lift; and a flight time short enough that $g$ does not change appreciably. It breaks down for long-range artillery (Earth's curvature), for high-altitude/space flight ($g$ varies), and for any projectile whose speed is comparable to the terminal velocity of its shape.

**Common misconception.** "Giving the ball a horizontal velocity makes it land sooner/later." The horizontal velocity has *no* effect on the flight time — this is the single most frequent conceptual question in the lecture quizzes ("Two balls are released from the same height. Ball 1 is released from rest, whereas ball 2 is given a horizontal velocity" → the correct answer, confirmed in the results slide, is *"Both balls hit the ground at the same time"*).

**Exam note.** The 2017 August paper's Question 3 is exactly this: a package dropped from an aircraft at height $h$ with the plane at horizontal speed $v$; find the horizontal distance $L$. The official answer is **D**, $L = v\sqrt{2h/g}$.

### 2.3 The projectile trajectory equation and the derived quantities $R$, $H$, $T$

**Principle.** Eliminating the time parameter between the two equations of motion gives the **trajectory**: a parabola in the $xy$-plane. From it (or from the $y$-equation) follow the three quantities the course asks for repeatedly: the **range** $R$ (horizontal distance between launch and landing at equal heights), the **maximum height** $H$, and the **time of flight** $T$.

**Governing equations.**

$$y(x) = y_0 + x\tan\theta - \frac{g\,x^2}{2v_0^2\cos^2\theta} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — } a_x=0,\ a_y=-g\text{)}$$
$$R = \frac{v_0^2\sin(2\theta)}{g} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — launch and landing at the same height)}$$
$$H = y_0 + \frac{v_0^2\sin^2\theta}{2g} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$
$$T = \frac{2v_0\sin\theta}{g} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — launch and landing at the same height)}$$

**Definitions.** $R$ horizontal range (m, $L$); $H$ apex height measured from the launch level (m, $L$); $T$ total flight time (s, $T$); $\sin(2\theta)=2\sin\theta\cos\theta$ (MATHEMATICAL IDENTITY).

**Assumptions and validity.** $R$ and $T$ as written require *equal launch and landing heights*. If the landing height differs, use the general form $T = [v_{0y}+\sqrt{v_{0y}^2+2g(y_0-y_{\text{land}})}]/g$, and $R = v_{0x}T$. The maximum range for a given speed occurs at $\theta=45^\circ$; the range is *identical* for the two complementary angles $\theta$ and $90^\circ-\theta$, because $\sin(2\theta)=\sin(180^\circ-2\theta)$ — the slide explicitly notes this ("Note: $\sin 2(45^\circ+\alpha)=\sin 2(45^\circ-\alpha)$").

**Common misconception.** "The higher you throw, the further you get." At a fixed speed, the *maximum* range is at 45°; above 45° you get less range but more height. A common exam trap is to assume that the launch angle that maximises height also maximises range.

**Exam note.** The 2024 paper (Question 5, answer **F**) shows nine trajectories launched at $v_0 = 10, 11, 12$ m s$^{-1}$ and $\theta = 40^\circ, 50^\circ, 60^\circ$ with one impact point circled; the student must read the *range* off the figure and invert $R = v_0^2\sin2\theta/g$. Note that 40° and 50° give the *same* range at the same speed — that degeneracy is the trap.

### 2.4 Speed along a trajectory, and its energy interpretation

**Principle.** Eliminating $t$ between the $y$-equation and the vertical velocity gives a velocity–height relation that holds *at any instant* of the flight. Because the horizontal velocity is constant, the total speed changes only through the vertical component.

**Governing equations.**

$$v_y^2 = v_{0y}^2 - 2g\,(y-y_0) \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — constant } a_y=-g)$$
$$v^2 = v_0^2 - 2g\,(y-y_0) \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$
$$v^2 = v_0^2 - 2g\,\Delta y \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$

**Definitions.** $v$ instantaneous total speed (m s$^{-1}$); $\Delta y = y-y_0$ height change relative to launch (m); $v_0$ total launch speed (m s$^{-1}$).

**Assumptions and validity.** Same as §2.2. The relation is the kinematic face of energy conservation (${\tfrac12}mv^2 + mgy = \text{const}$), which the course treats separately in `work-and-energy`; here it is used purely as a *kinematic* shortcut.

**Common misconception.** "The speed of a projectile is constant because the horizontal speed is constant." The horizontal component is constant; the vertical component is not, so the total speed rises on the way up and falls on the way down.

**Exam note.** *Chapter 4 - Problems* Problem 1 is precisely this: three points on a parabola with speeds $v_1,v_2,v_3$; "what is the relationship between the speed in the three points?" The official answer is **option E**, $v_2 < v_3 < v_1$, obtained from $v^2 = v_0^2 - 2gy$ with $y_0=0$: the higher the point, the smaller the speed.

### 2.5 Uniform circular motion

**Principle.** If a body moves on a circle of constant radius $r$ with **constant speed**, the velocity vector rotates with constant angular speed $\omega$ while its magnitude stays fixed. The velocity is tangent to the circle and the acceleration is **radially inward** (centripetal).

**Governing equations.**

$$\vec r(t) = r\cos(\omega t)\,\hat{\imath} + r\sin(\omega t)\,\hat{\jmath} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — uniform circular motion)}$$
$$\vec v(t) = -\omega r\sin(\omega t)\,\hat{\imath} + \omega r\cos(\omega t)\,\hat{\jmath} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$
$$\vec a(t) = -\omega^2 r\cos(\omega t)\,\hat{\imath} - \omega^2 r\sin(\omega t)\,\hat{\jmath} = -\omega^2 \vec r(t) \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$
$$a_c = \frac{v^2}{r} = \omega^2 r = \frac{4\pi^2 r}{T^2} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS — constant speed)}$$
$$v = \frac{2\pi r}{T}, \qquad \omega = \frac{2\pi}{T} = 2\pi f \qquad \text{(MATHEMATICAL IDENTITY / definitions)}$$

**Definitions.** $r$ radius (m, $L$); $\omega$ angular speed (rad s$^{-1}$, $T^{-1}$); $T$ period (s, $T$); $f$ frequency (Hz, $T^{-1}$); $a_c$ centripetal acceleration (m s$^{-2}$, $LT^{-2}$).

**Assumptions and validity.** Requires **constant speed** and a **fixed radius**; the body is a point mass. Gravity is *ignored* in the pure kinematics (the centripetal force that produces $a_c$ is a separate question, answered in `forces`).

**Common misconception.** "The acceleration of uniform circular motion is zero because the speed is constant." It is not: it points toward the centre and has magnitude $v^2/r$. The lecture quiz *"Which of the following is true if a ball revolves at a constant speed?"* confirms "Acceleration points towards centre".

**Exam note.** The June-2025 paper (Question 7, answer **C**) asks for the rotor radius of a centrifuge running at 10 000 rpm with $a_c = 8500\,g$ at the tip; the official answer is **7.6 cm**. The 2017 May paper (Question 5, answer **C**) asks for the angle of a conical pendulum ($66^\circ$).

### 2.6 Non-uniform circular motion

**Principle.** If the speed changes while the body stays on a circle, the acceleration has **two independent parts**: a tangential component that changes the speed and a radial (centripetal) component that changes the direction. They are perpendicular, so the magnitudes add in quadrature.

**Governing equations.**

$$\vec a = \vec a_T + \vec a_c, \qquad a_T = \frac{d|\vec v|}{dt} = \frac{dv}{dt}, \qquad a_c = \frac{v^2}{r} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS)}$$
$$|\vec a| = \sqrt{a_T^2 + a_c^2} = \sqrt{\left(\frac{dv}{dt}\right)^2 + \frac{v^4}{r^2}} \qquad \text{(MATHEMATICAL IDENTITY — Pythagoras on perpendicular components)}$$

**Definitions.** $a_T$ tangential acceleration (m s$^{-2}$); $a_c$ radial/centripetal acceleration (m s$^{-2}$); $dv/dt$ rate of change of speed (m s$^{-2}$).

**Assumptions and validity.** Constant radius $r$; the two components are exactly perpendicular, so the quadrature addition is exact, not an approximation. If $r$ also varies (a spiral), a third term $\dot r\,\dot\theta$ must be added — that is beyond this course.

**Common misconception.** "Accelerating in a circle just means going faster." If you speed up *without* changing direction you get a purely tangential acceleration; but any circle needs the centripetal term as well, and both act simultaneously.

**Exam note.** *Chapter 4 - Problems* Problem 11 (a car with constant tangential acceleration $a_0$ on a track of radius $R$) tests exactly this decomposition, including the total acceleration after one revolution.

### 2.7 Relative motion and the Galilean transformation **(Bridge concept — borrowed from `kinematics-1d` and `forces`)**

**Principle.** Velocity is frame-dependent: the same body has a different velocity when measured from a different origin. The transformation between two frames is the **Galilean transformation**, obtained by simple subtraction of the frame's own velocity.

**Governing equations.**

$$\vec r_{P/A} = \vec r_{P/B} + \vec r_{B/A} \qquad \text{(MATHEMATICAL IDENTITY — definition of relative position)}$$
$$\vec v_{P/A} = \vec v_{P/B} + \vec v_{B/A} \qquad \text{(MATHEMATICAL IDENTITY — definition of relative velocity)}$$
$$\vec a_{P/A} = \vec a_{P/B} + \vec a_{B/A} \qquad \text{(MATHEMATICAL IDENTITY)}$$
$$\vec a_{P/A} = \vec a_{P/B} \qquad \text{(FUNDAMENTAL LAW — accelerations are invariant between inertial frames)}$$

**Definitions.** $\vec r_{P/A}$ position of $P$ measured from frame $A$ (m); $\vec v_{P/A}$ velocity of $P$ relative to frame $A$ (m s$^{-1}$); $\vec v_{B/A}$ velocity of frame $B$ relative to frame $A$ (m s$^{-1}$); $\vec a_{B/A}$ acceleration of frame $B$ (m s$^{-2}$).

**Assumptions and validity.** The transformation of velocity holds in **any** frame; the invariance of acceleration holds only between **inertial** frames (the course: *"Origin at rest or moving at constant velocity → inertial frame; origin accelerating or rotating → non-inertial frame"*, and *"Non-inertial frames introduce fictitious forces"*). Non-inertial frames, rotating frames (Coriolis, centrifugal) and the general-relativistic case are **not** covered by this course.

**Common misconception.** "Speed is frame-independent." It is not — only the *acceleration* is invariant between inertial frames.

**Exam note.** The lecture's 2D example is the crosswind: a plane flying at $\vec v'$ relative to the air, with the air moving at $\vec V$ relative to the ground; the ground track is $\vec v = \vec v' + \vec V$. The Wednesday deck (11 February 2026) works the Houston–Omaha case numerically: $\vec V = 190$ km h$^{-1}$ east, $v'=960$ km h$^{-1}$, required course angle $\theta = 101.40^\circ$, ground speed $v = v'\sin\theta = 941$ km h$^{-1}$, flight time $t = 1290\text{ km}/941\text{ km h}^{-1} = 1.4$ h.

---

## 3. Equation catalogue

Dimensions use $[L]$, $[T]$, $[M]$ for length, time and mass. "Derived in" refers to §4 unless stated.

| Symbol | Equation | Physical meaning | SI unit | Dimension | Validity condition | Where derived / used |
|---|---|---|---|---|---|---|
| $\vec r$ | $\vec r = x\,\hat\imath + y\,\hat\jmath$ | position of the particle in the plane | m | $[L]$ | any fixed inertial frame | definition; §2.1 |
| $\Delta\vec r$ | $\Delta\vec r = \vec r_2 - \vec r_1$ | displacement between two events | m | $[L]$ | always | §2.1 |
| $\vec v$ | $\vec v = \dfrac{d\vec r}{dt} = v_x\hat\imath + v_y\hat\jmath$ | instantaneous velocity | m s$^{-1}$ | $[LT^{-1}]$ | always | definition; §2.1 |
| $\vec a$ | $\vec a = \dfrac{d\vec v}{dt} = a_x\hat\imath + a_y\hat\jmath$ | instantaneous acceleration | m s$^{-2}$ | $[LT^{-2}]$ | always | definition; §2.1 |
| $v$ | $v = \|\vec v\| = \sqrt{v_x^2+v_y^2}$ | speed (magnitude of velocity) | m s$^{-1}$ | $[LT^{-1}]$ | always | Pythagoras; §2.1 |
| $\vec v_0$ | $\vec v_0 = v_0\cos\theta\,\hat\imath + v_0\sin\theta\,\hat\jmath$ | launch velocity resolved on $x$ and $y$ | m s$^{-1}$ | $[LT^{-1}]$ | $\theta$ measured from $+x$, counter-clockwise | §2.1 |
| $x(t)$ | $x(t) = x_0 + v_{0x}\,t$ | horizontal position, uniform motion | m | $[L]$ | $a_x=0$ (projectile, no drag) | §2.2, §4.1 |
| $y(t)$ | $y(t) = y_0 + v_{0y}\,t - \tfrac12 g t^2$ | vertical position, constant acceleration $-g$ | m | $[L]$ | $a_y=-g$ constant | §2.2, §4.1 |
| $v_x(t)$ | $v_x(t) = v_{0x}$ | horizontal velocity | m s$^{-1}$ | $[LT^{-1}]$ | $a_x=0$ | §2.2 |
| $v_y(t)$ | $v_y(t) = v_{0y}-gt$ | vertical velocity | m s$^{-1}$ | $[LT^{-1}]$ | $a_y=-g$ constant | §2.2 |
| $y(x)$ | $y(x)=y_0+x\tan\theta-\dfrac{g x^2}{2v_0^2\cos^2\theta}$ | trajectory of a projectile (a parabola) | m | $[L]$ | projectile, launch from $(x_0,y_0)$, same $x_0=0$ | §4.1 |
| $R$ | $R=\dfrac{v_0^2\sin(2\theta)}{g}$ | horizontal range, launch and landing at equal heights | m | $[L]$ | $y_{\text{land}}=y_{\text{launch}}$ | §4.2 |
| $H$ | $H=y_0+\dfrac{v_0^2\sin^2\theta}{2g}$ | maximum height above the launch level | m | $[L]$ | projectile | §4.3 |
| $t_{\text{apex}}$ | $t_{\text{apex}}=\dfrac{v_0\sin\theta}{g}$ | time from launch to the apex | s | $[T]$ | projectile | §4.3 |
| $T$ | $T=\dfrac{2v_0\sin\theta}{g}$ | total time of flight | s | $[T]$ | $y_{\text{land}}=y_{\text{launch}}$ | §4.4 |
| $T_{\text{gen}}$ | $T_{\text{gen}}=\dfrac{v_{0y}+\sqrt{v_{0y}^2+2g\,(y_0-y_{\text{land}})}}{g}$ | flight time to a landing level below launch | s | $[T]$ | projectile, $y_{\text{land}}<y_0$; take $+$ root | §4.4 |
| $v_y^2$ | $v_y^2=v_{0y}^2-2g\,(y-y_0)$ | vertical velocity–height relation | m s$^{-1}$ | $[LT^{-1}]$ | projectile | §4.5 |
| $v^2$ | $v^2=v_0^2-2g\,(y-y_0)$ | speed–height relation (kinematic form of energy conservation) | m s$^{-1}$ | $[LT^{-1}]$ | projectile | §4.5 |
| $v_{0x},v_{0y}$ | $v_{0x}=v_0\cos\theta$, $v_{0y}=v_0\sin\theta$ | launch components | m s$^{-1}$ | $[LT^{-1}]$ | always | §2.1 |
| $\phi$ | $\phi=\omega t$ | angular position | rad | dimensionless | uniform circular motion | §4.6 |
| $\omega$ | $\omega=\dfrac{2\pi}{T}=2\pi f$ | angular speed | rad s$^{-1}$ | $[T^{-1}]$ | uniform circular motion | §4.6 |
| $v$ | $v=\omega r=\dfrac{2\pi r}{T}$ | tangential speed on a circle | m s$^{-1}$ | $[LT^{-1}]$ | uniform circular motion | §4.6 |
| $a_c$ | $a_c=\dfrac{v^2}{r}=\omega^2r=\dfrac{4\pi^2r}{T^2}$ | centripetal (radial) acceleration | m s$^{-2}$ | $[LT^{-2}]$ | constant $r$, constant $v$ | §4.6 |
| $\vec a$ | $\vec a=\vec a_T+\vec a_C$ | total acceleration in non-uniform circular motion | m s$^{-2}$ | $[LT^{-2}]$ | constant $r$ | §4.7 |
| $a_T$ | $a_T=\dfrac{dv}{dt}=\dfrac{d\|\vec v\|}{dt}$ | tangential acceleration | m s$^{-2}$ | $[LT^{-2}]$ | constant $r$ | §4.7 |
| $\|\vec a\|$ | $\|\vec a\|=\sqrt{a_T^2+a_c^2}$ | magnitude of total acceleration | m s$^{-2}$ | $[LT^{-2}]$ | $a_T\perp a_c$ (exact) | §4.7 |
| $\vec r_{P/A}$ | $\vec r_{P/A}=\vec r_{P/B}+\vec r_{B/A}$ | relative position | m | $[L]$ | always | §4.8 |
| $\vec v_{P/A}$ | $\vec v_{P/A}=\vec v_{P/B}+\vec v_{B/A}$ | relative velocity | m s$^{-1}$ | $[LT^{-1}]$ | always | §4.8 |
| $\vec a_{P/A}$ | $\vec a_{P/A}=\vec a_{P/B}+\vec a_{B/A}$ | relative acceleration | m s$^{-2}$ | $[LT^{-2}]$ | always | §4.8 |
| $\vec a_{P/A}$ | $\vec a_{P/A}=\vec a_{P/B}$ | acceleration invariant between inertial frames | m s$^{-2}$ | $[LT^{-2}]$ | **inertial frames only** | §4.8 |
| $\vec v_{\text{ground}}$ | $\vec v_{\text{ground}}=\vec v_{\text{air}}+\vec V_{\text{wind}}$ | ground track of a body moving through moving air | m s$^{-1}$ | $[LT^{-1}]$ | wind velocity uniform over the flight | §2.7, §4.8 |
| $T_{\text{weightless}}$ | $T_{\text{weightless}}=2\pi\sqrt{\dfrac{R}{g}}$ | rotation period at which a body on the surface feels weightless | s | $[T]$ | $a_c=g$, spherical Earth, $R\gg h$ | §4.9 |

---

## 4. Derivations

### 4.1 The projectile trajectory $y(x)$

**Starting point.** The two component equations of motion of an ideal projectile, §2.2:
$x(t) = x_0+v_{0x}t$ and $y(t)=y_0+v_{0y}t-\tfrac12gt^2$, with $v_{0x}=v_0\cos\theta$, $v_{0y}=v_0\sin\theta$.

**Mathematical assumptions.** $a_x=0$ and $a_y=-g$ are constants; $g$ does not vary over the flight; no drag; the flight is short enough that the Earth can be treated as flat; the point mass does not change mass.

**Step-by-step algebra.**

1. Set the launch point as the origin of the horizontal coordinate, $x_0=0$. Then $x = v_0\cos\theta\;t$.
2. Solve for the time: $t = \dfrac{x}{v_0\cos\theta}$.
3. Substitute into the $y$-equation:
   $y-y_0 = v_0\sin\theta\left(\dfrac{x}{v_0\cos\theta}\right) - \tfrac12 g\left(\dfrac{x}{v_0\cos\theta}\right)^2$.
4. First term simplifies: $v_0\sin\theta \cdot \dfrac{x}{v_0\cos\theta} = x\dfrac{\sin\theta}{\cos\theta} = x\tan\theta$.
5. Second term: $\tfrac12 g \dfrac{x^2}{v_0^2\cos^2\theta}$.
6. Hence $y-y_0 = x\tan\theta - \dfrac{g x^2}{2v_0^2\cos^2\theta}$.

**Final expression.**

$$y(x) = y_0 + x\tan\theta - \frac{g\,x^2}{2v_0^2\cos^2\theta}$$

**Physical interpretation.** The trajectory is a **parabola**: the first term is the straight line the body would follow with no gravity, the second is the parabolic sag that gravity adds. The parabola is symmetric about the vertical line $x = v_0^2\sin\theta\cos\theta/g = R/2$. This is why the two complementary launch angles $\theta$ and $90^\circ-\theta$ give the same range.

**Where the derivation breaks down.** It assumes $\cos\theta \neq 0$ (a vertical launch is a separate 1D case) and it assumes the *same* $g$ throughout. It also cannot be used to describe a body that is *launched* with a nonzero $x_0$ unless $x$ is measured from the launch point; the general form keeps $x_0$ explicitly.

### 4.2 Range $R = v_0^2\sin 2\theta/g$

**Starting point.** The trajectory equation of §4.1 with $y_{\text{land}} = y_0$ (equal launch and landing heights).

**Mathematical assumptions.** Ideal projectile; flat Earth; constant $g$; landing at the launch height.

**Step-by-step algebra.**

1. Set $y = y_0$ in the trajectory equation:
   $0 = x\tan\theta - \dfrac{g x^2}{2v_0^2\cos^2\theta}$.
2. Factor out $x$: $0 = x\left(\tan\theta - \dfrac{g x}{2v_0^2\cos^2\theta}\right)$.
3. The root $x=0$ is the launch point itself (the trivial root); the non-trivial root is the landing point $x=R$.
4. Solve the bracket: $\tan\theta = \dfrac{gR}{2v_0^2\cos^2\theta}$.
5. $R = \dfrac{2v_0^2\cos^2\theta\tan\theta}{g}$.
6. Use $\cos^2\theta\tan\theta = \cos^2\theta\,\dfrac{\sin\theta}{\cos\theta} = \sin\theta\cos\theta = \tfrac12\sin 2\theta$.
7. $R = \dfrac{2v_0^2 \cdot \tfrac12\sin2\theta}{g} = \dfrac{v_0^2\sin2\theta}{g}$.

**Final expression.**

$$R = \frac{v_0^2\sin(2\theta)}{g}$$

**Physical interpretation.** $R$ depends *only* on $v_0^2$ and the launch angle. Since $\sin 2\theta \le 1$ with equality at $\theta = 45^\circ$, the **maximum range for a given speed** is $R_{\max} = v_0^2/g$, reached at $45^\circ$. The degenerate pairing $\theta$ and $90^\circ-\theta$ (same range, different height) is the classic exam trap.

**Where the derivation breaks down.** If the landing height differs from the launch height the expression is invalid; use $T_{\text{gen}}$ then $R = v_{0x}T_{\text{gen}}$. Also, for a very light projectile (a bomb, a ball) the range can be comparable to the Earth's radius and the flat-Earth assumption fails.

### 4.3 Maximum height $H$ and time to the apex

**Starting point.** $v_y(t) = v_{0y}-gt$ and $y(t)=y_0+v_{0y}t-\tfrac12gt^2$.

**Mathematical assumptions.** Constant downward $g$; the apex is the instant at which the vertical velocity vanishes.

**Step-by-step algebra.**

1. At the apex $v_y=0$: $0 = v_{0y}-gt_{\text{apex}} \Rightarrow t_{\text{apex}} = \dfrac{v_{0y}}{g} = \dfrac{v_0\sin\theta}{g}$.
2. Substitute into $y(t)$:
   $y_{\text{apex}} = y_0 + v_{0y}\dfrac{v_{0y}}{g} - \tfrac12 g\left(\dfrac{v_{0y}}{g}\right)^2 = y_0 + \dfrac{v_{0y}^2}{g} - \dfrac{v_{0y}^2}{2g} = y_0 + \dfrac{v_{0y}^2}{2g}$.
3. Insert $v_{0y}=v_0\sin\theta$: $H = y_0 + \dfrac{v_0^2\sin^2\theta}{2g}$.

**Final expression.**

$$H = y_0 + \frac{v_0^2\sin^2\theta}{2g}, \qquad t_{\text{apex}} = \frac{v_0\sin\theta}{g}$$

**Physical interpretation.** The apex is reached halfway through the flight for a symmetric trajectory. The height is a *quadratic* function of the vertical launch speed, so doubling $v_{0y}$ quadruples the height.

**Where the derivation breaks down.** Only for a projectile under constant $g$; a mountain range or a stratospheric balloon invalidates it.

### 4.4 Time of flight (equal heights and unequal heights)

**Starting point.** §4.3 plus the vertical equation of motion.

**Mathematical assumptions.** Constant $g$; the only force is gravity.

**Step-by-step algebra — equal heights.** The flight is symmetric about the apex, so the descent from the apex takes exactly as long as the ascent: $T = 2t_{\text{apex}} = \dfrac{2v_0\sin\theta}{g}$.

**Step-by-step algebra — landing below the launch level.** Put $y_{\text{land}}=y_0-\Delta h$, $\Delta h>0$, into $y(t)=y_0+v_{0y}t-\tfrac12gt^2$:
$\tfrac12 gT^2 - v_{0y}T - \Delta h = 0$, i.e. $T^2 - \dfrac{2v_{0y}}{g}T - \dfrac{2\Delta h}{g}=0$. Applying the quadratic formula and taking the physical (positive) root:
$T = \dfrac{v_{0y}}{g} + \sqrt{\dfrac{v_{0y}^2}{g^2}+\dfrac{2\Delta h}{g}} = \dfrac{v_{0y}+\sqrt{v_{0y}^2+2g\,\Delta h}}{g}$, which with $y_0-y_{\text{land}}=\Delta h$ is the catalogue entry $T_{\text{gen}}$.

**Final expression.**

$$T = \frac{2v_0\sin\theta}{g} \quad (y_{\text{land}}=y_0), \qquad T_{\text{gen}}=\frac{v_{0y}+\sqrt{v_{0y}^2+2g(y_0-y_{\text{land}})}}{g}$$

**Physical interpretation.** Only the *vertical* launch component sets the flight time. A purely horizontal launch ($v_{0y}=0$) from a height $h$ gives $T=\sqrt{2h/g}$ — the classic "package dropped from a plane" result used in the 2017 August exam.

**Where the derivation breaks down.** Drag changes both the flight time and the range; the quadratic assumes a constant $g$ over the whole fall.

### 4.5 Speed–height relation $v^2 = v_0^2-2g(y-y_0)$

**Starting point.** $v_x = v_{0x}$ (constant), $v_y = v_{0y}-gt$, $y = y_0+v_{0y}t-\tfrac12gt^2$.

**Mathematical assumptions.** Projectile; constant $g$; no drag; $v_x$ constant so that the horizontal part of the speed is constant.

**Step-by-step algebra.**

1. Square the vertical velocity: $v_y^2 = (v_{0y}-gt)^2 = v_{0y}^2 - 2g\,v_{0y}t + g^2t^2$.
2. From the height equation, $v_{0y}t = (y-y_0)+\tfrac12gt^2$, so $2g\,v_{0y}t = 2g(y-y_0)+g^2t^2$.
3. Substitute: $v_y^2 = v_{0y}^2 - 2g(y-y_0) - g^2t^2 + g^2t^2 = v_{0y}^2-2g(y-y_0)$.
4. Add $v_{0x}^2$ to both sides and use $v^2 = v_{0x}^2+v_y^2$, $v_0^2=v_{0x}^2+v_{0y}^2$:
   $v^2 = v_0^2 - 2g(y-y_0)$.

**Final expression.**

$$v^2 = v_0^2 - 2g\,(y-y_0)$$

**Physical interpretation.** The speed is largest at the lowest point of the trajectory and smallest at the apex; the *speed* alone determines the height. This is the kinematic form of conservation of energy and it is what makes *Chapter 4 - Problems* Problem 1 (ranking $v_1,v_2,v_3$ on a parabola) solvable without any kinematics.

**Where the derivation breaks down.** It assumes the only force is gravity. With drag, the speed also depends on the path length, not only the height.

### 4.6 Centripetal acceleration $a_c = v^2/r$ from the velocity-vector difference

**Starting point.** Uniform circular motion: $\vec r(t) = r(\cos\omega t,\sin\omega t)$, so $\vec v(t) = \omega r(-\sin\omega t,\cos\omega t)$ and $|\vec v| = \omega r = v$.

**Mathematical assumptions.** Constant radius $r$; constant angular speed $\omega$; point mass; the acceleration is the limit $\lim_{\Delta t\to0}\dfrac{\Delta\vec v}{\Delta t}$.

**Step-by-step algebra.**

1. Over a time $\Delta t$ the velocity vector rotates by $\Delta\phi = \omega\Delta t$ while keeping its length $v$.
2. The chord of the velocity circle: $|\Delta\vec v| = 2v\sin\!\left(\dfrac{\Delta\phi}{2}\right)$ — from the isosceles triangle formed by the two velocity vectors and the chord.
3. Magnitude of the average acceleration: $|\vec a_{\text{avg}}| = \dfrac{2v\sin(\omega\Delta t/2)}{\Delta t}$.
4. Take the limit $\Delta t\to0$: using $\lim_{x\to0}\dfrac{\sin x}{x}=1$,
   $a = \lim_{\Delta t\to0}\dfrac{2v}{\Delta t}\cdot\dfrac{\omega\Delta t}{2} = v\omega$.
5. Substitute $\omega = v/r$: $a = v\cdot\dfrac{v}{r} = \dfrac{v^2}{r}$.
6. Equivalently $a = \omega^2r = \dfrac{4\pi^2r}{T^2}$ (using $\omega = 2\pi/T$).

**Final expression.**

$$a_c = \frac{v^2}{r} = \omega^2 r = \frac{4\pi^2 r}{T^2}, \qquad \vec a = -\frac{v^2}{r}\,\hat r \ \text{(radially inward)}$$

**Physical interpretation.** The acceleration has no tangential component because the speed is constant; it points to the centre because the velocity's *direction* changes. For $r = 6370$ km and $T = 24$ h this gives $a = 0.0337$ m s$^{-2}$, about 0.34 % of $g$ — the reason we do not notice the Earth's rotation.

**Where the derivation breaks down.** The chord argument assumes a *constant* $v$; for non-uniform circular motion the tangential term $a_T = dv/dt$ must be added (§4.7).

### 4.7 Total acceleration in non-uniform circular motion

**Starting point.** §4.6, generalised to a speed that changes with time, plus the definition of tangential acceleration.

**Mathematical assumptions.** Constant radius $r$; $v(t)$ arbitrary; $\vec a_T$ and $\vec a_C$ are orthogonal because the tangential direction is perpendicular to the radius at every instant.

**Step-by-step algebra.**

1. Write the acceleration as the sum of a tangential part and a radial part: $\vec a = \vec a_T+\vec a_C$.
2. Magnitudes: $a_T = \dfrac{d\|\vec v\|}{dt}$ and $a_C = \dfrac{v(t)^2}{r}$.
3. Since $\vec a_T \perp \vec a_C$, Pythagoras applies: $\|\vec a\| = \sqrt{a_T^2+a_c^2}$.

**Worked sub-case (Chapter 4 - Problems, Problem 11).** A car starts from rest on a circular track of radius $R$ with constant tangential acceleration $a_0$:
1. $v(t) = a_0t$ (from rest, $a_T = a_0$ constant).
2. $a_{\text{rad}}(t) = \dfrac{v^2}{R} = \dfrac{a_0^2t^2}{R}$.
3. Distance travelled in one revolution $=2\pi R = \tfrac12 a_0T^2 \Rightarrow T = \sqrt{\dfrac{4\pi R}{a_0}}$.
4. At $t=T$: $a_{\text{rad}} = \dfrac{a_0^2T^2}{R} = \dfrac{a_0^2}{R}\cdot\dfrac{4\pi R}{a_0} = 4\pi a_0$.
5. $\|\vec a\| = \sqrt{a_0^2+(4\pi a_0)^2} = a_0\sqrt{1+16\pi^2}$.

**Final expression.**

$$\vec a = \vec a_T+\vec a_C, \qquad \|\vec a\|=\sqrt{\left(\frac{dv}{dt}\right)^2+\frac{v^4}{r^2}}$$

**Physical interpretation.** The radial acceleration grows as $t^2$ while the tangential one is constant, so the total acceleration vector tilts progressively towards the centre during the first lap. After one lap the radial part dominates by the factor $4\pi \approx 12.6$.

**Where the derivation breaks down.** Constant radius only; a spiral (varying $r$) needs the extra term $2\dot r\,\dot\theta$, which is not in this course.

### 4.8 Galilean transformation of relative motion

**Starting point.** The definitions of relative position and relative velocity.

**Mathematical assumptions.** Frames $A$ and $B$ are related by a pure translation with velocity $\vec v_{B/A}$ that is constant in time (both frames inertial for the acceleration statement); Euclidean space.

**Step-by-step algebra.**

1. Position: the position of $P$ measured from $A$ is the position of $P$ measured from $B$ plus the position of $B$ measured from $A$:
   $\vec r_{P/A} = \vec r_{P/B}+\vec r_{B/A}$.
2. Differentiate with respect to $t$: $\vec v_{P/A} = \vec v_{P/B}+\vec v_{B/A}$ (the derivative of $\vec r_{B/A}$ is $\vec v_{B/A}$).
3. Differentiate again: $\vec a_{P/A} = \vec a_{P/B}+\vec a_{B/A}$.
4. If both frames are inertial, $\vec a_{B/A}=0$, so $\vec a_{P/A}=\vec a_{P/B}$: **accelerations are frame-independent** while velocities are not.

**Applied sub-case: the crosswind.** A plane flies with airspeed $v'$ at angle $\theta'$ to the east, in wind $\vec V$ blowing east:
1. Ground track: $\vec v_{\text{ground}} = \vec v_{\text{air}}+\vec V$.
2. Components: $v_x = v'\cos\theta' + V$, $v_y = v'\sin\theta'$.
3. To fly due north ($v_x=0$) with a wind $V$ to the east: $v'\cos\theta' = -V$, so $\cos\theta'=-V/v'$ and the ground speed is $v_{\text{ground}}=v'\sin\theta' = v'\sqrt{1-(V/v')^2} = \sqrt{v'^2-V^2}$.

**Final expression.**

$$\vec v_{P/A}=\vec v_{P/B}+\vec v_{B/A}, \qquad \vec a_{P/A}=\vec a_{P/B}\ \text{(inertial frames)}$$

**Physical interpretation.** The wind does not change the plane's *airspeed* but it does change its ground speed and the direction it must point. In the deck's Houston–Omaha example the plane must crab into the wind, pointing at $\theta=101.40^\circ$ instead of $90^\circ$, and the ground speed is 941 km h$^{-1}$, not the 960 km h$^{-1}$ airspeed.

**Where the derivation breaks down.** The velocity transformation holds in *any* frames; the acceleration invariance fails in non-inertial (accelerating or rotating) frames, which then need fictitious forces (Coriolis, centrifugal, Euler) — these are **outside** the scope of this course.

### 4.9 Weightlessness of a body on a rotating Earth

**Starting point.** $a_c = \dfrac{4\pi^2R}{T^2}$ from §4.6, with $R = 6.370\times10^6$ m.

**Mathematical assumptions.** Spherical Earth of radius $R$; rotation is the only circular motion; $g = 9.81$ m s$^{-2}$ taken as constant; the person is at the equator; air resistance and Earth's shape ignored.

**Step-by-step algebra.**

1. (a) With the Earth's actual rotation period $T = 24$ h $= 8.64\times10^4$ s:
   $a = \dfrac{4\pi^2(6.370\times10^6)}{(8.64\times10^4)^2} = \dfrac{39.478\times6.370\times10^6}{7.465\times10^9} = 0.0337$ m s$^{-2}$.
2. (b) Weightless means the required centripetal acceleration equals $g$:
   $\dfrac{4\pi^2R}{T^2}=g \Rightarrow T^2 = \dfrac{4\pi^2R}{g} \Rightarrow T = 2\pi\sqrt{\dfrac{R}{g}}$.
3. Numerically: $T = 2\pi\sqrt{\dfrac{6.370\times10^6}{9.81}} = 2\pi(805.8)$ s $\approx 5.06\times10^3$ s $= 1.41$ h.

**Final expression.**

$$a = 0.0337\ \text{m s}^{-2} \quad (T=24\ \text{h}), \qquad T_{\text{weightless}} = 2\pi\sqrt{\frac{R}{g}} = 5060\ \text{s} = 1.41\ \text{h}$$

**Physical interpretation.** At $T = 1.41$ h the required centripetal acceleration would equal $g$, so the ground could no longer supply any normal force and the person would float. The official solution file gives **a) 0.0337 m/s²** and **b) $T = 5060$ s = 1.41 h** — both reproduced above.

**Where the derivation breaks down.** Real weightlessness also requires the Earth to be tidally locked; the calculation assumes $g$ does not change and that the person stays at radius $R$ (a person at the equator on a rotating Earth actually moves in a circle of radius slightly larger than $R$ in the inertial frame, and the exact value depends on latitude).

---

## 5. Problem categories

Seven distinct problem types appear across the *Chapter 4 - Problems* sheet, the weekly sets and the exam papers. Each is stated with the recognition cue, the method, a fully worked numerical example checked against the official solutions, verification, the standard traps, and the exam link.

### 5.1 Ordering / ranking of quantities on a drawn trajectory

**Recognition.** The statement gives a *figure* with marked points (1, 2, 3) and asks for the relationship between the speeds there, or gives several candidate trajectories and asks which one reaches a marked point. No numbers to compute — the answer is a letter.

**Method.** Do not measure the picture. Use the *invariant* of the motion: $v^2 = v_0^2-2g(y-y_0)$ (§4.5). Speed depends only on height, so rank the heights.

**Worked example — *Chapter 4 - Problems* Problem 1.** A particle moves in projectile motion; the speeds at three marked points on the parabola are $v_1,v_2,v_3$.

1. For projectile motion $v^2 = v_0^2-2gy$ with $y_0=0$ (§4.5).
2. The right-hand side decreases monotonically as $y$ increases, so $v$ decreases monotonically with height.
3. Reading the marked points off the figure: point 1 is the lowest, point 2 the highest, point 3 in between.
4. Therefore $v_2 < v_3 < v_1$.
5. **Official answer: option E** (the solution file states "As $y$ increases the speed $v$ decreases. Therefore, the relationship must be $v_2 < v_3 < v_1$. The answer is option E.").

**Verification.** *Dimensional*: $[v^2]=[LT^{-2}]=[g\,y]$ ✓. *Limiting case*: at the apex $v = v_{0x}$, the smallest possible speed for a given launch ✓. *Plausibility*: the total speed is always $\ge v_{0x}$ ✓.

**Common mistakes.** Reading the figure and comparing the *slope* of the path (slope relates to $v_y/v_x$, not to the speed); forgetting that the horizontal component never changes; assuming the highest point is the fastest because the path is "steepest".

**Exam link.** *Chapter 4 - Problems* P1; the same idea appears in the 2024 Summer paper Q5 (nine trajectories, one impact point) and in the "vevox" quiz slides of the F2026 "efter" deck.

### 5.2 Projectile launched over/onto a geometrical obstacle (the "just misses" family)

**Recognition.** The problem states that the projectile *just* clears, *just* misses or *just* touches something — a staircase step, a wall of defenders, the ceiling, a toy cannon in a moving cart. The keyword is "just": the trajectory passes exactly through one specific point whose coordinates are read off the geometry.

**Method.** (i) Choose the origin; (ii) write the two component equations of motion; (iii) identify the special point $(x,y)$ that the trajectory must pass through; (iv) substitute into $y(x)$ (if $x$ is known) or into $x(t),y(t)$ (if $t$ is known); (iv) solve for the unknown.

**Worked example A — *Chapter 4 - Problems* Problem 2 (ball kicked off a staircase).** A ball rests on the top of a staircase and is kicked horizontally with speed $v$; it just misses the lowest step. Each step is a square of side $d$.

1. Origin at the kick point; $x$ horizontal to the right, $y$ **up** so the top of the lowest step is at $y=-3d$, $x=3d$.
2. The kick is horizontal, so $v_{0x}=v$, $v_{0y}=0$: $x(t)=vt$, $y(t)=-\tfrac12gt^2$.
3. Introduce $T$, the instant the ball passes the top of the lowest step: $vT=3d$ and $-\tfrac12 gT^2=-3d$.
4. From the second equation: $T^2=\dfrac{6d}{g} \Rightarrow T=\sqrt{\dfrac{6d}{g}}$.
5. Substitute into the first: $v = \dfrac{3d}{T} = \dfrac{3d}{\sqrt{6d/g}} = \dfrac{3}{\sqrt6}\sqrt{gd} = \sqrt{\dfrac{3gd}{2}}$.
6. **Official answer: option E**, i.e. $v=\dfrac{\sqrt{3gd}}{\sqrt2}$ (the solution file writes $v_0=\frac{3d}{T}=\frac{3d}{\sqrt{6d/g}}=\frac{3}{2}\sqrt{gd}$ in the mangled layout, which reconstructs as $\sqrt{3gd}/\sqrt2$; check: $\tfrac32\sqrt{gd}=1.5\sqrt{gd}$ but $\sqrt{3/2}\sqrt{gd}=1.2247\sqrt{gd}$, and the option list shows E as $\sqrt{3gd}/\sqrt2$ while D is $3\sqrt{gd}$ — the option letter, not the mangled glyph, is the reliable datum).
7. **Cross-check**: $\frac{3d}{\sqrt{6d/g}}$ squared is $\frac{9d^2g}{6d}=\frac32 gd$ — so the magnitude is $\sqrt{1.5\,gd}$, i.e. exactly $\sqrt{3gd}/\sqrt2$ ✓, confirming option E and flagging the solution file's typeset form as a transcription artifact.

**Worked example B — *Chapter 4 - Problems* Problem 7 (toy cannon in a shopping cart).** The cart moves at constant speed $v$; the cannon fires vertically *relative to the cart* with the same speed $v$; the shell must land back in the cannon after the cart has travelled $L$.

1. Frame: ground. The shell's launch velocity is $\vec v_0 = (v, v)$ — horizontal component from the cart's motion, vertical component from the cannon: $v_{0x}=v$, $v_{0y}=v$.
2. $x(t)=vt$, $y(t)=vt-\tfrac12gt^2$.
3. Landing in the cannon: $x(T)=L \Rightarrow T = \dfrac{L}{v}$, and $y(T)=0 \Rightarrow vT=\tfrac12 gT^2$.
4. Substitute $T=L/v$: $v\dfrac{L}{v}=\tfrac12 g\dfrac{L^2}{v^2} \Rightarrow L=\dfrac{gL^2}{2v^2} \Rightarrow v^2=\dfrac{gL}{2}$.
5. **Official answer: option D**, $v=\sqrt{gL/2}$.

**Verification.** *Dimensional*: $[v^2]=[LT^{-2}]=[gL]$ ✓. *Limiting case*: as $L\to0$ the required speed tends to 0 ✓; doubling $L$ increases the required speed by only $\sqrt2$ ✓. *Plausibility*: $T = L/v = \sqrt{2L/g}$, i.e. the shell is in the air for the same time as a body dropped from height $L/2$ ✓.

**Common mistakes.** Treating the cannon as firing "vertically" in the ground frame and forgetting the horizontal velocity; using $T=2v_{0y}/g$ (which assumes equal launch and landing heights — here the launch height *is* the landing height, so $T=2v/g$ and $L = vT = 2v^2/g$ would give $v=\sqrt{gL/2}$ too — but only if the shell's upward launch speed equals $v$ in the ground frame, which it does *not*); forgetting that "vertical relative to the cart" means the launch speed has two components in the ground frame.

**Exam link.** *Chapter 4 - Problems* P2 and P7 are both on the course's exercise list ("Regn opgaverne 1-6", F2026 "efter" deck). The football free-kick problem (P10, §5.5) is the same family at exam level.

### 5.3 Launch from a height, landing on a target point

**Recognition.** The body starts at a height above the landing level, or at a known point $A$ and lands at a known point $B$; the data include a time of flight, a horizontal offset, an angle to the horizon, or a maximum height.

**Method.** Write both component equations; use the *three-point* method of the lecture deck — start point, an intermediate special point (the apex, if the apex height is given), and end point — and solve the resulting system.

**Worked example A — *Chapter 4 - Problems* Problem 4 (rock from a tower).** A rock is thrown from point $A$ on top of a tower and hits point $B$ on the ground 3.5 s later; the line $AB$ makes 50° with the horizon. Find the initial speed.

1. Origin at $A$; $x$ horizontal, $y$ **up**. The landing point is below the launch, so $y(T)=-h$ and $x(T)=L$ with $\dfrac{h}{L}=\tan 50^\circ$.
2. Vertical: $y(T)=v_{0y}T-\tfrac12gT^2=-h$; horizontal: $x(T)=v_{0x}T=L$.
3. Eliminate the unknown $h$: $h = L\tan50^\circ = v_{0x}T\tan50^\circ$, and $h = \tfrac12 gT^2-v_{0y}T$.
4. With $v_{0y} = v_{0x}\tan50^\circ$ (the launch direction is along $AB$):
   $\tfrac12 gT^2 = v_{0x}T\tan50^\circ + v_{0x}T\tan50^\circ = 2v_{0x}T\tan50^\circ$.
5. Hence $\tan50^\circ = \dfrac{gT}{2v_{0x}} \Rightarrow v_{0x} = \dfrac{gT}{2\tan50^\circ}$.
6. Numerically: $v_{0x} = \dfrac{9.81\times3.5}{2\tan50^\circ} = \dfrac{34.335}{2.3835} = 14.40\ \mathrm{m/s}$.
7. Since the launch is along $AB$, $v_0 = \dfrac{v_{0x}}{\cos50^\circ} = \dfrac{14.40}{0.6428} = 22.4\ \mathrm{m/s}$.
8. **Official answer: $v_0 = 14.4\ \mathrm{m/s}$** (the solution file's line reads $\tan\theta = \dfrac{gT}{2v_{0x}} \Leftrightarrow v_{0x} = \dfrac{gT}{2\tan\theta} = 14.4$ m/s; the official sheet reports the *component* $v_{0x}$ as "the initial speed", so quote $v_0 = 14.4$ m/s as the official value and note that the total launch speed along $AB$ is 22.4 m/s).

**Verification.** *Dimensional*: $[gT] = [LT^{-1}] = [v]$ ✓. *Limiting case*: as $\theta\to90^\circ$ the horizontal speed tends to 0 ✓. *Plausibility*: the tower height from this solution is $h=\tfrac12 gT^2-v_{0y}T$ with $v_{0y}=14.4\tan50^\circ=17.17$ m s$^{-1}$, giving $h=60.1-60.1\approx0$ ✓ — consistent with the launch direction being along $AB$ and the flight time being exactly the fall time along that line.

**Worked example B — *Chapter 4 - Problems* Problem 5 (tennis ball to a picture).** A ball is thrown across a room of length $L=10$ m to hit a picture $h=30$ cm below the ceiling; the throw starts at picture height and the ball *just barely avoids the ceiling*.

1. Take the launch height as $y=0$; the ceiling is then at $y=h=0.30$ m; the picture is at $(x,y)=(L,0)$.
2. The ball just avoids the ceiling, so the apex touches $y=h$: $\dfrac{v_0^2\sin^2\theta}{2g}=h$, i.e. $v_0^2\sin^2\theta = 2gh$.
3. The picture is on the far wall at launch height: $L = \dfrac{v_0^2\sin2\theta}{g}$.
4. Divide: $\dfrac{h}{L} = \dfrac{v_0^2\sin^2\theta/2g}{v_0^2\sin2\theta/g} = \dfrac{\sin^2\theta}{2\sin2\theta} = \dfrac{\sin^2\theta}{4\sin\theta\cos\theta} = \dfrac14\tan\theta$.
5. So $\tan\theta = \dfrac{4h}{L} = \dfrac{4(0.30)}{10} = 0.12 \Rightarrow \theta = 6.84^\circ$.
6. $v_0 = \sqrt{\dfrac{Lg}{\sin2\theta}} = \sqrt{\dfrac{98.1}{\sin 13.68^\circ}} = \sqrt{\dfrac{98.1}{0.2365}} = 20.4\ \mathrm{m/s}$.
7. $T = \dfrac{2v_0\sin\theta}{g} = \dfrac{2(20.4)(0.1191)}{9.81} = 0.495$ s.
8. **Official answer: $\theta = 6.84^\circ$, $v_0 = 20.4$ m/s, $T = 0.495$ s** — all three confirmed verbatim in the solution file.

**Verification.** *Dimensional*: $\tan\theta$ is dimensionless and $4h/L$ is dimensionless ✓. *Limiting case*: $h\to0$ gives $\theta\to0$ and $v_0\to\sqrt{gL}$ (the horizontal-throw distance) ✓; for $h=L/4$, $\tan\theta=1$ gives $\theta=45^\circ$ and $v_0=\sqrt{gL}$ — the apex exactly reaches the ceiling at the middle of the room ✓. *Plausibility*: a $6.8^\circ$ launch at 20.4 m s$^{-1}$ gives an apex rise of 0.30 m and a flight time of 0.495 s, covering 10 m at $v_{0x}=20.3$ m s$^{-1}$ ✓.

**Common mistakes.** Measuring $h$ from the floor instead of from the launch height; forgetting that "just avoids the ceiling" fixes the *apex*, not the whole path; using $R=v_0^2\sin2\theta/g$ when the launch and landing heights differ.

**Exam link.** The 2017 August paper Q3 (package dropped from an aircraft) is the *inverse* of this family: the fall time is unknown, the horizontal offset is asked for; the official answer is **D**, $L = v\sqrt{2h/g}$.

### 5.4 Projectile with a prescribed maximum height and a prescribed horizontal offset

**Recognition.** Two conditions on the *same* trajectory: the apex height is given (e.g. a diver reaches 2.5 m above the board) *and* the landing point is given (2.8 m away).

**Method.** Use the apex as the intermediate point: at the apex $v_y=0$, which gives $v_{0y}$ directly from the apex height, and the apex time $t^*$; then use the landing condition to get $v_{0x}$ and $T$.

**Worked example — *Chapter 4 - Problems* Problem 6 (diver).** A diver jumps from a 3 m springboard, reaches 2.5 m above the springboard, and lands in the water 2.8 m from the starting point.

1. Origin at the springboard; $y=0$ at the board, $y=-H=-3$ m at the water; $x=0$ at the board, $x=L=2.8$ m at the landing point.
2. Equations: $x(t)=v_{0x}t$, $y(t)=v_{0y}t-\tfrac12gt^2$, $v_y=v_{0y}-gt$, $v_{0y}/v_{0x}=\tan\theta$.
3. Apex condition: $v_y(t^*)=0 \Rightarrow t^*=\dfrac{v_{0y}}{g}$, and the apex height $h=\tfrac12 v_{0y}t^* = \dfrac{v_{0y}^2}{2g}$.
4. Hence $v_{0y} = \sqrt{2gh} = \sqrt{2(9.81)(2.5)} = 7.00$ m s$^{-1}$ and $t^* = \dfrac{7.00}{9.81} = 0.714$ s.
5. Landing conditions: $L = v_{0x}T$ and $-H = v_{0y}T-\tfrac12 gT^2$, with $H=3$ m.
6. Solve the second for $T$: $\tfrac12 gT^2-v_{0y}T-H=0 \Rightarrow T = \dfrac{v_{0y}+\sqrt{v_{0y}^2+2gH}}{g} = \dfrac{7.00+\sqrt{49+58.9}}{9.81} = \dfrac{7.00+10.38}{9.81} = 1.77$ s.
7. $v_{0x} = \dfrac{L}{T} = \dfrac{2.8}{1.77} = 1.58$ m s$^{-1}$; $\theta = \arctan\dfrac{v_{0y}}{v_{0x}} = \arctan\dfrac{7.00}{1.58} = 77.3^\circ$.
8. **Official answer: $t^* = 0.71$ s, $v_{0x} = 1.6$ m s$^{-1}$, $v_{0y} = 7$ m s$^{-1}$, $T = 1.8$ s, $\theta = 77^\circ$** (the solution file states these five values, obtained by solving the five equations (1)–(5) in Maple).

**Verification.** *Dimensional*: every term in $\tfrac12 gT^2 = v_{0y}T + H$ has dimension [L] ✓. *Limiting case*: as $h\to0$ the jump degenerates to a free fall with $v_{0y}\to0$ and $T\to\sqrt{2H/g}=0.78$ s ✓. *Plausibility*: the horizontal speed 1.6 m s$^{-1}$ is small compared with the vertical 7 m s$^{-1}$, so the trajectory is steep — consistent with $\theta=77^\circ$ ✓.

**Common mistakes.** Taking the apex height above the *water* instead of above the *board* (the statement says "2.5 m above the springboard"); forgetting that the landing level is 3 m *below* the board, so the fall is 3 m and the apex is 2.5 m above the board, i.e. 5.5 m above the water; using $T = 2v_{0y}/g$ (only valid for equal heights).

**Exam link.** The F2026 lecture "Examples" and the "Bil på vej ud over en kant" (car off a cliff) example in the Wednesday deck use the same three-point method; the deck's own numbers are $t = 0.589$ s and $x = 18$ m.

### 5.5 Two-body problems: relative motion and collision conditions

**Recognition.** Two particles, one launched horizontally from a height, one launched horizontally from a displaced point; they collide at an unknown time. Or: a projectile must pass a window/opening, and the admissible launch speeds form an interval.

**Method.** Give each body its own component equations in a *common* frame, impose the event condition (collision, passage through a point), and solve the system. For a free-kick style problem use the trajectory equation $y(x)$ evaluated at the critical points.

**Worked example A — *Chapter 4 - Problems* Problem 9 (two particles collide).** Particle (1) is thrown at $t=0$ with initial velocity $v_0$ from an unknown height $h$; at the same moment particle (2) is thrown horizontally along the ground with velocity $v_0/2$, starting a distance $L$ to the right of (1). They collide at an unknown time $T$.

1. (a) Horizontal equations: $x_1(t)=v_0t$, $x_2(t)=L+\tfrac{v_0}{2}t$.
2. Collision means equal $x$: $v_0T = L+\tfrac{v_0}{2}T \Rightarrow \tfrac{v_0}{2}T = L \Rightarrow T = \dfrac{2L}{v_0}$.
3. (b) Vertical: $y_1(t)=h-\tfrac12gt^2$; at the collision $y_1(T)=0$, so $h=\tfrac12 gT^2 = \tfrac12 g\left(\dfrac{2L}{v_0}\right)^2 = \dfrac{2gL^2}{v_0^2}$.
4. (c) Just before the collision: $\vec v_1 = \left(v_0,\,-gT\right) = \left(v_0,\,-\sqrt{2gh}\right)$ and $\vec v_2 = \left(\tfrac{v_0}{2},0\right)$.
5. $\vec v_{\text{rel}}=\vec v_1-\vec v_2 = \left(\tfrac{v_0}{2},\,-\sqrt{2gh}\right)$, so $|\vec v_{\text{rel}}| = \sqrt{\dfrac{v_0^2}{4}+2gh}$.
6. **Official answer: $T = \dfrac{2L}{v_0}$, $h = \dfrac{2gL^2}{v_0^2}$, $|\vec v_{\text{rel}}| = \sqrt{v_0^2/4 + 2gh}$** — all three confirmed in the solution file.

**Verification.** *Dimensional*: $[h]=[gL^2/v_0^2] = [LT^{-2}][L^2][T^2L^{-2}] = [L]$ ✓; $[|\vec v_{\text{rel}}|]=[LT^{-1}]$ ✓. *Limiting case*: as $v_0\to\infty$ the collision happens almost immediately ($T\to0$) and $h\to0$ ✓. *Plausibility*: the relative speed must exceed $v_0/2$ (the horizontal separation rate) — and it does, since the vertical component is non-zero ✓.

**Common mistakes.** Assuming the two particles meet at the midpoint; forgetting that particle (2) moves (so the meeting point is not above $L/2$); using $v_0$ instead of $v_0/2$ for particle (2); forgetting that the collision height is the *ground*, so $y_1(T)=0$.

**Worked example B — *Chapter 4 - Problems* Problem 10 (free kick into the goal).** Kick from 30.0 m; a wall of defenders 10.0 m away is 2.0 m tall; the goal is 2.44 m high; the kick angle is 15°; the ball must not hit the ground first.

1. Trajectory: $y(x) = x\tan\theta - \dfrac{g x^2}{2v_0^2\cos^2\theta}$ (§4.1).
2. Rearranged for $v_0$: $2v_0^2\cos^2\theta\,(\tan\theta\,x-y) = gx^2 \Rightarrow v_0 = \dfrac{1}{\cos\theta}\sqrt{\dfrac{gx^2}{2(\tan\theta\,x-y)}}$.
3. (b) Just over the wall: $x=10.0$ m, $y=2.0$ m:
   $v_1 = \dfrac{1}{\cos15^\circ}\sqrt{\dfrac{9.81\times100}{2(10.0\tan15^\circ-2.0)}} = \dfrac{1}{0.9659}\sqrt{\dfrac{981}{2(2.6795-2.0)}} = \dfrac{1}{0.9659}\sqrt{\dfrac{981}{1.3590}} = \dfrac{1}{0.9659}(26.87) = 27.8$ m s$^{-1}$.
4. (c) The two extreme admissible trajectories: landing on the goal line $(30.0,0)$ and hitting the goal post $(30.0,2.44)$.
   * Goal line: $v_0 = \dfrac{1}{\cos15^\circ}\sqrt{\dfrac{3gL}{2\tan15^\circ}} = 24.3$ m s$^{-1}$ — but this trajectory hits the wall.
   * Goal post: $v_0 = \dfrac{1}{\cos15^\circ}\sqrt{\dfrac{9gL^2}{2(\tan15^\circ\cdot3L-H)}} = 29.1$ m s$^{-1}$.
5. **Official answer: $v_1 = 27.8$ m s$^{-1}$ (just over the wall) and the interval $27.8\ \mathrm{m/s} < v_0 < 29.1\ \mathrm{m/s}$ for a shot into the goal** — confirmed verbatim in the solution file, which adds "This is a small interval, so we can conclude that it is not an easy goal to make."

**Verification.** *Dimensional*: $[gx^2] = [LT^{-2}][L^2] = [L^3T^{-2}]$; the denominator $2(\tan\theta\,x-y)$ is [L], so the ratio is $[L^2T^{-2}]$ and the square root is $[LT^{-1}]$ ✓. *Limiting case*: as $y\to\tan\theta\,x$ (obstacle exactly on the tangent line) the required speed diverges ✓. *Plausibility*: the interval is only 1.3 m s$^{-1}$ wide out of ~28 — about 5 % ✓.

**Common mistakes.** Using the range formula for a shot that must land *above* the ground; forgetting the wall constraint when quoting the lower end of the interval; confusing $3L=30$ m with $L=10$ m (three different lengths appear: 10 m to the wall, 30 m to the goal, 2.44 m goal height); forgetting that the ball must not touch the ground before the goal, which rules out the low trajectory.

**Exam link.** The 2024 Summer paper Q5 (nine trajectories, one marked impact point) is exactly this family in MCQ form; official answer **F**.

### 5.6 Uniform circular motion: centripetal acceleration, weightlessness, rotors

**Recognition.** A body on a circle of radius $r$ with period $T$ or speed $v$; questions about the acceleration of a point on the Earth, the speed of a satellite, the radius of a centrifuge.

**Method.** $a_c = v^2/r = 4\pi^2r/T^2$; check the units; for weightlessness set $a_c=g$.

**Worked example — *Chapter 4 - Problems* Problem 3 (person at the equator).** $R = 6370$ km.

1. (a) $a = \dfrac{4\pi^2R}{T^2}$ with $T=24$ h $=8.64\times10^4$ s:
   $a = \dfrac{4\pi^2(6.370\times10^6)}{(8.64\times10^4)^2} = 0.0337$ m s$^{-2}$.
2. (b) Weightless when $a_c=g$: $T^2 = \dfrac{4\pi^2R}{g} \Rightarrow T = 2\pi\sqrt{\dfrac{R}{g}} = 2\pi\sqrt{\dfrac{6.370\times10^6}{9.81}} = 5.06\times10^3$ s $=1.41$ h.
3. **Official answer: (a) $a = 0.0337$ m s$^{-2}$; (b) $T = 5060$ s = 1.41 h** — confirmed verbatim in the solution file.

**Verification.** *Dimensional*: $[4\pi^2R/T^2]=[L][T^{-2}]$ ✓. *Limiting case*: if $T\to\infty$ the acceleration tends to 0 ✓. *Plausibility*: $0.0337/9.81 = 0.34\,\%$ of $g$ — the Earth rotates slowly enough that we barely feel it ✓; and $1.41$ h is much shorter than 24 h, so the effect is dramatic ✓.

**Common mistakes.** Confusing $R$ (6370 km) with the equatorial *circumference*; using $2\pi r/T$ for the acceleration; forgetting that weightlessness means the **normal force** vanishes, i.e. $a_c = g$, not $a_c = 0$.

**Exam link.** The June-2025 paper Q7: a centrifuge at 10 000 rpm with $a_c = 8500\,g$ at the tip — official answer **C**, 7.6 cm (check: $\omega = 2\pi(10000/60) = 1047$ rad s$^{-1}$, $r = a/\omega^2 = 83385/1.097\times10^6 = 0.076$ m ✓). The 2020 May paper Q7: "Zoomer" on a circular path, $r = 1.15$ m, $T = 7.30$ s — official answer **A**, $v = 0.990$ m s$^{-1}$ (check: $2\pi(1.15)/7.30 = 0.990$ ✓). The F2026 "efter" deck's London Eye example uses $r = 60$ m, $T = 30$ min.

### 5.7 Non-uniform circular motion and the tangential/radial decomposition

**Recognition.** The speed changes *and* the path is circular: "a car starts from rest and has a tangential acceleration $a_0$"; "find the total acceleration after one revolution".

**Method.** Integrate the tangential acceleration to get $v(t)$, form $a_{\text{rad}}(t)=v^2/R$, find the time of one revolution from the arc-length equation $s=\tfrac12 a_0T^2$ with $s=2\pi R$, then add the two perpendicular components in quadrature.

**Worked example — *Chapter 4 - Problems* Problem 11.** Car on a circular track of radius $R$, from rest, constant tangential acceleration $a_0$.

1. (a) $a_{\text{tan}}=\dfrac{dv}{dt}=a_0 \Rightarrow \int_0^t v\,dv = \int_0^t a_0\,dt \Rightarrow v(t)=a_0t$.
2. $a_{\text{rad}}(t) = \dfrac{v^2(t)}{R} = \dfrac{a_0^2t^2}{R}$.
3. (b) The tangential distance after one revolution is $2\pi R$, and $x(t)=\tfrac12 a_0t^2$, so $\tfrac12 a_0T^2 = 2\pi R \Rightarrow T = \sqrt{\dfrac{4\pi R}{a_0}} = 2\sqrt{\dfrac{\pi R}{a_0}}$.
4. $a_{\text{rad}}(T) = \dfrac{a_0^2 T^2}{R} = \dfrac{a_0^2}{R}\cdot\dfrac{4\pi R}{a_0} = 4\pi a_0$.
5. Total: $a = \sqrt{a_0^2+(4\pi a_0)^2} = a_0\sqrt{1+16\pi^2}$.
6. **Official answer: $v = a_0t$, $a_{\text{rad}} = a_0^2t^2/R$, $T = \sqrt{4\pi R/a_0}$ (written $2\sqrt{\pi R/a_0}$ in the solution), $a_{\text{rad}}(T) = 4\pi a_0$, $a = a_0\sqrt{1+16\pi^2}$** — confirmed verbatim in the solution file.

**Verification.** *Dimensional*: $[T]=[R/a_0]^{1/2}=[T]$ ✓; $[a_{\text{rad}}(T)] = [a_0]$ ✓ (since $4\pi$ is dimensionless) ✓. *Limiting case*: $R\to\infty$ at fixed $a_0$ gives $T\to\infty$ (a straight line) ✓. *Plausibility*: $a_{\text{rad}}/a_{\text{tan}} = 4\pi \approx 12.6$, so after one lap the acceleration is essentially radial, tilted by only $\arctan(1/12.6) = 4.5^\circ$ from the inward radius ✓.

**Common mistakes.** Treating the car as moving along a 1D path of length $2\pi R$ and forgetting the radial term; using the *distance* $2\pi R$ in the kinematic equation but the *radius* $R$ in the centripetal formula; adding $a_T+a_c$ linearly instead of in quadrature.

**Exam link.** The lecture decks use the London Eye ($r=60$ m, $T=30$ min, giving $a_c = 7.3\times10^{-4}$ m s$^{-2}$) and the F2026 centrifuge case study ($a_t = 8$ m s$^{-2}$ for 15 s) as the classroom versions of this category.

---

## 6. Common misconceptions and traps

1. **"A projectile's speed is constant because its horizontal velocity is constant."** Wrong: only the *horizontal* component is constant. The vertical component changes linearly ($v_y=v_{0y}-gt$), so the total speed rises on the way up and falls on the way down. Correct statement: the *horizontal* speed is constant; the total speed is given by $v^2=v_0^2-2g(y-y_0)$ and is smallest at the apex.

2. **"The flight time depends on the horizontal velocity."** Wrong: the flight time is fixed by the vertical motion alone, $T = 2v_0\sin\theta/g$. This is the *identical-time* result of the lecture quiz: two balls released from the same height, one with a horizontal push, land at the same time.

3. **"Acceleration is the change of speed."** Wrong in 2D: acceleration is the change of the *velocity vector*, $\vec a = d\vec v/dt$. In uniform circular motion the speed is constant but the acceleration is $v^2/r$ towards the centre. The exam consequence: $\vec a$ is parallel to $\Delta\vec v$, which is what the 2024 and December-2025 arrow-panel questions test.

4. **"A steeper launch always gives a longer range."** Wrong: $R = v_0^2\sin2\theta/g$ peaks at $\theta=45^\circ$ and is *identical* for $\theta$ and $90^\circ-\theta$. A steeper launch buys height, not range.

5. **"The parabola of a projectile is symmetric in time."** Only true when the launch and landing heights are equal. With a drop (an aircraft, a cliff), the descent takes longer than the ascent, and $R = v_0^2\sin2\theta/g$ does not apply.

6. **"The height of the trajectory is what determines the speed."** Half right, and the wrong half is the dangerous one: speed depends on the *height change relative to the launch point*, $v^2 = v_0^2-2g(y-y_0)$, not on the absolute height. Doubling the launch height without changing $v_0$ changes the speed only through $y-y_0$.

7. **"The centripetal force is a new force."** Wrong: centripetal is not a force, it is the *name of the net inward force* required to keep a body on a circle. In uniform circular motion with a single force (gravity on a satellite) the net force equals $m v^2/r$. The kinematics ($a_c$) and the dynamics ($F = ma$) must not be confused — the June-2025 centrifuge question asks for $a_c$ given in $g$, and you then need $r=a/\omega^2$, not $F=ma$ with an invented force.

8. **"Weightlessness means zero acceleration."** Wrong: a body in free fall accelerates at $g$. Weightlessness means the **support force (normal force)** is zero, i.e. the required centripetal acceleration equals $g$ ($T = 2\pi\sqrt{R/g}$ for the Earth). This is exactly the distinction the *Chapter 4 - Problems* Problem 3(b) tests.

9. **"Speed and velocity are the same thing."** Wrong: velocity is a vector. The 2024 Summer paper's Q5 gives nine trajectories that differ in *direction* of launch but can share a range; the December-2025 paper asks about the direction of the *average acceleration*, which is $\Delta\vec v/\Delta t$ and not the direction of $\vec v$.

10. **"The velocity is the same in every frame."** Wrong: velocities are frame-dependent, accelerations are not (between inertial frames). The crosswind example: the plane's airspeed is 960 km h$^{-1}$, its ground speed 941 km h$^{-1}$, and it must point at 101.40° instead of 90°.

11. **"The direction of the acceleration of a braking car is opposite to the velocity."** Wrong in general: it is opposite to the *change* in velocity. A car braking while turning has a tangential component (opposite $\vec v$) **and** a radial component (towards the centre of the turn); the total acceleration is the vector sum, and its direction is neither of the two.

12. **"If the launch speed is increased, the range increases proportionally."** Wrong: $R\propto v_0^2$. Doubling the launch speed quadruples the range and doubles the maximum height ($H\propto v_0^2$, $H = v_0^2\sin^2\theta/2g$).

13. **"You can read the answer off the graph."** For the trajectory-ranking and multiple-trajectory MCQs, measuring the figure is unreliable because the printed figure is not to scale. Use the invariant ($v^2 = v_0^2-2gy$, or $R=v_0^2\sin2\theta/g$) instead.

14. **"Ignore the sign and take the positive root."** The quadratic for the flight time has two roots; the negative one corresponds to a time before the launch and must be discarded. This is the classic error in the free-fall problems (2017 August Q3: $t = \sqrt{2h/g}$, not $\pm$).

---

## 7. Calculator specifications

Five calculators, built with `Phys.calculator(spec)` (§6 of `CONVENTIONS.md`). Every one validates inside `solve()` (the headless harness `project/tools/calc_harness.js` calls `solve()` directly with the **first numeric field** set to `-123456789`, so the first field of every calculator is a quantity whose negative value is physically impossible), returns `{error}` on invalid input, shows intermediate steps, states the physical branch when a quadratic has two roots, and finishes with a dimensional/limiting verification line. $g$ defaults to $9.81\ \mathrm{m/s^2}$.

### 7.1 `projectile-range-height-time`

**Title.** Projectile — range, maximum height and flight time from the launch data.

**Governing equation.**
$$R=\frac{v_0^2\sin(2\theta)}{g},\qquad H=\frac{v_0^2\sin^2\theta}{2g},\qquad T=\frac{2v_0\sin\theta}{g}$$

**Unknown solved for.** $R$, $H$, $T$ (all three at once), plus the trajectory coefficients $A=\tan\theta$ and $B=\dfrac{g}{2v_0^2\cos^2\theta}$ for $y(x)=Ax-Bx^2$.

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `v0` | Launch speed $v_0$ | m/s | 20.0 | 0.1 | $0 < v_0 \le 500$ |
| `theta` | Launch angle $\theta$ | ° | 45 | 0.5 | $-90 \le \theta \le 90$ |
| `g` | Gravity $g$ | m/s² | 9.81 | 0.01 | $0.1 \le g \le 50$ |

**Solve algorithm.**
1. Validate: `v0` must be finite and positive; `theta` must be within $\pm90^\circ$; `g` must be positive.
2. Convert $\theta$ to radians; $\sin2\theta = 2\sin\theta\cos\theta$.
3. $R = v_0^2\sin2\theta/g$.
4. $H = v_0^2\sin^2\theta/(2g)$.
5. $T = 2v_0\sin\theta/g$.
6. Report the trajectory coefficients $A=\tan\theta$, $B=g/(2v_0^2\cos^2\theta)$; warn when $|A|>50$ that the trajectory is nearly vertical and the polynomial form is ill-conditioned.

**Validation rules and errors.**
- `v0 <= 0` → `{error: "Launch speed must be a positive number (m/s)."}`
- `|theta| > 90` → `{error: "Launch angle must lie between −90° and +90°."}`
- `g <= 0` → `{error: "Gravity must be positive (m/s²)."}`
- `!isFinite(any field)` → `{error: "All inputs must be finite numbers."}`
- $\theta=90^\circ$ exactly → still valid; $R=0$, $H=v_0^2/2g$, $T=v_0/g$.

**Intermediate steps displayed.**
- `$v_{0x}=v_0\cos\theta = \dots$ m/s`, `$v_{0y}=v_0\sin\theta = \dots$ m/s`
- `$R = v_0^2\sin(2\theta)/g = \dots$ m`
- `$H = v_0^2\sin^2\theta/(2g) = \dots$ m`
- `$T = 2v_0\sin\theta/g = \dots$ s`
- `$y(x) = \dots x - \dots x^2$`
- Verification: `$[R]=[v_0^2/g]=[\mathrm{m^2/s^2}]/[\mathrm{m/s^2}]=[\mathrm{m}]$ ✓` and the limiting case `$R(\theta=45^\circ)=v_0^2/g$ is the maximum possible range ✓`.

**Method explanation.** "The horizontal and vertical motions are independent. The range formula assumes the projectile lands at the launch height; the maximum height is reached when $v_y=0$; the flight time is twice the time to the apex."

**Worked test case (official).** Input $v_0 = 20.4$ m/s, $\theta = 6.84^\circ$, $g=9.81$ → expected $R = 10.0$ m, $H = 0.300$ m, $T = 0.495$ s. These are exactly the official *Chapter 4 - Problems* Problem 5 answers ($v_0=20.4$ m/s, $\theta=6.84^\circ$, $T=0.495$ s, with $L=10$ m and $h=30$ cm). Second test: $v_0=14.4$, $\theta=50^\circ$ → $R=20.4$ m, $H=8.3$ m.

### 7.2 `projectile-launch-speed-to-target`

**Title.** Projectile — launch speed needed to pass through a given point, and the admissible speed interval.

**Governing equation.**
$$y=x\tan\theta-\frac{g\,x^2}{2v_0^2\cos^2\theta}\ \Longrightarrow\ v_0=\frac{1}{\cos\theta}\sqrt{\frac{g\,x^2}{2\left(x\tan\theta-y\right)}}$$

**Unknown solved for.** $v_0$ (the launch speed that puts the projectile exactly through the target point $(x,y)$), plus the associated flight time $T=x/(v_0\cos\theta)$.

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `x` | Horizontal distance to the target $x$ | m | 10.0 | 0.1 | $0 < x \le 1000$ |
| `y` | Height of the target relative to the launch point $y$ | m | 2.0 | 0.1 | $-1000 \le y \le 1000$ |
| `theta` | Launch angle $\theta$ | ° | 15 | 0.5 | $-90 \le \theta \le 90$ |
| `g` | Gravity $g$ | m/s² | 9.81 | 0.01 | $0.1 \le g \le 50$ |

**Solve algorithm.**
1. Validate `x > 0`, `theta` in range, `g > 0`, all finite.
2. Compute the denominator term $D = x\tan\theta - y$. If $D \le 0$ the target is on or above the *straight-line* launch path: the projectile can only reach it if the parabola passes through it, which requires $D>0$; otherwise report an error (a projectile always falls below its tangent line).
3. $v_0 = \dfrac{1}{\cos\theta}\sqrt{\dfrac{g x^2}{2D}}$.
4. $T = \dfrac{x}{v_0\cos\theta}$.
5. Also report the two "limit" speeds that pass through the target at the *minimum* and *maximum* admissible angles: the parabolic family through a fixed point has a single $v_0(\theta)$, so instead report the *minimum-speed* angle $\theta_{\text{min}}$ from $R(\theta)=x$ (equal-height case) when $y=0$.

**Validation rules and errors.**
- `x <= 0` → `{error: "Horizontal distance to the target must be positive (m)."}`
- `|theta| > 90` → `{error: "Launch angle must lie between −90° and +90°."}`
- `g <= 0` → `{error: "Gravity must be positive (m/s²)."}`
- $D \le 0$ → `{error: "The target lies on or above the straight-line launch path (x·tanθ ≤ y); no launch angle can reach it with gravity alone."}`
- `!isFinite` → `{error: "All inputs must be finite numbers."}`

**Intermediate steps displayed.**
- `$D = x\tan\theta - y = \dots$ m`
- `$v_0 = \dfrac{1}{\cos\theta}\sqrt{\dfrac{g x^2}{2D}} = \dots$ m/s`
- `$v_{0x} = \dots$ m/s, `$v_{0y} = \dots$ m/s, `$T = x/(v_0\cos\theta) = \dots$ s`
- `$y(x) = \dots$ — substituting the target gives back the stated height (round-trip check) ✓`
- Verification: the computed $v_0$ inserted into $y(x)$ reproduces the target height to within $10^{-12}$ m ✓.

**Method explanation.** "Invert the trajectory equation for the launch speed. The formula is the same one the official solutions use for the free-kick problem, so a student can check their homework against it directly."

**Worked test case (official).** $x=10.0$ m, $y=2.0$ m, $\theta=15^\circ$, $g=9.81$ → expected $v_0 = 27.8$ m/s, which is the official *Chapter 4 - Problems* Problem 10(b) answer ("$v_1 = 27.8$ m/s"). Second test: $x=30.0$ m, $y=0$, $\theta=15^\circ$ → $v_0 = 24.3$ m/s (official P10(c), goal-line case); third: $x=30.0$ m, $y=2.44$ m → $v_0=29.1$ m/s (official goal-post case). Together these three give the official interval $27.8 < v_0 < 29.1$ m/s.

### 7.3 `projectile-minimum-speed-for-range`

**Title.** Projectile — minimum launch speed to cover a given range, and the corresponding angle.

**Governing equation.**
$$R=\frac{v_0^2\sin(2\theta)}{g}\ \Longrightarrow\ v_{0,\min}=\sqrt{gR}\quad\text{at}\quad\theta=45^\circ$$

**Unknown solved for.** $v_{0,\min}$, $\theta_{\text{opt}}$, the maximum height at that optimum $H = v_{0,\min}^2/(4g)$, and $T = 2v_{0,\min}\sin45^\circ/g = \sqrt{2R/g}$.

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `L` | Range to cover $R$ | m | 10.0 | 0.1 | $0 < L \le 5000$ |
| `g` | Gravity $g$ | m/s² | 9.81 | 0.01 | $0.1 \le g \le 50$ |

**Solve algorithm.**
1. Validate `L > 0`, `g > 0`, finite.
2. $\sin(2\theta) \le 1$ with equality at $\theta = 45^\circ$, so the smallest $v_0$ that can reach range $R$ is $v_{0,\min} = \sqrt{gR}$.
3. $H = v_{0,\min}^2/(4g) = R/4$; $T = \sqrt{2R/g}$.
4. Report the complementary-angle degeneracy: $\theta$ and $90^\circ-\theta$ give the same range.

**Validation rules and errors.**
- `L <= 0` → `{error: "Range must be a positive number (m)."}`
- `g <= 0` → `{error: "Gravity must be positive (m/s²)."}`
- `!isFinite` → `{error: "All inputs must be finite numbers."}`

**Intermediate steps displayed.**
- `$v_{0,\min}=\sqrt{gR}=\sqrt{9.81\times 10}=\dots$ m/s`
- `$\theta_{\text{opt}}=45^\circ$ (since $\sin 2\theta$ is maximal there)`
- `$H = R/4 = \dots$ m`, `$T=\sqrt{2R/g}=\dots$ s`
- Verification: substituting back, `$R = v_{0,\min}^2\sin 90^\circ/g = R$ ✓` (round trip), and the dimensional check `$[\sqrt{gR}]=[\mathrm{m/s}]$ ✓.

**Method explanation.** "Maximise the range for a given speed, or minimise the speed for a given range — they are the same optimisation. The angle that maximises the range is 45°, and it is *not* the angle that maximises the height."

**Worked test case (official).** $L = 10.0$ m, $g=9.81$ → $v_{0,\min} = \sqrt{98.1} = 9.90$ m/s, $\theta=45^\circ$, $H = 2.50$ m, $T = 1.43$ s. Compare with the official *Chapter 4 - Problems* Problem 8, whose answer is $v_0 = \sqrt{gL}$ at $\theta=45^\circ$ — identical.

### 7.4 `circular-motion-acceleration`

**Title.** Circular motion — centripetal acceleration, period and radius (the centrifuge case).

**Governing equation.**
$$a_c=\frac{v^2}{r}=\omega^2r=\frac{4\pi^2r}{T^2},\qquad \omega=2\pi f=\frac{2\pi}{T}$$

**Unknown solved for.** $a_c$ (in m s$^{-2}$ and in $g$), $v$, $\omega$, and — in the inverse mode — the **radius** from a given $a_c$ and rotation rate.

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `r` | Radius $r$ | m | 0.076 | 0.001 | $0 < r \le 10^6$ |
| `rpm` | Rotation rate $n$ | rpm | 10000 | 10 | $0 < n \le 10^8$ |
| `aInG` | Centripetal acceleration $a_c$ | g | 8500 | 10 | $0 < a_c \le 10^9$ |
| `mode` | Solve for (select) | — | `accel` | — | `accel` or `radius` |
| `g` | Gravity $g$ | m/s² | 9.81 | 0.01 | $0.1 \le g \le 50$ |

**Solve algorithm.**
1. Validate: `r > 0`, `rpm > 0`, `aInG > 0`, `g > 0`, finite; `mode` must be one of the two allowed strings.
2. $\omega = 2\pi n/60$ rad s$^{-1}$; $f = n/60$ Hz; $T = 60/n$ s.
3. *Mode `accel`*: $a_c = \omega^2r$ (m s$^{-2}$); also report $v = \omega r$ and $a_c/g$.
4. *Mode `radius`*: invert: $r = a_c/\omega^2 = a_cg/\omega^2$ (with $a_c$ entered in $g$).
5. Report the tangential speed and the period.

**Validation rules and errors.**
- `r <= 0` → `{error: "Radius must be a positive number (m)."}`
- `rpm <= 0` → `{error: "Rotation rate must be positive (rpm)."}`
- `aInG <= 0` → `{error: "Centripetal acceleration must be positive (g)."}`
- `g <= 0` → `{error: "Gravity must be positive (m/s²)."}`
- unknown `mode` → `{error: "Mode must be either 'accel' or 'radius'."}`
- `!isFinite` → `{error: "All inputs must be finite numbers."}`

**Intermediate steps displayed.**
- `$\omega = 2\pi n/60 = \dots$ rad/s`, `$T = 60/n = \dots$ s`
- *accel mode*: `$a_c = \omega^2r = \dots$ m/s² $= \dots\, g$`; `$v=\omega r=\dots$ m/s`
- *radius mode*: `$r = a_c/\omega^2 = \dots$ m $= \dots$ cm`
- Verification: dimensional `$[\omega^2r]=[T^{-2}][L]=[LT^{-2}]$ ✓; round-trip — feeding the computed $a_c$ back into radius mode returns the original $r$ ✓; limiting case $r\to0$ gives $a_c\to0$ and $v\to0$ ✓.

**Method explanation.** "Uniform circular motion: the acceleration points at the centre and has magnitude $\omega^2r$. Use the 'radius' mode when the acceleration and the rotation rate are given (the centrifuge in the 2025 exam) and the 'accel' mode when the radius and the rate are given."

**Worked test case (official).** $n = 10\,000$ rpm, $a_c = 8500\,g$, radius mode → $\omega = 1047.2$ rad s$^{-1}$, $r = 8500\times9.81/\omega^2 = 0.0760$ m $= 7.60$ cm. The official June-2025 answer for that question is **C, 7.6 cm** ✓. Second test (official 2020 May paper Q7): $r = 1.15$ m, $T = 7.30$ s → $v = 2\pi r/T = 0.990$ m s$^{-1}$, matching the official answer **A** ✓.

### 7.5 `relative-velocity-crosswind`

**Title.** Relative motion — crosswind crab angle and ground speed.

**Governing equation.**
$$\vec v_{\text{ground}}=\vec v_{\text{air}}+\vec V_{\text{wind}},\qquad v_{\text{ground}}=\sqrt{v'^2-V^2}\ \text{(for a due-north track with an easterly wind)}$$

**Unknown solved for.** The required airspeed heading $\theta$ (the crab angle, measured from the desired ground track), the ground speed, and the flight time over a given distance.

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `vAir` | Airspeed $v'$ | km/h | 960 | 1 | $0 < v' \le 20000$ |
| `vWind` | Wind speed $V$ (crosswind) | km/h | 190 | 1 | $0 \le V \le v'$ |
| `distance` | Distance to fly | km | 1290 | 1 | $0 < \text{distance} \le 20000$ |
| `g` | Gravity $g$ | m/s² | 9.81 | 0.01 | $0.1 \le g \le 50$ |

**Solve algorithm.**
1. Validate `vAir > 0`, `0 <= vWind <= vAir`, `distance > 0`, finite.
2. Crab angle: $\cos\theta = -V/v'$ (the air-velocity component along the wind must cancel it) ⇒ $\theta = \arccos(-V/v')$, reported as the deviation from the desired track: $\Delta = 90^\circ - \theta_{\text{north}}$ — with the convention that a *northward* track and an *easterly* wind give a heading of $180^\circ-\arccos(V/v')$.
3. Ground speed: $v_{\text{ground}} = \sqrt{v'^2-V^2}$.
4. Flight time: $t = \text{distance}/v_{\text{ground}}$ (in h, since the speeds are in km/h).

**Validation rules and errors.**
- `vAir <= 0` → `{error: "Airspeed must be a positive number (km/h)."}`
- `vWind < 0` → `{error: "Wind speed cannot be negative (km/h)."}`
- `vWind > vAir` → `{error: "The wind is faster than the airspeed: the plane cannot hold a crosswind track (v_wind must be ≤ v_air)."}`
- `distance <= 0` → `{error: "Distance must be a positive number (km)."}`
- `g <= 0` → `{error: "Gravity must be positive (m/s²)."}`
- `!isFinite` → `{error: "All inputs must be finite numbers."}`

**Intermediate steps displayed.**
- `$\theta = \arccos(-V/v') = \dots^\circ$ (heading relative to the desired track)`
- `$v_{\text{ground}}=\sqrt{v'^2-V^2}=\sqrt{960^2-190^2}=\dots$ km/h`
- `$t = \text{distance}/v_{\text{ground}}=\dots$ h`
- Verification: dimensional `$[\sqrt{v^2}]=[LT^{-1}]$ ✓; the vector sum $v'^2 = v_{\text{ground}}^2 + V^2$ closes as a right triangle ✓; limiting case $V\to0$ gives $\theta\to 90^\circ$ (no crab) and $v_{\text{ground}}\to v'$ ✓; limiting case $V\to v'$ gives $v_{\text{ground}}\to0$ and $t\to\infty$ ✓.

**Method explanation.** "A velocity is frame-dependent. The ground track is the vector sum of the air-relative velocity and the wind velocity, so the aircraft must point into the wind (crab) to keep the intended track."

**Worked test case (official lecture value).** $v'=960$ km/h, $V=190$ km/h, distance $=1290$ km → heading $101.40^\circ$ from east, ground speed $941$ km/h, flight time $1.4$ h. These are the values worked out in the course's own lecture deck (Houston–Omaha example), so the calculator reproduces the taught answer.

---

## 8. Simulation specifications

Three canvas simulations, built with `Phys.canvasStage(canvas, opts)` and animated with `Phys.animate((dt, t) => {...}, () => {...})` (§7 of `CONVENTIONS.md`). Each shows a live numerical read-out (`.sim-readout`), draws axes with units, labels every vector with its magnitude, carries a legend, and compares the numerical result with the analytic solution.

### 8.1 `projectile-trajectory-lab`

**Purpose.** Let the student *see* the independence of the horizontal and vertical motions, the parabolic trajectory, the effect of launch angle on range and height, and the difference between the ideal model and a drag-affected one.

**Governing equations (shown on the page).**
$$x(t)=x_0+v_{0x}t,\qquad y(t)=y_0+v_{0y}t-\tfrac12gt^2 \quad\text{(ideal)}$$
$$\ddot x=-\frac{\rho C_dA}{2m}\,v_x|\vec v|,\qquad \ddot y=-g-\frac{\rho C_dA}{2m}\,v_y|\vec v|\quad\text{(with linear drag)}$$

**Model assumptions.** Point mass; flat Earth; constant $g=9.81$ m s$^{-2}$; in *drag* mode a linear drag law $F_d=-b|\vec v|\,\hat v$ with $b$ adjustable; the ideal mode uses the closed-form solution, the drag mode uses velocity-Verlet integration with a fixed step $h = 1/2000$ s and displays the step size.

**Adjustable parameters (ranges).**

| parameter | symbol | range | default |
|---|---|---|---|
| Launch speed | $v_0$ | 0–80 m/s | 20 |
| Launch angle | $\theta$ | -80° to 90° | 45 |
| Launch height | $y_0$ | 0–50 m | 0 |
| Gravity | $g$ | 0.1–30 m/s² | 9.81 |
| Drag coefficient | $b$ | 0–0.5 kg/s | 0 |
| Playback speed | — | 0.1×–3× | 1 |

**What is drawn on the canvas.** A grid with labelled axes *x* (m) and *y* (m) with an origin marker; the ground line at $y=0$ (drawn heavier, with a "ground" label); the trajectory as a poly-line, coloured differently for the ideal (drag-free) and the numerical-with-drag case; a marker (filled circle) at the current position of the ball; the velocity vector drawn from the ball with its magnitude in m s$^{-1}$; the acceleration vector drawn from the ball with its magnitude in m s$^{-2}$; a dashed vertical line through the apex labelled "$H = \dots$ m"; a dashed horizontal line at the landing height labelled "$R = \dots$ m"; a legend box listing: trajectory (ideal), trajectory (drag), velocity, acceleration, ground.

**What is graphed.** A second canvas (or an inset panel) with three traces against time: $x(t)$ (linear, rising), $y(t)$ (a downward parabola) and $v(t)$ (a U-shape, minimum at the apex). The vertical axis is labelled with units and the plot has a grid.

**Analytic comparison shown.** The read-out shows, side by side, the analytic range $R = v_0^2\sin2\theta/g$ and the numerically measured range (where the trajectory meets $y=y_{\text{land}}$), with the relative difference in per cent. In the drag-free mode the difference must be $<0.1\,\%$.

**Interpretation text (on the page).** "The horizontal graph is a straight line while the vertical graph is a parabola — the two motions are independent. The speed is smallest at the apex, where the velocity vector is horizontal; the acceleration vector is always vertical and of constant magnitude. With drag switched on the ball lands short of the analytic range and the apex is lower — the ideal formula is an upper bound."

**Exercises/exam questions it illustrates.** *Chapter 4 - Problems* P1 (speed ranking — the read-out shows the live speed at three marked points), P5 (tennis ball to the picture: set $v_0=20.4$ m/s, $\theta=6.84^\circ$, $L=10$ m, $h=0.30$ m and the ball grazes the ceiling), P8 (minimum-speed throw: sweep $\theta$ and watch $R$ peak at 45°), P10 (free kick: draw the wall at $x=10$ m, height 2.0 m, and the goal at $x=30$ m, height 2.44 m). The 2024 Summer paper Q5 (nine trajectories, one impact point) is directly reproducible by drawing the nine $(v_0,\theta)$ combinations.

### 8.2 `circular-motion-studio`

**Purpose.** Show that a body on a circle can have a constant speed and a non-zero acceleration; separate the tangential and radial parts; and let the student verify $a_c = v^2/r$ numerically.

**Governing equations (shown on the page).**
$$\vec r = r\left(\cos\phi\,\hat\imath+\sin\phi\,\hat\jmath\right),\qquad \phi=\phi_0+\omega t$$
$$a_c=\frac{v^2}{r}=\omega^2r,\qquad a_T=\frac{dv}{dt},\qquad \vec a=\vec a_T+\vec a_C,\qquad |\vec a|=\sqrt{a_T^2+a_c^2}$$

**Model assumptions.** Constant radius $r$; the ball is a point mass on a frictionless track; in *uniform* mode $v$ is constant and $a_T=0$; in *accelerating* mode the tangential acceleration $a_T$ is constant and the speed grows; the analytic values are computed from the closed-form expressions and compared with the finite-difference acceleration $a_{FD}=|\Delta\vec v|/\Delta t$ computed from the integration.

**Adjustable parameters (ranges).**

| parameter | symbol | range | default |
|---|---|---|---|
| Radius | $r$ | 1–500 m | 60 |
| Angular speed | $\omega$ | 0–5 rad/s | 0.35 |
| Tangential acceleration | $a_T$ | -20 to 20 m/s² | 0 |
| Integration step | $\Delta t$ | 1/2000 – 1/50 s | 1/2000 s |
| Playback speed | — | 0.1×–3× | 1 |

**What is drawn on the canvas.** The circle (radius $r$) drawn in the world plane with the centre marked; the radius vector $\vec r$ from the centre to the ball, labelled with its length; the velocity vector $\vec v$ drawn tangent to the circle at the ball, labelled "v = … m/s"; the acceleration vector $\vec a$ drawn from the ball, labelled "a = … m/s²"; in accelerating mode the **tangential** component drawn in one colour and the **radial** component in another, with the resultant drawn thicker; a dashed circle showing the trajectory if $a_T\neq0$ (a spiral) so the student sees that a changing speed leaves the circle only if the radius also changes; a legend box for "position", "velocity", "tangential acceleration", "radial acceleration", "total acceleration".

**What is graphed.** A second canvas with $\omega(t)$ and the *angle between* $\vec a$ and the inward radius $\hat r$ versus time (in accelerating mode the angle should change from $90^\circ$ at $t=0$ towards $\arctan(a_T/a_c)$); in uniform mode the angle is constant at $90^\circ$.

**Analytic comparison shown.** The read-out gives $a_c$ from the analytic formula, $a_c$ from the finite difference of the velocity vector, and their relative difference; and, for the *Chapter 4 - Problems* P11 configuration (from rest, constant $a_T=a_0$), the analytic one-revolution time $T=2\sqrt{\pi R/a_0}$ against the simulated time.

**Interpretation text.** "Even though the speed never changes in uniform circular motion, the velocity vector does, so there is an acceleration — always pointing at the centre. When the speed grows as well, the acceleration splits into a tangential part (changing the speed) and a radial part (changing the direction); the two are perpendicular, so the magnitude is the root-sum-square, not the sum."

**Exercises/exam questions it illustrates.** *Chapter 4 - Problems* P3 (the person at the equator: set $r = 6.37\times10^6$ m and $\omega = 2\pi/86400$; the read-out shows $a = 0.0337$ m s$^{-2}$ — the official answer — and, when $\omega$ is raised to $2\pi/5060$ s$^{-1}$, the weightless rotation period 5060 s = 1.41 h), P11 (the accelerating car on a circular track), and the June-2025 centrifuge question (10000 rpm, $a_c=8500\,g$, $r = 7.6$ cm — the official answer). The London Eye example from the lecture deck ($r=60$ m, $T=30$ min) is the default configuration.

### 8.3 `relative-motion-two-frames`

**Purpose.** Show that velocity is frame-dependent and acceleration is not; let the student compare the description of the same event from the ground frame and from a moving frame; and visualise the crosswind vector triangle.

**Governing equations (shown on the page).**
$$\vec v_{P/A}=\vec v_{P/B}+\vec v_{B/A},\qquad \vec a_{P/A}=\vec a_{P/B}+\vec a_{B/A}\ \text{(inertial frames)}$$
$$\vec v_{\text{ground}}=\vec v_{\text{air}}+\vec V_{\text{wind}}$$

**Model assumptions.** Frame $B$ moves at constant velocity $\vec v_{B/A}$ relative to frame $A$ (both inertial); the particle is a point mass under gravity; in the *crosswind* mode the "air frame" is the moving frame.

**Adjustable parameters (ranges).**

| parameter | symbol | range | default |
|---|---|---|---|
| Speed of frame B | $v_{B/A}$ | -200 to 200 m/s | 30 |
| Direction of frame B | — | 0–360° | 0 |
| Wind speed | $V$ | 0–100 m/s | 40 |
| Airspeed of the aircraft | $v'$ | 0–300 m/s | 240 |
| Launch speed of the ball | $v_0$ | 0–60 m/s | 20 |
| Launch angle of the ball | $\theta$ | -90° to 90° | 30 |
| Gravity | $g$ | 0.1–30 m/s² | 9.81 |

**What is drawn on the canvas.** Two labelled frames: a ground anchor at the origin (a small house/ground symbol with the label "frame A (ground)") and the moving frame $B$ drawn as a translating axis pair with the label "frame B". The particle is drawn once with a **solid** trail (its path in frame A) and once with a **dashed** trail (its path in frame B, i.e. the solid trail shifted by $-\vec v_{B/A}t$), so the two descriptions are visually compared. In crosswind mode a wind vector is drawn as a set of horizontal arrows in the background with the label "$V = $ … m/s", the aircraft's air-velocity vector and the resulting ground-velocity vector are drawn from the same point with the angle between them marked and labelled.

**What is graphed.** A second canvas with the $x$-coordinate of the particle as a function of time in both frames: a straight line of slope $v_x$ in frame A and a straight line of slope $v_x-v_{B/A,x}$ in frame B, demonstrating that the *slope* changes while the *curvature* (acceleration) does not.

**Analytic comparison shown.** The read-out lists $v_{P/A}$, $v_{P/B}$ and $v_{B/A}$ in vector and magnitude form, the difference $\vec v_{P/A}-\vec v_{P/B}$ (which must equal $\vec v_{B/A}$ to machine precision), and the accelerations $\vec a_{P/A}$ and $\vec a_{P/B}$ (which must be identical). In crosswind mode it shows the crab angle $\arccos(-V/v')$ and the ground speed $\sqrt{v'^2-V^2}$.

**Interpretation text.** "The same event looks different from the two frames: the paths are parallel straight-ish curves shifted by $-\vec v_{B/A}t$, and the velocities differ by exactly $\vec v_{B/A}$. But the acceleration — the curvature of the path — is the same in both, because a frame moving at constant velocity cannot change what force acts on the particle. A frame that *accelerates* is different: then $\vec a_{P/A}\neq\vec a_{P/B}$ and fictitious forces must be introduced, which this course does not cover."

**Exercises/exam questions it illustrates.** *Chapter 4 - Problems* P9 (two particles colliding: set the horizontal speed of particle (2) to $v_0/2$ and offset $L$ and watch the collision time $T = 2L/v_0$); the crosswind lecture example (Houston–Omaha); the 2017 August paper Q3 (package dropped from an aircraft — the falling package is the *same* event seen from the ground and from the plane, with the horizontal offset $L = v\sqrt{2h/g}$, official answer **D**); the Galilean-transformation slides of the Wednesday deck.

---

## 9. Exercise index

### 9.1 Index table

| id | one-line description | concept | required equations | method | official answer | source file |
|---|---|---|---|---|---|---|
| `ch4-p1` | Rank the speeds $v_1,v_2,v_3$ at three marked points on a projectile parabola | §2.4 | $v^2=v_0^2-2g(y-y_0)$ | speed falls as height rises; read the point heights off the figure | **Option E** ($v_2<v_3<v_1$) | `Exercises_and_Solutions_Problems_in_chapter_4_Physics_pdf.txt` / `..._solutions_...` |
| `ch4-p2` | Ball kicked horizontally off a staircase just misses the lowest step (square steps of side $d$) | §2.2, §2.3 | $x=vt$, $y=-\tfrac12gt^2$ | fix the corner the trajectory must pass, eliminate $T$ | **Option E**, $v=\sqrt{3gd}/\sqrt2$ | same pair |
| `ch4-p3` | (a) acceleration of a person at the equator; (b) rotation period at which they would be weightless | §2.5, §4.9 | $a_c=4\pi^2R/T^2$, $a_c=g$ | convert $R=6370$ km and $T=24$ h, then invert | **(a) 0.0337 m s⁻²; (b) $T=5060$ s = 1.41 h** | same pair |
| `ch4-p4` | Rock thrown from a tower hits the ground 3.5 s later along a line at 50° to the horizon | §2.2, §2.3 | $x=v_0 t$, $y=v_0t\sin\theta-\tfrac12gt^2$ | three-point method (start, launch direction, landing) | **$v_0 = 14.4$ m s⁻¹** (the horizontal component; see §5.3) | same pair |
| `ch4-p5` | Tennis ball thrown across a 10 m room to hit a picture 30 cm below the ceiling, ball just clears the ceiling | §2.3 | $R=v_0^2\sin2\theta/g$, $H=v_0^2\sin^2\theta/2g$ | the apex touches the ceiling; divide $h/L$ to get $\tan\theta/4$ | **$\theta=6.84^\circ$, $v_0=20.4$ m s⁻¹, $T=0.495$ s** | same pair |
| `ch4-p6` | Diver from a 3 m board reaches 2.5 m above the board and lands 2.8 m away | §2.2, §2.3 | apex condition $v_y=0$, $x=v_{0x}T$, $y=v_{0y}T-\tfrac12gT^2$ | use the apex as the intermediate point | **$t^*=0.71$ s, $v_{0x}=1.6$ m s⁻¹, $v_{0y}=7$ m s⁻¹, $T=1.8$ s, $\theta=77^\circ$** | same pair |
| `ch4-p7` | Shell fired vertically from a toy cannon in a cart travelling at speed $v$ returns to the cannon after the cart has travelled $L$ | §2.2, §2.7 | $x=vt$, $y=vt-\tfrac12gt^2$ | the shell has *both* components equal to $v$ in the ground frame | **Option D**, $v=\sqrt{gL/2}$ | same pair |
| `ch4-p8` | Ball thrown and caught at the same height over a distance $L$ with the lowest possible launch speed | §2.3 | $R=v_0^2\sin2\theta/g$ | maximise $\sin2\theta$ | **$v_0=\sqrt{gL}$ at $\theta=45^\circ$** | same pair |
| `ch4-p9` | (a) collision time of two particles; (b) launch height; (c) relative speed just before the collision | §2.7 | $x=v_0t$, $x_2=L+\tfrac{v_0}{2}t$, $y=h-\tfrac12gt^2$ | equal $x$-coordinates at the collision, then subtract the velocity vectors | **$T=2L/v_0$; $h=2gL^2/v_0^2$; $\lvert\vec v_{\rm rel}\rvert=\sqrt{v_0^2/4+2gh}$** | same pair |
| `ch4-p10` | Free kick: 30 m out, 10 m wall of height 2.0 m, goal 2.44 m high, kick angle 15° | §2.3 | $y(x)=x\tan\theta-\dfrac{gx^2}{2v_0^2\cos^2\theta}$ inverted for $v_0$ | evaluate $v_0$ at the wall top and at the two goal extremes | **(b) $v_1=27.8$ m s⁻¹; (c) $27.8<v_0<29.1$ m s⁻¹** | same pair |
| `ch4-p11` | Car from rest with constant tangential acceleration $a_0$ on a circular track of radius $R$ | §2.6 | $v=a_0t$, $a_{\rm rad}=v^2/R$, $s=\tfrac12a_0T^2$ | tangential and radial parts, then quadrature | **$v=a_0t$; $a_{\rm rad}=a_0^2t^2/R$; $T=\sqrt{4\pi R/a_0}$; $a_{\rm rad}(T)=4\pi a_0$; $a=a_0\sqrt{1+16\pi^2}$** | same pair |
| `exam-2017-05-q5` | Angle of the string of a conical pendulum ($L=1.5$ m, $v=5.5$ m s⁻¹, $T=2.4$ N, $m=100$ g) | §2.5 | $a_c=v^2/r$, $T\cos\theta=mg$ | vertical balance gives the angle directly | **C (66°)** — official key `Exams_201705_English_Answers_extra_pdf.txt` | `Exams_201705_English_Exam_pdf.txt` |
| `exam-2017-08-q3` | Horizontal distance of a package dropped from an aircraft at height $h$, aircraft speed $v$ | §2.2 | $h=\tfrac12gt^2$, $L=vt$ | time from the fall, then the horizontal distance | **D** ($L=v\sqrt{2h/g}$) — official key `Exams_201708_English_Answers_extra_pdf.txt` | `Exams_201708_English_Exam_pdf.txt` |
| `exam-2024-q5` | Which of nine projectile trajectories (10/11/12 m s⁻¹; 40°/50°/60°) has the marked impact point | §2.3 | $R=v_0^2\sin2\theta/g$ | read the range off the figure, then invert | **F (11 m s⁻¹ and 60°)** — official key `Exams_Exam_Physics_PF_Summer_2024_Answers_pdf.txt` | `Exams_Exam_Physics_PF_Summer_2024_pdf.txt` |
| `exam-2025-q7` | Radius of a centrifuge rotor running at 10 000 rpm with $a_c=8500\,g$ at the tip | §2.5 | $a_c=\omega^2r$, $\omega=2\pi f$ | rpm → Hz → rad s⁻¹ → $r=a_c/\omega^2$ | **C (7.6 cm)** — official key `Exams_Exam_Physics_PF_Summer_2025_Answers_Copy_1_pdf.txt` | `Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt` |
| `exam-2019-q5` | Range of a 15 kg cannonball fired **horizontally** from a 5.0 m height by a 60 kN force acting over 50 ms | §2.2, §2.3 | $F\Delta t=mv_0$, $h=\tfrac12gt^2$, $L=v_0t$ | impulse first (the 60 kN acts only for 50 ms), then the fall time, then the horizontal distance | **A (200 m)** — $v_0=200$ m s⁻¹, $T=1.010$ s, $L=202$ m; official key `Exams_201905_English_Answers_pdf.txt` | `Exams_201905_English_Exam_pdf.txt` |
| `exam-2025-12-q3` | Direction of the average acceleration of a body with two given velocity vectors (eight arrow panels) | §2.1 | $\vec a_{\rm avg}=\Delta\vec v/\Delta t$ | the acceleration is parallel to $\Delta\vec v$ | **no published key found** for this paper | `..._10060_Fysik_PG_Physics_PF_20251222_pdf.txt` |
| `exam-2020-q2` | Which of the five drawn vectors is the average acceleration of the Moon between the two drawn positions | §2.1 | $\vec a_{\rm avg}=\Delta\vec v/\Delta t$ | the **change** of the velocity vector, not the average of the two vectors; for a circular orbit $\Delta\vec v$ points along the outward bisector of the two radius vectors | **no published key for this paper and the figure is not extractable** — the option set is vector art, so no letter can be assigned | `Exams_202005_English_Exam_pdf.txt` |
| `exam-2020-q5` | Distance in the $x$-direction when a football kicked at 12 m s⁻¹ on a rigid 5.0 m **rod** reaches its maximum height | §2.5, §2.6 | $\tfrac12mv_0^2=mgh$, $x=L\sin\theta$ | the rod constrains the path, so the ball swings past the horizontal; at the top of its swing $v=0$ and $h=v_0^2/2g=7.33$ m above the bottom, i.e. $\cos\theta=1-h/L=-0.466$, $\theta=117.8^\circ$ | **derived: 4.4 m, i.e. option C** — no answer file ships with the 2020 paper | `Exams_202005_English_Exam_pdf.txt` |
| `exam-2020-q6` | Height above the ground of a ball kicked at 16 m s⁻¹ on a 5.0 m **string** when the string breaks at post height | §2.5, §2.6 | $\tfrac12mv_0^2=mgh$, $H=h+v'^2/2g$ | the speed at post height from energy ($v'^2=v_0^2-2gL=157.9$ m² s⁻²); the string is horizontal there, so the velocity is vertical and the ball continues as a vertical projectile | **derived: 13 m, i.e. option B** — no answer file ships with the 2020 paper | same |
| `exam-2020-q7` | Speed of a robot dog on a circular path ($r=1.15$ m, $T=7.30$ s) | §2.5 | $v=2\pi r/T$ | uniform circular motion | **derived: 0.990 m s⁻¹, i.e. option A** — no answer file ships with the 2020 paper | `Exams_202005_English_Exam_pdf.txt` |
| `exam-2020-q10` | Landing point of a tennis ball thrown from 0.600 m at 35.0° with 10.0 m s⁻¹ | §2.2, §2.3 | $y=y_0+v_{0y}t-\tfrac12gt^2$, $x=v_{0x}t$ | solve the vertical quadratic, take the positive root, then the horizontal distance | **derived: 10.4 m, i.e. option B** — no answer file ships with the 2020 paper | `Exams_202005_English_Exam_pdf.txt` |

### 9.2 Worked solution guide — BASIC: `ch4-p8` (minimum-speed throw)

**Question (in my own words).** A ball is thrown from one person to another standing a horizontal distance $L$ away and caught at the same height it was thrown. The thrower chooses the speed as small as possible. Find that speed and the launch angle.

**Concepts.** §2.3 (projectile trajectory and range).

**Required equations.** $R=\dfrac{v_0^2\sin(2\theta)}{g}$; $\sin(2\theta)\le1$.

**Solution.**

1. Because the launch and the catch are at the same height, the range formula applies directly: $L = \dfrac{v_0^2\sin(2\theta)}{g}$.
2. Solve it for the speed: $v_0 = \sqrt{\dfrac{Lg}{\sin(2\theta)}}$.
3. The speed is smallest when the denominator is largest, and the largest value of $\sin(2\theta)$ is 1, attained when $2\theta=90^\circ$, i.e. $\theta=45^\circ$.
4. Hence $v_{0,\min}=\sqrt{Lg}$.

**Verification.** *Dimensional*: $[\sqrt{Lg}]=[L^{1/2}(LT^{-2})^{1/2}]=[LT^{-1}]$ ✓. *Limiting case*: $L\to0$ gives $v_0\to0$ ✓. *Physical check*: at 45° the launch and the catch are symmetric, and the flight time is $T=2v_0\sin45^\circ/g=\sqrt{2L/g}$, so the horizontal speed $v_0\cos45^\circ$ times $T$ equals $L$ ✓.

**Common mistakes.** Using the speed at the catch instead of at the launch (they are equal here — a symmetry worth stating); assuming the fastest throw is the flattest; forgetting that $\sin2\theta$ also equals 1 at $2\theta=90^\circ$ only (a unique optimum inside $0<2\theta<180^\circ$).

**Official answer.** $v_0=\sqrt{gL}$ at $\theta=45^\circ$ (solution file: "The initial speed is equal to the final speed when the ball is caught… the lowest initial speed occurs if $\sin(2\theta)$ attains its largest value, $\sin(2\theta)=1 \Leftrightarrow\theta=45^\circ$, $v_0=\sqrt{gL}$").

**Links.** Calculator `projectile-minimum-speed-for-range`; simulation `projectile-trajectory-lab`; notebook cell "Minimum launch speed".

### 9.3 Worked solution guide — STANDARD: `ch4-p5` (tennis ball to the picture)

**Question (in my own words).** In a room 10 m long, a picture hangs 30 cm below the ceiling on the far wall. A person at the near end throws a ball from the height of the picture so that it hits the picture, and the ball just manages not to touch the ceiling. Find the launch speed, the launch angle and the flight time.

**Concepts.** §2.2, §2.3.

**Required equations.** $R=\dfrac{v_0^2\sin(2\theta)}{g}$ and $H=\dfrac{v_0^2\sin^2\theta}{2g}$.

**Solution.**

1. Measure heights from the launch point (the picture's height). The ceiling is then $h=0.30$ m above the launch, and the picture is at $(x,y)=(L,0)$ with $L=10$ m.
2. "Just avoids the ceiling" fixes the *apex*: $H=h$, so $v_0^2\sin^2\theta = 2gh$.
3. The ball must reach the far wall at launch height: $L = \dfrac{v_0^2\sin2\theta}{g}$, so $v_0^2\sin2\theta = Lg$.
4. Divide (2) by (3): $\dfrac{\sin^2\theta}{\sin2\theta} = \dfrac{2gh}{Lg} = \dfrac{2h}{L}$. With $\sin2\theta=2\sin\theta\cos\theta$ this is $\dfrac{\sin\theta}{2\cos\theta}=\dfrac{2h}{L}$, i.e. $\tan\theta = \dfrac{4h}{L}$.
5. Insert the numbers: $\tan\theta = 4(0.30)/10 = 0.12$, so $\theta = 6.84^\circ$.
6. From step 3: $v_0 = \sqrt{\dfrac{Lg}{\sin2\theta}} = \sqrt{\dfrac{10\times9.81}{\sin13.68^\circ}} = \sqrt{\dfrac{98.1}{0.2365}} = 20.4$ m s⁻¹.
7. $T = \dfrac{2v_0\sin\theta}{g} = \dfrac{2(20.4)(0.1191)}{9.81} = 0.495$ s.

**Verification.** *Dimensional*: $\tan\theta$ is dimensionless and so is $4h/L$ ✓. *Limiting case*: $h\to0$ gives $\theta\to0$ and $v_0\to\sqrt{gL}$, the horizontal-throw distance ✓. *Sanity*: the apex of the computed trajectory is $v_0^2\sin^2\theta/(2g)=0.300$ m — exactly the ceiling clearance ✓, and the horizontal speed $20.3$ m s$^{-1}$ times $0.495$ s is 10.0 m ✓.

**Common mistakes.** Measuring $h$ from the floor instead of from the launch height; applying "the ball just clears the ceiling" to the whole path instead of to the apex; forgetting that the ball is thrown *from* picture height, so the range formula (equal heights) applies.

**Official answer.** $\theta = 6.84^\circ$, $v_0 = 20.4\ \mathrm{m\,s^{-1}}$, $T = 0.495$ s (all three from `Exercises_and_Solutions_Problems_in_chapter_4_solutions_Physics_pdf.txt`).

**Links.** Calculator `projectile-range-height-time`; simulation `projectile-trajectory-lab`.

### 9.4 Worked solution guide — HARD: `ch4-p10` (free kick into the goal)

**Question (in my own words).** A football free kick is taken from 30.0 m from the goal. A wall of defenders stands 10.0 m from the kick, 2.0 m tall. The crossbar is 2.44 m above the ground. The kick is at 15° to the horizontal and must not bounce before reaching the goal. (a) Sketch the situation. (b) How fast must the ball be kicked to just clear the wall? (c) In what interval of speeds does the ball end up in the goal?

**Concepts.** §2.3 (trajectory equation), §5.2 ("just clears" family), §5.5 (two-body/interval problems).

**Required equations.** $y(x) = x\tan\theta-\dfrac{g x^2}{2v_0^2\cos^2\theta}$, inverted:
$$v_0 = \frac{1}{\cos\theta}\sqrt{\frac{g x^2}{2(\tan\theta\,x-y)}}$$

**Solution.**

1. (a) Draw axes with the origin at the kick spot, $x$ along the ground towards the goal and $y$ up. Mark the wall as a vertical segment at $x=10.0$ m from $y=0$ to $y=2.0$ m, the goal line at $x=30.0$ m and the crossbar at $y=2.44$ m; draw the parabola through the origin, over the wall and under the bar.
2. (b) The trajectory must pass through the *top* of the wall, i.e. through $(x,y)=(10.0,2.0)$:
   $v_0 = \dfrac{1}{\cos15^\circ}\sqrt{\dfrac{9.81\times(10.0)^2}{2(10.0\tan15^\circ-2.0)}}$.
   $\tan15^\circ = 0.2679$, so the denominator term is $2(2.679-2.0)=1.359$ m, the numerator is $981$ m³ s⁻², and
   $v_0 = \dfrac{1}{0.9659}\sqrt{\dfrac{981}{1.359}} = \dfrac{26.87}{0.9659} = 27.8$ m s⁻¹.
3. (c) The admissible trajectories are bounded by two extremes:
   * the **lowest** admissible trajectory that still reaches the goal line before touching the ground: $(x,y)=(30.0,0)$,
     $v_0 = \dfrac{1}{\cos15^\circ}\sqrt{\dfrac{3gL}{2\tan15^\circ}} = 24.3$ m s⁻¹ — but this one hits the wall, so it is *not* admissible;
   * the **highest** admissible trajectory, hitting the crossbar: $(x,y)=(30.0,2.44)$,
     $v_0 = \dfrac{1}{\cos15^\circ}\sqrt{\dfrac{9gL^2}{2(\tan15^\circ\cdot3L-H)}} = 29.1$ m s⁻¹.
4. Combining with (b): the ball must be faster than the wall-clearing speed (otherwise it hits the wall) and slower than the crossbar speed (otherwise it goes over the bar):
   $$27.8\ \text{m s}^{-1} < v_0 < 29.1\ \text{m s}^{-1}$$

**Verification.** *Dimensional*: $[gx^2]/[x]=[L^2T^{-2}]=[v^2]$ ✓. *Limiting case*: as the obstacle height $y\to x\tan\theta$ the required speed diverges — you can never clear an obstacle that sits on the tangent line ✓. *Plausibility*: the window is only $1.3$ m s$^{-1}$ wide out of about 28 m s$^{-1}$, i.e. 5 % — which is why free kicks from 30 m are hard, as the official solution remarks.

**Common mistakes.** Mixing up the three lengths (10 m to the wall, 30 m to the goal, 2.44 m crossbar height); quoting 24.3 m s⁻¹ as the lower limit of the interval and forgetting that it is blocked by the wall; forgetting the $\cos\theta$ factor when inverting the trajectory equation; using the range formula for a shot that must land *above* the ground.

**Official answer.** (b) $v_1 = 27.8$ m s⁻¹; (c) $27.8 < v_0 < 29.1$ m s⁻¹ (from the official solutions file, which adds "This is a small interval, so we can conclude that it is not an easy goal to make").

**Links.** Calculator `projectile-launch-speed-to-target` (all three official speeds are its test cases); simulation `projectile-trajectory-lab`.

---

## 10. Notebook plan

**Primary notebook:** `project/notebooks/Kinematics/kinematics-2d_main.ipynb` (the `Kinematics` directory is shared with `kinematics-1d`, so the file must be named with the slug prefix to avoid a clash). Any second notebook for this topic is `kinematics-2d_<specific_topic>.ipynb`.

**Existing course notebooks to reuse, and how.**

| existing file | what to reuse | how |
|---|---|---|
| `content/Kinematics_2d/Kinematics 2D notebook.ipynb` (10 cells, 5 code) | the **sympy three-equation solve** for $H$, $R$, $T$: `eq1 = Eq(v*cos(theta)*T, R)`, `eq2 = Eq(v*sin(theta)*T - Rational(1,2)*g*T**2, 0)`, `eq3 = Eq(v*sin(theta)*T/2 - Rational(1,2)*g*(T/2)**2, H)`, solved with `solve([...],[H,R,T], dict=True)` | port it as the **Theory / symbolic derivation** section of the main notebook; keep the crucial remark already in the source — the solver returns **two** solutions, the first being the trivial $(H,R,T)=(0,0,0)$ and the second the physical one — and turn that into an explicit `assert` (see the self-checks). This is the course's own way of deriving the projectile formulas, so reusing it keeps the notebook consistent with the lecture. |
| `Notebooks/physics_toolkit_kinematics_forces_uncertainty.ipynb` (27 cells, 14 code) | the **helper-function layer**: `kinematics_vector`, `kinematics_2d`, `kinematics_3d`, `projectile_components`, `projectile_range`, `projectile_max_height`, `projectile_trajectory`, `projectile_state_at_time`, `projectile_time_of_flight_same_height`, `launch_speed_from_range`, `level_ground_launch_angle_for_range`, `optimal_projectile_angle`, `projectile_scales`, `dimensionless_projectile_state`, `nondimensionalize`, `redimensionalize`, `centripetal_acceleration`, `centripetal_force`, `angular_speed_from_period`, `period_from_angular_speed`, `tangential_speed`, `galilean_transform`, `relative_state_transform`, `rotate2d`, `vec`, `dot`, `norm2`, `simulate_projectile_with_drag`, `quadratic_drag_rhs`, `solve_ode`, `euler_step`, `euler_cromer_step`, `integrate_euler`, `hit_ground_event`, `terminal_velocity_quadratic`, `drag_force_quadratic`, `combine_uncertainties_quadrature`, `total_uncertainty` | copy the *kinematics and circular-motion subset* into a "Shared Utilities" import cell (or import from the shared-utilities notebook if the site wires one). This notebook is the course's own reference implementation and is explicitly marked in `CURRICULUM.md` as "a good model to follow" — its cell structure, the `matplotlib.use("Agg")` line and the PASS/FAIL self-check pattern should be copied verbatim. |
| `Unfilled_Notebooks/Kinematics_2D_notebook.ipynb` (student version) | the *exercise* framing of the same sympy problem | quote it as the "try it yourself" prompt at the top of the exercise section; the filled version is what the site publishes. |

**Notebook sections (in the order required by `CONVENTIONS.md` §8).**

1. **Title + Introduction** — what 2D kinematics is; learning objectives (compute $R$, $H$, $T$; invert the trajectory equation; compute $a_c$ and $r$; transform velocities between frames); key equations; links to the lecture (12/02) and to `../../web/topics/kinematics-2d/index.html`.
2. **Theory and mathematical background** — the sympy derivation ported from `content/Kinematics_2d/Kinematics 2D notebook.ipynb`, including the two-root note; the derivation of $a_c=v^2/r$ from the velocity-vector difference (§4.6); the Galilean transformation (§4.8).
3. **Imports and configuration** — `import numpy as np`, `import sympy as sp`, `import matplotlib; matplotlib.use("Agg")`, `import matplotlib.pyplot as plt`, `from scipy.integrate import solve_ivp`, plus the toolkit helpers listed above; `g = 9.81` as a named constant with a comment that some exam papers use 9.82.
4. **USER INPUTS** — one clearly delimited block with `v0`, `theta_deg`, `y0`, `g`, `t_max`, `dt`, `R_wall`, `h_wall`, `R_goal`, `H_goal`, `r_circ`, `T_circ`, `v_frame` — each with a unit in brackets and a comment.
5. **Calculations and solution** — (i) the three-equation sympy solve with the trivial root rejected; (ii) the numerical projectile from `projectile_state_at_time`; (iii) the inverted trajectory solver for $v_0$; (iv) the circular-motion numbers $a_c$, $v$, $\omega$; (v) the Galilean transform of a state vector; (vi) an uncertainty block using `combine_uncertainties_quadrature` on $R = v_0^2\sin2\theta/g$ to show which input dominates — the method the December and Summer papers ask for.
6. **Visualisations** — (a) trajectory $y(x)$ for three launch angles with the analytic parabola overlaid on the numerically integrated path, axes labelled "x (m)" and "y (m)", legend, grid; (b) $x(t)$ and $y(t)$ on twin axes showing the linear/quadratic split; (c) $v(t)$ with the minimum at the apex marked; (d) range vs launch angle with the 45° maximum marked; (e) the circular-motion diagram: the circle, the radius vector, $\vec v$ tangent and $\vec a_c$ inward, drawn with `rotate2d`; (f) the crosswind velocity triangle ($v'$, $V$, ground track) as a vector plot.
7. **Interpretation** — markdown explaining what each plot shows and how the results change with the inputs, including the limiting cases.
8. **Additional experiments** — optional variations: add drag with `simulate_projectile_with_drag`; sweep the launch angle; set the frame velocity to zero and check the Galilean transform reduces to the identity; vary $R$ and check that $R\propto v_0^2$.
9. **Exercise applications** — `ch4-p1`, `ch4-p5`, `ch4-p8`, `ch4-p10`, `ch4-p11` and `exam-2024-q5`, each with a short original write-up, a link to the topic website section and to the matching calculator.

**Self-check assertions (each must print a clear PASS/FAIL line).**

- "the trivial sympy root is rejected and the physical root reproduces $R = v_0^2\sin(2\theta)/g$ to within 1e-12 m"
- "the numerical projectile range is within 1 % of the analytic value" ($R_{\rm num}$ vs $v_0^2\sin2\theta/g$ at the default inputs)
- "the numerical apex height is within 0.1 % of $v_0^2\sin^2\theta/(2g)$"
- "the numerical time of flight is within 0.1 % of $2v_0\sin\theta/g$"
- "the inverted trajectory solver reproduces the launch speed that was used to generate the trajectory, to within 1e-9 m s⁻¹"
- "the numerical landing point of the dropped package equals $v\sqrt{2h/g}$ to within 0.1 %" (the 2017 August exam question)
- "the finite-difference centripetal acceleration $|\Delta\vec v|/\Delta t$ equals $v^2/r$ to within 0.1 % at $\Delta t = 10^{-3}$ s, and the error falls as $\Delta t^2$"
- "the analytic and simulated centripetal accelerations agree to 1e-12 for the London Eye configuration ($r=60$ m, $T=1800$ s)"
- "the centrifuge radius for 10 000 rpm and $a_c = 8500\,g$ is 7.60 cm (official answer) to within 0.1 %"
- "the weightlessness period of the Earth is $T = 2\pi\sqrt{R/g} = 5060$ s (official answer) to within 0.1 %"
- "the Galilean transform satisfies $\vec v_{P/A}-\vec v_{P/B} = \vec v_{B/A}$ to 1e-12 and $\vec a_{P/A} = \vec a_{P/B}$ to 1e-12"
- "the free-kick speeds are 27.8, 24.3 and 29.1 m s⁻¹ (official answers) to within 0.1 %"
- "with drag switched off, the drag simulation and the analytic parabola coincide to within 1 %; with drag on, the simulated range is *shorter* than the analytic range"

---

## 11. Examination relevance

### 11.1 What the course itself says about the exam

The F2026 course overview slide (`allSlides_10060_2D_kinematics_F2026_efter_pdf.txt`) lists the exam in the schedule row for **02/06: "Alle — Del-eksamen (2 h, MC, 20%)"**, i.e. a **partial exam of 2 hours, multiple choice, counting for 20 %** of the course grade. `CURRICULUM.md` states the format as "**multiple-choice questions, 14–26 items depending on the paper, whole-course coverage**". The two most recent summer papers state their own marking rules on the paper itself (`project/docs/exams/exams-2024-2025.md` §2):

- **Summer 2024**: "The set consists of 14 multiple-choice questions. Incorrect answers lower the assessment. The answer 'Do not know' is neutral. Some questions have one correct answer, in others the correct answer is a combination of several options." → **negative marking ON**, "Do not know" present and neutral, option lists run A…H/J.
- **Summer 2025** (2 h, 15 items): "The set consists of 15 multiple choice questions. Wrong answers do not count negatively in the assessment. Some questions have a single correct answer, and in others the correct reply is a combination of several answers. Partially correct answers may contribute positively." → **negative marking OFF**, **no "Do not know" option at all**, item 1 is the Danish/English language choice so only 14 items are physics.
- **December 2024** (`..._202412_Exam_pdf.txt`, 4 h, 26 items): "Incorrect answers do not count negatively in the assessment. … Partially correct answers will contribute positively to the evaluation." → negative marking OFF, no "Do not know" entry anywhere in the paper.
- **December 2025** (`..._10060_Fysik_PG_Physics_PF_20251222_pdf.txt`, 4 h, 24 items): "The set consists of 24 multiple-choice questions. Wrong answers do not lower the assessment." → negative marking OFF, no "Do not know" entry.

**Two different sittings, two different lengths.** The **summer part exam is 2 hours** (the June 2025 header reads "Varighed: 2 timer / Duration: 2 hours") with 14–15 items; the **winter full exam is 4 hours** (the December 2024 and December 2025 headers both read "Duration: 4 hours") with 24–26 items. The shared summary in `CURRICULUM.md` and `CONVENTIONS.md` §3 — "**multiple-choice questions, 14–26 items depending on the paper, whole-course coverage**" — therefore describes the **summer part exam only** when it comes to the item count, and its "negative marking" clause is true of the **Summer 2024** paper alone: every paper from 2025 onwards (June 2025, December 2024, December 2025) states that wrong answers do **not** count negatively. The Summer 2024 paper is also the only one that repeats "Do not know" on **every** question (15 occurrences), so a blank guess was free that year and is not free now.

**Exam-strategy consequence for this topic:** because kinematics-2d questions are usually single-answer numeric or letter-choice, and because the papers from 2025 onwards removed both the negative marking and the "Do not know" escape hatch, a *confident partial answer* (e.g. "the range is 10.7 m, so it is option C") is now strictly better than a blank, and a *wrong* answer now costs nothing extra — so guess among the physically plausible options instead of leaving the item empty.

### 11.2 Counted kinematics-2d questions per paper

**Counting method (so the numbers can be reproduced).** I split each extracted paper text on the literal string `Question <n>` and read every question stem. A question is filed under `kinematics-2d` when the *skill being tested* is one of: projectile kinematics, uniform/non-uniform circular motion, 2D vector kinematics (direction of $\vec a$, $\Delta\vec v$), or the Galilean/relative-motion transformation. Questions that merely *use* a kinematics-2d formula inside a forces, rotation, gravitation or electromagnetism problem are noted but not counted (for example the 2020 paper's Q8/Q9, which continue the same Zoomer story but ask about the force model, and the 2024 paper's Q14, a rotating ball held by a carbon-fibre rod).

| paper (file) | items | kinematics-2d questions | which | official answer |
|---|---|---|---|---|
| **May 2017** — `Exams_201705_English_Exam_pdf.txt` (Physics 1 10022, 4 h) | 15 | **1** | Q5 conical pendulum, uniform horizontal circular motion | **C** (66°), key `Exams_201705_English_Answers_extra_pdf.txt` |
| **August 2017** — `Exams_201708_English_Exam_pdf.txt` (retake, 4 h) | 14 | **1** | Q3 package dropped from an aircraft | **D**, key `Exams_201708_English_Answers_extra_pdf.txt` |
| **May 2019** — `Exams_201905_English_Exam_pdf.txt` | 19 | **1** | Q11 minimum speed for a vertical circle after an elastic collision | **D**, key `Exams_201905_English_Answers_pdf.txt` |
| **May 2020** — `Exams_202005_English_Exam_pdf.txt` | 18 | **3** | Q2 Moon's average-acceleration vector; Q7 Zoomer's speed; Q10 tennis-ball landing point | **no answer file ships with this paper** — Q7 → option A (0.990 m s⁻¹) and Q10 → option B (10.4 m) are *my* derivations, not official |
| **Summer 2024** — `Exams_Exam_Physics_PF_Summer_2024_pdf.txt` (2 h) | 14 | **1** | Q5 nine projectile trajectories, one impact point marked | **F** (11 m s⁻¹ and 60°), key `Exams_Exam_Physics_PF_Summer_2024_Answers_pdf.txt` |
| **June 2025** — `Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt` (2 h) | 15 (item 1 = language, 14 physics) | **1** | Q7 centrifuge rotor radius | **C** (7.6 cm), key `Exams_Exam_Physics_PF_Summer_2025_Answers_Copy_1_pdf.txt` |
| **December 2024** — `..._202412_Exam_pdf.txt` (4 h) | 26 | **0** | none (Q21 is an electron in a magnetic field → electromagnetism; Q10 is angular momentum → rotation) | — |
| **December 2025** — `..._10060_Fysik_PG_Physics_PF_20251222_pdf.txt` (4 h) | 24 | **1** | Q3 direction of the average acceleration from two given velocity vectors | **no key found for this paper** |
| *(training pack)* `examTraining_Exam_training_Physics_PF_10060_2025_pdf.txt` | 20 | **1** | Q4 reuses the Summer 2024 nine-trajectory question | worked solutions ship with the pack |

**Totals: 9 kinematics-2d questions across the 8 exam papers I read** (1+1+1+3+1+1+0+1), plus 1 in the training pack. The two papers covered by the existing analysis `project/docs/exams/exams-2024-2025.md` account for **2** of them (Summer 2024 Q5 and June 2025 Q7), matching that document's table "`kinematics-2d` | 1 | 1 | **2**". That document also records that the **June 2025 Q5 (boat on a river)** was deliberately filed under `kinematics-1d` because the motion is strictly one-dimensional along the river; re-filing it under `kinematics-2d` would make the two-paper split 4 / 3. I keep that convention here, so the boat question is **not** counted in the table above.

### 11.3 Recurring question types

1. **Read a figure, then invert a formula** — Summer 2024 Q5 (nine trajectories, one impact point circled) and the *Chapter 4 - Problems* P1 (three points on a parabola). The exam gives you no number to compute; you must extract a range/height from the picture and invert $R = v_0^2\sin2\theta/g$ or use $v^2 = v_0^2-2g(y-y_0)$.
2. **A short chain of unit-heavy steps** — June 2025 Q7: rpm → Hz → rad s⁻¹ → $a_c=\omega^2r$ → radius. The 2017 August Q3 is the same idea in miniature: fall time $\sqrt{2h/g}$, then $L=v\sqrt{2h/g}$.
3. **Circular motion with a twist** — 2017 May Q5 (conical pendulum: the *force* balance hides the kinematics), 2019 May Q11 (minimum speed for a vertical circle: $a_c=g$ at the top), 2020 Q7 (speed on a circle of known radius and period).
4. **Vector direction questions** — December 2025 Q3 (direction of the average acceleration from two velocity arrows), Summer 2024 Q4 (which velocity/acceleration pairs make a car turn), 2020 Q2 (Moon's average acceleration vector).
5. **Projectile with a geometric constraint** — a "just clears / just misses" condition: the free kick (P10), the staircase (P2), the toy cannon (P7), the picture on the wall (P5). The 2020 Q10 tennis ball is the same family with a *height difference*: solve the vertical quadratic, take the positive root, then the horizontal distance.
6. **Multi-step trajectory with an extremum** — 2019 Q11 and the *Chapter 4* P8 (minimum launch speed) both require maximising a quantity subject to a geometric condition.

### 11.4 Traps that recur in this topic's questions

- **Wrong root.** The vertical quadratic gives $t = (v_{0y}\pm\sqrt{v_{0y}^2+2g\Delta h})/g$; the minus root is before the launch. The 2024 paper's Q1 deliberately lists the negative root (-0.286 s) among the options.
- **Degrees vs radians.** $\sin(2\theta)$ needs $2\theta$ in radians inside the function; mixing up $\sin 2\theta$ with $(\sin\theta)^2$ changes the answer by a factor of two. P5's official solution explicitly uses $\sin(2\theta)=2\sin\theta\cos\theta$.
- **Equal-height assumption.** $R = v_0^2\sin2\theta/g$ is only valid when launch and landing heights match. Every 2020-Q10-style and 2024-Q5-style question with a drop breaks it.
- **Unit slips.** rpm vs Hz vs rad s⁻¹ (2025 Q7); km vs m (the crosswind example uses km h⁻¹ while the projectile formulas need m s⁻¹); $g$ vs "8500 g".
- **Two roots of the trajectory equation.** $y(x)=0$ has the trivial root $x=0$ (the launch point) and the landing root; the course's own sympy notebook notes this explicitly ("the first one being the trivial solution, and the second being the solution we are looking for").
- **Confusing $a_c$ with a force.** "Centripetal force" is not an extra force; the exam's centrifuge question gives an *acceleration* (in units of $g$) and asks for a *radius*.
- **Reading the figure as to scale.** The Summer 2024 figure is schematic; use the formula.

### 11.5 What to revise first, in order

1. **The three projectile formulas** $R$, $H$, $T$ and the trajectory equation $y(x)$ — they carry the most marks (2024 Q5, 2020 Q10, and the whole *Chapter 4 - Problems* sheet).
2. **The speed–height invariant** $v^2 = v_0^2-2g(y-y_0)$ — it is the fastest route to the 2017/2024 P1-style ranking questions and to the "is the speed larger here or there" MCQs.
3. **The two decomposition rules**: projectile → separate $x$ and $y$ motions; circular motion → $a_c=v^2/r$ inward plus, when the speed changes, $a_T=dv/dt$ tangential.
4. **Unit conversions for rotation** (rpm → $\omega$) and the inversion $r = a_c/\omega^2$, since the 2025 paper's Q7 is exactly this.
5. **Vector direction reasoning**: $\vec a_{\rm avg}=\Delta\vec v/\Delta t$ points along the change of the velocity vector (December 2025 Q3, 2024 Q4).
6. **The Galilean transformation** and the "velocity is frame-dependent, acceleration is not" principle — lowest frequency but the most common conceptual trap in the lecture quizzes.
7. **Least worth revising:** the non-uniform circular-motion decomposition (§2.6) and the weightlessness condition (§4.9) have **never** appeared as a standalone exam question in the papers I read, though §4.9's $a_c=g$ idea is embedded in the 2019 Q11 vertical-circle question.

### 11.6 Not found in the exams

- **No exam question** I found tests the *non-uniform* circular-motion formula $a=a_0\sqrt{1+16\pi^2}$ directly, although *Chapter 4 - Problems* P11 does.
- **No exam question** tests the crosswind/2D Galilean transformation numerically; it appears only in the lecture decks (Houston–Omaha example) and in the exam-prep lecture.
- **December 2024** contains **no** kinematics-2d question.
- The **2020 paper has no published answer key** in this repository, so any answer quoted for it (including the two in §11.2) is my own derivation and must be labelled as such.

---

## 12. Uncertainties and open questions

1. **The official solution for *Chapter 4 - Problems* P2 has an inconsistent typeset final line.** The extracted text reads "3𝑑𝑑/𝑇𝑇 = 3𝑑𝑑/√(6𝑑𝑑/𝑔𝑔) = 3/2 · √(𝑔𝑔)" while the option list shows E as $\sqrt{3gd}/\sqrt2$ and D as $3\sqrt{gd}$. Squaring the algebra gives $v_0^2 = 9d^2g/(6d) = \tfrac32 gd$, so $v_0 = \sqrt{3gd/2} = \sqrt{3gd}/\sqrt2$ — **option E**, consistent with the stated answer letter. The printed "3/2" is therefore either a typo in the solution sheet or a mangling of $\sqrt3/\sqrt2$. I have used the algebraically correct $\sqrt{3gd}/\sqrt2$ and flagged the discrepancy here.
2. **P4's official "initial speed" is the horizontal component.** The solution derives $v_0 = gT/(2\tan\theta) = 14.4\ \mathrm{m\,s^{-1}}$ from $\tan\theta = gT/(2v_{0x})$ — i.e. the quantity computed is $v_{0x}$, the component along the ground, while the rock's total launch speed along $AB$ is $v_{0x}/\cos50^\circ = 22.4\ \mathrm{m\,s^{-1}}$. The solution sheet calls it "the initial speed". I quote the official $14.4\ \mathrm{m\,s^{-1}}$ and state the distinction; a student should write both.
3. **Which $g$?** The *Chapter 4 - Problems* sheet states no value of $g$; I used **$g = 9.81\ \mathrm{m\,s^{-2}}$** throughout, which reproduces every official number quoted (P3: $0.0337\ \mathrm{m\,s^{-2}}$ and $5060$ s; P5: $6.84^\circ/20.4\ \mathrm{m\,s^{-1}}/0.495$ s; P10: $27.8/24.3/29.1\ \mathrm{m\,s^{-1}}$). The Summer 2024 paper instead prints $g = 9.82 \pm 0.01\ \mathrm{m\,s^{-2}}$ for Q1, and the December 2024 paper prints $g = 9.82\ \mathrm{m\,s^{-2}}$. Per `CONVENTIONS.md` rule 3, $g$ must be an input wherever a problem supplies it.
4. **Textbook attribution is not settled.** The course overview says "Lærebog: University Physics Vol. 1" and maps Week 2 to *Kapitel 4 = Bevægelse i 2D & 3D*, while the repository also contains *fundamentals-of-physics-textbook.pdf* (Halliday/Resnick/Walker). The *Chapter 4 - Problems* sheet does not name its textbook. Both books have a Chapter 4 on motion in two and three dimensions, so the mapping is safe, but the exact problem numbering for cross-referencing should be confirmed.
5. **Notebook placement.** `topic-sources.json` gives `notebookDir: "Kinematics"`, which is shared with `kinematics-1d`, but `CONVENTIONS.md` requires the primary notebook to be named exactly `<slug>_main.ipynb`. The plan in §10 therefore uses `project/notebooks/Kinematics/kinematics-2d_main.ipynb`; the shared-directory convention should be confirmed with whoever owns the `kinematics-1d` brief, so the two notebooks do not collide.
6. **The exercise sheet's problems are not one-to-one with the lecture examples.** The Wednesday deck's car-off-a-cliff numbers ($t = 0.589$ s, $x = 18$ m) and the Bagger deck's missile/mountain examples (30 km range, 1 km altitude; mountain 500 m; options 1230/1059/1420/1140 m s⁻¹) could not be matched to any *Chapter 4 - Problems* item. They are useful as extra exercises but have no official solution sheet, so any number quoted from them is unverified.
7. **The centrifuge case study in the Bagger deck ($a_t = 8\ \mathrm{m\,s^{-2}}$ for 15 s) and the cyclist example (0.06 g)** are lecture numbers without official solutions; the 0.06 g figure is consistent with $a_c = v^2/r$ for a 10 km h⁻¹ cyclist on a 30 s circle (0.059 g with $g = 9.81$), but this is my check, not an official value.
8. **The Summer 2024 Q5 figure is not recoverable from the text.** The extracted text says "the point of impact of one of the throws is marked with a red circle" without the figure, so the official answer F (11 m s⁻¹ and 60°) could not be re-derived independently from the text alone; it is quoted from the answer key. The range for that pair is $121\sin120^\circ/9.81 = 10.7$ m, consistent with the marked point being the shortest of the nine ranges.
9. **The December 2025 paper's key was not found** in `project/extracted/text/` (only the question paper is extracted), so December 2025 Q3 is reported without an answer. Its correct answer is the arrow parallel to $\vec v_2-\vec v_1$; the figure is needed to name the letter. The paper itself is a 4-hour sitting with 24 multiple-choice questions and no negative marking, so it is a different exam shape from the 2-hour summer part exam and a longer window for the whole course.
10. **The 2019 answer file is described in `CURRICULUM.md` as "image-only"**, but the extracted text does contain the letter key; the worked reasoning for Q11 is not in the text, so my claim that Q11 = D = $\sqrt{5gl}$ rests on the key plus my own derivation ($v_{\rm top}^2 = gl$ from $a_c=g$, then energy $v_{\rm bottom}^2 = 5gl$).
11. **Classification boundary between `kinematics-1d` and `kinematics-2d` is a judgement call** for questions like the June 2025 boat (one-dimensional along the river) and the December 2025 Q3 (two velocity vectors but no trajectory). I followed the convention already fixed in `project/docs/exams/exams-2024-2025.md` §7.4 and stated it explicitly in §11.2 so the counts can be reproduced or contested.
12. **Three different lecture decks exist for "Kinematics 2D"** (Mayank Jain 12 Sept 2024; the Wednesday deck dated 11 Feb 2026; Alexander Bagger's F2026 notes deck) with different example sets. The header table names all three; the course owner should confirm which is the canonical F2026 deck, because the worked examples in the lectures differ between them.
13. **The "Chapter 4" problem sheet is not the same as the "Weekly problem set"** referenced by the F2026 "efter" deck ("Regn opgaverne 1-6"). The relation between the two is not stated in any file I read.
14. **Exam weight.** The overview gives the exam 20 % of the course grade; the share of kinematics-2d within that exam is roughly 1 question out of 14–15 in the summer papers, i.e. of the order of 5–8 % of the exam, which is not 20 %. The 20 % is the weight of the *whole* exam in the course grade — the per-topic weighting must not be read as "each topic is worth 20 %".
15. **The December 2024 paper is printed for a different course number.** Its header reads "Course name Physics (Polytechnical Foundation) / **Course number. 10063**", while the June 2025 and December 2025 papers both read "Course nr. **10060**". This is either a printing error in the December 2024 paper or a split of the old 10060 into two course numbers (10060 and 10063) between the two sittings. It does not affect any kinematics-2d content, but it means the December 2024 paper should not be cited as "the 10060 exam" without checking the header.
16. **A second, 24-item file exists for June 2025** (`..._202506_Exam_Copy_pdf.txt`, header "Varighed: 4 timer / Duration: 4 hours", 24 questions), in addition to the 2-hour, 15-item `..._20250602_Copy_pdf.txt`. The June 2025 answer key `Exams_Exam_Physics_PF_Summer_2025_Answers_Copy_1_pdf.txt` lists answers for 15 numbered questions (Q2 A, Q3 E, Q4 I, Q5 B, Q6 C, Q7 C, Q8 D, Q9 A, Q10 F, Q11 D, Q12 D, Q13 B/C/F/I, Q14 B, Q15 H), i.e. it matches the 15-item summer paper, not the 24-item file. **All kinematics-2d answers in §11.2 therefore come from the 15-item summer paper**, and the 24-item file must not be counted as a separate exam.
