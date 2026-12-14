# Gravitation - Topic Brief

| Field | Value |
|---|---|
| **Slug** | `gravitation` |
| **Title** | Gravitation |
| **Notebook directory** | `Gravitation` |
| **Website directory** | `project/web/topics/gravitation/` |
| **Priority** | MEDIUM |
| **Lectures** | **Lecture 6 — *Gravitation***, Tuesday 06/10-2026, DTU, Physics (PF) — `Slides/Lecture6_Gravity_10060.pdf` (deck footer "Tuesday 06/10-2026", DTU, Physics (PF)); covers Newton → potential energy → Kepler → Einstein. **Autumn lecture, week 6** — "Uge 6 \| Gravitation", lecturer **Alexander Simon Thrysøe** (DTU), deck id `E26 06`, `allSlides/E26__06__gravitation__10060__alec.pdf`. **Problem class, Chapter 13 "Gravity"**, 07 October 2026, DTU Energy — `allSlides/20261007_Chapter_13_upload.pdf`. **Danish note 6 of 12**, "Gravitation – 6: Newton, energi og kredsløb", Efterår 2026 — `allSlides/noter-06-gravitation - Copy.html`. |
| **Textbook chapters** | **OpenStax, *University Physics* Vol. 1, Chapter 13 "Gravitation"** (§13.1–13.7). This is the course's declared pensum for the topic: the Danish note states *"Pensum er OpenStax University Physics vol. 1, kapitel 13, og eksamen forudsætter, at man har læst det: spørgsmålene kan handle om alt i kapitlet, også det, der ikke står her."* The weekly problem set cites "Problem 13.6" and "Opg 13.29", i.e. exercises from this same chapter. (Halliday/Resnick/Walker *Fundamentals of Physics* is the other course text; gravitation is its chapter 13 as well.) |
| **Formula-booklet chapter** | Chapter **11 "Gravitation"** in the course booklet `Formula_Booklets/Unknown-6.pdf` (`project/extracted/text/Formula_Booklets_Unknown_6_pdf.txt`, ch. 11, p. 914) and **"Gravitation (Chapter 13)"** in the OpenStax-numbered booklet `Formula_Booklets/Unknown-5.pdf` (`..._Unknown_5_pdf.txt`, p. 450). Both are reproduced in the two tables in §3. |
| **Block** | Mechanics (autumn half: thermal physics → gravitation → electromagnetism) |
| **Prerequisites** | `forces` (Newton's 2nd law, free-body diagrams, $F=ma$, centripetal force $a_c=v^2/r$), `kinematics-1d`/`kinematics-2d` (acceleration from $v$-$t$ and $x$-$t$ graphs — needed for the 201705 Q3 stone-drop), `work-and-energy` (work-energy theorem, conservative forces, $W=-\Delta U$), `potential-energy` (potential energy and zero-point conventions), `rotation` (angular momentum $L=\mathbf r\times m\mathbf v$, conservation of $L$), `uncertainties` (propagation for derived quantities) |
| **Leads to** | `energy-conservation` (gravitational binding as the archetype of a bound system), `electric-charges-fields` (Coulomb's law as the exact inverse-square analogue of Newton's gravitational law), `thermodynamics` (via work-and-energy / rotation / gravitation, per the curriculum edge list) |
| **Source files (the ones you read)** | `project/extracted/text/Slides_Lecture6_Gravity_10060_Copy_pdf.txt`; `project/extracted/text/allSlides_E26_06_gravitation_10060_alec_pdf.txt`; `project/extracted/text/allSlides_noter_06_gravitation_Copy_html.txt`; `project/extracted/text/allSlides_dex6_tyngdefeltet_Copy_html.txt`; `project/extracted/text/allSlides_20261007_Chapter_13_upload_pdf.txt`; `project/extracted/notebooks/Exercises_and_Solutions_Problems_in_Gravitation_ipynb.txt`; `project/extracted/notebooks/Exercises_and_Solutions_Solutions_in_Gravitation_ipynb.txt`; `project/extracted/notebooks/Unfilled_Notebooks_Gravitation_notebook_ipynb.txt`; `project/extracted/text/opgave-transcripts/20261007__Opgaver_fra_forelsningen-1.md`; `project/extracted/text/opgave-transcripts/20261007__Opgaver_fra_forelsningen-2.md`; `project/extracted/text/Formula_Booklets_Unknown_5_pdf.txt`; `project/extracted/text/Formula_Booklets_Unknown_6_pdf.txt`; `project/extracted/text/allSlides_E26_00_kursusoversigt_10060_alec_pdf.txt`; `project/extracted/text/Slides_Lecture_13_exam_prep_011226_pdf.txt`; exam papers `Exams_201705_English_Exam_pdf.txt` + `Exams_201705_English_Answers_extra_pdf.txt`, `Exams_202005_English_Exam_pdf.txt`, `Exams_201905_English_Exam_pdf.txt`, `Exams_201708_English_Exam_pdf.txt`, `Exams_Exam_Physics_PF_Summer_2024_pdf.txt`, `Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt`, `10060_..._202412_Exam_pdf.txt` + `10060_..._202412_Answers_pdf.txt`, `examTraining_Exam_training_Physics_PF_10060_2025_pdf.txt` + `examTraining_Exam_training_Physics_PF_10062_2025_solutions_pdf.txt`; `project/docs/opgave-transcription-notes.md` |

---

## 1. Topic identity and scope

**What the topic is.** Gravitation is the course's treatment of the inverse-square force between masses and everything that follows from it: the gravitational force law, the gravitational *field* and the distinction between mass, weight and apparent weight, gravitational potential energy with its exact and near-surface forms, escape velocity and the bound/unbound dichotomy, circular and elliptical orbits, Kepler's three laws, the tidal gradient, and the boundaries of the Newtonian description (general relativity, black holes, dark matter).

**Why it exists in the course.** Gravitation is the autumn-half bridge from the *mechanical* body of the course to the *unified-field* body. The course has already taught Newton's second law (`forces`), work and energy (`work-and-energy`), potential energy (`potential-energy`), conservation of mechanical energy (`energy-conservation`) and angular momentum (`rotation`). Gravitation is the first topic that puts all five of those into a single concrete problem — an orbit — and the first topic with a *field* concept that the later electricity and magnetism chapters will mirror. It is also the only place where the course meets $1/r^2$ scaling, which recurs verbatim in Coulomb's law.

**What the course's own lecture deck says about it.** The E26 week-6 deck states four learning objectives (Danish, translated):

1. *"Bruge Newtons gravitationslov til at beregne tyngdekraften mellem to objekter"* — use Newton's law of gravitation to compute the gravitational force between two objects.
2. *"Vurdere hvornår den eksakte og den approksimerede potentielle gravitationelle energi kan bruges og anvende potentiel energi i beregninger med energibevarelse"* — judge when the exact and the approximate gravitational potential energy may be used, and apply potential energy in energy-conservation calculations.
3. *"Regne på objekters kredsløbsfart og omløbstid"* — compute orbital speed and orbital period.
4. *"Kende til keplers love og begrænsningerne ved klassisk gravitationsteori"* — know Kepler's laws and the limitations of classical gravitation theory.

The same deck, slide by slide, works through: Newton's gravitational law as a *vector* law $\vec F_g = -G\,\frac{mM}{r^2}\,\hat r$; surface gravity $a = GM_\oplus/R_\oplus^2 = 9.81\ \mathrm{m/s^2}$; the conservativeness of gravity ($\vec F_g = -\nabla U$); the gravitational potential $U = -GMm/r$ with $U=0$ at $r=\infty$; the exact-vs-$mgh$ comparison; energy conservation $\tfrac12 mv_1^2 - GMm/r_1 = \tfrac12 mv_2^2 - GMm/r_2$; escape velocity; circular-orbit speed and period; Kepler's three laws; Einstein's theory, black holes and $R_S = 2GM/c^2$.

The spring-half deck `Lecture6_Gravity_10060.pdf` runs the same arc but ends on Einstein, and adds two exam-style discussions: the **orbital "chalk throw"** (what speed must a 3.28 g piece of chalk have, thrown tangentially at $h = 2\ \mathrm{m}$, to orbit the Earth — the answer is absurdly large, which is the pedagogical point), and **galactic orbits** (Milky Way and Andromeda, each $8\times10^{11}$ solar masses, centres $2.5$ million light years apart: $v \approx 47\ \mathrm{km/s}$, $T \approx 50\times10^9$ years). It also covers the ISS at 400 km (period $\approx 92.5$ min) and planetary slingshots / gravity assists (New Horizons at Jupiter, Voyager 1 at the outer planets, Cassini at Titan).

The Danish note *noter-06-gravitation* is explicitly **not** the pensum but a summary of it, and it adds three things the decks do not: the **interior field** of a planet ($g(r) = 4\pi G\rho r/3$ for constant density; zero inside a spherical shell), the **two-planet escape velocity** $v_{esc} = \sqrt{2G(M_1/r_1 + M_2/r_2)}$, and the **Hohmann transfer** between two circular orbits. It also supplies the course's "four typical mistakes" list (§6).

**What is NOT covered here (so the website agent does not drift).**

- **Electric, magnetic and electromagnetic fields** belong to `electric-charges-fields`, `sources-magnetic-field` etc. Gravity is used here only as the *comparison* case for Coulomb's law. Do not derive electric field lines, flux or Gauss's law in this topic.
- **General relativity is not derived.** The topic ends at the level of "Newtonian gravity is the weak-field, low-speed limit; GR adds light bending, gravitational time dilation and the Schwarzschild radius". No tensor calculus, no metric, no geodesic equations.
- **Black-hole physics is not developed.** $R_S = 2GM/c^2$ is presented as a *back-of-envelope* comparison (and the note explicitly says the classical $E=\tfrac12mv^2$ argument is not a valid derivation for light) — not as a derivation.
- **Dark matter is mentioned, not used.** The note and the Chapter-13 sheet flag the galactic rotation-curve discrepancy; there is no quantitative dark-matter calculation.
- **Precession of perihelion, the Roche limit, binary-star dynamics, launch-site latitude optimisation, and rocket mechanics** are out of scope (the Chapter-13 sheet has "Science fiction" and "Launch sites" slides, but these are discussion prompts, not examination material).
- **Two-body problems with comparable masses** ($m \approx M$) are only handled via the footnote that Kepler's third law then determines $M+m$; the full barycentric treatment is not required.
- **Tidal locking and the Moon's recession** are mentioned in one sentence in the note; they are not examinable content.
- **Numerical integration of orbits** is a *course exercise* (Problem 5 of `Problems in Gravitation.ipynb`), so it is covered — but the *general* ODE-integration method belongs to `equations-of-motion`; here it is used only with the gravitational force law.

**Notation used throughout.** $m$ test mass, $M$ central mass, $M_\oplus = 5.97\times10^{24}\ \mathrm{kg}$, $R_\oplus = 6.37\times10^6\ \mathrm{m}$ (6370 km), $\mu = GM_\oplus = 3.982\times10^{14}\ \mathrm{m^3/s^2}$, $G = 6.67\times10^{-11}\ \mathrm{N\,m^2/kg^2}$, $r$ distance **from the centre** of the central mass, $h$ altitude above the surface ($r = R+h$), $g_0 = 9.81\ \mathrm{m/s^2}$ at Earth's surface unless a source states otherwise, $a$ semi-major axis (NOT acceleration — this collision of meanings is itself a source of student error), $e$ eccentricity, $L$ angular momentum, $K$ kinetic energy, $U$ gravitational potential energy, $E = K+U$ total mechanical energy.

---

## 2. Concepts

Ordered so that each concept uses only earlier ones. §2.3 is marked **(Bridge)** because the *apparent-weight* material is imported from the `forces` topic.

### 2.1 Newton's law of universal gravitation

**Principle.** Two point masses attract each other with a force directed along the line joining them, proportional to the product of the masses and inversely proportional to the square of the separation. This is the first force in physics postulated as an *action at a distance* — no contact, no medium, and the force falls to zero only at infinite separation (Lecture 6, slide 3). Newton's own formulation is in terms of *both* masses; the modern form $F = GMm/r^2$ is the same law with the near mass treated as a test particle in the field of a much heavier, spherically symmetric central mass.

**Governing equations.**

$$\vec F_{1\to2} = -G\,\frac{m_1 m_2}{r^3}\,(\vec r_2 - \vec r_1) \qquad \text{FUNDAMENTAL LAW (vector form)}$$
$$F = G\,\frac{m_1 m_2}{r^2},\qquad G = 6.67\times10^{-11}\ \mathrm{N\,m^2\,kg^{-2}} \qquad \text{FUNDAMENTAL LAW (magnitude)}$$

**Definitions.** $G$ gravitational constant, $\mathrm{N\,m^2\,kg^{-2}}$, dimension $L^3M^{-1}T^{-2}$. $m_1,m_2$ point masses, $\mathrm{kg}$, dimension $M$. $r$ separation between the two mass centres, $\mathrm{m}$, dimension $L$. $F$ magnitude of the mutual gravitational force, $\mathrm{N}$, dimension $MLT^{-2}$.

**Assumptions and validity.** Holds exactly for **point masses** (or, by the shell theorem, for **spherically symmetric** bodies measured from the centre). For extended bodies of non-spherical shape the point-mass model is an approximation, good when $r$ is large compared with the body's size. Newton's law is an approximation valid for $v \ll c$ and weak fields; it fails near black holes and for light itself (see §2.7). It is *exact* in its Newtonian domain — no approximation enters in the $1/r^2$ form itself.

**Common misconception.** "The gravitational force between two objects is the same on both." The *forces* are indeed equal and opposite (Newton's third law), but the *accelerations* are not: $F = ma$ gives the smaller mass the larger acceleration. Also: "gravity is weak because the forces are tiny." Two 1 kg masses 1 m apart attract with $6.67\times10^{-11}\ \mathrm{N}$ — immeasurable against friction, which is exactly why Cavendish had to build a torsion balance.

**Exam note.** The Chapter-13 sheet stresses that the law must be applied to **all** sources and the forces **summed as vectors**, not as scalars — forces in opposite directions subtract, forces in the same direction add. The weekly problem set (week 20261007, page 2) is exactly this: three equal 2 kg bodies, find the resultant on body A for two different geometries (exercise **E1** in §9). The deck's own comparison shows gravity is the weakest of the four fundamental interactions, and also the only one that is always attractive.

### 2.2 The gravitational field

**Principle.** A field describes how an influence varies from place to place. The gravitational field $\vec g$ is **force per unit test mass**: the acceleration a test mass acquires when released. For a spherically symmetric central mass $M$, the field outside the body depends only on $M$ and on the distance $r$ from its *centre*, not on the mass distribution inside (shell theorem). Inside a body of constant density the field grows linearly with $r$; inside an ideal spherical shell it is zero everywhere.

**Governing equations.**

$$\vec g(r) = -\frac{GM}{r^2}\,\hat r \qquad \text{DERIVED FORMULA UNDER ASSUMPTIONS (spherical symmetry, } r\ge R)$$
$$g(r) = \frac{GM(r)}{r^2} \qquad \text{DERIVED FORMULA UNDER ASSUMPTIONS (interior, spherically symmetric)}$$
$$g(r) = \frac{4}{3}\pi G\rho\, r \qquad \text{DERIVED FORMULA UNDER ASSUMPTIONS (interior, constant density)}$$
$$\vec F = m\,\vec g \qquad \text{MATHEMATICAL IDENTITY (definition of the field)}$$
$$g_0 = \frac{GM_\oplus}{R_\oplus^2} = 9.81\ \mathrm{m/s^2} \qquad \text{DERIVED FORMULA UNDER ASSUMPTIONS}$$

**Definitions.** $\vec g$ gravitational field (acceleration), $\mathrm{m\,s^{-2}}$, dimension $LT^{-2}$; numerically identical in $\mathrm{N/kg}$. $M(r)$ mass enclosed within radius $r$, $\mathrm{kg}$. $\rho$ mass density, $\mathrm{kg\,m^{-3}}$, dimension $ML^{-3}$. $r$ distance from the centre, $\mathrm{m}$.

**Assumptions and validity.** The $GM/r^2$ form requires $r \ge R$ and spherical symmetry. The $4\pi G\rho r/3$ form requires constant density and applies only for $r \le R$ — it is a *model*, not true of the real Earth. $g_0 = GM_\oplus/R_\oplus^2$ uses the spherically symmetric Earth model; the real Earth is oblate and rotating, so a *scale* reading differs from $mg$ by up to ~0.3 %.

**Common misconception.** "The field is zero where the force is zero." Force on a body is zero only if the body has zero mass; the *field* is a property of space and is non-zero wherever the source mass is. Also: "gravitational field strength at 400 km is nearly zero, so astronauts are weightless." It is not: $g = g_0 R^2/r^2 = 9.81\,(6.37/6.77)^2 = 8.69\ \mathrm{m/s^2}$, about 89 % of the surface value. Weightlessness is *free fall*, not a weak field.

**Exam note.** The note's "Kontrolspørgsmål" makes this the first oral check: *"Er tyngdekraften nul inde i ISS? Nej … Vægtløsheden skyldes, at station og astronaut er i fælles frit fald."* The dex-6 interactive (`dex6-tyngdefeltet`) is built exactly on this: it displays $g = GM/r^2$, the per-unit-mass energies $K/m$, $U/m$, $E/m$ with $E/m = \tfrac12 v^2 - GM/r$, and the tidal stretching $\Delta g \approx 2GM\ell/r^3$.

### 2.3 Mass, weight and apparent weight **(Bridge)**

**Principle.** **Mass** is intrinsic and measured in kg; **weight** is the gravitational force $w = mg$, measured in N and dependent on the local $g$ and therefore on the location; **apparent weight** is the *contact force* a scale registers — the normal force $N$ between you and the floor. The Danish note's learning objective #1 is exactly this discrimination: *"Skelne mellem gravitationskraft, tyngdefelt, masse og tilsyneladende vægt."*

**Governing equations.**

$$w = mg \qquad \text{DERIVED FORMULA UNDER ASSUMPTIONS (near-surface, uniform } g)$$
$$N - mg = m a_y \;\Longrightarrow\; N = m(g + a_y) \qquad \text{DERIVED FORMULA UNDER ASSUMPTIONS (support accelerating with the body)}$$

**Definitions.** $w$ weight (gravitational force), $\mathrm{N}$. $N$ normal force / apparent weight, $\mathrm{N}$. $a_y$ vertical acceleration of the support, $\mathrm{m/s^2}$, positive upward. $g$ local field strength, $\mathrm{m/s^2}$.

**Assumptions and validity.** Valid whenever the body and its support share the same acceleration. In free fall $a_y = -g$ and $N = 0$ even though the gravitational field is not zero — this is why astronauts float: the station and the astronaut fall together.

**Common misconception.** "An astronaut has no weight because there is no gravity in space." False: the astronaut has its full weight $mg$; what it lacks is a *support force*. Also "a bathroom scale measures weight in newtons." A scale normally reports kilograms, obtained by dividing the contact force by a nominal $g$ — so it reads *apparent* weight, and a scale in a rising lift reads high.

**Exam note.** This is `forces` content that gravitation re-uses, and the exam uses it as a trap: the 201905 disc question gives "the gravitational acceleration is $g$" purely so the student can set up the static-friction condition, and the 202412 exam gives $g = 9.82\ \mathrm{m/s^2}$ as a supplied constant. The distinction between $g_0$ (surface value) and $g(r)$ (local value) is examinable: always state which one you used.

### 2.4 Gravitational potential energy

**Principle.** Gravity is conservative: the work it does between two points depends only on the endpoints, not on the path. It therefore admits a potential energy. With the zero of potential at infinite distance, the potential energy of a test mass $m$ outside a spherically symmetric mass $M$ is $U(r) = -GMm/r$ — **negative at every finite distance**, because the zero has been placed arbitrarily far away. Moving *outward* raises $U$ (it becomes less negative); moving *inward* lowers it. The work done by gravity is $W_{grav} = -\Delta U$.

**Governing equations.**

$$U(r) = -\frac{GMm}{r},\qquad U(\infty) = 0 \qquad \text{DERIVED FORMULA UNDER ASSUMPTIONS (external, }U(\infty)=0)$$
$$\Delta U = U(r_2) - U(r_1) = GMm\left(\frac{1}{r_1} - \frac{1}{r_2}\right) \qquad \text{DERIVED FORMULA UNDER ASSUMPTIONS}$$
$$\Delta U = GMm\left(\frac1R - \frac1{R+h}\right) = m g_0 h\,\frac{R}{R+h} \approx m g_0 h \qquad \text{APPROXIMATION (valid when } h \ll R)$$
$$W_{grav} = -\Delta U \qquad \text{MATHEMATICAL IDENTITY (definition of a conservative force)}$$

**Definitions.** $U$ gravitational potential energy, $\mathrm{J}$, dimension $ML^2T^{-2}$. $g_0$ surface field strength, $\mathrm{m/s^2}$. $h$ height above the surface, $\mathrm{m}$. $R$ body radius, $\mathrm{m}$.

**Assumptions and validity.** The exact form $U=-GMm/r$ requires spherical symmetry and $r \ge R$. The $mgh$ form is an approximation valid only for $h \ll R$: the exact gain is $\tfrac{R}{R+h}$ times the $mgh$ estimate. At 400 km the factor $R/(R+h) = 6.37/6.77 = 0.94$, so the exact energy increase is ~94 % of $m g_0 h$ — already a 6 % error, so **in satellite altitudes use the exact $U=-GMm/r$**, not $mgh$. For several bodies the potentials add: $U = \sum_i U_i$.

**Common misconception.** "Negative potential energy means the body has less energy than nothing." No — the sign only records the choice of zero point; with $U(\infty)=0$ every finite $r$ gives $U<0$. The related trap: "moving from $U=-20$ MJ to $U=-10$ MJ *decreases* the energy." It *increases* it by 10 MJ. Separating bodies always costs energy.

**Exam note.** Learning objective #2 of the week-6 deck is to *judge when the exact and the approximate potential energy may be used* — this is a "which formula do I use" question, and it is exactly the kind of discrimination a multiple-choice option set exploits (options differing only by a factor $R/(R+h)$ or by 6 % in the result). The note's "four typical mistakes" list includes using height instead of distance from the centre.

### 2.5 Energy, escape velocity, bound and unbound orbits

**Principle.** In a field of one fixed central mass, with no other forces doing work, the total mechanical energy $E = K + U$ is conserved. The sign of $E$ — not the speed at a particular instant — decides whether the object can ever get away. $E < 0$: gravitationally bound, it must fall back or stay in a closed orbit. $E = 0$: the marginal case, it escapes with speed tending to zero at infinity. $E > 0$: unbound. The minimum speed that still allows escape from radius $r$ is the **escape velocity** $v_{esc} = \sqrt{2GM/r}$.

**Governing equations.**

$$E = K + U = \tfrac12 m v^2 - \frac{GMm}{r} \qquad \text{DERIVED FORMULA UNDER ASSUMPTIONS (fixed central mass)}$$
$$\tfrac12 m v_1^2 - \frac{GMm}{r_1} = \tfrac12 m v_2^2 - \frac{GMm}{r_2} \qquad \text{DERIVED FORMULA UNDER ASSUMPTIONS (energy conservation)}$$
$$v_{esc}(r) = \sqrt{\frac{2GM}{r}} \qquad \text{DERIVED FORMULA UNDER ASSUMPTIONS (marginal case } E=0)$$
$$v_{esc} = \sqrt{2G\left(\frac{M_1}{r_1} + \frac{M_2}{r_2}\right)} \qquad \text{DERIVED FORMULA UNDER ASSUMPTIONS (two fixed planets)}$$
$$E<0 \;\Rightarrow\; \text{bound};\quad E = 0 \;\Rightarrow\; \text{marginal};\quad E>0 \;\Rightarrow\; \text{unbound} \qquad \text{MATHEMATICAL IDENTITY (sign classification)}$$

**Definitions.** $E$ total mechanical energy, $\mathrm{J}$. $K = \tfrac12 mv^2$, $\mathrm{J}$. $v_{esc}$ escape speed, $\mathrm{m/s}$. $r_1, r_2$ distances from the *centres* of planets 1 and 2, $\mathrm{m}$.

**Assumptions and validity.** Requires that the central mass is fixed (i.e. $m \ll M$), that no engine does work, that there is no drag, and that the trajectory does not hit the planet. Escape speed is a *speed*, not a velocity: it is only reached along the radial direction; an object launched below $v_{esc}$ in a tangential direction may still never return (it can enter a highly eccentric ellipse), so "speed" and "escape" are not the same statement. The two-planet formula assumes both planets are held fixed and the object escapes to infinity without collision.

**Common misconception.** "Escape velocity is $\sqrt{2}$ times orbital velocity — so a satellite in a circular orbit only needs 41 % more speed to leave." That is *true* ($v_{esc} = \sqrt2\, v_{circ}$, a factor 1.414), but the accompanying claim that "the satellite can simply speed up in place" is false: a tangential burn at the same point raises the *apogee* and lowers the *perigee*, producing an ellipse. To actually escape, the burn must raise the *specific orbital energy* to $E\ge0$ — a prograde burn of $\sqrt2 - 1 \approx 41$ % applied at the *perigee* of the circular orbit does it. Another trap: "the escape velocity from the surface is 11.2 km/s, so I need 11.2 km/s to leave." No — you need 11.2 km/s *at the surface with no further propulsion*; a rocket with continuous thrust does not need that speed at any point.

**Exam note.** Course exercise **E3** (escape velocity between two planets) is the direct test: even if the two gravitational forces *cancel* at the starting point, the escape velocity is **not** zero, because escaping requires climbing out of *both* potential wells. The note's own control question: *"Kræfterne fra to planeter ophæver hinanden. Er undvigelsesfarten så nul? Nej."* The Denmark deck's slide 21 makes the same point with $v_{esc} = \sqrt2\,v_{orbit}$.

### 2.6 Circular orbits and satellite motion

**Principle.** In a circular orbit the speed is constant but the **velocity direction changes continuously**, so there is an acceleration $a_c = v^2/r$ directed at the centre. The only force is gravity, and gravity already points at the centre, so there is no extra "centripetal force" to be added — the word simply names the *net inward force*. Setting $GMm/r^2 = m v^2/r$ cancels the satellite's mass entirely: orbital speed and period are properties of the *central body*, not of the satellite.

**Governing equations.**

$$\frac{GMm}{r^2} = m\frac{v^2}{r} \qquad \text{DERIVED FORMULA UNDER ASSUMPTIONS (circular orbit, }m \ll M)$$
$$v_{circ} = \sqrt{\frac{GM}{r}} = \sqrt{\frac{\mu}{r}} \qquad \text{DERIVED FORMULA UNDER ASSUMPTIONS}$$
$$T = \frac{2\pi r}{v_{circ}} = 2\pi\sqrt{\frac{r^3}{GM}} \qquad \text{DERIVED FORMULA UNDER ASSUMPTIONS}$$
$$K = \frac{GMm}{2r},\qquad U = -\frac{GMm}{r},\qquad E = -\frac{GMm}{2r} \qquad \text{DERIVED FORMULA UNDER ASSUMPTIONS}$$
$$r_{geo} = \left(\frac{GM\,T_{sid}^2}{4\pi^2}\right)^{1/3} \qquad \text{DERIVED FORMULA UNDER ASSUMPTIONS (geostationary)}$$

**Definitions.** $v_{circ}$ orbital speed, $\mathrm{m/s}$. $T$ orbital period, $\mathrm{s}$. $r$ orbital radius from the centre, $\mathrm{m}$. $a_c$ centripetal acceleration, $\mathrm{m/s^2}$.

**Assumptions and validity.** Circular orbit, no drag, no other bodies, Earth (or the central body) non-rotating for the simple period formula. The mass $m$ cancels, so the answer is independent of satellite mass — but this only holds because $m \ll M$. For a **geostationary** orbit three further conditions apply: the orbit must be **circular**, in the **equatorial plane**, and in the **same direction** as Earth's rotation, with $T$ equal to the *sidereal* day $86164\ \mathrm{s}$ (23 h 56 min), not the solar day. Geosynchronous orbits with the same period but tilted or retrograde are not geostationary.

**Common misconception.** "The satellite needs a force to keep it moving" or "gravity and a centrifugal force balance, so the satellite could coast without gravity." In an inertial frame gravity is the *only* force; it does not cancel anything — it *is* the centripetal acceleration. The rotating-frame picture with a fictitious centrifugal force is a different bookkeeping, not an extra real force. Also: "a higher orbit is faster because the satellite has more potential energy." A higher circular orbit is *slower* ($v \propto r^{-1/2}$) but has a *longer* period ($T \propto r^{3/2}$) and a *less negative* total energy ($E = -GMm/2r$ becomes less negative as $r$ grows) — so reaching a higher orbit costs energy even though the final speed is lower. That last point is the famous counter-intuitive result the deck puts on slide 24 and the note illustrates in its Figure 6.2 (two short burns, lower final speed, but higher total energy).

**Exam note.** Course exercise **E1** (ISS) is the canonical problem: read the altitude, get $r = R+h$, then $v = \sqrt{\mu/r}$ and $T = 2\pi r/v$. The official solution notebook uses $h = 413.87\ \mathrm{km}$ and gets $v = 7661.46\ \mathrm{m/s}$ and $T = 5563.47\ \mathrm{s} = 92.72\ \mathrm{min}$; the note's worked variant with $h = 427.63\ \mathrm{km}$ gives $v = 7.65\ \mathrm{km/s}$ and $T = 5580\ \mathrm{s} = 93.0\ \mathrm{min}$. A related exam-type item: given $T$ and $M$, find $r$ — the exam-training 2025 Q10 asks for the distance of a planet from its star given $m$, $T = 1039$ days and $M$ (answer **H**, $149\times10^6\ \mathrm{km}$, official solution confirmed).

### 2.7 Kepler's laws, elliptical orbits, tides and the limits of Newtonian gravity

**Principle.** For an isolated system with a very massive central body, the trajectory is a **conic section**: a circle ($e = 0$), an ellipse ($0 \le e < 1$), a parabola ($e = 1$) or a hyperbola ($e > 1$). The central mass sits at a **focus**, not at the centre. The three laws are: (1) the orbit is an ellipse with the central mass at one focus; (2) the radius vector sweeps out **equal areas in equal times** — this follows from conservation of angular momentum, because gravity is radial and exerts no torque; (3) $T^2 \propto a^3$ for orbits about the same central mass, where $a$ is the **semi-major axis** (not the instantaneous distance $r$). The speed anywhere on the ellipse follows from the vis-viva equation. Two further themes close the topic: the **tide** is produced by the *gradient* of the field, which falls off as $1/r^3$, and **Einstein's theory** identifies gravity with the curvature of space-time, of which Newtonian gravity is the weak-field, slow-motion limit.

**Governing equations.**

$$r_p = a(1-e),\qquad r_a = a(1+e),\qquad a = \frac{r_p + r_a}{2} \qquad \text{MATHEMATICAL IDENTITY (ellipse geometry)}$$
$$\frac{dA}{dt} = \frac{L}{2m} = \text{constant} \qquad \text{DERIVED FORMULA UNDER ASSUMPTIONS (Kepler II, from } L = m r v_\perp)$$
$$T^2 = \frac{4\pi^2 a^3}{GM} \qquad \text{DERIVED FORMULA UNDER ASSUMPTIONS (Kepler III, } m \ll M)$$
$$v^2 = GM\left(\frac{2}{r} - \frac{1}{a}\right) \qquad \text{DERIVED FORMULA UNDER ASSUMPTIONS (vis-viva)}$$
$$r_p v_p = r_a v_a \qquad \text{MATHEMATICAL IDENTITY (Kepler II at the apsides, tangential velocity)}$$
$$\frac{\ell}{r} = 1 + e\cos\theta,\qquad \ell = a(1-e^2) \qquad \text{DERIVED FORMULA UNDER ASSUMPTIONS (conic form)}$$
$$\Delta g \approx \frac{2GM\ell}{r^3}\qquad (\ell \ll r) \qquad \text{APPROXIMATION (tidal gradient)}$$
$$R_S = \frac{2GM}{c^2} \qquad \text{DERIVED FORMULA UNDER ASSUMPTIONS (Schwarzschild radius, } r \ll R_S\text{ invalid)}$$

**Definitions.** $a$ semi-major axis, $\mathrm{m}$ (dimension $L$) — *not* an acceleration. $e$ eccentricity, dimensionless. $r_p, r_a$ periapsis/apoapsis distances, $\mathrm{m}$ (perigee/apogee about Earth; perihelion/aphelion about the Sun). $L$ angular momentum, $\mathrm{kg\,m^2/s}$, dimension $ML^2T^{-1}$. $A$ swept area, $\mathrm{m^2}$. $v_\perp$ velocity component perpendicular to the radius vector, $\mathrm{m/s}$. $\ell$ (in $\Delta g$) radial size of the body experiencing the tide, $\mathrm{m}$; $\ell$ (in the conic form) semi-latus rectum, $\mathrm{m}$. $R_S$ Schwarzschild radius, $\mathrm{m}$. $c = 299\,792\,458\ \mathrm{m/s}$.

**Assumptions and validity.** Kepler's laws hold for an isolated two-body system with one dominant central mass; with comparable masses the third law becomes $T^2 = 4\pi^2 a^3/[G(M+m)]$. The conic form requires non-zero angular momentum; a purely radial throw is a degenerate case. The tidal-gradient approximation needs $\ell \ll r$; it is the *gradient* of $g$, not $g$ itself, that produces tides, and because the gradient falls as $1/r^3$ while the field falls as $1/r^2$, the Moon (much closer, much less massive) produces ~2.2× the tidal effect of the Sun. The Schwarzschild radius is quoted, not derived: the classical argument "set $v_{esc}=c$" is invalid because $E=\tfrac12 mv^2$ does not apply to light, although GR yields the same radius.

**Common misconception.** "Kepler's third law says $T^2 \propto r^3$." For a *circle* $r$ is the orbital radius; for an *ellipse* the law uses the **semi-major axis $a$**, which is a property of the whole orbit and does not change as the satellite moves. Also: "the speed is greatest at perihelion, so $v = \sqrt{GM/r}$ applies there." No — $v=\sqrt{GM/r}$ is the *circular* speed at radius $r$ and is **not** the local speed on an ellipse; use the vis-viva equation. The note flags exactly this: *"v = GM/r må ikke bruges som den lokale fart i denne ellipse; den gælder kun for en cirkelbane med radius r."* And: "the speed is zero at apoapsis." Only the **radial** component is zero there; the tangential component is not.

**Exam note.** The **202412 exam, Question 9** asks exactly the "where is the Earth?" question for a satellite in an elliptical orbit with position and velocity shown at six points: the answer is the point at which the velocity is tangent and the distance is the largest — i.e. the apoapsis. The official answer key gives **D**. The note's "Fem typiske fejl" list adds: using the circular speed in an ellipse, confusing negative energy with *decreasing* energy, and using $L = mrv$ when $v$ is not perpendicular to $r$ (the correct form is $L = mr v_\perp$).

---

## 3. Equation catalogue

Tags: **FL** = FUNDAMENTAL LAW · **DF** = DERIVED FORMULA UNDER ASSUMPTIONS · **AP** = APPROXIMATION · **MI** = MATHEMATICAL IDENTITY.

| Symbol | Equation | Physical meaning | SI unit | SI dimension | Validity condition | Derived in |
|---|---|---|---|---|---|---|
| $\vec F_{1\to2}$ | $-G\,\dfrac{m_1m_2}{r^3}(\vec r_2-\vec r_1)$ | gravitational force on body 1 from body 2 | $\mathrm{N}$ | $MLT^{-2}$ | point masses (FL); spherical symmetry for extended bodies | §4.1 |
| $F$ | $G\dfrac{m_1m_2}{r^2}$ | magnitude of mutual gravitational attraction | $\mathrm{N}$ | $MLT^{-2}$ | point masses (FL) | §4.1 |
| $G$ | $6.67\times10^{-11}$ | universal gravitational constant | $\mathrm{N\,m^2\,kg^{-2}}$ | $L^3M^{-1}T^{-2}$ | Newtonian gravity; measured by Cavendish | — |
| $\vec F_{\text{tot}}$ | $\sum_j \vec F_{j\to 1}$ | resultant gravitational force (superposition) | $\mathrm{N}$ | $MLT^{-2}$ | linear superposition (FL) | §4.1 |
| $\vec g(r)$ | $-\dfrac{GM}{r^2}\,\hat r$ | gravitational field of a point/spherical mass | $\mathrm{m\,s^{-2}}$ | $LT^{-2}$ | spherical symmetry, $r\ge R$ (DF) | §4.2 |
| $g(r)$ | $\dfrac{GM(r)}{r^2}$ | field from the mass enclosed within $r$ | $\mathrm{m\,s^{-2}}$ | $LT^{-2}$ | spherical symmetry (DF) | §4.2 |
| $g_{\text{inside}}$ | $\dfrac{4}{3}\pi G\rho\,r$ | field inside a uniform-density body | $\mathrm{m\,s^{-2}}$ | $LT^{-2}$ | constant $\rho$, $r\le R$ (DF) | §4.2 |
| $g_0$ | $\dfrac{GM_\oplus}{R_\oplus^2}=9.81$ | surface value of the field (course value $g=9.81$) | $\mathrm{m\,s^{-2}}$ | $LT^{-2}$ | spherical Earth, non-rotating (DF) | §4.2 |
| $\dfrac{g(r)}{g_0}$ | $\left(\dfrac{R}{r}\right)^2$ | field at radius $r$ relative to the surface | $1$ | $1$ | $r=R+h$ (DF) | §4.2 |
| $h_{1/2}$ | $R(\sqrt2-1)$ | height at which the field is half the surface value | $\mathrm{m}$ | $L$ | spherical body (DF) | §4.2 |
| $w$ | $mg$ | weight (gravitational force) | $\mathrm{N}$ | $MLT^{-2}$ | uniform $g$ over the body (DF) | §4.2 |
| $N$ | $m(g+a_y)$ | apparent weight (normal force) | $\mathrm{N}$ | $MLT^{-2}$ | body and support share $a_y$ (DF) | §4.2 |
| $U(r)$ | $-\dfrac{GMm}{r}$ | gravitational potential energy, $U(\infty)=0$ | $\mathrm{J}$ | $ML^2T^{-2}$ | spherical source, $r\ge R$ (DF) | §4.3 |
| $U(r_2)-U(r_1)$ | $GMm\left(\dfrac{1}{r_1}-\dfrac{1}{r_2}\right)$ | potential-energy change between two radii | $\mathrm{J}$ | $ML^2T^{-2}$ | as above (DF) | §4.3 |
| $W_{\text{grav}}$ | $-\Delta U$ | work done by gravity between two radii | $\mathrm{J}$ | $ML^2T^{-2}$ | conservative field (MI) | §4.3 |
| $\Delta U$ (near surface) | $m g_0 h\,\dfrac{R}{R+h}$ | exact energy gain for a height $h$ above a surface | $\mathrm{J}$ | $ML^2T^{-2}$ | spherical body (DF) | §4.4 |
| $\Delta U \approx m g_0 h$ | $m g_0 h$ | constant-$g$ approximation | $\mathrm{J}$ | $ML^2T^{-2}$ | $h\ll R$ (AP) | §4.4 |
| $\vec F_g=-\nabla U$ | $\vec F_g = -\nabla U$ | force is the negative gradient of the potential | $\mathrm{N}$ | $MLT^{-2}$ | conservative field (MI) | §4.3 |
| $E$ | $K+U=\tfrac12mv^2-\dfrac{GMm}{r}$ | total mechanical energy | $\mathrm{J}$ | $ML^2T^{-2}$ | fixed central mass, no non-conservative work (DF) | §4.5 |
| $E_1=E_2$ | $\tfrac12mv_1^2-\dfrac{GMm}{r_1}=\tfrac12mv_2^2-\dfrac{GMm}{r_2}$ | conservation of mechanical energy | $\mathrm{J}$ | $ML^2T^{-2}$ | as above (DF) | §4.5 |
| $v_{\text{esc}}(r)$ | $\sqrt{\dfrac{2GM}{r}}$ | escape speed from radius $r$ | $\mathrm{m\,s^{-1}}$ | $LT^{-1}$ | fixed source, $E=0$ marginal case (DF) | §4.5 |
| $v_{\text{esc}}$ (Earth surface) | $11.2\ \mathrm{km\,s^{-1}}$ | escape speed from Earth's surface | $\mathrm{m\,s^{-1}}$ | $LT^{-1}$ | Earth parameters (DF) | §4.5 |
| $v_{\text{esc}}$ (two planets) | $\sqrt{2G\left(\dfrac{M_1}{r_1}+\dfrac{M_2}{r_2}\right)}$ | escape speed from two fixed planets | $\mathrm{m\,s^{-1}}$ | $LT^{-1}$ | both planets fixed, no collision (DF) | §4.6 |
| $\dfrac{1}{r_{\max}}$ | $\dfrac{1}{R}-\dfrac{v_0^2}{2GM}$ | radial-throw rearrangement: $1/r_{\max}$ from launch speed | $\mathrm{m^{-1}}$ | $L^{-1}$ | purely radial throw (DF) | §4.5 |
| $v_{\text{circ}}$ | $\sqrt{\dfrac{GM}{r}}=\sqrt{\dfrac{\mu}{r}}$ | orbital speed in a circular orbit | $\mathrm{m\,s^{-1}}$ | $LT^{-1}$ | circular orbit, $m\ll M$ (DF) | §4.7 |
| $T$ | $2\pi\sqrt{\dfrac{r^3}{GM}}$ | orbital period (circular orbit) | $\mathrm{s}$ | $T$ | circular orbit (DF) | §4.7 |
| $K_{\text{circ}}$ | $\dfrac{GMm}{2r}$ | kinetic energy in a circular orbit | $\mathrm{J}$ | $ML^2T^{-2}$ | circular orbit (DF) | §4.8 |
| $U_{\text{circ}}$ | $-\dfrac{GMm}{r}$ | potential energy in a circular orbit | $\mathrm{J}$ | $ML^2T^{-2}$ | circular orbit (DF) | §4.8 |
| $E_{\text{circ}}$ | $-\dfrac{GMm}{2r}$ | total energy in a circular orbit | $\mathrm{J}$ | $ML^2T^{-2}$ | circular orbit (DF) | §4.8 |
| $U=-2K$ | $U = -2K$, $E=-K$ | energy identities for a circular orbit | $\mathrm{J}$ | $ML^2T^{-2}$ | circular orbit (MI) | §4.8 |
| $v_{\text{esc}}=\sqrt2\,v_{\text{circ}}$ | $v_{\text{esc}}^2 = 2v_{\text{circ}}^2$ | escape vs orbital speed at the same radius | $\mathrm{m\,s^{-1}}$ | $LT^{-1}$ | circular-orbit comparison (DF) | §4.8 |
| $r_{\text{geo}}$ | $\left(\dfrac{GM T_{\text{sid}}^2}{4\pi^2}\right)^{1/3}$ | geostationary orbital radius | $\mathrm{m}$ | $L$ | circular, equatorial, prograde, $T_{\text{sid}}=86164\ \mathrm{s}$ (DF) | §4.9 |
| $h_{\text{geo}}$ | $r_{\text{geo}}-R_\oplus$ | geostationary altitude ($3.578\times10^7\ \mathrm{m}$) | $\mathrm{m}$ | $L$ | as above (DF) | §4.9 |
| $r_p$ | $a(1-e)$ | periapsis distance | $\mathrm{m}$ | $L$ | ellipse (MI) | §4.10 |
| $r_a$ | $a(1+e)$ | apoapsis distance | $\mathrm{m}$ | $L$ | ellipse (MI) | §4.10 |
| $a$ | $\dfrac{r_p+r_a}{2}$ | semi-major axis | $\mathrm{m}$ | $L$ | ellipse (MI) | §4.10 |
| $e$ | $\dfrac{r_a-r_p}{r_a+r_p}$ | eccentricity from apsides (rearranged form) | $1$ | $1$ | ellipse (MI) | §4.10 |
| $v_p/v_a$ | $\dfrac{r_a}{r_p}$ | speed ratio at the apsides | $1$ | $1$ | tangential at apsides, $L$ conserved (DF) | §4.10 |
| $v^2$ (vis-viva) | $GM\left(\dfrac{2}{r}-\dfrac{1}{a}\right)$ | speed at distance $r$ on an orbit of semi-major axis $a$ | $\mathrm{m^2\,s^{-2}}$ | $L^2T^{-2}$ | two-body, $m\ll M$ (DF) | §4.11 |
| $\dfrac{dA}{dt}$ | $\dfrac{L}{2m}$ | areal velocity (Kepler II) | $\mathrm{m^2\,s^{-1}}$ | $L^2T^{-1}$ | central force, no torque (DF) | §4.10 |
| $L$ | $m r v_\perp$ | angular momentum | $\mathrm{kg\,m^2\,s^{-1}}$ | $ML^2T^{-1}$ | $v_\perp$ = component perpendicular to $\vec r$ (MI) | §4.10 |
| $T^2$ | $\dfrac{4\pi^2a^3}{GM}$ | Kepler's third law | $\mathrm{s^2}$ | $T^2$ | ellipse about one dominant mass (DF) | §4.11 |
| $\left(\dfrac{T_1}{T_2}\right)^2$ | $\left(\dfrac{a_1}{a_2}\right)^3$ | Kepler III ratio form | $1$ | $1$ | same central mass (DF) | §4.11 |
| $M$ (from an orbit) | $\dfrac{4\pi^2a^3}{GT^2}$ | central mass inferred from a satellite's period | $\mathrm{kg}$ | $M$ | $m\ll M$ (DF) | §4.11 |
| $R$ (from $g$) | $\sqrt{\dfrac{GM}{g}}$ | body radius from its surface field | $\mathrm{m}$ | $L$ | spherical body (DF) | §4.11 |
| $\dfrac{\ell}{r}$ | $1+e\cos\theta$ | conic equation in polar coordinates | $1$ | $1$ | $L\ne0$, focus at the origin (DF) | §4.10 |
| $\Delta g$ | $\dfrac{2GM\ell}{r^3}$ | tidal difference in $g$ across a body of size $\ell$ | $\mathrm{m\,s^{-2}}$ | $LT^{-2}$ | $\ell\ll r$ (AP) | §4.12 |
| $\dfrac{\Delta g_{\text{Sun}}}{\Delta g_{\text{Moon}}}$ | $2.2$ | solar vs lunar tidal strength | $1$ | $1$ | Earth–Moon–Sun distances (DF) | §4.12 |
| $R_S$ | $\dfrac{2GM}{c^2}$ | Schwarzschild radius | $\mathrm{m}$ | $L$ | quoted, not derived (DF/AP) | §2.7 |
| $v_0$ | $\sqrt{\dfrac{GM}{R}}$ | non-dimensional speed unit ($v_0=\sqrt{\mu/R}$) | $\mathrm{m\,s^{-1}}$ | $LT^{-1}$ | simulation scaling (MI) | §8 |
| $t_0$ | $\sqrt{\dfrac{R^3}{GM}}$ | non-dimensional time unit | $\mathrm{s}$ | $T$ | simulation scaling (MI) | §8 |
| $\varepsilon$ | $\dfrac{V_X^2+V_Y^2}{2}-\dfrac{1}{\sqrt{X^2+Y^2}}$ | non-dimensional specific energy | $1$ | $1$ | $GM=R=1$ units (MI) | §8 |
| $\ell_{\text{nd}}$ | $X V_Y-Y V_X$ | non-dimensional specific angular momentum | $1$ | $1$ | $GM=R=1$ units (MI) | §8 |
| $a_{\text{Hohmann}}$ | $\dfrac{r_1+r_2}{2}$ | semi-major axis of the transfer ellipse | $\mathrm{m}$ | $L$ | coplanar circular orbits (MI) | §4.9 |
| $T_{\text{transfer}}$ | $\pi\sqrt{\dfrac{a^3}{GM}}$ | transfer time (half the transfer-orbit period) | $\mathrm{s}$ | $T$ | as above (DF) | §4.9 |

---

## 4. Derivations

### 4.1 Newton's gravitational force as a vector law, and superposition

**Starting point.** Two point masses $m_1$ at $\vec r_1$ and $m_2$ at $\vec r_2$; the separation vector $\vec r = \vec r_2-\vec r_1$ with $r=|\vec r|$. The force on 1 must point *towards* 2 and must scale as $1/r^2$ (inverse-square).

**Mathematical assumptions.** Point masses; static source (the field is not time dependent); Euclidean space.

**Steps.**
1. Magnitude from the inverse-square hypothesis: $F = G m_1m_2/r^2$.
2. Direction: from 1 towards 2, i.e. along $\vec r$, so $\hat r = (\vec r_2-\vec r_1)/r$.
3. Combine: $\vec F_{1\to2} = F\hat r = \dfrac{Gm_1m_2}{r^2}\cdot\dfrac{\vec r_2-\vec r_1}{r} = \dfrac{Gm_1m_2(\vec r_2-\vec r_1)}{r^3}$.
4. Sign check with $\hat r$ defined from the source *to* the field point: the force on $m$ at $\vec r$ from $M$ at the origin is $\vec F = -G mM\,\hat r/r^2$ (the E26 deck's vector form).
5. Superposition: $\vec F_{\text{tot},1} = \sum_j \vec F_{j\to1}$ — the field of several bodies adds linearly.

**Final expression.** $\vec F_{1\to2} = -G m_1 m_2 (\vec r_2-\vec r_1)/r^3$ (sign convention: attraction).

**Physical interpretation.** Gravity is a *central* force: its line of action always passes through the source's centre. That single fact is what makes angular momentum conserved (no torque) and therefore what makes Kepler's second law true.

**Where it breaks down.** Not valid for non-spherical extended bodies at comparable distances; not valid in the strong-field regime ($r \lesssim R_S$); it does not describe light correctly (photons are deflected by $4GM/(c^2b)$, twice the Newtonian prediction for a straight-line impulse).

### 4.2 Gravitational field, surface value and the altitude dependence

**Starting point.** Newton's law, applied to a test mass $m$ near a spherically symmetric body of mass $M$ and radius $R$.

**Mathematical assumptions.** $m \ll M$ so the body does not move; spherical symmetry of the source; $r \ge R$ for the exterior formula.

**Steps.**
1. $F = G m M/r^2$ and $F = m g$ (definition of the field) give $g(r) = \dfrac{GM}{r^2}$.
2. At the surface: $g_0 = \dfrac{GM_\oplus}{R_\oplus^2} = \dfrac{6.67\times10^{-11}\times5.97\times10^{24}}{(6.37\times10^6)^2} = \dfrac{3.984\times10^{14}}{4.058\times10^{13}} = 9.81\ \mathrm{m/s^2}$.
3. At altitude $h$, $r = R+h$, so $\dfrac{g(R+h)}{g_0} = \dfrac{R^2}{(R+h)^2}$.
4. For the "half the field" height: $g(R+h) = g_0/2 \Rightarrow R^2/(R+h)^2 = 1/2 \Rightarrow R+h = \sqrt2 R \Rightarrow h = (\sqrt2-1)R = 0.414\,R$.
5. Interior field: for $r<R$ and constant density $\rho$, $M(r) = \frac43\pi r^3\rho$, so $g(r) = \dfrac{G\frac43\pi r^3\rho}{r^2} = \dfrac43\pi G\rho r$ (linear in $r$, zero at the centre). Inside a spherical *shell* the enclosed mass is zero, so $g=0$ everywhere (the shell theorem's limiting case).

**Final expression.** $g(r) = GM/r^2$ outside; $g(r)=\frac43\pi G\rho r$ inside a uniform body; $h_{1/2} = (\sqrt2-1)R \approx 0.414 R$.

**Physical interpretation.** The field falls off as $1/r^2$ but *much more slowly* than the potential ($1/r$) or the potential energy ($1/r$): doubling the distance quarters the force. At 400 km the field is still 89 % of its surface value, which is why the ISS is not free of gravity.

**Where it breaks down.** The uniform-density interior model is wrong for the real Earth (density rises with depth); the exterior $GM/r^2$ is wrong for a rotating, oblate Earth at the ~0.3 % level; for a *test* mass comparable to $M$ the two-body problem must be used instead.

### 4.3 Gravitational potential energy from the work integral

**Starting point.** Gravity is conservative and radial: $F_r = -GMm/r^2$ (attractive, so the radial force component is negative for outward displacement).

**Mathematical assumptions.** Spherical source; $U(\infty)=0$ by choice of zero; work done by gravity equals the negative change in potential energy.

**Steps.**
1. $W = \int_{r_1}^{r_2} F_r\,dr = \int_{r_1}^{r_2}\left(-\dfrac{GMm}{r^2}\right)dr$.
2. Antiderivative: $\int -r^{-2}dr = r^{-1}$, so $W = GMm\left[\dfrac{1}{r}\right]_{r_1}^{r_2} = GMm\left(\dfrac{1}{r_1}-\dfrac{1}{r_2}\right)$.
3. By definition $W = -\Delta U$, so $\Delta U = GMm\left(\dfrac{1}{r_2}-\dfrac{1}{r_1}\right)$.
4. With $U(r_1)=0$ (i.e. $r_1\to\infty$): $U(r) = -\dfrac{GMm}{r}$.

**Final expression.** $U(r) = -GMm/r$; $W_{\text{grav}} = GMm(1/r_1-1/r_2)$.

**Physical interpretation.** $U$ is negative everywhere at finite $r$ because the zero has been placed at infinity; the *increase* in $U$ when moving outward is positive (it becomes less negative), and this is the energy the spacecraft must supply to climb out. Note the useful rearrangement used in the exercise sheets: $\Delta U$ depends only on the *endpoints*, never on the path — which is why a straight radial throw and a tangential throw need the same energy to reach the same radius.

**Where it breaks down.** Not valid for a non-spherical source; it says nothing about the *time* taken, which is what the Kepler's-third-law machinery is for; for a source comparable in mass to the test mass, replace $M$ by $M+m$.

### 4.4 Exact energy gain vs the $mgh$ approximation

**Starting point.** Raise a mass $m$ from the surface ($r=R$) to $r=R+h$ of a spherical body.

**Mathematical assumptions.** Spherical body of radius $R$; constant surface field $g_0=GM/R^2$ for the approximate form only.

**Steps.**
1. Exact: $\Delta U = GMm\left(\dfrac1R-\dfrac{1}{R+h}\right) = GMm\,\dfrac{h}{R(R+h)}$.
2. Substitute $GM = g_0R^2$: $\Delta U = g_0R^2m\,\dfrac{h}{R(R+h)} = m g_0 h\,\dfrac{R}{R+h}$.
3. Approximate: if $h\ll R$ then $R/(R+h) = 1/(1+h/R) \approx 1 - h/R$, so $\Delta U \approx m g_0 h$.
4. Error: the approximation overestimates by the factor $R/(R+h)$; at $h = 400\ \mathrm{km}$ with $R=6370\ \mathrm{km}$ the factor is $6370/6770 = 0.941$, i.e. the $mgh$ estimate is ~6.3 % too large.

**Final expression.** $\Delta U = m g_0 h\,R/(R+h)$ (exact); $\Delta U \approx m g_0 h$ when $h\ll R$.

**Physical interpretation.** The constant-$g$ picture and the inverse-square picture differ because gravity weakens as you climb: the work done per metre falls continuously, so the average force is smaller than $g_0$. The exact form *underestimates* the $mgh$ result, always.

**Where it breaks down.** The $mgh$ form is fine for a jump of a few metres on Earth (relative error $<0.1\%$) and wrong at satellite altitudes. It also has no meaning at all near a small body, where a single "height above the surface" does not characterise the position.

### 4.5 Escape velocity and the radial throw

**Starting point.** A mass $m$ is launched radially outward from radius $R$ with speed $v_0$ and coasts (no engine, no drag). Find the greatest radius it reaches, and the launch speed for which it escapes.

**Mathematical assumptions.** Fixed central mass $M$; energy conservation; purely radial motion (so $L=0$ and the trajectory is a degenerate conic).

**Steps.**
1. Energy conservation between launch and the turning point ($v=0$ there): $\tfrac12mv_0^2 - \dfrac{GMm}{R} = 0 - \dfrac{GMm}{r_{\max}}$.
2. Divide by $m$ and multiply by $-1$: $\dfrac{GM}{r_{\max}} = \dfrac{GM}{R} - \dfrac12 v_0^2$.
3. Take the reciprocal: $\dfrac{1}{r_{\max}} = \dfrac{1}{R} - \dfrac{v_0^2}{2GM}$ — the form the note and the exercise sheets ask for.
4. Escape means $r_{\max}\to\infty$, i.e. $1/r_{\max}\to0$: $\dfrac{v_0^2}{2GM} = \dfrac1R \Rightarrow v_0 = \sqrt{\dfrac{2GM}{R}}$.
5. Numerically for Earth: $v_{\text{esc}} = \sqrt{2\times3.982\times10^{14}/6.37\times10^6} = \sqrt{1.2504\times10^8} = 1.118\times10^4\ \mathrm{m/s} = 11.2\ \mathrm{km/s}$.
6. Note $v_{\text{esc}} = \sqrt2\,v_{\text{circ}}(R)$, since $v_{\text{circ}} = \sqrt{GM/R}$.

**Final expression.** $1/r_{\max} = 1/R - v_0^2/(2GM)$; $v_{\text{esc}}(r)=\sqrt{2GM/r}$.

**Physical interpretation.** Escape is a statement about *energy*, not about speed: what matters is that the total mechanical energy be non-negative. The kinetic energy needed grows as $1/r$, so escaping from a low orbit is much harder than from a high one — but the *speed* needed falls as $1/\sqrt r$, which is why the last few km/s are the expensive part.

**Where it breaks down.** The radial-only assumption; a tangential launch of speed $v_{\text{esc}}$ does not produce radial escape but a parabolic orbit with $E=0$; the derivation ignores the finite size of the central body (a speed slightly below $v_{\text{esc}}$ can still escape if it is launched tangentially at high altitude); it ignores drag and rotation.

### 4.6 Escape velocity from two fixed planets

**Starting point.** A test mass $m$ sits between two planets of masses $M_1$ and $M_2$ at distances $r_1$ and $r_2$ from their centres, and is launched so that it escapes the pair to infinity.

**Mathematical assumptions.** Both planets are fixed (i.e. $m\ll M_1, M_2$); the total energy of the test mass is conserved; no collision en route; the sum of the two potentials applies.

**Steps.**
1. Total potential energy: $U = -\dfrac{GM_1m}{r_1}-\dfrac{GM_2m}{r_2}$ (potentials add).
2. At infinity: $U\to0$ and $K\to0$ for the marginal escape case, so $E = 0$.
3. Therefore $\tfrac12 m v_e^2 - \dfrac{GM_1m}{r_1} - \dfrac{GM_2m}{r_2} = 0$.
4. Solve: $v_e = \sqrt{2G\left(\dfrac{M_1}{r_1}+\dfrac{M_2}{r_2}\right)}$.
5. Consistency check: if the two forces cancel exactly at the launch point ($GM_1/r_1^2 = GM_2/r_2^2$ with collinear centres) the *net force* is zero, but the *potentials* do not cancel, so $v_e \ne 0$. Escape requires climbing out of two wells, not out of a saddle-free point.

**Final expression.** $v_e = \sqrt{2G(M_1/r_1 + M_2/r_2)}$.

**Physical interpretation.** This is the clearest exam trap in the topic: a point where the gravitational forces balance is a *static* equilibrium point, but it is a saddle point of the potential, not a maximum — the test mass can sit there, yet to leave it must still possess escape energy. The relevant quantity is the *potential*, not the *field*.

**Where it breaks down.** Assumes the planets are held fixed and do not move; breaks down if the mass is not negligible compared with the planets, or if the trajectory passes through either planet (the derivation gives a formal answer, not a physical one).

### 4.7 Circular orbital speed and period

**Starting point.** A satellite of mass $m$ moves in a circular orbit of radius $r$ about a fixed central mass $M$.

**Mathematical assumptions.** Circular orbit ($r$ = constant); $m\ll M$; spherical central body; no other forces.

**Steps.**
1. The only force is gravity, directed inward: $F = GMm/r^2$.
2. The satellite has constant speed but a turning velocity vector, so it has centripetal acceleration $a_c = v^2/r$ inward. Newton's second law: $F = m a_c = m v^2/r$.
3. Equate: $\dfrac{GMm}{r^2} = \dfrac{mv^2}{r}$. The satellite mass cancels.
4. Solve for speed: $v = \sqrt{\dfrac{GM}{r}}$.
5. Period: the distance travelled in one orbit is the circumference $2\pi r$, so $T = 2\pi r/v = 2\pi\sqrt{\dfrac{r^3}{GM}}$.

**Final expression.** $v_{\text{circ}} = \sqrt{GM/r}$; $T = 2\pi\sqrt{r^3/GM}$.

**Physical interpretation.** Orbital speed depends only on the size of the orbit and the mass of the central body — not on the satellite's mass. That is why the Apollo missions and the ISS need the same speed regardless of payload, and why the low-orbit speed is the expensive part of reaching space.

**Where it breaks down.** Circular orbits are a measure-zero special case of the general elliptical motion; the formula $v=\sqrt{GM/r}$ is *not* the local speed on an ellipse. It also breaks down for a central body of finite size (the orbit may intersect the body) and for comparable masses ($M\to M+m$).

### 4.8 The energies of a circular orbit, and $v_{\text{esc}}=\sqrt2\,v_{\text{circ}}$

**Starting point.** A circular orbit of radius $r$ (from §4.7) plus the potential energy from §4.3.

**Mathematical assumptions.** Circular orbit; $U(\infty)=0$.

**Steps.**
1. $K = \tfrac12mv^2 = \tfrac12m\dfrac{GM}{r} = \dfrac{GMm}{2r}$.
2. $U = -\dfrac{GMm}{r}$.
3. $E = K+U = \dfrac{GMm}{2r}-\dfrac{GMm}{r} = -\dfrac{GMm}{2r}$.
4. Identities: $U = -2K$ and $E = -K$. Because $K>0$, $E<0$: every circular orbit is bound.
5. $v_{\text{esc}}^2 = 2GM/r$ and $v_{\text{circ}}^2 = GM/r$, hence $v_{\text{esc}} = \sqrt2\,v_{\text{circ}}$.
6. Consequence for orbital transfers: raising a satellite from a lower circular orbit to a higher one requires *adding* energy even though the final speed is *lower*, because $E = -GMm/(2r)$ becomes less negative as $r$ grows (this is the note's Figure 6.2 argument).

**Final expression.** $K = GMm/(2r)$, $U = -GMm/r$, $E = -GMm/(2r)$, $v_{\text{esc}} = \sqrt2\,v_{\text{circ}}$.

**Physical interpretation.** The three energies have fixed ratios: half the magnitude of the potential is kinetic, and the total is negative with magnitude equal to the kinetic energy. "Bound" is therefore not a matter of the sign of $U$ alone (always negative) but of the sign of the *total*.

**Where it breaks down.** The ratio $U=-2K$ is special to circular orbits; on an ellipse the ratio varies with position (at the apsides $E = K+U$ still holds but $K\ne |U|/2$). The claim $E<0$ for a circular orbit also assumes the central body is fixed.

### 4.9 Geostationary orbit and the Hohmann transfer

**Starting point.** Two practical orbit problems: (a) where must a satellite sit to appear fixed above one point on the rotating Earth; (b) how do you move a satellite from a low circular orbit to a high one?

**Mathematical assumptions.** (a) Spherical Earth, sidereal day $T_{\text{sid}} = 86164\ \mathrm{s}$, circular orbit in the equatorial plane, prograde. (b) Coplanar circular orbits, two-burn (Hohmann) transfer, impulses only.

**Steps.**
1. (a) The orbital period must equal the Earth's rotation period: $T = T_{\text{sid}} = 86164\ \mathrm{s}$.
2. From §4.7, $T^2 = 4\pi^2r^3/(GM)$, so $r = \left(\dfrac{GM T^2}{4\pi^2}\right)^{1/3} = \left(\dfrac{3.982\times10^{14}\times(86164)^2}{4\pi^2}\right)^{1/3}$.
3. Numerically: $(86164)^2 = 7.4264\times10^9$; $GM T^2 = 2.9572\times10^{24}$; $4\pi^2 = 39.478$; quotient $= 7.4917\times10^{22}$; cube root $= 4.215\times10^7\ \mathrm{m}$.
4. Altitude: $h = r - R_\oplus = 4.215\times10^7 - 6.37\times10^6 = 3.578\times10^7\ \mathrm{m} = 35780\ \mathrm{km}$.
5. (b) The transfer ellipse touches both orbits, so its apsides are $r_1$ and $r_2$ and its semi-major axis is $a = (r_1+r_2)/2$.
6. The spacecraft travels half of the transfer ellipse, so the transfer time is half a period: $T_{\text{tr}} = \pi\sqrt{a^3/(GM)}$.

**Final expression.** $r_{\text{geo}} = 4.215\times10^7\ \mathrm{m}$, $h_{\text{geo}} = 3.578\times10^7\ \mathrm{m}$, $T_{\text{sid}}=86164\ \mathrm{s}$; $a = (r_1+r_2)/2$, $T_{\text{tr}} = \pi\sqrt{a^3/GM}$.

**Physical interpretation.** Geostationary is a *three-condition* solution (period, latitude, direction), so there is exactly one such orbit. The Hohmann transfer is the most fuel-efficient two-impulse transfer between coplanar circular orbits, but it is slow — half an orbital period of the transfer ellipse, e.g. ~5 months from LEO to the Moon's distance.

**Where it breaks down.** Real transfers are not impulsive and not coplanar; the geostationary radius ignores $J_2$ (oblateness) perturbations, which shift the station-keeping longitude by degrees; the Hohmann transfer is not optimal for large $\Delta r$.

### 4.10 Kepler I and II: the ellipse and the areal velocity

**Starting point.** A two-body system with central force $F_r = -GMm/r^2$ and angular momentum $L = m r v_\perp$.

**Mathematical assumptions.** $m\ll M$; isolated system (no external torque); point masses.

**Steps.**
1. *Kepler II.* Gravity is purely radial, so its torque about the central mass is zero: $\tau = \vec r\times\vec F = 0$. Hence $\dfrac{dL}{dt}=0$ and $L = mrv_\perp = \text{constant}$.
2. The area swept in a small time $dt$ is the triangle $\tfrac12 r v_\perp dt$, so $\dfrac{dA}{dt} = \tfrac12 r v_\perp = \dfrac{L}{2m} = \text{constant}$ — equal areas in equal times.
3. *Kepler I.* The orbit is a conic section because the inverse-square force is the only force for which this is true; solving the orbit equation gives $r(\theta) = \dfrac{\ell}{1+e\cos\theta}$ with $\ell = a(1-e^2)$, where $e$ is set by the initial conditions ($e=0$ circle, $0<e<1$ ellipse, $e=1$ parabola, $e>1$ hyperbola).
4. At the apsides the velocity is perpendicular to $\vec r$, so $v_\perp = v$ there and $L = m r_p v_p = m r_a v_a$, giving $\dfrac{v_p}{v_a} = \dfrac{r_a}{r_p}$.
5. Apsis geometry of the ellipse with the focus at the origin: $r_p = a(1-e)$, $r_a = a(1+e)$, so $a = (r_p+r_a)/2$ and $e = (r_a-r_p)/(r_a+r_p)$.

**Final expression.** $\dfrac{dA}{dt} = L/(2m)$; $r(\theta) = \ell/(1+e\cos\theta)$; $v_p/v_a = r_a/r_p$; $r_p = a(1-e)$, $r_a = a(1+e)$.

**Physical interpretation.** The planet moves fastest at periapsis and slowest at apoapsis — not because gravity is stronger there (it is) but because angular momentum conservation forces the same areal rate, so the near end must be traversed with a larger perpendicular velocity. This is the note's warning: the *circular* speed $\sqrt{GM/r}$ is not the local speed on an ellipse.

**Where it breaks down.** Requires a central force and zero torque — a real satellite in low Earth orbit experiences $J_2$ perturbations and drag, so the areal rate drifts slowly. The conic form breaks down for $L=0$ (radial fall).

### 4.11 Kepler's third law and the vis-viva equation

**Starting point.** A body of mass $m$ in a closed orbit about a dominant mass $M$; use energy and the ellipse geometry.

**Mathematical assumptions.** $m\ll M$; closed (elliptical) orbit; two-body isolation.

**Steps.**
1. *Third law for a circle:* from §4.7, $T^2 = 4\pi^2r^3/(GM)$, and for a circle $a=r$, so $T^2 = 4\pi^2a^3/(GM)$.
2. *Third law for an ellipse:* the ellipse's area is $\pi a b$ with $b = a\sqrt{1-e^2}$, and the areal rate is $L/(2m)$, so $T = \dfrac{\pi ab}{L/(2m)} = \dfrac{2\pi m a^2\sqrt{1-e^2}}{L}$. With $L^2 = GMm^2 a(1-e^2)$ (from the vis-viva/energy relation below) this simplifies to $T = 2\pi\sqrt{a^3/(GM)}$.
3. *Vis-viva:* total energy $E = \tfrac12mv^2 - GMm/r$ is constant. For an ellipse, $E = -GMm/(2a)$ (the generalisation of §4.8). Setting the two expressions equal and dividing by $m$: $\tfrac12v^2 - \dfrac{GM}{r} = -\dfrac{GM}{2a}$, hence $v^2 = GM\left(\dfrac{2}{r}-\dfrac{1}{a}\right)$.
4. Check at the apsides with $r_p = a(1-e)$: $v_p^2 = GM\left(\dfrac{2}{a(1-e)}-\dfrac1a\right) = \dfrac{GM}{a}\dfrac{1+e}{1-e}$; and $v_a^2 = \dfrac{GM}{a}\dfrac{1-e}{1+e}$, so $v_p/v_a = (1+e)/(1-e) = r_a/r_p$ — consistent with §4.10.
5. *Inverting for the central mass:* $M = 4\pi^2a^3/(GT^2)$ — this is how the mass of the Earth (or of a exoplanet's star) is measured from a satellite's period.

**Final expression.** $T^2 = 4\pi^2a^3/(GM)$; $v^2 = GM(2/r-1/a)$; $M = 4\pi^2a^3/(GT^2)$.

**Physical interpretation.** Kepler's third law is a *mass measurement* law: you can weigh a planet by timing one moon. The law uses the semi-major axis, which is why two satellites at the same instantaneous distance from the planet can have very different periods.

**Where it breaks down.** $m\ll M$ — for a binary star, replace $M$ by $M_1+M_2$. Real systems are perturbed by other planets, non-sphericity and radiation pressure. For a hyperbolic trajectory ($e>1$) there is no period and $E>0$, so the third law does not apply.

### 4.12 The tidal gradient

**Starting point.** A body of radial size $\ell$ (e.g. the Earth, $\ell = R_\oplus$) is immersed in the field of a distant mass $M$ at distance $r$ (e.g. the Moon).

**Mathematical assumptions.** $r \gg \ell$ (tidal approximation); $M$ fixed; expansion to first order in $\ell/r$.

**Steps.**
1. Field at the near and far ends: $g_{\text{near}} = GM/(r-\ell/2)^2$, $g_{\text{far}} = GM/(r+\ell/2)^2$.
2. Expand with $(1\pm x)^{-2} \approx 1\mp2x$ for $x = \ell/(2r) \ll 1$: $g_{\text{near}} \approx \dfrac{GM}{r^2}\left(1+\dfrac{\ell}{r}\right)$, $g_{\text{far}} \approx \dfrac{GM}{r^2}\left(1-\dfrac{\ell}{r}\right)$.
3. Difference: $\Delta g = g_{\text{near}}-g_{\text{far}} \approx \dfrac{2GM\ell}{r^3}$.
4. The *gradient* of the field, $dg/dr = -2GM/r^3$, is what differs across the body — the tides come from the *difference* in $g$ between the near and far ends, not from $g$ itself.
5. Lunar vs solar tide: $\dfrac{\Delta g_{\text{Sun}}}{\Delta g_{\text{Moon}}} = \dfrac{M_\odot}{M_{\text{Moon}}}\left(\dfrac{r_{\text{Moon}}}{r_\odot}\right)^3 = \dfrac{1.99\times10^{30}}{7.35\times10^{22}}\left(\dfrac{3.84\times10^8}{1.50\times10^{11}}\right)^3 = 2.7\times10^7\times1.68\times10^{-8} = 0.45$ — i.e. the solar tide is 0.45 of the lunar tide, so the Moon produces about 2.2 times the solar tide. The Moon wins because of the $1/r^3$ scaling, despite being 27 million times less massive.

**Final expression.** $\Delta g \approx 2GM\ell/r^3$; Moon/Sun tidal ratio $\approx 2.2$.

**Physical interpretation.** The field itself falls as $1/r^2$ and is nearly the same at the near and far ends of the Earth; it is the *gradient* (falling as $1/r^3$) that produces the bulge. This is why the tide-generating force is far more sensitive to distance than the field is.

**Where it breaks down.** Requires $r \gg \ell$ (fails for the Moon's own tides on itself, or for a body in a close binary); it neglects the centrifugal term of the rotating-frame description (which is essential for the full equilibrium-tide theory); it is a linearised expression and gives no prediction of the phase lag of the bulge (the note notes the bulge is slightly ahead of the Moon, which makes the Moon recede and slows Earth's rotation).

---

## 5. Problem categories

Twelve distinct problem types were found across the course exercise sets (`Problems in Gravitation.ipynb` / `Solutions in Gravitation.ipynb`), the unfilled notebook (`Gravitation notebook.ipynb`), the handwritten weekly problem set of week 20261007 (Chapter 13 exercise class) and the exam papers. Each category lists one worked example with its **official** answer and the file that answer comes from.

### PC1 — Resultant gravitational force on a body (vector superposition)

**Recognition.** "Find the net gravitational force on body A" with two or three other bodies at given separations; forces along a line, some in the same direction, some opposed.

**Method.** Draw/assign an axis; compute each pairwise force with $F = Gm_im_j/r^2$; attach a sign; add.

**Solution steps.**
1. Fix $+x$ to the right; write each force with its sign: $F = F_B + F_C$ (same direction) or $F = F_B - F_C$ (opposed).
2. Evaluate each term, keeping SI units: $F_B = G m_A m_B/r_{AB}^2$, $F_C = G m_A m_C/r_{AC}^2$.
3. Add algebraically. Report with sign and unit.

**Worked example (official answer).** Weekly set week 20261007 page 2, Problem 13.6: three 2 kg bodies, $r_{AB}=0.5$ m, $r_{AC}=0.1$ m.
- (a) both attractions to the right: $F_B = G(2)^2/(0.5)^2 = 1.069\times10^{-9}\ \mathrm{N}$; $F_C = G(2)^2/(0.1)^2 = 2.669\times10^{-8}\ \mathrm{N}$; $F = F_B+F_C = \mathbf{2.8\times10^{-8}\ \mathrm{N}}$ (right).
- (b) $C$ now pulls to the left: $F_C = -2.669\times10^{-8}\ \mathrm{N}$, $F_B = G(2)^2/(0.4)^2 = 1.668\times10^{-9}\ \mathrm{N}$; $F = F_B+F_C = \mathbf{-2.5\times10^{-8}\ \mathrm{N}}$ (left).
*Source: `project/extracted/text/opgave-transcripts/20261007__Opgaver_fra_forelsningen-1.md` (sheet values as written).*

**Verification.** Dimensional check: $G m^2/r^2 \to (\mathrm{N\,m^2/kg^2})(\mathrm{kg^2})/\mathrm{m^2} = \mathrm{N}$. Plausibility: the closer body dominates ($F_C/F_B = 25$ in part a because $(0.5/0.1)^2 = 25$), so the resultant must be within 4 % of $F_C$.

**Common mistakes.** Adding magnitudes when the forces are opposed; using $r$ instead of $r^2$; mixing up which body is which when no figure is given.

**Exam link.** The 201705 paper's Q3 uses the same skill in its inverse form (find $R$ from $g$). The Chapter-13 sheet's slide 2 opens with the vector law and warns that forces must be summed as vectors.

### PC2 — Orbital speed and period of a circular orbit

**Recognition.** "Find the speed/period of a satellite in a circular orbit of radius $r$ about a mass $M$", or "find $r$ given $T$".

**Method.** $v = \sqrt{GM/r}$, $T = 2\pi\sqrt{r^3/GM}$; use $r = R+h$.

**Solution steps.**
1. Convert $r$ to metres from the **centre**: $r = R + h$.
2. $v = \sqrt{GM/r}$; check $v \ll c$.
3. $T = 2\pi r/v$ (or directly $2\pi\sqrt{r^3/GM}$); convert to minutes/hours.

**Worked example (official answer).** Weekly set week 20261007 page 7, "Opg 13.29" (solution-only sheet, statement reconstructed): $M = 1.5\times10^{15}\ \mathrm{kg}$, $r = 6\times10^8\ \mathrm{m}$. **As written on the sheet**: $v = \sqrt{GM/r} = 4.08\ \mathrm{m/s} = 14.7\ \mathrm{km/t}$ and $T = 2\pi r/v = 926\ \mathrm{s} = 2.6$ timer.
*These two results are mutually inconsistent with the given $M$ and $r$ (recomputing from the stated $M$, $r$ gives $v \approx 1.3\times10^{-2}\ \mathrm{m/s}$ and $T \approx 2.9\times10^{11}\ \mathrm{s}$; and $4.08\ \mathrm{m/s}$ with $r = 6\times10^8$ m implies $T \approx 9.2\times10^{8}\ \mathrm{s}$, not 926 s). See §12. The sheet's values are quoted unchanged here on purpose.*

**Verification.** $T^2 = 4\pi^2r^3/(GM)$ must reproduce $T$; $v = 2\pi r/T$ must reproduce $v$. Units: $\mathrm{m\,s^{-1}}$ and $\mathrm{s}$.

**Common mistakes.** Using the altitude $h$ instead of the radius $r$; forgetting that $m$ cancels; using the local speed on an ellipse with $\sqrt{GM/r}$.

**Exam link.** The exam-training 2025 Q10 asks for the orbital *radius* from $M$ and $T$ (the inverse of this category).

### PC3 — Radius (or mass) of a planet from its surface field

**Recognition.** "A stone dropped from height $h$ hits the ground after time $t$ on a planet of mass $M$; find the planet's radius." The trick is that the *kinematics* gives $g$, and $g$ gives $R$.

**Method.** Kinematics first ($g$ from the fall), then $g = GM/R^2 \Rightarrow R = \sqrt{GM/g}$.

**Solution steps.**
1. From rest: $h = \tfrac12 g t^2 \Rightarrow g = 2h/t^2$.
2. $R = \sqrt{GM/g}$.
3. Sanity-check against the Earth's $g = 9.81\ \mathrm{m/s^2}$.

**Worked example (official answer).** 201705 Physics 1 exam, Q3: unknown planet, $M = 1.07\times10^{24}\ \mathrm{kg}$, stone dropped $1.80$ m, impact after $0.87$ s.
- $g = 2(1.80)/(0.87)^2 = 4.76\ \mathrm{m/s^2}$ (official solution prints $4.75$).
- $R_P = \sqrt{GM/g} = \sqrt{6.67\times10^{-11}\times1.07\times10^{24}/4.75} = 3.87\times10^6\ \mathrm{m}$.
- **Official answer: B) $3.87\times10^6\ \mathrm{m}$.** Options were 2.36, 3.87, 2.70, 4.37 (all $\times10^6$ m).
*Source: `project/extracted/text/Exams_201705_English_Exam_pdf.txt` + `Exams_201705_English_Answers_extra_pdf.txt`.*

**Verification.** Dimensional: $\sqrt{GM/g} = \sqrt{(\mathrm{m^3kg^{-1}s^{-2}}\cdot\mathrm{kg})/(\mathrm{m\,s^{-2}})} = \mathrm{m}$ ✓. Plausibility: $g = 4.75$ is about half the Earth's, and $R = 3.87\times10^6$ m is a bit smaller than Earth's — so $M$ must be much smaller than Earth's. ✓

**Common mistakes.** Forgetting the factor 2 in $h = \tfrac12 gt^2$; using $g = 9.81$ because the problem "is about Earth" (it is not); confusing $R$ with the altitude.

**Exam link.** 201705 Q3 (answer B), and it is the archetypal "two-step, two-topics" question.

### PC4 — Satellite motion at a given altitude (the ISS problem)

**Recognition.** "A satellite orbits the Earth at altitude $h$; find its speed, period and the local $g$."

**Method.** As PC2, plus $g(h) = g_0 R^2/(R+h)^2$ as an extra deliverable.

**Solution steps.**
1. $r = R_\oplus + h$ (e.g. $6.37\times10^6 + 4.1387\times10^5 = 6.7839\times10^6$ m).
2. $v = \sqrt{GM_\oplus/r}$.
3. $T = 2\pi r/v$.
4. $g(r) = g_0(R/r)^2$, and express as a percentage of $g_0$.

**Worked example (official answer).** `Problems in Gravitation.ipynb` / `Solutions in Gravitation.ipynb`, Exercise 1 (ISS): with $h = 413.87\times10^3$ m, $G = 6.67\times10^{-11}$, $M = 5.97\times10^{24}$ kg, $R = 6.37\times10^6$ m:
- $r = 6.7839\times10^6$ m.
- $v = \mathbf{7661.46\ \mathrm{m/s}}$ (official notebook value).
- $T = \mathbf{5563.47\ \mathrm{s} = 92.72\ \mathrm{min}}$ (official notebook value).
*Source: `project/extracted/notebooks/Exercises_and_Solutions_Solutions_in_Gravitation_ipynb.txt`.*

**Verification.** $2\pi r/v = 2\pi(6.7839\times10^6)/7661.46 = 5563.5$ s ✓ (consistent with the official $T$). Plausibility: $v = 7.66$ km/s is above the 7.9 km/s surface circular speed? No — it is *below* the surface circular speed $7.91$ km/s, as it must be, since the orbit is at a larger radius and $v\propto r^{-1/2}$. ✓

**Common mistakes.** Using $h$ in place of $r$; using $M_\oplus + m$; quoting $v$ in km/s when the formula needs m/s; mixing the note's $427.63$ km data with the notebook's $413.87$ km data (they are two different versions of the same exercise).

**Exam link.** The 202412 exam Q9 is the ellipse version of the same orbital-motion family (answer **D**).

### PC5 — Energy conservation between two points in a gravitational field

**Recognition.** "An object moves from A to B in a gravitational field; find its speed at B", where A and B are at different distances from the central mass and the path may be curved.

**Method.** Write the energy equation at both points and solve; use $U = -GMm/r$.

**Solution steps.**
1. $\tfrac12mv_1^2 - GMm/r_1 = \tfrac12mv_2^2 - GMm/r_2$.
2. Divide out $m$: $\tfrac12v_1^2 - GM/r_1 = \tfrac12v_2^2 - GM/r_2$.
3. Solve for the unknown $v_2$: $v_2^2 = v_1^2 + 2GM(1/r_2 - 1/r_1)$.
4. Sign check: $v_2 < v_1$ iff $r_2 > r_1$.

**Worked example (official answer).** `Problems in Gravitation.ipynb` Exercise 2 (elliptic orbit A → B): the satellite travels from A to the opposite side of the Earth, with $3R$ between A and B, so $r_A = R$ and $r_B = 2R$. The official solution notebook writes
$$\text{Eq}\left(\tfrac12 m v_1^2 - \frac{GMm}{R},\; \tfrac12 m v_2^2 - \frac{GMm}{2R}\right) \quad\Longrightarrow\quad v_2^2 = v_1^2 - \frac{GM}{R}.$$
*Source: `project/extracted/notebooks/Exercises_and_Solutions_Solutions_in_Gravitation_ipynb.txt`.*

**Verification.** With $v_1^2 = GM/R$ (a circular orbit at $R$) the result gives $v_2 = 0$, i.e. the satellite would arrive at $2R$ with zero speed — consistent with a circular orbit's apoapsis. ✓ Dimensional: every term is $\mathrm{m^2s^{-2}}$ after dividing by $m$. ✓

**Common mistakes.** Using $U = +GMm/r$ (sign error); using $mgh$ for a large $r_2/r_1$ ratio; thinking energy conservation applies to a *non-conservative* situation (a powered transfer) — there the engine does work and $E$ is not conserved.

**Exam link.** Every energy question in the topic reduces to this; the E26 week-6 deck's learning objective #2 is exactly it.

### PC6 — Escape velocity

**Recognition.** "Find the speed needed to escape from the surface of a planet / from a point between two planets."

**Method.** Set the total energy equal to zero (marginal escape) and solve; for two planets, add both potentials.

**Solution steps.**
1. $E=0$ at infinity: $\tfrac12mv_e^2 - \sum_i GM_i m/r_i = 0$.
2. One planet: $v_e = \sqrt{2GM/r}$.
3. Two planets: $v_e = \sqrt{2G(M_1/r_1 + M_2/r_2)}$.
4. Note $v_e = \sqrt2\,v_{\text{circ}}(r)$.

**Worked example (official answer).** `Problems in Gravitation.ipynb` Exercise 3 (two planets): the official solution notebook sets
$$\text{Eq}\left(-\frac{GM_1m}{d_1} - \frac{GM_2m}{d_2} + \tfrac12 m v_e^2,\; 0\right) \quad\Longrightarrow\quad v_e = \sqrt{2G\left(\frac{M_1}{d_1} + \frac{M_2}{d_2}\right)}.$$
*Source: `project/extracted/notebooks/Exercises_and_Solutions_Solutions_in_Gravitation_ipynb.txt`.*

**Verification.** If the two planets are far apart and $M_2/d_2$ is negligible, the result reduces to the single-planet escape velocity ✓. If the two forces cancel exactly at the launch point, the formula still gives a **non-zero** $v_e$ — the correct physics, because the potential is a saddle point, not a maximum (see §12 note and the note's own control question). Dimensional check: $\sqrt{GM/r} = \mathrm{m/s}$ ✓.

**Common mistakes.** Concluding $v_e = 0$ where the forces balance; forgetting that escape needs *energy*, not zero force; using $v_e = \sqrt{GM/r}$ (that is the circular speed).

**Exam link.** Note §"Kontrolspørgsmål" asks this explicitly ("Kræfterne fra to planeter ophæver hinanden. Er undvigelsesfarten så nul? Nej."), and it is a natural multiple-choice trap.

### PC7 — Radial throw: greatest height reached

**Recognition.** "A ball is thrown straight up with speed $v_0$ from the surface of a planet; how high does it reach?" — and, crucially, whether the throw speed is *comparable to* the escape speed (then $mgh$ is wrong).

**Method.** Energy conservation with the turning point at $v=0$.

**Solution steps.**
1. $\tfrac12mv_0^2 - GMm/R = -GMm/r_{\max}$.
2. Rearrange to the form the sheets ask for: $\dfrac{1}{r_{\max}} = \dfrac{1}{R} - \dfrac{v_0^2}{2GM}$.
3. $h = r_{\max} - R$.
4. Sanity check: for $v_0 \ll v_{\text{esc}}$, $h \approx v_0^2/(2g_0)$; for $v_0 \ge v_{\text{esc}}$, no turning point (escape).

**Worked example (official answer).** Danish note, Example 2 (radial throw at $8.0$ km/s from Earth's surface, $\mu = GM_\oplus = 3.982\times10^{14}\ \mathrm{m^3/s^2}$, $R_\oplus = 6.37\times10^6$ m):
- $1/r_{\max} = 1/(6.37\times10^6) - (8.0\times10^3)^2/(2\times3.982\times10^{14}) = 1.5699\times10^{-7} - 8.0362\times10^{-8} = 7.6629\times10^{-8}\ \mathrm{m^{-1}}$.
- $r_{\max} = \mathbf{1.305\times10^7\ \mathrm{m}}$; $h = r_{\max} - R_\oplus = \mathbf{6.68\times10^6\ \mathrm{m}}$ (official note values).
*Source: `project/extracted/text/allSlides_noter_06_gravitation_Copy_html.txt`, Example 2.*

**Verification.** Limiting case: if the throw were slow, $h \to v_0^2/2g_0 = 6.4\times10^7/19.62 = 3.26\times10^6$ m — the exact answer is *larger*, as it must be, because gravity weakens with height. ✓ Consistency: $v_0 = 8.0$ km/s is below $v_{\text{esc}} = 11.2$ km/s, so a finite $r_{\max}$ exists ✓.

**Common mistakes.** Using $mgh$ for a 6.7 Mm throw (it underestimates by a factor $R/(R+h) = 0.49$ — a factor of two!); computing $h = r_{\max}$ instead of $r_{\max}-R$; forgetting that $r$ is measured from the centre.

**Exam link.** Directly parallels PC3 (given $g$ find $R$) and PC6 (escape is the $v_0 \to v_{\text{esc}}$ limit of this formula).

### PC8 — Flyby / grazing encounter (energy **and** angular momentum)

**Recognition.** "A body passes a planet with impact parameter $b$; find its speed at closest approach and its speed far away." Two unknowns → two conserved quantities.

**Method.** Energy: $\tfrac12mv_1^2 - GMm/r_1 = \tfrac12mv_2^2 - GMm/r_2$. Angular momentum: $L = m b v_\infty$ far away, $L = m r_{\min} v_{\min}$ at closest approach (where $v$ is perpendicular to $\vec r$).

**Solution steps.**
1. Write $L_{\text{far}} = m b v_\infty$ (impact parameter $b$ = perpendicular distance from the centre to the incoming *line of motion*, not the distance to the body at closest approach).
2. At closest approach $r_{\min}=R$ (grazing the surface): $L = m R v_{\text{surf}}$.
3. Equate: $b v_\infty = R v_{\text{surf}}$.
4. Energy between infinity (where $U=0$, $v=v_\infty$) and the surface.
5. Solve the two equations for $v_\infty$ and $v_{\text{surf}}$.

**Worked example (official answer).** `Problems in Gravitation.ipynb` Exercise 4 (grazing flyby): the official solution notebook uses
$$\text{Eq}\left(\tfrac12 m v_1^2,\; -\frac{GMm}{R} + \tfrac12 m v_2^2\right),\qquad \text{Eq}\left(3R\,m v_1,\; R\,m v_2\right) \quad\Longrightarrow\quad v_2 = 3v_1,\;\; v_1 = \sqrt{\frac{GM}{4R}}.$$
With $R = 6.37\times10^6$ m and $\mu = 3.982\times10^{14}\ \mathrm{m^3/s^2}$: $v_1 = v_\infty = \mathbf{3.95\ \mathrm{km/s}}$ and $v_2 = v_{\text{surface}} = \mathbf{11.9\ \mathrm{km/s}}$ (official note values, note §9 Problem 4).
*Sources: `.../Solutions_in_Gravitation_ipynb.txt` and `allSlides_noter_06_gravitation_Copy_html.txt`.*

**Verification.** $v_{\text{surface}} = 11.9$ km/s exceeds the surface escape velocity $11.2$ km/s — but the object is *grazing*, not escaping, because it is not radial and it still has angular momentum: a non-zero $L$ keeps the orbit bound. ✓ Plausibility: the speed increase from 3.95 to 11.9 km/s is exactly the speed-up a gravity assist delivers — the mechanism behind the Voyager and Cassini flybys discussed in the Lecture-6 deck.

**Common mistakes.** Using $b$ where $r_{\min}$ belongs, or vice versa; forgetting that $v \perp \vec r$ only at the apsides; thinking "close pass ⇒ escape"; applying energy conservation but not angular-momentum conservation (or vice versa).

**Exam link.** The Lecture-6 deck's "planetary slingshot / gravity assist" slide is the physics behind it; this is the "hard" exercise of the set.

### PC9 — Central mass from an orbital period (Kepler III inverted)

**Recognition.** "The Moon orbits the Earth with period $T$ at distance $r$; find the Earth's mass." Also: "a planet orbits a star with period $T$; find the orbital radius."

**Method.** $M = 4\pi^2r^3/(GT^2)$ or $r = (GMT^2/4\pi^2)^{1/3}$.

**Solution steps.**
1. Convert $T$ to seconds (days $\times 86400$).
2. $M = 4\pi^2r^3/(GT^2)$.
3. Or invert: $r = (GM T^2/4\pi^2)^{1/3}$.

**Worked example (official answer).** Danish note, Example 5 (Earth's mass from the Moon): $r = 3.84\times10^8$ m, $T = 27.3$ døgn $= 2.35872\times10^6$ s, $G = 6.67\times10^{-11}$:
$M = 4\pi^2(3.84\times10^8)^3/(6.67\times10^{-11}\times(2.35872\times10^6)^2) = \mathbf{6.02\times10^{24}\ \mathrm{kg}}$ (official note value; the note's own table lists $5.97\times10^{24}$ kg for the Earth, i.e. ~0.8 % apart, consistent with rounding of $T$ and $r$).
*Source: `allSlides_noter_06_gravitation_Copy_html.txt`, Example 5.*

**Verification.** A mass of $6.02\times10^{24}$ kg matches the accepted $5.97\times10^{24}$ kg ✓. Dimensional: $4\pi^2r^3/(GT^2) = \mathrm{m^3}/[(\mathrm{m^3kg^{-1}s^{-2}})(\mathrm{s^2})] = \mathrm{kg}$ ✓.

**Common mistakes.** Forgetting to convert days to seconds (a factor of 86400, and the error propagates as $T^2$); confusing $a$ with $r$ for an elliptical orbit; using $M+m$ when the masses are comparable.

**Exam link.** The exam-training 2025 paper Q10 is exactly this in the inverse direction.

### PC10 — Elliptical orbit: geometry, apsis speeds, and where is the central mass?

**Recognition.** "The satellite is at point P with velocity v; where is the Earth?" or "find the speed at perigee and apogee given $r_p$ and $r_a$."

**Method.** Ellipse geometry ($r_p = a(1-e)$, $r_a = a(1+e)$, $a = (r_p+r_a)/2$), angular momentum at the apsides ($r_pv_p = r_av_a$), and vis-viva $v^2 = GM(2/r-1/a)$.

**Solution steps.**
1. From the figure, identify the two apsides and the position of the focus.
2. $a = (r_p+r_a)/2$, $e = (r_a-r_p)/(r_a+r_p)$.
3. Vis-viva at each apsis: $v_p = \sqrt{GM(2/r_p - 1/a)}$, $v_a = \sqrt{GM(2/r_a - 1/a)}$.
4. Check the ratio: $v_p/v_a = r_a/r_p$.
5. The central mass is at the **focus**, on the side of the *apoapsis* (the far end), not at the ellipse centre.

**Worked example (official answer).** Danish note, Example 6: an orbit with $r_p = 2R_\oplus$ and $r_a = 6R_\oplus$, so $a = 4R_\oplus$:
- $v_p = \sqrt{GM(2/(2R) - 1/(4R))} = \sqrt{3GM/(4R)} = \mathbf{6.85\ \mathrm{km/s}}$.
- $v_a = \sqrt{GM(2/(6R) - 1/(4R))} = \sqrt{GM/(12R)} = \mathbf{2.28\ \mathrm{km/s}}$.
- Ratio $v_p/v_a = 3 = r_a/r_p$ ✓ (official note states the ratio is 3).
*Source: `allSlides_noter_06_gravitation_Copy_html.txt`, Example 6.*

**Verification.** The vis-viva apsis ratio is $v_p/v_a = (1+e)/(1-e)$, which is identically $r_a/r_p$ (since $r_a/r_p = a(1+e)/a(1-e)$). With $e = (6-2)/(6+2) = 0.5$ this gives $v_p/v_a = 1.5/0.5 = 3 = r_a/r_p = 6R/2R$ ✓, and the note's printed speeds give $6.85/2.28 = 3.005$ ✓. Independently, $v_p = \sqrt{GM\cdot3/(4R)} = \sqrt{3.982\times10^{14}\times3/(4\times6.37\times10^6)} = 6847\ \mathrm{m/s}$ ✓ and $v_a = \sqrt{GM/(12R)} = 2282\ \mathrm{m/s}$ ✓. The angular-momentum relation is satisfied too: $r_pv_p = 2R\times6847 = 8.72\times10^{10}$ and $r_av_a = 6R\times2282 = 8.72\times10^{10}$ ✓. **All three independent routes — vis-viva, the eccentricity ratio, and conservation of angular momentum — give the same answer, so the note's example is fully self-consistent.**

**Common mistakes.** Placing the central mass at the ellipse centre; using $\sqrt{GM/r}$ as the local speed; using $r$ instead of $a$ in Kepler's third law; assuming the speed is zero at apoapsis.

**Exam link.** The 202412 exam Q9 asks exactly the "where is the Earth?" question on an elliptical orbit with six labelled points; **official answer D**. The note's "Fem typiske fejl" list is written around this family of errors.

### PC11 — Non-dimensional orbit simulation and the escape threshold

**Recognition.** "Simulate the motion; for which initial speed does the object escape rather than fall back?" The trick is that the *dimensionless* initial conditions are given, and the escape threshold must be found from the energy.

**Method.** Scale everything by $R$ and $v_0 = \sqrt{GM/R}$; integrate $\ddot{\vec r} = -GM\vec r/r^3$ with a terminal event on the planet's surface.

**Solution steps.**
1. Non-dimensionalise: $X = x/R$, $Y = y/R$, $V_X = v_x/v_0$, $V_Y = v_y/v_0$, $t_0 = \sqrt{R^3/GM}$.
2. Specific energy: $\varepsilon = \tfrac12(V_X^2+V_Y^2) - 1/\sqrt{X^2+Y^2}$.
3. Escape criterion: $\varepsilon \ge 0$.
4. For the start $(X,Y,V_X,V_Y) = (2,0,0,1)$: $\varepsilon = \tfrac12(0+1) - 1/2 = 0$ — **exactly** the escape boundary. Escape requires $V_Y > 1$.
5. Circular orbit at the same start: $V_Y = 1/\sqrt2 \approx 0.707$.
6. Numerically integrate with `solve_ivp(..., atol=1e-8, rtol=1e-8)` and a terminal event on $1 - X^2 - Y^2 = 0$ (planet surface) or on $Y = 0$ with `direction = 1` (period).

**Worked example (official answer).** `Problems in Gravitation.ipynb` Exercise 5 / `Solutions in Gravitation.ipynb`: the official notebook's threshold is **$V_Y > 1$** (critical value 1, boundary $\varepsilon = 0$), and the official integration uses `atol=1e-8, rtol=1e-8` with a terminal `hit` event on $1.0 - X^2 - Y^2$.
*Source: `project/extracted/notebooks/Exercises_and_Solutions_Solutions_in_Gravitation_ipynb.txt`.*

**Verification.** At $V_Y = 1$, $\varepsilon = 0$ exactly, which is the parabolic case — the object recedes to infinity with $v \to 0$ ✓. The circular value $V_Y = 1/\sqrt2$ reproduces the analytic circular speed at $r = 2R$: $v_{\text{circ}} = \sqrt{GM/(2R)} = v_0/\sqrt2$ ✓.

**Common mistakes.** Using $\tfrac12(V_X+V_Y)^2$ instead of $\tfrac12(V_X^2+V_Y^2)$ for the kinetic energy — this is exactly the error flagged in the note's errata for Hint 2 of the course exercise, and it changes the answer. Using the wrong escape criterion. Ignoring that $V_Y=1$ is exactly marginal.

**Exam link.** The note's §9 gives the full worked solutions to all five `Problems in Gravitation` problems, including this one; the error list for Hint 2 is printed in the note.

### PC12 — Satellite launched at half the escape velocity: altitude and impact speed

**Recognition.** "The satellite has a speed equal to half the escape velocity; find its altitude; then it is stopped and falls to the ground; find the impact speed."

**Method.** Two energy/Newton steps: (i) circular-orbit condition for the altitude, (ii) energy conservation for the free fall.

**Solution steps.**
1. $v_{\text{esc}} = \sqrt{2GM/R}$; the satellite speed is $v = v_{\text{esc}}/2 = \sqrt{GM/(2R)}$.
2. Circular orbit: $mv^2/(R+h) = GMm/(R+h)^2 \Rightarrow v^2(R+h) = GM \Rightarrow R+h = GM/v^2 = 2R$, so $h = R$.
3. Impact speed from $R+h = 2R$ down to $R$: $-\frac{GMm}{R+h} = -\frac{GMm}{R} + \tfrac12mv^2 \Rightarrow v_{\text{impact}} = \sqrt{GM/R}$.

**Worked example (official answer).** `project/extracted/notebooks/Unfilled_Notebooks_Gravitation_notebook_ipynb.txt`, Example 1 (Cells 3–9). The notebook's symbolic answers are: $v_{\text{esc}} = \sqrt{2GM/R}$; $v = v_{\text{esc}}/2$; the altitude equation `Eq(m*v**2/(R+h), G*M*m/(R+h)**2)` giving **$h = R$**; and the free-fall equation `Eq(-G*M*m/(R+h), -G*M*m/R + Rational(1,2)*m*v**2)` giving **$v_{\text{impact}} = \sqrt{GM/R}$**.
Evaluating with the notebook's own constants ($G = 6.67\times10^{-11}$, $M = 5.97\times10^{24}$ kg, $R = 6370\times10^3$ m): $v_{\text{esc}} = 11.18$ km/s, $v = 5.59$ km/s, **$h = 6370$ km** (i.e. $r = 2R = 12740$ km), **$v_{\text{impact}} = 7.91$ km/s**.

**Verification.** $v_{\text{impact}} = \sqrt{GM/R} = v_{\text{circ}}$ at the surface — a beautiful consistency: dropping the satellite from rest at $2R$ gives it exactly the surface circular speed, because $\Delta U = GMm/(2R)$ equals the surface-orbit kinetic energy $GMm/(2R)$ ✓. And $h = R$ because $v = v_{\text{esc}}/2 \Rightarrow v^2 = GM/(2R) \Rightarrow r = GM/v^2 = 2R$ ✓.

**Common mistakes.** Using $mgh$ for the drop from 6370 km (wrong by a factor $R/(R+h) = 0.5$); forgetting that the impact speed equals the *surface circular speed* and therefore is *below* the escape speed.

**Exam link.** Structurally identical to the note's Example 4 (energy budget for a probe reaching a 400 km orbit) and to exam items asking for an "orbital transfer" speed.

---

## 6. Common misconceptions and traps

1. **"The gravitational force is the same on both bodies, so they accelerate equally."** *Wrong:* the *forces* are equal and opposite, but $F = ma$ gives $a = G M/r^2$ for the test mass, independent of its own mass. The larger mass moves less. *Correct:* equal forces, unequal accelerations; only in the limit $m_1=m_2$ are the accelerations equal in magnitude.
2. **"Weight is the same everywhere, it is $mg = 9.81$ N per kg."** *Wrong:* weight $= mg$ varies with $g$; at 400 km $g = 8.69\ \mathrm{m/s^2}$, and on Venus $g = 8.87\ \mathrm{m/s^2}$, on the Moon $1.62$. *Correct:* mass is invariant, weight is local; state which $g$ you use.
3. **"Mass and weight are the same thing."** *Wrong:* mass is an intrinsic property in kg; weight is a force in N and depends on $g$. *Correct:* 1 kg on Earth and 1 kg on the Moon have the same mass but different weights ($9.81$ N vs $1.62$ N).
4. **"Astronauts in orbit are weightless because there is no gravity up there."** *Wrong:* $g$ at the ISS is 89 % of the surface value. *Correct:* they are weightless because they and the station are in *free fall* together — the support force is zero, the gravitational force is not.
5. **"Use $r$ = height above the surface."** *Wrong:* every formula in the topic uses $r$ = distance from the **centre**; $r = R+h$. *Correct:* convert first. (First entry in the note's "Fire typiske fejl".)
6. **"The potential energy is negative, so the gravitational energy decreases as the object falls."** *Wrong:* $U<0$ is only a statement about the zero point; as the object falls $U$ becomes *more* negative, i.e. it *decreases*, but the total energy $E=K+U$ is constant, and $K$ increases. *Correct:* negative $U$ with zero at infinity; compare $E$, not $U$ alone. (Third entry in the note's error list.)
7. **"The speed in an orbit is $v = \sqrt{GM/r}$ everywhere."** *Wrong:* that is the *circular* speed at radius $r$. On an ellipse use the vis-viva equation $v^2 = GM(2/r-1/a)$. *Correct:* $\sqrt{GM/r}$ is only valid for a circular orbit. (Second entry in the note's error list.)
8. **"At the apoapsis the satellite stops."** *Wrong:* only the *radial* velocity component vanishes there; the tangential component is $v_a = \sqrt{GM/(12R)} = 2.28$ km/s in the note's example. *Correct:* $L = m r v_\perp$ is conserved; the satellite is fastest at periapsis and slowest at apoapsis, but never at rest.
9. **"Where the two planets' gravity cancels, the escape velocity is zero."** *Wrong:* the forces cancel but the *potentials* do not; the point is a saddle point, not a maximum. *Correct:* $v_e = \sqrt{2G(M_1/r_1+M_2/r_2)} > 0$.
10. **"Higher orbit means higher speed."** *Wrong:* $v = \sqrt{GM/r}$ *decreases* with $r$; the *period* increases ($T\propto r^{3/2}$). *Correct:* a higher orbit is slower but takes longer and has a higher (less negative) total energy, which is why climbing to it costs fuel.
11. **"Escape velocity is 11.2 km/s, so that is the speed I need to have at the surface."** *Wrong:* 11.2 km/s is the speed needed for a *ballistic* (engine-off) escape from the surface; a rocket with continuous thrust never reaches that speed and still escapes. *Correct:* the statement is about *total energy* per unit mass, not about any instantaneous speed.
12. **"Kepler's third law is $T^2 \propto r^3$."** *Wrong:* it is $T^2 \propto a^3$ with $a$ the semi-major axis; $r$ only equals $a$ for a circle. *Correct:* use $a$ for ellipses.
13. **"Use $L = mrv$."** *Wrong:* only if $v \perp \vec r$; in general $L = m r v_\perp$. *Correct:* use the perpendicular component (fourth entry in the note's error list).
14. **"The Earth is at the centre of the elliptical orbit."** *Wrong:* the central mass sits at a **focus**. *Correct:* the centre of the ellipse is the midpoint of the major axis, and the focus is displaced from it by $ae$.
15. **"A body must move faster than the circular speed to escape."** *Wrong:* it must have $E \ge 0$, i.e. $v \ge \sqrt2\,v_{\text{circ}}$ at the same radius — but a *radial* launch needs exactly $\sqrt2 v_{\text{circ}}$ while a tangential launch needs $v_{\text{esc}}$; the threshold depends on the direction. *Correct:* use the energy criterion; note that $\sqrt2 v_{\text{circ}}$ is the *radial* escape speed from the same radius.
16. **"Tides are caused by the Moon's gravity pulling harder on the near side."** *Wrong (incomplete):* that is only half of it. *Correct:* the tide is the *difference* in $g$ between the near and far ends, $\Delta g \approx 2GM\ell/r^3$; because the gradient falls as $1/r^3$, the Moon produces ~2.2× the solar tide despite being 27 million times less massive.
17. **"Gravity is a force, so it does work and is not conservative."** *Wrong:* gravity *is* conservative; it does work, but the work depends only on the endpoints. *Correct:* $W = -\Delta U$; path-independence is the definition of conservativeness.
18. **"A scale reads your mass, so it must read the same on the Moon."** *Wrong:* a scale measures the contact force and divides by a nominal $g$; it would read the same *mass*, but only because the division is by the same nominal $g$ — the *force* it measures is different. *Correct:* distinguish the measured force from the reported mass.
19. **"Inside a solid planet the gravitational field is zero because the mass is 'used up'."** *Wrong:* only the mass *outside* radius $r$ contributes to the field at $r$ (shell theorem), so the interior field is set by the enclosed mass. *Correct:* for uniform density $g(r) = \tfrac43\pi G\rho r$, rising linearly from 0 at the centre.
20. **"Newton's law of gravitation is exact everywhere."** *Wrong:* it is exact in its domain (point masses, slow speeds, weak fields) but fails for light and near black holes. *Correct:* GR is the generalisation; $R_S = 2GM/c^2$ marks where the two descriptions diverge.

---

## 7. Calculator specifications

Five calculators. All follow the `Phys.calculator(spec)` contract in `project/docs/CONVENTIONS.md` §6: `solve(v)` returns `{ result, steps, method, warning }` on success or `{ error, steps }` on invalid input; `steps` entries are HTML fragments and may contain inline `$...$` math; `result` is plain text via `Phys.num(x, "unit", digits)`.

**Shared validation rules (apply to every calculator below).**
- The **first numeric field** in each `fields` array is a strictly positive, physically impossible-to-be-negative quantity (a mass, a length, a radius or a distance). This is deliberate: the headless harness `project/tools/calc_harness.js` calls `solve()` directly with the first numeric field set to `-123456789`, bypassing the browser UI, and requires an `{ error: ... }` return.
- `solve()` performs its own physical validation as its first action; the `min`/`max` attributes on fields are UI affordances only and must not be relied on.
- Any field that may legitimately be negative (a velocity component, a signed height relative to a datum, a force component) is placed **after** the first field and is range-checked explicitly inside `solve()`.
- Out-of-range behaviour is always an `{ error: "..." }` return with a human-readable message naming the offending quantity and the allowed range. No calculator ever returns `NaN`, `Infinity`, a blank result, or a hard-coded answer.
- Every result states its unit; every calculator shows its own intermediate algebra in `steps`, and adds a **verification step** (dimensional check or limiting case) as the final entry.
- All constants that a course problem supplies are **fields**, not hard-coded values. In particular `g` is an input wherever the problem supplies it (CONVENTIONS §9 rule 3).

---

### CALC-1 `gravitation-force-between-masses`

| item | value |
|---|---|
| **id** | `gravitation-force-between-masses` |
| **title** | Gravitational force between two masses |
| **governing equation** | $\displaystyle F = G\,\frac{m_1 m_2}{r^2},\qquad \vec F_{1\to2} = -G\,\frac{m_1 m_2}{r^3}(\vec r_2-\vec r_1)$ |
| **unknown solved for** | the magnitude $F$ of the mutual gravitational force (and, optionally, the resulting accelerations $a_1, a_2$) |

**Exact input fields**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `m1` | Mass $m_1$ | kg | 5.97e24 | any (text input for exponents) | $0 < m_1 \le 10^{34}$ kg |
| `m2` | Mass $m_2$ | kg | 7.35e22 | any | $0 < m_2 \le 10^{34}$ kg |
| `r` | Separation $r$ (centre to centre) | m | 3.84e8 | any | $r \ge 1\times10^{-12}$ m and $r \le 10^{16}$ m |
| `G` | Gravitational constant $G$ | N·m²/kg² | 6.67e-11 | any | $10^{-12} \le G \le 10^{-9}$ |

**Solve algorithm (plain steps).**
1. Validate: `m1 > 0`, `m2 > 0`, `r >= 1e-12`, `G` in range, all finite. Otherwise return `{ error }` naming the field.
2. Compute $\mu_1 = G m_1$ and $\mu_2 = G m_2$.
3. Compute $F = \mu_1\mu_2/r^2$.
4. Compute the accelerations $a_1 = F/m_1 = Gm_2/r^2$ and $a_2 = F/m_2 = Gm_1/r^2$ (they differ unless $m_1 = m_2$).
5. Compute the surface-to-surface alternative only if the user also supplies a radius; otherwise skip.
6. Return `result` = `Phys.num(F, "N", 4)`, plus the two accelerations as extra lines.

**Validation rules and errors.**
- `m1 <= 0` → `{ error: "Mass m₁ must be a positive number." }`
- `m2 <= 0` → `{ error: "Mass m₂ must be a positive number." }`
- `r < 1e-12` → `{ error: "Separation r must be at least 1×10⁻¹² m." }`
- `r > 1e16` → `{ error: "Separation r above 10¹⁶ m is outside the range where the point-mass model is meaningful." }`
- `G` outside $[10^{-12},10^{-9}]$ → `{ error: "G must be between 1×10⁻¹² and 1×10⁻⁹ N·m²/kg²." }`

**Intermediate steps displayed.**
- `$F = G m_1 m_2 / r^2 = (${G})(${m1})(${m2})/(${r})^2$`
- `$Gm_1 = ${mu1}\ \mathrm{N\,m^2/kg},\quad Gm_2 = ${mu2}\ \mathrm{N\,m^2/kg}$`
- `$F = ${F}\ \mathrm{N}$`
- `$a_1 = F/m_1 = ${a1}\ \mathrm{m/s^2},\quad a_2 = F/m_2 = ${a2}\ \mathrm{m/s^2}$`
- *Verification:* "Dimensional check: $[G m_1 m_2/r^2] = \mathrm{N\,m^2/kg^2}\cdot\mathrm{kg^2}/\mathrm{m^2} = \mathrm{N}$ ✓"

**Explanation of method.** Newton's law of universal gravitation applied to two point masses (or spherically symmetric bodies measured from their centres). The force is attractive, so the direction is always along the line joining the centres; only the magnitude is computed here.

**Verification.** Dimensional analysis as above. Limiting case: if $m_2 \ll m_1$, then $a_1 \to 0$ (the heavy body barely accelerates) while $a_2 = Gm_1/r^2$ stays finite — the calculator shows exactly this, which is the direct rebuttal of misconception 1 in §6.

**Worked test case (expected answer).** $m_1 = 5.97\times10^{24}$ kg (Earth), $m_2 = 7.35\times10^{22}$ kg (Moon), $r = 3.84\times10^8$ m, $G = 6.67\times10^{-11}$:
$F = 6.67\times10^{-11}\times5.97\times10^{24}\times7.35\times10^{22}/(3.84\times10^8)^2 = 1.9842\times10^{20}$ N; $a_1 = 3.32\times10^{-5}\ \mathrm{m/s^2}$; $a_2 = 2.70\times10^{-3}\ \mathrm{m/s^2}$.
The harness probe sets `m1 = -123456789` → must return `{ error: "Mass m₁ must be a positive number." }`.

---

### CALC-2 `gravitation-field-strength`

| item | value |
|---|---|
| **id** | `gravitation-field-strength` |
| **title** | Gravitational field strength and the height at which it halves |
| **governing equation** | $\displaystyle g(r) = \frac{GM}{r^2} = g_0\left(\frac{R}{r}\right)^2,\qquad r = R+h,\qquad h_{1/2} = (\sqrt2-1)\,R$ |
| **unknown solved for** | the local field strength $g$ at radius $r$ (or altitude $h$), and the altitude at which $g$ has dropped to a chosen fraction of the surface value |

**Exact input fields**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `M` | Central mass $M$ | kg | 5.97e24 | any | $0 < M \le 10^{34}$ kg |
| `R` | Body radius $R$ | m | 6.37e6 | any | $R \ge 1\times10^{3}$ m and $R \le 10^{14}$ m |
| `r` | Distance from centre $r$ | m | 6.77e6 | any | $r \ge R$ and $r \le 10^{16}$ m |
| `G` | Gravitational constant $G$ | N·m²/kg² | 6.67e-11 | any | $10^{-12} \le G \le 10^{-9}$ |

**Solve algorithm (plain steps).**
1. Validate $M>0$, $R \ge 10^3$ m, $r \ge R$ (a point *inside* the body is outside the point-mass formula's validity — return an error pointing the user to the interior formula $\tfrac43\pi G\rho r$), $G$ in range.
2. Compute the surface value $g_0 = GM/R^2$.
3. Compute $g(r) = GM/r^2$.
4. Compute the ratio $g(r)/g_0 = (R/r)^2$ and the corresponding percentage.
5. Compute the altitude at which the field is half the surface value: $h_{1/2} = (\sqrt2-1)R$.
6. Also report the altitude $h = r - R$ corresponding to the chosen $r$.

**Validation rules and errors.**
- `M <= 0` → `{ error: "Central mass M must be a positive number." }`
- `R < 1e3` → `{ error: "Body radius R must be at least 1×10³ m." }`
- `r < R` → `{ error: "Distance r must satisfy r ≥ R: the formula GM/r² is the exterior field. Inside a uniform body use g = (4/3)πGρr." }`
- `G` out of range → `{ error: "G must be between 1×10⁻¹² and 1×10⁻⁹ N·m²/kg²." }`

**Intermediate steps displayed.**
- `$g_0 = GM/R^2 = (${G})(${M})/(${R})^2 = ${g0}\ \mathrm{m/s^2}$`
- `$g(r) = GM/r^2 = ${g}\ \mathrm{m/s^2}$`
- `$g(r)/g_0 = (R/r)^2 = (${R}/${r})^2 = ${ratio}$ → ${pct}\ %\ \text{of the surface value}$`
- `$h_{1/2} = (\sqrt2-1)R = 0.4142\times(${R}) = ${hhalf}\ \mathrm{m}$`
- `$h = r - R = ${h}\ \mathrm{m}$`
- *Verification:* "Dimensional check: $[GM/r^2] = \mathrm{m^3kg^{-1}s^{-2}}\cdot\mathrm{kg}/\mathrm{m^2} = \mathrm{m\,s^{-2}}$ ✓"

**Explanation of method.** The exterior field of a spherically symmetric body falls as $1/r^2$ with $r$ measured from the **centre**, so the altitude $h$ enters only through $r = R+h$. The halving height follows from setting $g(r) = g_0/2$, i.e. $r = \sqrt2 R$.

**Verification.** Limiting case: at $r = R$ the result must return exactly $g_0$ (the ratio equals 1). The calculator checks this internally and appends "Limit check: $r = R$ gives $g = g_0$ ✓" when $r$ and $R$ are within 0.1 % of each other.

**Worked test case (expected answer).** Venus, $M = 4.87\times10^{24}$ kg, $R = 6.05\times10^6$ m: $g_0 = 8.87\ \mathrm{m/s^2}$ (official note Example 1); $h_{1/2} = 0.4142\times6.05\times10^6 = 2.51\times10^6$ m ≈ 2500 km (official note value). The harness probe sets `M = -123456789` → `{ error: "Central mass M must be a positive number." }`.

---

### CALC-3 `gravitation-potential-energy`

| item | value |
|---|---|
| **id** | `gravitation-potential-energy` |
| **title** | Gravitational potential energy and the work to change altitude |
| **governing equation** | $\displaystyle U(r) = -\frac{GMm}{r},\qquad \Delta U = GMm\left(\frac1{r_1}-\frac1{r_2}\right) = m g_0 h\,\frac{R}{R+h}$ |
| **unknown solved for** | the potential-energy difference $\Delta U$ between two radii (or between a surface and an altitude), together with the exact-vs-$mgh$ comparison and the work done by gravity |

**Exact input fields**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `m` | Test mass $m$ | kg | 130 | 1 | $0 < m \le 10^{20}$ kg |
| `M` | Central mass $M$ | kg | 5.97e24 | any | $0 < M \le 10^{34}$ kg |
| `R` | Body radius $R$ (radius at $r_1$) | m | 6.37e6 | any | $R \ge 10^{3}$ m and $R \le 10^{14}$ m |
| `r2` | Outer distance from centre $r_2$ | m | 6.77e6 | any | $r_2 \ge R$ and $r_2 \le 10^{16}$ m |
| `G` | Gravitational constant $G$ | N·m²/kg² | 6.67e-11 | any | $10^{-12} \le G \le 10^{-9}$ |

**Solve algorithm (plain steps).**
1. Validate $m > 0$, $M > 0$, $R \ge 10^3$ m, $r_2 \ge R$, $G$ in range.
2. Compute $U_1 = -GMm/R$ and $U_2 = -GMm/r_2$.
3. $\Delta U = U_2 - U_1$.
4. Compute the exact altitude form $\Delta U_{\text{exact}} = m g_0 h R/(R+h)$ with $h = r_2 - R$ and $g_0 = GM/R^2$.
5. Compute the approximation $\Delta U_{mgh} = m g_0 h$.
6. Compute the relative error of the approximation, $(mgh - \Delta U_{\text{exact}})/\Delta U_{\text{exact}}$.
7. Compute the work done **by** gravity, $W_{\text{grav}} = -\Delta U$, and state the sign convention: positive $W_{\text{grav}}$ means gravity did positive work (a fall); moving outward costs energy.
8. Return `result` = `Phys.num(deltaU, "J", 4)` with the sign stated.

**Validation rules and errors.**
- `m <= 0` → `{ error: "Test mass m must be a positive number." }`
- `M <= 0` → `{ error: "Central mass M must be a positive number." }`
- `R < 1e3` → `{ error: "Body radius R must be at least 1×10³ m." }`
- `r2 < R` → `{ error: "Outer distance r₂ must be ≥ R (the outer point must not be inside the body)." }`
- `G` out of range → `{ error: "G must be between 1×10⁻¹² and 1×10⁻⁹ N·m²/kg²." }`

**Intermediate steps displayed.**
- `$U_1 = -GMm/R = ${U1}\ \mathrm{J},\qquad U_2 = -GMm/r_2 = ${U2}\ \mathrm{J}$`
- `$\Delta U = U_2-U_1 = ${dU}\ \mathrm{J}$`
- `$g_0 = GM/R^2 = ${g0}\ \mathrm{m/s^2},\quad h = r_2-R = ${h}\ \mathrm{m}$`
- `$\Delta U_{\text{exact}} = m g_0 h\,\dfrac{R}{R+h} = ${dUexact}\ \mathrm{J}$`
- `$\Delta U_{mgh} \approx m g_0 h = ${dUmgh}\ \mathrm{J}\quad$ (relative error ${err} %)`
- `$W_{\text{grav}} = -\Delta U = ${Wgrav}\ \mathrm{J}$ (work done by gravity; positive = falling)`
- *Verification:* "Dimensional check: $[GMm/r] = \mathrm{m^3kg^{-1}s^{-2}}\cdot\mathrm{kg^2}/\mathrm{m} = \mathrm{kg\,m^2s^{-2}} = \mathrm{J}$ ✓"

**Explanation of method.** Gravity is conservative, so the change in potential energy depends only on the endpoints. The zero of $U$ is placed at infinity, which is why both $U_1$ and $U_2$ are negative while $\Delta U$ for an outward move is positive. The calculator always shows the exact $1/r$ form *and* the constant-$g$ approximation with its error, because choosing between them is learning objective #2 of the week-6 lecture.

**Verification.** Limiting case: for $h \ll R$, $\Delta U_{\text{exact}} \to m g_0 h$ and the relative error $\to 0$; the calculator prints "Approximation valid (error < 1 %)" when $h/R < 0.01$, and explicitly warns "Do not use $mgh$ at this altitude — the error is ${err} %" when $h/R > 0.1$.

**Worked test case (expected answer).** Probe of mass $m = 130$ kg lifted from Earth's surface to $r_2 = 6.77\times10^6$ m (400 km altitude), $M = 5.97\times10^{24}$ kg, $R = 6.37\times10^6$ m:
- $g_0 = 9.81\ \mathrm{m/s^2}$, $h = 4.00\times10^5$ m.
- $\Delta U_{\text{exact}} = 130\times9.81\times4.00\times10^5\times(6.37/6.77) = 4.803\times10^8$ J (official note value $0.480\times10^9$ J ✓).
- $\Delta U_{mgh} = 5.103\times10^8$ J — the approximation overestimates by 6.3 %.
- $W_{\text{grav}} = -4.803\times10^8$ J (gravity does negative work on an upward lift).
The harness probe sets `m = -123456789` → `{ error: "Test mass m must be a positive number." }`.

---

### CALC-4 `gravitation-escape-velocity`

| item | value |
|---|---|
| **id** | `gravitation-escape-velocity` |
| **title** | Escape velocity from a planet (or from two planets) |
| **governing equation** | $\displaystyle v_{\text{esc}} = \sqrt{\frac{2GM}{r}},\qquad v_{\text{esc,2}} = \sqrt{2G\left(\frac{M_1}{r_1}+\frac{M_2}{r_2}\right)},\qquad v_{\text{esc}} = \sqrt2\,v_{\text{circ}}$ |
| **unknown solved for** | the escape speed, plus the orbital speed at the same radius for comparison, plus the specific energy at launch |

**Exact input fields**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `M` | Central mass $M$ | kg | 5.97e24 | any | $0 < M \le 10^{34}$ kg |
| `r` | Distance from centre $r$ | m | 6.37e6 | any | $r \ge 10^{3}$ m and $r \le 10^{16}$ m |
| `v0` | Launch speed $v_0$ (optional; omit for pure escape speed) | m/s | 0 | 0.1 | $0 \le v_0 \le 10^{9}$ m/s |
| `M2` | Second planet mass $M_2$ (optional) | kg | 0 | any | $0 \le M_2 \le 10^{34}$ kg |
| `r2` | Distance to second planet $r_2$ (optional) | m | 0 | any | $r_2 \ge 10^{3}$ m if $M_2>0$ |
| `G` | Gravitational constant $G$ | N·m²/kg² | 6.67e-11 | any | $10^{-12} \le G \le 10^{-9}$ |

**Solve algorithm (plain steps).**
1. Validate $M > 0$, $r \ge 10^3$ m, $v_0 \ge 0$, $M_2 \ge 0$, $G$ in range. If $M_2 > 0$ then $r_2$ must be $\ge 10^3$ m.
2. Compute the one-planet escape speed $v_{\text{esc}} = \sqrt{2GM/r}$.
3. If $M_2 > 0$, compute the two-planet escape speed $v_{\text{esc,2}} = \sqrt{2G(M/r + M_2/r_2)}$; use this as the headline result.
4. Compute the circular-orbit speed at the same radius $v_{\text{circ}} = \sqrt{GM/r}$ and show $v_{\text{esc}} = \sqrt2\,v_{\text{circ}}$ numerically.
5. If $v_0 > 0$, compute the specific energy $\varepsilon = \tfrac12 v_0^2 - GM/r$ and classify: `E < 0` → bound; `E = 0` → marginal escape; `E > 0` → unbound.
6. If $\varepsilon < 0$, also compute the greatest radius for a radial launch: $1/r_{\max} = 1/r - v_0^2/(2GM)$, and report $h = r_{\max}-r$.
7. Return `result` = `Phys.num(vEsc, "m/s", 5)`.

**Validation rules and errors.**
- `M <= 0` → `{ error: "Central mass M must be a positive number." }`
- `r < 1e3` → `{ error: "Distance r must be at least 1×10³ m." }`
- `v0 < 0` → `{ error: "Launch speed v₀ cannot be negative." }`
- `M2 < 0` → `{ error: "Second mass M₂ cannot be negative." }`
- `M2 > 0 && r2 < 1e3` → `{ error: "Distance r₂ to the second planet must be at least 1×10³ m when M₂ > 0." }`
- `G` out of range → `{ error: "G must be between 1×10⁻¹² and 1×10⁻⁹ N·m²/kg²." }`

**Intermediate steps displayed.**
- `$v_{\text{esc}} = \sqrt{2GM/r} = \sqrt{2(${G})(${M})/(${r})} = ${vEsc}\ \mathrm{m/s}$`
- `$v_{\text{circ}} = \sqrt{GM/r} = ${vCirc}\ \mathrm{m/s},\qquad v_{\text{esc}}/v_{\text{circ}} = ${ratio}$ (should be 1.4142)`
- two-planet line: `$v_{\text{esc,2}} = \sqrt{2G(M/r + M_2/r_2)} = ${vEsc2}\ \mathrm{m/s}$`
- energy line: `$\varepsilon = \tfrac12 v_0^2 - GM/r = ${eps}\ \mathrm{J/kg}$ → ${classification}`
- radial-throw line (only when $\varepsilon<0$): `$\dfrac{1}{r_{\max}} = \dfrac{1}{r}-\dfrac{v_0^2}{2GM} = ${inv}\ \mathrm{m^{-1}} \Rightarrow r_{\max} = ${rmax}\ \mathrm{m},\ h = ${h}\ \mathrm{m}$`
- *Verification:* "Dimensional check: $[GM/r] = \mathrm{m^2s^{-2}}$, so $\sqrt{\cdot}$ is $\mathrm{m\,s^{-1}}$ ✓"

**Explanation of method.** Escape is decided by the **sign of the total mechanical energy**, not by the instantaneous speed. Setting $E = 0$ (the marginal case, $v\to0$ at infinity) gives the escape speed. With two planets the potentials add, so the escape speed is set by the sum of the two potential wells — it does **not** vanish where the two forces happen to cancel.

**Verification.** Two independent checks are shown: (a) $v_{\text{esc}}/v_{\text{circ}}$ must equal $\sqrt2 = 1.41421$; (b) when the user enters $v_0 = v_{\text{esc}}$, the computed $\varepsilon$ must be 0 to within rounding — the calculator prints "Check: entering v₀ = v_esc reproduces ε = 0 ✓" when it does.

**Worked test case (expected answer).** Earth surface: $M = 5.97\times10^{24}$ kg, $r = 6.37\times10^6$ m → $v_{\text{esc}} = \mathbf{11.18\ \mathrm{km/s}}$ (official note value: $11.2$ km/s); $v_{\text{circ}} = 7.91$ km/s; ratio 1.4142. The harness probe sets `M = -123456789` → `{ error: "Central mass M must be a positive number." }`.

---

### CALC-5 `gravitation-circular-orbit`

| item | value |
|---|---|
| **id** | `gravitation-circular-orbit` |
| **title** | Circular orbit: speed, period and altitude |
| **governing equation** | $\displaystyle v_{\text{circ}} = \sqrt{\frac{GM}{r}},\qquad T = 2\pi\sqrt{\frac{r^3}{GM}},\qquad r = R+h$ |
| **unknown solved for** | the orbital speed, the orbital period and the corresponding altitude for a chosen radius — and, in the inverse mode, the radius required for a given period |

**Exact input fields**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `M` | Central mass $M$ | kg | 5.97e24 | any | $0 < M \le 10^{34}$ kg |
| `R` | Body radius $R$ | m | 6.37e6 | any | $R \ge 10^{3}$ m and $R \le 10^{14}$ m |
| `r` | Orbital radius from centre $r$ | m | 6.77e6 | any | $r \ge R$ and $r \le 10^{16}$ m |
| `Tgiven` | Required period (optional; if > 0 the calculator solves for $r$ instead) | s | 0 | 1 | $0 \le T_{\text{given}} \le 10^{10}$ s |
| `G` | Gravitational constant $G$ | N·m²/kg² | 6.67e-11 | any | $10^{-12} \le G \le 10^{-9}$ |

**Solve algorithm (plain steps).**
1. Validate $M>0$, $R\ge10^3$ m, $r\ge R$, $T_{\text{given}}\ge0$, $G$ in range.
2. If $T_{\text{given}} > 0$: solve $r = (GM T^2/4\pi^2)^{1/3}$; check $r \ge R$ (otherwise the requested period is inside the planet — error); then use this $r$.
3. Compute $v = \sqrt{GM/r}$.
4. Compute $T = 2\pi r/v$ (and check it against $2\pi\sqrt{r^3/GM}$).
5. Compute the altitude $h = r - R$ and the local field $g(r) = GM/r^2$ as a percentage of $g_0 = GM/R^2$.
6. Compute the orbital energy $E = -GMm/(2r)$ per unit mass $\varepsilon = -GM/(2r)$ and show $\varepsilon = -\tfrac12 v^2$.
7. Return `result` = `Phys.num(T, "s", 5)` plus the speed line.

**Validation rules and errors.**
- `M <= 0` → `{ error: "Central mass M must be a positive number." }`
- `R < 1e3` → `{ error: "Body radius R must be at least 1×10³ m." }`
- `r < R` → `{ error: "Orbital radius r must be ≥ R (the orbit must lie outside the body)." }`
- `Tgiven > 0` and the resulting `r < R` → `{ error: "A period of ${Tgiven} s corresponds to r = ${r} m, which lies inside the body of radius ${R} m — no circular orbit exists there." }`
- `G` out of range → `{ error: "G must be between 1×10⁻¹² and 1×10⁻⁹ N·m²/kg²." }`

**Intermediate steps displayed.**
- `$r = R+h = (${R}) + (${r}-${R}) = ${r}\ \mathrm{m}$`
- `$v_{\text{circ}} = \sqrt{GM/r} = \sqrt{(${G})(${M})/(${r})} = ${v}\ \mathrm{m/s}$`
- `$T = 2\pi r/v = 2\pi(${r})/(${v}) = ${T}\ \mathrm{s} = ${Tmin}\ \mathrm{min}$`
- `$g(r) = GM/r^2 = ${g}\ \mathrm{m/s^2} = ${pct}\ \%\ \text{of}\ g_0 = ${g0}\ \mathrm{m/s^2}$`
- `$\varepsilon = -GM/(2r) = ${eps}\ \mathrm{J/kg},\qquad -\tfrac12 v^2 = ${eps2}\ \mathrm{J/kg}$`
- *Verification:* "Consistency: $2\pi\sqrt{r^3/GM} = ${T2}\ \mathrm{s}$, matching $2\pi r/v$ ✓" and "Energy check: $\varepsilon = -\tfrac12 v_{\text{circ}}^2$ ✓"

**Explanation of method.** Setting $GMm/r^2 = mv^2/r$ for a circular orbit cancels the satellite mass entirely, so the speed and period depend only on the central body and the orbital radius. The calculator also runs the inverse Kepler's-third-law mode, which is the form the exam-training 2025 Q10 asks for.

**Verification.** Two independent period formulas ($2\pi r/v$ and $2\pi\sqrt{r^3/GM}$) are computed and compared; the specific orbital energy is checked against $-\tfrac12 v^2$.

**Worked test case (expected answer).** ISS: $M = 5.97\times10^{24}$ kg, $R = 6.37\times10^6$ m, $r = 6.78387\times10^6$ m (i.e. $h = 413.87$ km) → $v = \mathbf{7661.46\ \mathrm{m/s}}$, $T = \mathbf{5563.47\ \mathrm{s} = 92.72\ \mathrm{min}}$ — the official `Solutions in Gravitation.ipynb` values. In inverse mode, $T = 86164$ s (sidereal day) → $r = 4.215\times10^7$ m, $h = 3.578\times10^7$ m (official note geostationary values). The harness probe sets `M = -123456789` → `{ error: "Central mass M must be a positive number." }`.

---

## 8. Simulation specifications

Three simulations, implemented as `Phys.canvasStage(canvasEl, opts)` stages (CONVENTIONS §7). All three integrate with **velocity Verlet** (or RK4) using a fixed-timestep accumulator, compare against the analytic solution where one exists, draw vectors at correct scale with labelled magnitudes, label axes with units, include a legend, and show live numbers in a `.sim-readout`.

### SIM-1 `gravitation-orbit-simulator`

| item | value |
|---|---|
| **id** | `gravitation-orbit-simulator` |
| **purpose** | Show that an orbit is *continuous free fall*: launch a body from a planet with a chosen speed and direction and watch it either orbit, fall back, or escape. Directly rebuts the two most common misconceptions (weightlessness = no gravity; a higher orbit is faster). |
| **governing equations** | $\displaystyle \ddot{\vec r} = -\frac{GM}{r^3}\vec r \quad\text{(integrated)};\qquad v_{\text{circ}} = \sqrt{\frac{GM}{r}};\qquad v_{\text{esc}} = \sqrt{\frac{2GM}{r}};\qquad \varepsilon = \tfrac12 v^2-\frac{GM}{r}$ |
| **model assumptions** | Fixed spherical central body (mass $M$, radius $R$), point-mass test particle with no drag, no rotation of the central body, Newtonian gravity only (no relativistic or oblate corrections). The test particle's mass is irrelevant (it cancels) and is not shown. |

**Adjustable parameters (with ranges).**

| parameter | label | range | default |
|---|---|---|---|
| `M` | Planet mass (in $M_\oplus$) | 0.05 – 20 $M_\oplus$ | 1 |
| `R` | Planet radius (in $R_\oplus$) | 0.3 – 3 $R_\oplus$ | 1 |
| `r0` | Start distance from centre (in $R_\oplus$) | 1.05 – 12 $R_\oplus$ | 3 |
| `v0` | Start speed (in $v_{\text{circ}}$ at $r_0$) | 0 – 2.0 $v_{\text{circ}}$ | 1.0 |
| `theta0` | Launch direction (angle from the radial-outward direction) | 0 – 360° | 90° (tangential) |
| `dt` | Integration step | 0.001 – 0.05 (in units of $t_0=\sqrt{R^3/GM}$) | 0.005 |

**What is drawn on the canvas.**
- Axis frame with `xLabel: "x (R⊕)"`, `yLabel: "y (R⊕)"`, `equalScale: true`, `grid: true`, world bounds auto-fitted to $\pm 1.3\,r_{\max}$ with a minimum of $\pm 6 R_\oplus$.
- The planet as a filled circle of radius $R_\oplus$ (scaled), centred at the origin, in the theme's `panel` colour with an `accent` rim.
- The test particle as a small filled dot at the current position.
- **Velocity vector** drawn in `accent` from the particle, scaled so that $v_{\text{circ}}(r_0)$ maps to a fixed pixel length, labelled `v = … km/s`.
- **Gravitational force / acceleration vector** drawn in a second colour from the particle, pointing at the centre, scaled consistently, labelled `a = GM/r² = … m/s²`.
- A **trail** of the path (fading), and, once a full orbit has closed, the ellipse itself drawn as a dashed curve.
- **Legend** in the corner: `planet`, `test mass`, `velocity`, `gravitational acceleration`, `trail`.
- **A horizontal reference line** at the planet's surface so "impact" is visible.

**What is graphed (a small panel below the canvas).**
- $r(t)$ against $t$, with the surface radius $R_\oplus$ as a dashed horizontal line and the escape/impact moment marked.
- $\varepsilon(t)$ (specific mechanical energy) against $t$: a flat line proves energy conservation by the integrator; drift is visible if the step is too large.

**Analytic comparison shown.** The simulator overlays the analytic values of $r_{\text{apo}}$ and $r_{\text{peri}}$ (from the vis-viva relation $1/r_a + 1/r_p = 2GM/(GM a)$ with $a = -GM/(2\varepsilon)$) against the numerically measured extremes, and prints the relative difference in the readout: "numerical $r_{\text{apo}}$ = … m, analytic = … m, Δ = … %". For a circular launch ($\theta_0 = 90°$, $v_0 = 1.0\,v_{\text{circ}}$) the numerical orbit must stay on a circle of constant radius to within the integrator tolerance.

**Interpretation text (shown under the canvas).**
- If $\varepsilon < 0$ the path is closed: "Bound orbit — the body returns to where it started. Note that the body never stops moving; it keeps falling, but it keeps missing the planet too."
- If $\varepsilon = 0$: "Marginal escape — the body recedes forever, slowing to zero speed at infinity."
- If $\varepsilon > 0$: "Unbound — the body leaves the system with a positive speed at infinity: $v_\infty = \sqrt{2\varepsilon}$."
- If the path crosses the surface: "Impact — the body strikes the planet at $t = …$ s with speed … km/s. This is why a satellite must also clear the planet's *atmosphere*, not just reach orbit speed."

**Exercises/exam questions it illustrates.** Course exercise **E1** (ISS orbit, PC4); the note's control question about weightlessness; the note's "Fire typiske fejl" #1 (using height instead of distance from the centre) and #2 (using the circular speed on an ellipse); 202412 exam **Q9** (elliptical orbit).

---

### SIM-2 `gravitation-energy-explorer`

| item | value |
|---|---|
| **id** | `gravitation-energy-explorer` |
| **purpose** | Make the *sign* of the total mechanical energy physically tangible: sweep the launch speed from 0 to $2\,v_{\text{esc}}$ and watch $K$, $U$ and $E$ trade places, and see the orbit type change from ellipse → circle → parabola → hyperbola at the exact critical speeds. |
| **governing equations** | $\displaystyle K=\tfrac12mv^2,\quad U=-\frac{GMm}{r},\quad E=K+U;\qquad v_{\text{circ}}=\sqrt{\frac{GM}{r}},\ v_{\text{esc}}=\sqrt{\frac{2GM}{r}},\ v_{\text{esc}}=\sqrt2\,v_{\text{circ}};\qquad e:\ E<0\Rightarrow 0\le e<1,\ E=0\Rightarrow e=1,\ E>0\Rightarrow e>1$ |
| **model assumptions** | Same as SIM-1 (fixed spherical central body, point test mass, no drag). Here the *launch speed* is the free variable; the radius is held fixed at $r_0$. |

**Adjustable parameters (with ranges).**

| parameter | label | range | default |
|---|---|---|---|
| `M` | Central mass (in $M_\oplus$) | 0.05 – 20 | 1 |
| `r0` | Launch radius (in $R_\oplus$) | 1.05 – 20 | 2 |
| `vfrac` | Launch speed as a fraction of $v_{\text{esc}}$ | 0 – 2.0 | 0.7071 |
| `theta0` | Launch direction | 0 – 360° | 90° |
| `dt` | Integration step | 0.001 – 0.05 | 0.005 |

**What is drawn on the canvas.** The planet circle; the launch point marked with a small cross and the local $v_{\text{circ}}$ and $v_{\text{esc}}$ drawn as two concentric dashed circles (so the user can *see* where the speed sits relative to the two critical speeds); the trajectory; the velocity and acceleration vectors as in SIM-1; a legend; axes labelled `x (R⊕)` / `y (R⊕)`.

**What is graphed.** A single chart with three curves against launch speed $v/v_{\text{esc}}$ on the horizontal axis:
- $K/m$ (rising parabola),
- $U/m$ (constant horizontal line at $-GM/r_0$),
- $E/m = K/m + U/m$ (rising line crossing zero exactly at $v/v_{\text{esc}} = 1$),
with vertical dashed markers at $v/v_{\text{circ}} = 1/\sqrt2 = 0.7071$ (circle) and $v/v_{\text{esc}} = 1$ (parabola), and a shaded band marking the **bound** region $v/v_{\text{esc}} < 1$.

**Analytic comparison shown.** The $E/m$ curve is compared with the analytic $\varepsilon(v) = \tfrac12v^2 - GM/r_0$, whose zero is at $v = v_{\text{esc}}$; the simulator prints "numerical zero of E/m at v = … km/s, analytic v_esc = … km/s, Δ = … %". The orbit-type label is derived from the *numerically computed* $\varepsilon$ and is displayed next to the analytic prediction, so the student sees that the classification is a consequence of the energy, not a separate rule.

**Interpretation text.**
- "The total energy $E$ is a straight line in $v$ that crosses zero at the escape speed. Below the crossing the orbit is bound; above it the object leaves the system."
- "The potential energy $U$ does not depend on the launch speed — only the kinetic energy changes. This is why 'throwing harder' changes $E$ but not $U$."
- "The circular orbit sits at $v = v_{\text{circ}} = v_{\text{esc}}/\sqrt2$, exactly where the orbit-type label reads *circle*. Changing the launch angle away from 90° at the same speed turns the circle into an ellipse that dips toward the planet."
- "Negative $E$ does not mean 'the energy is negative and decreasing'. $E$ is constant; the negative sign only says the system is bound."

**Exercises/exam questions it illustrates.** Course exercise **E3** (escape velocity, PC6); the note's "Fire typiske fejl" #3 (confusing negative energy with decreasing energy); note control question about two cancelling planets (PC6 verification); the Lecture-6 deck slide showing $v_{\text{esc}} = 2\,v_{\text{orbit}}$ (which the simulator renders as the *correct* $\sqrt2$ relation, so the deck's own slide should be read as $v_{\text{esc}}^2 = 2v_{\text{orbit}}^2$ — see §12).

---

### SIM-3 `gravitation-tides`

| item | value |
|---|---|
| **id** | `gravitation-tides` |
| **purpose** | Show that a *tide* is produced by the **gradient** of the field, not by the field itself: the Moon's pull on the near side of the Earth is only marginally stronger than on the far side, and it is that small difference that stretches the ocean. |
| **governing equations** | $\displaystyle g(r) = \frac{GM}{r^2};\qquad \Delta g \approx \frac{2GM\ell}{r^3}\quad(\ell\ll r);\qquad \frac{\Delta g_{\odot}}{\Delta g_{\text{Moon}}} = \frac{M_\odot}{M_{\text{Moon}}}\left(\frac{r_{\text{Moon}}}{r_\odot}\right)^3 = 2.2$ |
| **model assumptions** | Two spherical bodies (Earth and Moon/Sun); the tides are modelled as the *difference* in $g$ between the near and far ends of a body of radial size $\ell$; no ocean dynamics, no resonance, no phase lag. The Earth is not rotating in the calculation, though a rotation toggle is provided for the sketch. |

**Adjustable parameters (with ranges).**

| parameter | label | range | default |
|---|---|---|---|
| `Mpert` | Perturbing mass (Moon / Sun / custom, in $M_\oplus$) | 0.003 (Sun) – 0.1 (Moon) | 0.0123 (Moon) |
| `d` | Distance to the perturbing body (in $R_\oplus$... or in units of the orbital radius) | 15 – 400 $R_\oplus$ | 60.3 $R_\oplus$ |
| `bodyRadius` | Radius of the stretched body $\ell$ (in $R_\oplus$) | 0.3 – 3 | 1 |
| `mode` | Perturber | Moon / Sun | Moon |
| `showGradient` | Show the $1/r^3$ gradient profile | on / off | on |

**What is drawn on the canvas.**
- The central body as a circle, **stretched into an ellipse** along the Earth–perturber axis by the factor $\Delta g/g_0$ (exaggerated by a user-controlled visual factor, labelled as such on the canvas so the exaggeration is never mistaken for the physics).
- The perturbing body as a small circle at distance $d$.
- **Arrows** from the central body toward the perturber at three radii (near, centre, far) with lengths proportional to $GM/r^2$ and labelled with their $g$ values; the near and far arrows are visually almost the same length — which is the point.
- A **second, exaggerated arrow set** showing the *difference* $\Delta g$ (or a zoomed inset), labelled $\Delta g \approx 2GM\ell/r^3$.
- A legend: `central body`, `perturbing body`, `gravitational pull g(r)`, `difference Δg (exaggerated)`, `tidal bulge (exaggerated)`.
- Axes labelled in $R_\oplus$.

**What is graphed.** $g(r)$ across the central body (nearly flat, labelled "almost constant — this is NOT the tide") plotted against the *gradient* $-dg/dr = 2GM/r^3$ on the same chart with a second y-axis, so the student sees the $1/r^2$ vs $1/r^3$ difference directly. A second chart compares the lunar and solar $\Delta g$ as the perturber's distance is swept from 15 to 400 $R_\oplus$, showing the steep $1/r^3$ fall-off.

**Analytic comparison shown.** The plotted $g(r)$ is compared with the exact values $GM/(r\mp\ell/2)^2$ at the near and far ends, and the difference is compared with the approximation $2GM\ell/r^3$; the readout prints "exact Δg = …, approximation 2GMℓ/r³ = …, relative error = … %" (small for $\ell \ll r$).

**Interpretation text.**
- "The gravitational pull at the near side is only about 1 % larger than at the far side. The tide is that 1 %, not the pull itself."
- "Because the *gradient* falls as $1/r^3$ while the field falls as $1/r^2$, the Moon produces about 2.2 times the solar tide even though it is 27 million times less massive."
- "The bulge on the near side is slightly stronger than the bulge on the far side, and it sits slightly ahead of the perturber — so the Moon slowly gains energy and recedes, while Earth's rotation slows. (This last part is outside the model's scope; it is mentioned for context only.)"

**Exercises/exam questions it illustrates.** The DEX-6 interactive (`dex6-tyngdefeltet`) is the course's own version of this simulation and shows the same $\Delta g \approx 2GM\ell/r^3$ formula; the Chapter-13 sheet's tides slide; the Lecture-6 deck's tide slide with the ordering $g_{\text{near}} > g_{\text{centre}} > g_{\text{far}}$; note §" tide ratio 2.2.

---

## 9. Exercise index

### 9.1 Table of all course exercises for this topic

| id | one-line description | concept | required equations | method | official answer | source file |
|---|---|---|---|---|---|---|
| **E1** | Satellite (ISS) at altitude $h = 413.87$ km: find orbital speed, period and local $g$ | §2.6 circular orbits | $v=\sqrt{GM/r}$, $T=2\pi\sqrt{r^3/GM}$, $g=GM/r^2$ | substitute $r=R+h$ into the circular-orbit formulas | $v = 7661.46\ \mathrm{m/s}$; $T = 5563.47\ \mathrm{s} = 92.72\ \mathrm{min}$ | `Exercises_and_Solutions/Solutions in Gravitation.ipynb` (Exercise 1) |
| **E1-note** | Same exercise with the note's data $h = 427.63$ km | §2.6 | as E1 | as E1 | $v = 7.65\ \mathrm{km/s}$; $T = 93\ \mathrm{min}$ | `noter-06-gravitation`, §9 Problem 1 |
| **E2** | Satellite travels from A to the opposite side of the Earth, $3R$ apart (so $r_A = R$, $r_B = 2R$): relate $v_1$ and $v_2$ | §2.4, §2.7 | $\tfrac12mv_1^2-GMm/R = \tfrac12mv_2^2-GMm/(2R)$ | energy conservation between two radii | $v_2^2 = v_1^2 - GM/R$ | `Solutions in Gravitation.ipynb` (Exercise 2) |
| **E3** | Escape velocity from a point between two planets | §2.5 | $v_e=\sqrt{2G(M_1/d_1+M_2/d_2)}$ | set $E=0$ with both potentials | $v_e=\sqrt{2G(M_1/d_1+M_2/d_2)}$ | `Solutions in Gravitation.ipynb` (Exercise 3) |
| **E4** | Grazing flyby: impact parameter $b=3R$, find the far-away and surface speeds | §2.7 | $L=mrv_\perp$, $\tfrac12mv_1^2 = -GMm/R+\tfrac12mv_2^2$ | energy **and** angular-momentum conservation | $v_2=3v_1$, $v_1=\sqrt{GM/(4R)}=3.95$ km/s, $v_2=11.9$ km/s | `Solutions in Gravitation.ipynb` (Exercise 4); `noter-06-gravitation` §9 Problem 4 |
| **E5** | Non-dimensional orbit simulation: for which initial $V_Y$ does the body escape? | §2.5, §2.7 | $\varepsilon=\tfrac12(V_X^2+V_Y^2)-1/\sqrt{X^2+Y^2}$ | non-dimensionalise, integrate, apply the $\varepsilon\ge0$ criterion | escape requires **$V_Y > 1$** (critical value 1, boundary $\varepsilon=0$); circular at the same start needs $V_Y=1/\sqrt2\approx0.707$ | `Solutions in Gravitation.ipynb` (Exercise 5); `noter-06-gravitation` §9 (with the Hint-2 erratum) |
| **E6** | Satellite launched at half the escape velocity: find its altitude, then its impact speed after being stopped | §2.4, §2.5 | $v_{\text{esc}}=\sqrt{2GM/R}$; $mv^2/(R+h)=GMm/(R+h)^2$; $W=-\Delta U$ | circle condition for (a); energy conservation for (b) | $h = R$ (= 6370 km, i.e. $r=2R$); $v_{\text{impact}}=\sqrt{GM/R}=7.91$ km/s | `Unfilled Notebooks/Gravitation notebook.ipynb`, Example 1 (Cells 3–9) |
| **E7** | Simulate a satellite from $x=2R$, $v_x=0$, $v_y=7000$ m/s; find the orbital period | §2.6, §2.7 | $\ddot{\vec r}=-GM\vec r/r^3$ with a terminal event on $y=0$ | numerical integration (`solve_ivp`, `atol=rtol=1e-8`, event `hit` with `direction=1`) | **period = 50375.47 s = 839.59 min = 13.99 h** | `Unfilled Notebooks/Gravitation notebook.ipynb`, Example 2 (Cell with `solve_ivp`) |
| **E8** | Three-body resultant force: two 2 kg bodies pull on a third, same side then opposite sides | §2.1 | $F=Gm_Am_B/r^2$, vector sum | pairwise forces with signs | (a) $F = 2.8\times10^{-8}$ N; (b) $F = -2.5\times10^{-8}$ N | `opgave-transcripts/20261007__Opgaver_fra_forelsningen-1.md` (Problem 13.6) |
| **E9** | Circular orbit of $M=1.5\times10^{15}$ kg at $r=6\times10^8$ m: find $v$ and $T$ | §2.6 | $v=\sqrt{GM/r}$, $T=2\pi r/v$ | circular-orbit formulas | *as written on the sheet*: $v = 4.08$ m/s $= 14.7$ km/t, $T = 926$ s $= 2.6$ timer — **internally inconsistent**, see §12 | `opgave-transcripts/20261007__Opgaver_fra_forelsningen-2.md` ("Opg 13.29", solution-only sheet) |
| **E10** | Unknown planet: a stone dropped $1.80$ m lands in $0.87$ s; find the planet's radius | §2.2 | $g=2h/t^2$, $R=\sqrt{GM/g}$ | kinematics first, then the field law | $g=4.75$ m/s², $R_P=3.87\times10^6$ m → **answer B** | `Exams/201705 English Exam` Q3 + `Answers_extra` |
| **E11** | Satellite in an elliptical orbit with six labelled points: where is the Earth? | §2.7 | $r_p=a(1-e)$, $r_a=a(1+e)$, $v^2=GM(2/r-1/a)$ | identify the apsides; the central mass is at the focus on the apoapsis side | **answer D** | `10060 ... 202412 Exam` Q9 + `202412 Answers` |
| **E12** | A planet of mass $5.97\times10^{24}$ kg orbits a star of mass $2.43\times10^{29}$ kg with period 1039 days: find the orbital distance | §2.7 | $r=(GMT^2/4\pi^2)^{1/3}$ | Kepler III inverted | $T=8.98\times10^7$ s; **answer H) $149\times10^6$ km** | `examTraining ... Physics PF 10060 2025` Q10 + `... 10062 2025 solutions` |
| **E13** | Venus probe (130 kg): weight at the surface and the height at which the field is half | §2.2 | $g_0=GM/R^2$, $h_{1/2}=(\sqrt2-1)R$ | field law + solve $g(r)=g_0/2$ | $g_0=8.87$ m/s², $F=1153$ N, $h=2.51\times10^6$ m ≈ 2500 km | `noter-06-gravitation`, Example 1 |
| **E14** | Radial throw at 8.0 km/s from Earth's surface: greatest height reached | §2.5 | $1/r_{\max}=1/R-v_0^2/(2GM)$ | energy conservation to the turning point | $r_{\max}=1.305\times10^7$ m, $h=6.68\times10^6$ m | `noter-06-gravitation`, Example 2 |
| **E15** | Energy budget for raising a 130 kg probe to a 400 km orbit | §2.4, §2.6 | $\Delta E=\Delta K+\Delta U$, $\Delta U=GMm(1/R-1/r)$ | energy conservation split into kinetic and potential parts | $\Delta E=4.30\times10^9$ J, $\Delta U=0.480\times10^9$ J, $K=3.82\times10^9$ J | `noter-06-gravitation`, Example 4 |
| **E16** | Elliptical orbit with $r_p=2R_\oplus$, $r_a=6R_\oplus$: find the speeds at the apsides | §2.7 | vis-viva $v^2=GM(2/r-1/a)$; $a=(r_p+r_a)/2$ | ellipse geometry then vis-viva | $v_p=6.85$ km/s, $v_a=2.28$ km/s, ratio 3 | `noter-06-gravitation`, Example 6 |
| **E17** | Earth's mass from the Moon's orbital period and distance | §2.7 | $M=4\pi^2r^3/(GT^2)$ | Kepler III inverted | $M=6.02\times10^{24}$ kg | `noter-06-gravitation`, Example 5 |
| **E18** | Geostationary orbit: radius, altitude and period | §2.6 | $r=(GMT_{\text{sid}}^2/4\pi^2)^{1/3}$, $T_{\text{sid}}=86164$ s | Kepler III + the three geostationary conditions | $r=4.215\times10^7$ m, $h=3.578\times10^7$ m, $T=86164$ s | `noter-06-gravitation` (geostationary section) |
| **E19** | Lunar vs solar tide: which is stronger and by how much | §2.7 | $\Delta g\approx2GM\ell/r^3$ | ratio of the two tidal gradients | Moon/Sun ratio $= 2.2$ | `noter-06-gravitation` (tide section) |
| **E20** | Chalk-in-orbit poll: what launch speed would a 3.28 g piece of chalk need at $h=2$ m to orbit the Earth? | §2.6 | $v=\sqrt{GM/r}$ at $r=R+2$ m | insert the near-surface radius | $v\approx 7.91$ km/s (the poll's point: absurdly large, so "chalking into orbit" is impossible) | `E26 06 gravitation` deck (Vevox poll slide) |
| **E21** | Galactic orbit of the Milky Way/Andromeda pair | §2.6 | $v=\sqrt{GM/r}$, $T=2\pi\sqrt{r^3/GM}$ | treat $8\times10^{11}$ solar masses as $M$ and $2.5\times10^6$ ly as the separation | $v\approx47$ km/s, $T\approx50\times10^9$ years | `Lecture6_Gravity_10060` deck (galactic orbits slide) |

**Index of non-exercise course items with a derivable answer:** the Chapter-13 exercise-session deck (`allSlides/20261007_Chapter_13_upload.pdf`) closes with a problem slide giving the Earth's orbital radius $a_E = 0.150\times10^9$ km — from which $T_E = 2\pi\sqrt{a_E^3/(GM_\odot)} \approx 3.16\times10^7$ s $\approx 1.00$ year, a useful self-check on Kepler's third law.

### 9.2 Worked solution guide (representative problems)

**E1 (basic) — ISS orbital speed and period.**
*Recognition.* Altitude given, not radius → convert first. *Method.* $r=R+h$, then $v=\sqrt{GM/r}$, $T=2\pi r/v$.
*Steps.* (1) $r = 6.37\times10^6 + 4.1387\times10^5 = 6.78387\times10^6$ m. (2) $v=\sqrt{6.67\times10^{-11}\times5.97\times10^{24}/6.78387\times10^6} = \sqrt{5.8697\times10^7} = 7661.4$ m/s. (3) $T = 2\pi\times6.78387\times10^6/7661.4 = 5563.5$ s $= 92.72$ min. (4) $g(r) = 3.982\times10^{14}/(6.78387\times10^6)^2 = 8.65$ m/s² $= 88.2\%$ of $g_0 = 9.81$ m/s².
*Verification.* $2\pi\sqrt{r^3/(GM)}$ gives the same $T$ ✓; $v < v_{\text{circ}}(R)=7.91$ km/s, as it must be for a higher orbit ✓; $v \ll c$ ✓.
*Official answer.* $v = 7661.46$ m/s, $T = 5563.47$ s = 92.72 min — matches the official notebook exactly.

**E4 (standard) — grazing flyby.**
*Recognition.* Two unknowns (speeds far away and at the surface) → need **two** conservation laws. *Method.* Angular momentum with the impact parameter, then energy.
*Steps.* (1) At infinity the velocity is perpendicular to the radius vector of magnitude $b = 3R$, so $L = m b v_1 = 3R\,m\,v_1$. (2) At the grazing surface contact, $r=R$ and $v \perp \vec r$, so $L = R\,m\,v_2$. (3) Equate: $3R v_1 = R v_2 \Rightarrow v_2 = 3v_1$. (4) Energy between infinity ($U=0$) and the surface ($U=-GMm/R$): $\tfrac12 m v_1^2 = -GMm/R + \tfrac12 m v_2^2$. (5) Substitute $v_2 = 3v_1$: $\tfrac12 v_1^2 = -GM/R + \tfrac92 v_1^2 \Rightarrow 4v_1^2 = GM/R \Rightarrow v_1 = \sqrt{GM/(4R)}$. (6) Numbers: $v_1 = \sqrt{3.982\times10^{14}/(4\times6.37\times10^6)} = 3953$ m/s $= 3.95$ km/s; $v_2 = 11.86$ km/s $\approx 11.9$ km/s.
*Verification.* $v_2 = 3v_1$ ✓ by construction; $v_2 = 11.9$ km/s exceeds the surface escape speed $11.2$ km/s, yet the orbit is bound — because $L\ne0$ (a tangential pass with non-zero angular momentum cannot escape on a radial path). Energy check: $\tfrac12 v_1^2 = 7.81\times10^6$ and $-GM/R+\tfrac12 v_2^2 = -6.25\times10^7 + 7.03\times10^7 = 7.81\times10^6$ ✓.
*Official answer.* $v_1 = 3.95$ km/s, $v_2 = 11.9$ km/s, $v_2 = 3v_1$ — matches the official notebook and the note.

**E10 (hard) — unknown planet radius.**
*Recognition.* A kinematics problem in disguise: the fall gives $g$, and $g$ gives $R$. *Method.* Two steps in two different topics.
*Steps.* (1) Free fall from rest: $h=\tfrac12 g t^2 \Rightarrow g = 2h/t^2 = 2(1.80)/(0.87)^2 = 3.60/0.7569 = 4.756$ m/s². (2) Surface field: $g = GM/R^2 \Rightarrow R = \sqrt{GM/g} = \sqrt{6.67\times10^{-11}\times1.07\times10^{24}/4.756} = \sqrt{1.5006\times10^{13}} = 3.8738\times10^6$ m. (3) Choose the option $3.87\times10^6$ m.
*Verification.* Dimensional: $\sqrt{GM/g} = \mathrm{m}$ ✓. Plausibility: $g = 4.76$ m/s² is about half of Earth's, and $R = 3.87\times10^6$ m is 61 % of Earth's radius; with $M = 1.07\times10^{24}$ kg = 18 % of Earth's mass, $g \propto M/R^2 = 0.18/0.37 = 0.49$ — consistent with $4.76/9.81 = 0.485$ ✓. Limiting check: if $g$ had been taken as 9.81 the radius would come out $2.70\times10^6$ m (option C) — the trap the question is built around.
*Official answer.* **B) $3.87\times10^6$ m** (official answer file prints $g = 4.75$ m/s² and $R_P = \sqrt{GM/g} = 3.87\times10^6$ m).

---

## 10. Notebook plan

**Directory:** `project/notebooks/Gravitation/`
**Primary notebook:** `gravitation_main.ipynb` (mandatory name; the website links to exactly this file).
**Additional notebook:** `gravitation_orbits.ipynb` (the numerical-orbit / simulation material, split out so the main file stays readable).

**Existing course notebooks to reuse, and how.**

| existing notebook | cells | how to reuse it |
|---|---|---|
| `Exercises and Solutions/Problems in Gravitation.ipynb` (8 cells) | 5 exercise statements | The **statements** are already written in the course's own wording; cite them by exercise number (E1–E5 above) and re-derive the answers rather than copying the text. Keep the cell order (ISS → ellipse → two-planet escape → flyby → simulation) as the notebook's spine. |
| `Exercises and Solutions/Solutions in Gravitation.ipynb` (23 cells, 10 code) | the official sympy/numPy solutions | Reuse its **symbolic setups** (`Eq`, `solve`, `solve_ivp` with `atol=rtol=1e-8` and the `hit` event on $1-X^2-Y^2$) as the model for the notebook's own code cells. Copy the **answers** (7661.46 m/s; 5563.47 s; $v_2^2=v_1^2-GM/R$; $v_e=\sqrt{2G(M_1/d_1+M_2/d_2)}$; $v_2=3v_1$, $v_1=\sqrt{GM/(4R)}$; escape for $V_Y>1$) as the reference values for the self-checks. |
| `Unfilled Notebooks/Gravitation notebook.ipynb` (14 cells) | Example 1 (altitude + impact speed), Example 2 (simulation → period 50375.47 s), Example 3 (3-panel animation) | Reuse Example 2's **integration pattern** (`y0 = [2.0*R, 0.00001, 0.0, 7000.0]`, `hit` event with `direction = 1`, the tiny $y$-offset trick that prevents the event firing at $t=0$) and Example 3's **three-panel layout** ($x(t)$, $y(t)$, orbit). Example 1's symbolic equations (`Eq(m*v**2/(R+h), G*M*m/(R+h)**2)` and `Eq(-G*M*m/(R+h), -G*M*m/R + ½*m*v**2)`) become the notebook's sympy derivation cells. |

**Sections of `gravitation_main.ipynb` (in order, per CONVENTIONS §8).**

1. **Title + Introduction** — what gravitation is, the four week-6 learning objectives, the key equations ($F=GMm/r^2$, $U=-GMm/r$, $v=\sqrt{GM/r}$, $T=2\pi\sqrt{r^3/GM}$, vis-viva), links to `../../web/topics/gravitation/index.html`, and the list of related lectures and exercises E1–E21.
2. **Theory and mathematical background** — the seven concepts of §2 in condensed form, the validity condition of each equation, and the three "sign" stories: $U<0$, $E<0$ (bound) and $g$ decreasing with altitude.
3. **Imports and configuration** — `import numpy as np`, `import matplotlib; matplotlib.use("Agg")`, `import matplotlib.pyplot as plt`, `from scipy.integrate import solve_ivp`, `from sympy import symbols, Eq, Rational, solve, sqrt, simplify`, and the constant block `$G=6.67\times10^{-11}$, $M_\oplus=5.97\times10^{24}$, $R_\oplus=6.37\times10^6$, $g_0=9.81$, $c=2.998\times10^8$`.
4. **USER INPUTS** — the delimited block with `M_earth`, `R_earth`, `G`, `g0`, `h_orbit`, `m_probe`, `v0_throw`, `dt`, `t_max`, `n_steps`, each with a name, unit in brackets and a comment.
5. **Calculations and solution** — six code/markdown cells: (5a) the field at an altitude and the halving height; (5b) the circular-orbit speed/period for the ISS altitude (E1); (5c) the potential-energy change, exact vs $mgh$, with the relative error (E15); (5d) the escape speed and the two-planet version (E3) — **sympy** derivation of $v_{\text{esc}}=\sqrt{2GM/R}$ with `sqrt` and `simplify`; (5e) the sympy derivation of the apsis relations and the vis-viva equation from $E=-GMm/(2a)$ (E16); (5f) the radial-throw rearrangement $1/r_{\max}=1/R-v_0^2/(2GM)$ (E14).
6. **Visualisations** — four figures: (6a) $g(r)$ versus $r$ with the surface marked and the $g_0(R/r)^2$ curve; (6b) $U(r)$, $K(r)$ and $E(r)$ on one chart showing the circular-orbit point; (6c) the energy bar chart as a function of launch speed with the zero crossing at $v_{\text{esc}}$ (the SIM-2 chart reproduced in matplotlib); (6d) the ellipse from the vis-viva apsis speeds with the focus marked.
7. **Interpretation** — markdown explaining the numbers: why the ISS still feels 88 % of $g$, why $mgh$ fails at 400 km, why $\varepsilon = 0$ is the escape boundary, why a higher circular orbit is slower but costs energy.
8. **Additional experiments** — (i) vary $h$ and plot $v$ and $T$; (ii) set $v_0 = v_{\text{esc}}$ in the radial throw and watch $r_{\max}\to\infty$; (iii) change $M$ and observe that $g_0$ scales as $M$ while $R$ is fixed; (iv) switch the central mass to Venus ($M=4.87\times10^{24}$ kg, $R=6.05\times10^6$ m) and reproduce $g_0=8.87$ m/s².
9. **Exercise applications** — E1, E4, E10 and E13 worked in the notebook with links to the website section and to the calculators `gravitation-circular-orbit`, `gravitation-escape-velocity`, `gravitation-field-strength`.

**Reusable helper functions (defined once in the imports/configuration cell).**

```python
def field_strength(M, r, G=G):        # m/s^2, exterior field, r from the CENTRE
    return G * M / r**2

def potential_energy(m, M, r, G=G):   # J, zero at infinity
    return -G * M * m / r

def circular_speed(M, r, G=G):        # m/s
    return np.sqrt(G * M / r)

def orbital_period(M, r, G=G):        # s
    return 2*np.pi*np.sqrt(r**3 / (G*M))

def escape_speed(M, r, G=G):          # m/s
    return np.sqrt(2*G*M / r)

def specific_energy(v, M, r, G=G):    # J/kg  (negative => bound)
    return 0.5*v**2 - G*M/r

def vis_viva(v_r, a, M, G=G):         # m/s at radius r on an orbit of semi-major axis a
    return np.sqrt(G*M*(2/v_r - 1/a))

def tidal_difference(M, ell, r, G=G): # m/s^2, first-order gradient across a body of size ell
    return 2*G*M*ell/r**3

def gravitational_accel(state, t, M=M_earth, G=G):   # for scipy.integrate.solve_ivp
    x, y, vx, vy = state
    r3 = (x**2 + y**2)**1.5
    return [vx, vy, -G*M*x/r3, -G*M*y/r3]
```

**Plots to produce.** Every plot gets a title, axis labels **with units**, a legend, a grid and `plt.subplots(..., constrained_layout=True)`: (1) field vs radius with the surface value marked; (2) the three energies vs radius with the circular-orbit crossing; (3) energy components vs launch speed with the escape crossing; (4) the elliptical orbit with the focus and the two apsides; (5) the trajectory from the numerical integration with the planet drawn to scale; (6) $x(t)$ and $y(t)$ as the two-panel version of the unfilled notebook's Example 3.

**Self-check assertions with expected values** (each prints PASS/FAIL and the assertion is *hard*, not a warning).

```python
checks = []
# 1. ISS speed matches the official Solutions notebook
checks.append(("ISS speed", abs(circular_speed(M_earth, R_earth + 4.1387e5) - 7661.46) < 0.5))
# 2. ISS period matches the official notebook
checks.append(("ISS period", abs(orbital_period(M_earth, R_earth + 4.1387e5) - 5563.47) < 0.5))
# 3. Escape speed from Earth's surface is 11.18 km/s
checks.append(("Earth escape speed", abs(escape_speed(M_earth, R_earth) - 11181.0) < 5.0))
# 4. v_esc = sqrt(2) * v_circ
checks.append(("v_esc/v_circ", abs(escape_speed(M_earth, R_earth)/circular_speed(M_earth, R_earth) - np.sqrt(2)) < 1e-10))
# 5. Surface field reproduces g = 9.81 m/s^2
checks.append(("surface g", abs(field_strength(M_earth, R_earth) - 9.81) < 0.02))
# 6. Halving height is (sqrt(2)-1) R
r_half = R_earth*np.sqrt(2)
checks.append(("half-field height", abs(field_strength(M_earth, r_half)/field_strength(M_earth, R_earth) - 0.5) < 1e-12))
# 7. Circular-orbit specific energy equals -v^2/2
checks.append(("E = -v^2/2", abs(specific_energy(circular_speed(M_earth, R_earth), M_earth, R_earth) + 0.5*circular_speed(M_earth, R_earth)**2) < 1e-6))
# 8. Radial throw: 8.0 km/s reaches r_max = 1.305e7 m (official note Example 2)
r_max = 1.0/(1.0/R_earth - (8.0e3)**2/(2*G*M_earth))
checks.append(("radial throw r_max", abs(r_max - 1.305e7) < 5.0e3))
# 9. Tidal ratio Moon/Sun = 2.2 (official note).  d g ~ M/r^3, so the LUNAR tide
#    relative to the solar one is (M_moon/M_sun)*(r_sun/r_moon)^3  ->  2.2
ratio = (M_moon/M_sun)*(r_sun/r_moon)**3
checks.append(("tidal ratio", abs(ratio - 2.2) < 0.05))
# 10. Apsis speeds for r_p=2R, r_a=6R: 6.85 and 2.28 km/s (official note Example 6)
checks.append(("v_periapsis", abs(vis_viva(2*R_earth, 4*R_earth, M_earth) - 6850) < 20))
checks.append(("v_apoapsis",  abs(vis_viva(6*R_earth, 4*R_earth, M_earth) - 2280) < 20))
# 11. Numerical integrator conserves energy to 1e-8 of the initial value
checks.append(("energy conservation", rel_energy_drift < 1e-8))
# 12. Numerical period matches the unfilled notebook's 50375.47 s
checks.append(("simulated period", abs(T_sim - 50375.47) < 50.0))
```

The summary line printed at the end must be e.g. `PASS 12/12` / `FAIL 12/12` with the failing check names listed.

**For `gravitation_orbits.ipynb`** (the split-out notebook): non-dimensional scaling ($X=x/R$, $V_X=v_x/v_0$, $v_0=\sqrt{GM/R}$, $t_0=\sqrt{R^3/GM}$), the specific energy $\varepsilon=\tfrac12(V_X^2+V_Y^2)-1/\sqrt{X^2+Y^2}$, the escape threshold $V_Y>1$ (E5), the circular value $V_Y=1/\sqrt2$, the three-panel animation (E7, period 50375.47 s), and a comparison of the numerically integrated ellipse against the analytic vis-viva prediction of $r_p$ and $r_a$. It must warn about the Hint-2 error $\tfrac12(V_X+V_Y)^2$ versus the correct $\tfrac12(V_X^2+V_Y^2)$.

---

## 11. Examination relevance

### 11.1 What the course overview says about the exam format

From `project/extracted/text/allSlides_E26_00_kursusoversigt_10060_alec_pdf.txt`, slide 10 (course overview, autumn 2026):
- The exam is a **multiple-choice exam lasting 4 hours**.
- The questions cover **the whole course — both the spring and the autumn half** (so gravitation is examinable in every exam sitting, even though it is taught in the autumn).
- **All aids are permitted except internet access and local LLMs.** (The course slides state: internet and local LLM are not allowed; a "Don't know" answer is *neutral*, i.e. it is neither right nor wrong; wrong answers are penalised.)
- The exam-prep deck `Slides_Lecture_13_exam_prep_011226_pdf.txt` (Luise Theil Kuhn, 01-12-2026) was scanned for a gravitation section: **none was found**, so gravitation was not singled out in that revision session.

**Negative marking.** The wording differs by paper but the mechanism is consistent:
- 201705 and 201708 headers: *"Wrong answers deduct in the evaluation."*
- 201905 and 202005 headers: *"Wrong answers will have a negative impact."*
- 20250602 header: *"Wrong answers do not count negatively in the ..."* (wording truncated in the extraction).

So on the older papers there is a deduction for wrong answers; on the 2025 paper the wording appears to state the opposite. **This is an inconsistency in the paper headers that should be checked against the full 2025 paper text before quoting it to students.** Practical consequence for a topic like gravitation, where several MCQ options are physically plausible (e.g. $3.87\times10^6$ vs $2.70\times10^6$ m), is the same either way: make sure the *reasoning* is solid before committing to an option.

### 11.2 Count of gravitation questions, by paper

I read the full text of every exam paper available in `project/extracted/text/` and searched each for the gravitation vocabulary (`gravitat`, `escape`, `Kepler`, `orbit`, `planet`, `moon`, `satellite`, `tidal`, `ellips`). Counts are of **questions**, not of keyword hits, and each question was read before being classified.

| exam paper (file) | total questions | questions that test gravitation | which |
|---|---|---|---|
| `Exams_201705_English_Exam_pdf.txt` | 15 | **1** | Q3 — unknown planet, find its radius from a dropped stone |
| `Exams_201708_English_Exam_pdf.txt` | 15 | **0** | none |
| `Exams_201905_English_Exam_pdf.txt` | 19 | **0** | the only hit is "the gravitational acceleration is $g$" used as a *given* in a static-friction/rotating-disc question — that is a `forces`/`rotation` question, not gravitation |
| `Exams_202005_English_Exam_pdf.txt` | 18 | **0** | Q2 shows the Moon at two points of its orbit and asks for the **average acceleration vector** — that is a kinematics/vector-average question that *uses* an orbit as its setting; it tests no gravitational law |
| `Exams_Exam_Physics_PF_Summer_2024_pdf.txt` | 14 | **0** | the hits are "$g = 9.82 \pm 0.01$ m/s²" supplied as a datum for a projectile question, and a glossary line defining $g$ |
| `Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt` | 15 | **0** | the only hit is a free-body diagram listing "a gravitational force, a normal force and a…" — a rotation/friction question |
| `10060_..._202412_Exam_pdf.txt` | 26 | **1** | Q9 — satellite in an elliptical orbit; at which of A–E is the Earth? |
| `examTraining_Exam_training_Physics_PF_10060_2025_pdf.txt` | 20 | **1** | Q10 — planet in a circular orbit around a star; find the orbital distance |

**Total: 3 gravitation questions across 8 papers (147 questions total).** I am reporting exactly this and no more. **No frequency percentage is claimed**, because three hits over eight papers of differing length and differing coverage of the autumn half is far too small a sample to support a statistic. Two of the three are also *not* from a live exam but from an exam-training set, so in the live exams alone the count is **2 in 6 papers** (201705 and 202412).

Note the **201705 paper is a Physics 1 (10018) paper**, i.e. from the earlier Physics 1 course, and its gravitation question is correspondingly elementary (a dropped stone). The two papers from the current 10060 Physics (PG) course (202412 and the 2025 training set) contain the harder, more elliptical-orbit-flavoured questions.

### 11.3 The three gravitation questions in detail

**201705, Question 3 — unknown planet radius (answer B).**
The planet has mass $1.07\times10^{24}$ kg; a stone is dropped from $1.80$ m and hits the ground after $0.87$ s. Options: $2.36$, $3.87$, $2.70$, $4.37$ ($\times10^6$ m). Official solution: $g = 4.75$ m/s², $R_P = \sqrt{GM/g} = 3.87\times10^6$ m → **B**. *Tested:* the combination of free-fall kinematics ($g = 2h/t^2$) with the surface-field law ($g = GM/R^2$). *Trap:* using $g = 9.81$ because the problem "is about planets" gives option C ($2.70\times10^6$ m); forgetting the factor 2 in $h = \tfrac12 gt^2$ gives a different option.

**202412, Question 9 — where is the Earth? (answer D).**
"A satellite moves around the Earth in an elliptical orbit. The satellite's position and velocity are shown in the figure below at six different points in time. At which of the shown positions A, B, C, D, or E is the Earth located?" Options A–E plus two combined options, F) "A or E" and G) "B or D". Official answer key: **D**. *Tested:* the geometry of an ellipse — the central mass sits at a **focus**, and the focus lies on the apoapsis side, so the Earth is at the position furthest from the satellite's *periapsis*, not at the geometric centre. *Trap:* choosing the geometric centre of the drawn ellipse, or choosing the point where the velocity arrow is longest (that is the perigee side, diametrically opposite the Earth).

**Exam training 2025, Question 10 — orbital distance (answer H).**
A planet of mass $5.97\times10^{24}$ kg is in a circular orbit around a star of mass $2.43\times10^{29}$ kg with period 1039 days. Options A–J plus K) "Don't know"; official marking: **H) $149\times10^6$ km**. Official solution: $T = 1039\text{ days} = 8.98\times10^7$ s, then $r = \left(\frac{GM T^2}{4\pi^2}\right)^{1/3} = 1.49\times10^8$ km. *Tested:* Kepler's third law inverted, with the day→second conversion as the main numerical trap (forgetting the 86400 factor changes $r$ by a factor of about 440).

### 11.4 Recurring question types

Across the three confirmed questions and the course exercise set, four types recur:
1. **Inverse-field problems** — given a measured $g$ (or a free-fall time), find $R$ or $M$ (201705 Q3; note Example 5).
2. **Orbital speed and period** — given $M$, $r$ (or $h$), find $v$ and $T$, or invert (201705-style, exam-training Q10, note Example 3).
3. **Energy-based orbit problems** — given positions/speeds at two points, find an unknown speed, escape speed or whether the orbit is bound (course exercises E2, E3, E5; note Examples 2 and 6).
4. **Ellipse geometry / qualitative orbit reasoning** — where is the central mass, which point is perigee, why is the satellite faster there (202412 Q9; note Example 6).

### 11.5 Traps seen in the actual papers

- Using the *local* value of $g$ when the problem intends a given constant, or vice versa (201705 Q3 and the 2020/2024 papers all supply $g$ explicitly; the 202412 paper supplies $g = 9.82$ m/s² — note **9.82**, not 9.81).
- Not converting days to seconds (exam-training Q10).
- Choosing the ellipse's geometric centre rather than its focus (202412 Q9).
- Confusing mass with weight, or forgetting that the satellite's mass cancels from the orbital formulas.
- Using $r = h$ instead of $r = R+h$.

### 11.6 What to revise first

Given only three confirmed questions, the highest-yield revision order is:
1. **$r$ vs $h$**, and the surface field $g = GM/R^2$ — used by the most common question shape and the easiest to get wrong by a factor.
2. **Circular-orbit speed and period**, and their inversion (Kepler III) — two of the three confirmed questions are of this kind.
3. **The energy equation** $\tfrac12mv^2 - GMm/r = $ const, in all its forms (energy conservation, escape velocity, bound vs unbound). This is also the single most reusable tool in the topic: it answers every "find the speed at B" and "does it escape" question.
4. **Ellipse geometry**: focus, apsides, $r_p = a(1-e)$, $r_a = a(1+e)$, and the vis-viva equation.
5. Last, and only if time allows: the interior field, the geostationary orbit, the tidal gradient and the Schwarzschild radius — these are taught and appear in the lecture notes, but I found **no exam question** testing them in the eight papers I read. Do not let them crowd out items 1–4.

### 11.7 What this means for the website

- The gravitation topic page must state plainly that gravitation is examinable in every sitting because the exam covers the whole course, even though it is taught in the autumn half.
- The three confirmed exam questions should each get a worked solution on the page, with the official answer letter stated, and each should link to the relevant calculator (CALC-2 for E10, CALC-5 for E12, and SIM-1 for E11).
- The exam-prep deck of 01-12-2026 contains no gravitation section, so the website's revision list should not claim otherwise.

---

## 12. Uncertainties and open questions

1. **The weekly problem set sheet "Opg 13.29" (week 20261007, page 7) is internally inconsistent.** The sheet writes $M = 1.5\times10^{15}$ kg, $r = 6\times10^8$ m, then $v = \sqrt{GM/r} = 4.08$ m/s $= 14.7$ km/t and $T = 2\pi r/v = 926$ s $= 2.6$ timer. These do not follow from one another: with $G = 6.67\times10^{-11}$ the stated $M$ and $r$ give $v \approx 1.3\times10^{-2}$ m/s, and the stated $v = 4.08$ m/s with $r = 6\times10^8$ m gives $T \approx 9.2\times10^8$ s, not 926 s. The transcriber flagged exactly this ("the exponents and results as written are not mutually consistent … one or more digits/exponents on the sheet may differ from what was read here"). I have **quoted the sheet's values unchanged** in §9 (E9) and in PC2, and I have **not** corrected them. Possible readings I cannot distinguish: the exponent on $M$ may be $10^{15}$ or $10^{24}$; the radius may be $6\times10^8$ or $6\times10^4$; and $T$ may be $9.26\times10^8$ s rather than 926 s. *This should be checked against the original handwritten page or the textbook problem before the number is used in any student-facing material.*
2. **The A/B/C body labels on the week-20261007 page-2 sheet are inferred, not read.** The transcription notes state: *"The subscripts on the forces in 20261007 ($F_B$, $F_C$, $m_A$, $m_B$, $m_C$, $r_{AB}$) are small handwritten letters; I read them as B and C, but A/B/C labelling of the bodies is inferred from the notation only, since no figure appears on the page."* I have therefore described the geometry functionally ("both attractions to the right" in part a, "$C$ now pulls to the left" in part b) rather than asserting a spatial layout.
3. **The same sheet leaves $G$ symbolic.** The notes record: *"20261007 page 2: the value of G is used symbolically (no numeric value written down), so it is not stated on the sheet."* The numerical answers on that sheet ($1.069\times10^{-9}$ N etc.) imply $G = 6.67\times10^{-11}$, which I used when checking the arithmetic — but that value is my inference, not the sheet's.
4. **The Danish note's Venus example prints an intermediate expression that cannot be right as typeset.** The note reads (after PDF text extraction): *"Højden er derfor $h = (2-1)R = 0{,}414 \cdot 6{,}05\cdot10^6\ \mathrm{m} = 2{,}51\cdot10^6\ \mathrm{m}$"*. The final numbers are correct for $h = (\sqrt2-1)R$ (since $0.4142\times6.05\times10^6 = 2.51\times10^6$ m), so the **√2 was lost in text extraction** and the printed "$2-1$" should read "$\sqrt2-1$". I have used the physically correct form throughout (§2.2, §4.2, CALC-2, E13). I flag it because anyone re-reading the raw PDF text will hit the same apparent error.
5. **Two ISS data sets coexist and both are legitimate.** The `Solutions in Gravitation.ipynb` uses $h = 413.87$ km (giving $v = 7661.46$ m/s, $T = 5563.47$ s), while the note's worked variant and the `Problems in Gravitation.ipynb` fallback data use $h = 427.63$ km (giving $v = 7.65$ km/s, $T = 93$ min). These are two versions of the same exercise, not a contradiction. The website must quote each number with its source.
6. **The `Problems in Gravitation.ipynb` statement contains a physics error that the note explicitly corrects.** The course exercise's Hint 2 states the kinetic energy as `0.5*(V_X + V_Y)**2`; the correct non-dimensional kinetic energy is `0.5*(V_X**2 + V_Y**2)`. The Danish note prints this correction in its §9 ("Kinetisk energi: Hint 2 skal bruge $0.5(V_X^2+V_Y^2)$, ikke $0.5(V_X+V_Y)^2$"). With the wrong hint, the escape threshold computed in exercise E5 is wrong. The website and notebook must use the corrected form and should say that the correction comes from the note.
7. **The Lecture-6 deck's escape-velocity slide is ambiguously worded.** The slide reads "$v_{esc} = 2\,v_{orbit}$" as printed, while the correct relation is $v_{esc} = \sqrt2\,v_{orbit}$ (equivalently $v_{esc}^2 = 2v_{orbit}^2$). Every worked number in the course ($11.2$ km/s vs $7.91$ km/s) is consistent with $\sqrt2$, not with 2. I have used $\sqrt2$ throughout and treat the deck's slide as a typesetting slip, but I have not seen the slide image, only its extracted text, so it is possible the deck shows a squared relation whose extraction lost the exponent. **Verify against the original slide before quoting the deck.**
8. **The E26 autumn lecture deck has internal date inconsistencies.** The file is named `E26__06__gravitation__10060__alec.pdf` (autumn 2026, week 6) and the Danish note is labelled "Efterår 2026", but the deck's own footer reads "E25 06" and one slide carries the date "07.10.2024". The deck may be a lightly-edited carry-over from the 2025 version. The *content* is consistent with the note and with the Chapter-13 session of 07-10-2026; only the labelling is doubtful. The header table's lecture entry therefore cites the deck's own stated week and lecturer (Alexander Simon Thrysøe) rather than a specific date for this deck, and cites the date only for the Lecture-6 deck ("Tuesday 06/10-2026") and the Chapter-13 session ("07 October 2026").
9. **The two copies of `noter-06-gravitation - Copy.html` in the source tree** (`.../1232026_624_PM/` and `.../1232026_624_PM 2/`) are byte-identical in length (45017 bytes) and both extract to `allSlides_noter_06_gravitation_Copy_html.txt`; I could not run a checksum comparison to the identical second copy, so "identical" rests on the manifest lengths plus the fact that the extracted text is the same document. Not material to any number in this brief.
10. **The exam headers disagree on negative marking** — 201705/201708 say wrong answers "deduct in the evaluation", 201905/202005 say they "have a negative impact", and 20250602's extracted wording says wrong answers "do not count negatively". I have quoted all three wordings in §11.1 rather than picking one; the 2025 wording should be checked against the full paper.
11. **Whether the 2020 Moon question (Q2) should be counted as gravitation.** It shows the Moon at two orbital positions and asks for the average acceleration vector. It is *set* in an orbit but *tests* kinematics (vector averaging / circular motion), and it uses no gravitational law, so I counted it as **not** a gravitation question. A reviewer who classifies by setting rather than by tested concept would count it, giving 4 instead of 3. The counting rule I used is stated explicitly in §11.2 so the number can be re-derived.
12. **The note's own "Four/Five typical mistakes" list (§6 of the note) is the authority for several of my §6 items**; I have translated and extended it, so the wording is mine but the physics is the note's. Items I added from elsewhere (misconceptions 14–20) are standard treatments and are not independently sourced from a course file — in particular the claim that a scale divides the contact force by a nominal $g$, and the interior-field formula, which comes from the note's own interior-field section.
13. **The Schwarzschild radius is quoted, never derived.** The lecture slide $R_S = 2GM/c^2$ with $c = 299\,792.458$ m/s is presented alongside the classical $v_{esc} = c$ argument; I have flagged in §2.7 that the classical argument is not valid for light. No course file gives a GR derivation, so the brief must not claim one.
14. **Exam question numbering across papers is not directly comparable.** The papers use different total question counts (14 to 26) and different layouts; my "total questions" column is the highest "Question *n*." marker found in each file, which for the 202412 paper is 26 but for others may undercount if a question number is printed in a non-standard way. This affects only the denominator of the "3 in 8 papers" statement, not the count of gravitation questions, each of which was located and read individually.
15. **Not verified: the specific lecture date of the week-6 gravitation lecture.** The E26 deck is titled "Uge 6 | Gravitation" without a date, and I inferred the 06/10-2026 Tuesday from the separate `Lecture6_Gravity_10060` deck footer and the 07-10-2026 Chapter-13 session. The two could be the same lecture taught twice (once with the older English deck, once with the Danish one) or two separate sessions in the same week. The curriculum file lists them as separate assets (`E26__06__gravitation` and `Lecture6_Gravity_10060`), so I have kept them as separate entries.

---

**Source-of-truth rule.** Every numerical result quoted in this brief was checked against the official solutions files (`Solutions in Gravitation.ipynb`, `examTraining_..._10062_2025_solutions_pdf.txt`, `Exams_201705_English_Answers_extra_pdf.txt`, `10060_..._202412_Answers_pdf.txt`) or against the Danish note's printed worked solutions, and the file is named in every case. Where a sheet or deck is internally inconsistent (items 1, 4, 7 above) the source's own value is quoted unchanged and the inconsistency is stated here rather than silently corrected. Where a value is my own derivation rather than a quoted one (for example the numeric evaluation of the Unfilled notebook's symbolic expressions in E6, or the $T_E \approx 1.00$ year check for the Chapter-13 slide's $a_E$), the derivation is shown so it can be re-checked.
