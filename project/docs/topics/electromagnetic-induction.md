# Electromagnetic Induction - Topic Brief

| Field | Value |
|---|---|
| Slug | `electromagnetic-induction` |
| Title | Electromagnetic Induction |
| Notebook directory | `Electromagnetism` (shared with `electric-charges-fields`, `electric-potential-currents`, `magnetic-fields-forces`, `sources-magnetic-field`, `generators-motors`) |
| Website directory | `project/web/topics/electromagnetic-induction/` (sections `#overview #theory #formulas #problems #calculators #simulations #exercises`) |
| Priority | HIGH |
| Lectures | E26 11 — *Elektromagnet og induktion* (Alexander Simon Thrysøe, DTU; 10060 Fysik (PG)); Faraday's law and Lenz's law, chapter 13.1–13.2. Lecture 12 — *Electromagnetic induction* (24.-11.-2026, Luise Theil Kuhn, DTU Energy, "EM6, 10060 Physics (PG)"); emf 10.1, Faraday 13.1, Lenz 13.2, motional emf 13.3, induced electric fields 13.4. Lecture 13 — *Generatorer og elektromotorer* (Bjarke S. Jessen, Efterår 2026) and the Danish note 12 *Generatorer og elektromotorer* (10060 Fysik (PG), efterår 2026) close the block and reuse this topic's equations. |
| Textbook chapters | OpenStax *University Physics*, **Volume 2**, ch. 13 (13.1 Magnetic flux, 13.2 Faraday's law, 13.3 Lenz's law, 13.4 Motional emf, 13.5 emf of a rotating coil, 13.6 Energy and work in induction, 13.8 Induced electric fields), plus ch. 10.1 (EMF and batteries) and ch. 12 (sources of the magnetic field) as prerequisites. The lecture decks and the Danish note use Halliday-style numbering for the same material: ch. 10.1, 13.1 Faraday, 13.2 Lenz, 13.3 Motional emf, 13.4 Induced electric fields. Course reading guide (fall 2026): "Electromagnetism 5" = 12.4, 12.6–12.7, 10.1, 13.1–13.2 (read examples 12.9 and 13.1); "Electromagnetism 6" = 13.3–13.4 (read examples 13.6 and 13.8). |
| Formula-booklet chapter | Course formula booklet (`Notebooks_FormulaBooklet_pdf.txt`), **ch. 17 "Electromagnetic induction"** (pp. 14–15); equivalent section in `Physics_PF_Formula_Booklet_docx.txt` pp. 58–59 (Magnetic flux, Faraday's law, Lenz's law, induced emf, induced electric field). A student-made summary booklet (`Formula_Booklets_Unknown_7_pdf.txt`) ch. 16 covers the same ground in 16.1–16.9. |
| Block | Electromagnetism |
| Prerequisites | `magnetic-fields-forces`, `sources-magnetic-field` (also `electric-potential-currents` for the emf definition) |
| Leads to | `generators-motors` |
| Source files (read) | `project/extracted/text/Slides_Lecture_12_Electromagnetic_induction_pdf.txt`; `project/extracted/text/allSlides_E26_11_elektromagneter_og_induktion_10060_alec_pdf.txt`; `project/extracted/text/allSlides_Lecture_12_part1_pdf.txt` (generators deck, supplementary); `project/extracted/text/Exercises_and_Solutions_Exercises_EM_week6_pdf.txt` and `..._Exercises_EM_week6_w_solutions_pdf.txt` (official solutions); `project/extracted/text/Exercises_and_Solutions_Exercises_EM_week5_solutions_pdf.txt`; `project/extracted/text/Notebooks_FormulaBooklet_pdf.txt`; `project/extracted/text/Formula_Booklets_Unknown_7_pdf.txt`; `project/extracted/text/10060_Physics_Polytechnical_Foundation_Spring_2026_12102026_601_PM_Physics_PF_Formula_Booklet_docx.txt`; `project/extracted/text/10060_..._1232026_624_PM_2_noter_12_generatorer_og_elektromotorer_v10_html.txt`; `project/extracted/text/allSlides_Reading_guide_fall_2026_pdf.txt`; `project/extracted/text/opgave-transcripts/20261118__Opgaver_fra_forelsningen-2.md`, `-3.md`, `20261126__Opgaver_fra_forelsningen-1.md`, `-2.md`; `project/docs/opgave-transcription-notes.md`; `project/docs/exams/exams-2024-2025.md`; `project/docs/exercise-data.json`; exam texts `10060_..._202412_Exam_pdf.txt` + `..._202412_Answers_pdf.txt`, `10060_..._20251222_pdf.txt`, `10060_..._202506_Exam_Copy_pdf.txt` + answers, `Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt`, `Exams_and_Solutions_Combined_exams_and_solutions_pdf.txt`; `project/docs/CONVENTIONS.md`, `CURRICULUM.md`, `topic-sources.json`, `project/docs/topics/forces.md` |

---

## 1. Topic identity and scope

Electromagnetic induction is the mechanism by which a **time-varying magnetic flux** produces an electromotive force, and therefore a current, in a closed conductor. It is the bridge between "a magnetic field exists" and "a magnetic field does work". The topic runs from the flux definition through Faraday's law and Lenz's law, through motional emf, to the non-conservative electric field of a changing field, and closes with the eddy-current phenomena (braking, heating) that the sustainable-energy framing of the course uses.

**In scope**

- Magnetic flux through a surface, including the angle dependence $\Phi_m = BA\cos\theta$ and the surface integral form.
- Faraday's law for one turn and for $N$ turns; the average form $\lvert\varepsilon_{\text{avg}}\rvert = N\lvert\Delta\Phi_m\rvert/\Delta t$; emf as a *voltage difference*, not a force (the wording used in Lecture 12).
- Lenz's law as the sign/direction rule, with the right-hand-rule procedure for the direction of the induced current.
- Motional emf $\varepsilon = B\ell v$, derived twice: from Lorentz-force balance ($E = vB$) and from Faraday's law applied to a loop whose area grows.
- Induced electric fields: $\oint \mathbf{E}\cdot d\boldsymbol{\ell} = -d\Phi_m/dt$, the $E(r)$ field of a circular region of changing field and of a solenoid with decaying current.
- Eddy currents, Lenz braking (magnet in a copper tube, resistive heating, magnetometer/metal detector, maglev and metro braking), and the energy bookkeeping $P_{\text{mech}} = I\varepsilon$.
- The rotating-coil generator as the first application: $\varepsilon(t) = \varepsilon_0\sin\omega t$ with $\varepsilon_0 = NBA\omega$, and the induced torque $\tau = NIAB\sin\theta$. This is the hand-over point to `generators-motors`; the generator itself is briefed there, but the emf law belongs here.

**Out of scope (covered elsewhere)**

- Self-inductance and mutual inductance, RL circuits, energy stored in an inductor (`electric-potential-currents`).
- AC generators with three phases, motors, commutators, transformers and grid distribution (`generators-motors`).
- The Biot–Savart law, Ampère's law, and magnetic materials (`sources-magnetic-field`).
- Maxwell's displacement current and the full electromagnetic wave picture (not covered in this course's EM block as extracted).

**Cross-cutting conventions**

- Right-hand rule is used throughout for $\hat{\mathbf n}$ and for the direction of the induced current; a fixed positive surface normal is kept for the whole circuit, and the sign of $\varepsilon$ then comes out of the minus sign in Faraday's law.
- No gravitational acceleration enters this topic. Where a free-falling magnet is used as a reference (magnet in a copper tube), the deck's free-fall time of $1.7\,\mathrm{m}$ in $0.59\,\mathrm{s}$ is consistent with $g = 9.81\,\mathrm{m/s^2}$; that value is the one used here.
- Numerical answers quoted below are taken from the course's official solutions wherever an official solution exists. Where no official key exists (December 2025 paper) the value is labelled "derived".

---

## 2. Concepts

### 2.1 Magnetic flux (Bridge)

**Principle.** The magnetic flux through a surface $S$ measures how much magnetic field passes through that surface, signed with respect to a chosen unit normal $\hat{\mathbf n}$: $\Phi_m = \int_S \mathbf{B}\cdot\hat{\mathbf n}\,dA$. For a uniform field over a planar surface of area $A$ inclined at angle $\theta$ between $\mathbf B$ and $\hat{\mathbf n}$, $\Phi_m = BA\cos\theta$.

**Governing equations.**

$$\Phi_m=\int_S\mathbf{B}\cdot\hat{\mathbf n}\,dA \tag{FUNDAMENTAL\ LAW}$$

$$\Phi_m = BA\cos\theta \tag{DERIVED\ FORMULA\ UNDER\ ASSUMPTIONS}$$

$$\Phi_m=\pi r^2 B \quad\text{(field normal to a circular loop of radius }r\text{)} \tag{DERIVED\ FORMULA\ UNDER\ ASSUMPTIONS}$$

**Definitions.** $\Phi_m$ magnetic flux, weber (Wb), dimension $\mathrm{kg\,m^2\,s^{-2}\,A^{-1}}$ (= $\mathrm{T\,m^2}$); $\mathbf B$ magnetic flux density, tesla (T), $\mathrm{kg\,s^{-2}\,A^{-1}}$; $A$ surface area, $\mathrm{m^2}$; $\theta$ angle between $\mathbf B$ and the surface normal, rad (dimensionless); $\hat{\mathbf n}$ unit normal, dimensionless.

**Assumptions and validity.** The $BA\cos\theta$ form requires a uniform $\mathbf B$ over the whole surface and a planar surface. The integral form is general. The flux is a property of the *surface with its chosen normal*, not of the field alone; reversing $\hat{\mathbf n}$ reverses the sign.

**Common misconception.** "The flux through a loop is $BA$." It is $BA\cos\theta$: a loop whose normal is parallel to $\mathbf B$ encloses zero *signed* flux. A field that threads the loop but is parallel to its plane contributes nothing to the induced emf.

**Exam note.** December 2025 Q23/Q24 turn entirely on the angle between the field and the loop normal (the field is into the plane, the loop lies in the plane, so $\cos\theta = \pm 1$); the sign of the induced current follows from $\hat{\mathbf n}$ and the minus sign in Faraday's law.

### 2.2 Faraday's law and induced emf

**Principle.** A changing magnetic flux through a circuit produces an electromotive force around that circuit. The emf is a voltage difference (work per unit charge, $\varepsilon = W/q$), not a force on a charge. For $N$ turns sharing the same flux, $\varepsilon = -N\,d\Phi_m/dt$.

**Governing equations.**

$$\varepsilon = -N\frac{d\Phi_m}{dt} \tag{FUNDAMENTAL\ LAW}$$

$$\lvert\varepsilon_{\text{avg}}\rvert = N\frac{\lvert\Delta\Phi_m\rvert}{\Delta t} \tag{DERIVED\ FORMULA\ UNDER\ ASSUMPTIONS}$$

$$I = \frac{\varepsilon}{R} \tag{DERIVED\ FORMULA\ UNDER\ ASSUMPTIONS}$$

**Definitions.** $\varepsilon$ induced emf, volt (V), $\mathrm{kg\,m^2\,s^{-3}\,A^{-1}}$; $N$ number of turns, dimensionless (integer); $R$ total resistance of the circuit, ohm ($\Omega$), $\mathrm{kg\,m^2\,s^{-3}\,A^{-2}}$; $I$ induced current, ampere (A).

**Assumptions and validity.** The differential form applies to a rigid (or explicitly moving) closed conducting path with well-defined geometry; the minus sign encodes Lenz's law. The average form is exact only if $\Phi_m$ is linear in time. $I=\varepsilon/R$ requires the circuit to be ohmic and neglects self-inductance — the course explicitly assumes "vi ser bort fra selvinduktion" (Danish note 12) in every generator example.

**Common misconception.** "The induced emf appears because the field pushes the electrons." A static field does not push charges around a closed loop (the circulation $\oint \mathbf{E}\cdot d\boldsymbol{\ell}$ of a static field is zero). The emf comes from the *change* of flux, and the driving "field" is non-conservative (see 2.5).

**Exam note.** Faraday's law is named explicitly in options of the June 2025 paper (course 10062) and is the operating law of every induction question in the December 2024 and December 2025 papers.

### 2.3 Lenz's law and the direction of the induced current

**Principle.** The induced current flows in the direction whose own magnetic field opposes the *change* in flux that produced it. The minus sign in Faraday's law is Lenz's law in algebraic form.

**Governing equations.**

$$\oint_C \mathbf{E}\cdot d\boldsymbol{\ell} = \varepsilon = -N\frac{d\Phi_m}{dt} \tag{FUNDAMENTAL\ LAW}$$

$$\mathbf B_{\text{loop}}=\frac{\mu_0 I}{2R}\;\text{(single circular loop of radius }R\text{)} \tag{DERIVED\ FORMULA\ UNDER\ ASSUMPTIONS}$$

**Definitions.** $C$ integration path (one turn around the loop), m; $\mu_0 = 4\pi\times10^{-7}\,\mathrm{H/m}$, vacuum permeability, $\mathrm{kg\,m\,s^{-2}\,A^{-2}}$; $\mathbf B_{\text{loop}}$ field produced by the induced current itself, T.

**Assumptions and validity.** "Oppose the *change*", never "oppose the field". If the external field is decreasing, the induced current supports it and points the same way as the external field; if the external field is increasing, the induced current opposes it. The field of a current loop is taken from `sources-magnetic-field` (course formula booklet ch. 15/16 and the solenoid field $B=\mu_0 n I$).

**Common misconception.** "The induced current always opposes the external field." If the external field decreases, the induced current reinforces it. The exam-safe statement is: the induced current opposes the *change of* the flux.

**Exam note.** The course booklet gives a four-step direction procedure: (1) pick the positive surface normal $\hat{\mathbf n}$, (2) write $\Phi_m$ with that normal, (3) evaluate $d\Phi_m/dt$ including its sign, (4) read the current direction from $\varepsilon$ with the right-hand rule. Repeat every one of those steps on a December 2024 or June 2025 question and the direction is right.

### 2.4 Motional emf

**Principle.** A conductor moving through a static magnetic field has charges pushed by the magnetic part of the Lorentz force, $q\,\mathbf v\times\mathbf B$; in steady state the resulting electric force $qE$ balances it, $E = vB$, and the charge separation across the rod produces an emf $\varepsilon = B\ell v$.

**Governing equations.**

$$\mathbf F_B = q\,\mathbf v\times\mathbf B \tag{FUNDAMENTAL\ LAW}$$

$$E = vB \quad\text{(perpendicular motion)} \tag{DERIVED\ FORMULA\ UNDER\ ASSUMPTIONS}$$

$$\varepsilon = B\ell v \tag{DERIVED\ FORMULA\ UNDER\ ASSUMPTIONS}$$

$$I = \frac{B\ell v}{R} \tag{DERIVED\ FORMULA\ UNDER\ ASSUMPTIONS}$$

$$F_{\text{mag}} = I\ell B = \frac{B^2\ell^2 v}{R} \tag{DERIVED\ FORMULA\ UNDER\ ASSUMPTIONS}$$

**Definitions.** $v$ speed of the conductor relative to the field, $\mathrm{m\,s^{-1}}$; $\ell$ length of the rod perpendicular to $\mathbf v$ and $\mathbf B$, m; $E$ charge-separation field inside the rod, $\mathrm{V\,m^{-1}}$; $F_{\text{mag}}$ magnetic force on the rod, N ($\mathrm{kg\,m\,s^{-2}}$).

**Assumptions and validity.** $\mathbf v$, $\mathbf B$ and the rod must be mutually perpendicular for $\varepsilon = B\ell v$; in general $\varepsilon = (\mathbf v\times\mathbf B)\cdot\boldsymbol{\ell}$. The rod's charges must be free to move and the circuit must be closed for a steady current. The force formula $B^2\ell^2 v/R$ assumes the resistance $R$ is constant and that the field is confined to the region of the rod.

**Common misconception.** "A magnetic field does no work, so it cannot drive a current." A magnetic field does no work on a *single* charge, but it does exert forces that separate charges and hence does work around the whole circuit (the work is done by the agent pushing the rod).

**Exam note.** The moving-rod-on-rails figure from Danish note 12 (Fig. 12.1) is the canonical picture; a rod with $B=0.50\,\mathrm{T}$, $\ell=0.40\,\mathrm{m}$, $v=3.0\,\mathrm{m/s}$ gives $\varepsilon = 0.60\,\mathrm{V}$ and, with $R=0.20\,\Omega$, $I = 3.0\,\mathrm{A}$ (Lecture 12, Kuhn).

### 2.5 Induced electric field

**Principle.** A changing magnetic field creates an electric field whose circulation around a closed path is non-zero: $\oint \mathbf E\cdot d\boldsymbol{\ell} = -d\Phi_m/dt$. This field exists even where there is no conductor; a conductor merely makes the current visible.

**Governing equations.**

$$\oint_C \mathbf{E}\cdot d\boldsymbol{\ell} = -\frac{d\Phi_m}{dt} \tag{FUNDAMENTAL\ LAW}$$

$$E(r)=\frac{r}{2}\left|\frac{dB}{dt}\right| \quad (r\le a) \tag{DERIVED\ FORMULA\ UNDER\ ASSUMPTIONS}$$

$$E(r)=\frac{a^2}{2r}\left|\frac{dB}{dt}\right| \quad (r>a) \tag{DERIVED\ FORMULA\ UNDER\ ASSUMPTIONS}$$

$$E_{\text{out}}(r)=\frac{\alpha\mu_0 n I_0 R^2}{2r}e^{-\alpha t},\quad E_{\text{in}}(r)=\frac{\alpha\mu_0 n I_0 r}{2}e^{-\alpha t} \tag{DERIVED\ FORMULA\ UNDER\ ASSUMPTIONS}$$

**Definitions.** $a$ radius of the circular region in which $B$ changes, m; $r$ radius of the circular path on which $E$ is evaluated, m; $n$ turns per unit length of the solenoid, $\mathrm{m^{-1}}$; $I_0$ initial current, A; $\alpha$ decay constant of the solenoid current, $\mathrm{s^{-1}}$; $R$ solenoid radius, m.

**Assumptions and validity.** The circular-region formulas require axial symmetry, a uniform $dB/dt$ inside the region, zero field outside it, and a path that is a circle concentric with the region. The solenoid formulas require a long solenoid, $B=\mu_0 n I$ inside and $B\approx 0$ outside, and $I(t)=I_0 e^{-\alpha t}$. In the course booklet the solenoid field is given without the factor $1/2$ in the extraction; the weekly problem set (2026-11-26, opg. 29.36) confirms the $1/2$ (its answer $1.02\times10^{-4}\,\mathrm{V/m}$ only reproduces with $E = \tfrac{1}{2}r\mu_0 n\,dI/dt$). The two $r$-dependences match at the boundary $r=a$.

**Common misconception.** "There is no electric field unless there is a charge." The induced field is non-conservative: its line integral around a closed path is non-zero, which is why it cannot be described by a scalar potential and why its circulation grows as $1/r$ outside the changing region.

**Exam note.** December 2025 Q23/Q24 ask for the induced current in a loop in a time-dependent field — the same algebra with $I = \varepsilon/R$. The weekly problem set exercises the solenoid case directly.

### 2.6 Eddy currents, Lenz braking and the energy balance (Bridge)

**Principle.** A bulk conductor in a changing field develops closed current loops (eddy currents, *hvirvelstrømme*) whose magnetic force opposes the motion that produced them. The mechanical energy removed from the body appears as Joule heat in the conductor: $P = I^2R = I\varepsilon$.

**Governing equations.**

$$P_{\text{heat}} = I^2R = I\varepsilon \tag{DERIVED\ FORMULA\ UNDER\ ASSUMPTIONS}$$

$$P_{\text{mech}} = F_{\text{mag}} v = \frac{B^2\ell^2 v^2}{R} \tag{DERIVED\ FORMULA\ UNDER\ ASSUMPTIONS}$$

$$v_{\text{terminal}}\;\Rightarrow\; mg = \frac{B^2\ell^2 v_{\text{terminal}}}{R} \tag{DERIVED\ FORMULA\ UNDER\ ASSUMPTIONS}$$

**Definitions.** $P_{\text{heat}}$ Joule heating power, W ($\mathrm{kg\,m^2\,s^{-3}}$); $P_{\text{mech}}$ mechanical power removed from the moving body, W; $v_{\text{terminal}}$ terminal speed of a falling magnet, $\mathrm{m\,s^{-1}}$.

**Assumptions and validity.** Requires a finite conductivity (a plastic tube gives negligible braking, as the note 12 experiment shows), a closed conducting path, and the quasi-static assumption that the field does not change appreciably during one circuit circulation. Self-inductance is neglected.

**Common misconception.** "Lenz's law makes the magnet stop instantly." The braking force is finite and *velocity dependent* ($F\propto v$), so the magnet approaches a terminal speed rather than being arrested; in the copper tube it descends at nearly constant speed instead of free-falling.

**Exam note.** The course uses this concept for its applications slide ("Induktion er overalt": eddy-current brake, metal detector, maglev, metro brake, cryostat cooling, hand generator). Recognising the *category* of the problem is worth more than the algebra in the multiple-choice exam.

### 2.7 Rotating-coil generator emf (Bridge)

**Principle.** A coil of $N$ turns and area $A$ rotating with angular speed $\omega$ in a uniform field has a flux per turn $\Phi_m = BA\cos\omega t$; Faraday's law turns that into a sinusoidal emf of amplitude $\varepsilon_0 = NBA\omega$.

**Governing equations.**

$$\Phi_m = BA\cos(\omega t) \tag{DERIVED\ FORMULA\ UNDER\ ASSUMPTIONS}$$

$$\varepsilon(t) = NBA\omega\sin(\omega t) = \varepsilon_0\sin(\omega t),\qquad \varepsilon_0 = NBA\omega \tag{DERIVED\ FORMULA\ UNDER\ ASSUMPTIONS}$$

$$\tau = N|IA B\sin\theta| \tag{DERIVED\ FORMULA\ UNDER\ ASSUMPTIONS}$$

$$P_{\text{mech}} = I\varepsilon \tag{DERIVED\ FORMULA\ UNDER\ ASSUMPTIONS}$$

**Definitions.** $\omega$ angular speed, $\mathrm{rad\,s^{-1}}$; $\theta$ angle between the coil normal and $\mathbf B$, rad; $\varepsilon_0$ emf amplitude, V; $\tau$ torque on the coil, N·m ($\mathrm{kg\,m^2\,s^{-2}}$).

**Assumptions and validity.** Uniform field, rigid coil, sinusoidal motion, negligible winding resistance and self-inductance (explicit in Danish note 12), so that $I(t) = \varepsilon(t)/R_0$ is in phase with $\varepsilon(t)$. $\omega = 2\pi f$; a power plant running at $50\,\mathrm{rev/s}$ produces $50\,\mathrm{Hz}$.

**Common misconception.** "A generator's emf is constant." It is sinusoidal; the average over a half revolution is zero, which is why the course pairs it with the commutator (DC) and three-phase windings (AC) in `generators-motors`.

**Exam note.** The hand generator of the week-6 exercise sheet is the reference: $N=200$, $B=0.25\,\mathrm{T}$, $A=20\,\mathrm{cm^2}$, $5.0\,\mathrm{rev/s}$ gives $\varepsilon_0 = 3.1\,\mathrm{V}$ (official answer).
---

## 3. Equation catalogue

| Symbol | Equation | Physical meaning | SI unit | Dimension | Validity condition | Derived in |
|---|---|---|---|---|---|---|
| $\Phi_m$ | $\Phi_m = \int_S \mathbf{B}\cdot\hat{\mathbf n}\,dA$ | Signed magnetic flux through $S$ with normal $\hat{\mathbf n}$ | Wb | $\mathrm{kg\,m^2\,s^{-2}\,A^{-1}}$ | Any surface; sign fixed by $\hat{\mathbf n}$ | 2.1 |
| $\Phi_m$ | $\Phi_m = BA\cos\theta$ | Flux through a planar surface in a uniform field | Wb | $\mathrm{kg\,m^2\,s^{-2}\,A^{-1}}$ | Uniform $\mathbf B$, planar surface | 2.1 |
| $\Phi_m$ | $\Phi_m = \pi r^2 B$ | Flux through a circular loop with $B\perp$ loop | Wb | $\mathrm{kg\,m^2\,s^{-2}\,A^{-1}}$ | Field normal to the loop, uniform over it | 2.1 |
| $\varepsilon$ | $\varepsilon = -N\,d\Phi_m/dt$ | Faraday's law: induced emf around $N$ turns | V | $\mathrm{kg\,m^2\,s^{-3}\,A^{-1}}$ | Closed path, differentiable $\Phi_m(t)$ | 2.2 |
| $\varepsilon$ | $\lvert\varepsilon_{\text{avg}}\rvert = N\lvert\Delta\Phi_m\rvert/\Delta t$ | Average emf over a time interval | V | $\mathrm{kg\,m^2\,s^{-3}\,A^{-1}}$ | $\Phi_m$ linear in $t$ over the interval | 4.1 |
| $I$ | $I = \varepsilon/R$ | Ohmic response of the induced circuit | A | $\mathrm{A}$ | Ohmic conductor, self-inductance neglected | 2.2 |
| $\varepsilon$ | $\varepsilon = -N\,d(BA\cos\theta)/dt$ | Faraday applied to a rotating or tilting coil | V | $\mathrm{kg\,m^2\,s^{-3}\,A^{-1}}$ | Constant $B$, $A$; variable $\theta(t)$ | 4.2 |
| $\varepsilon$ | $\varepsilon = B\ell v$ | Motional emf across a rod of length $\ell$ | V | $\mathrm{kg\,m^2\,s^{-3}\,A^{-1}}$ | $\mathbf v\perp\mathbf B\perp\boldsymbol{\ell}$, steady state | 4.3 |
| $I$ | $I = B\ell v/R$ | Current in the moving-rod circuit | A | $\mathrm{A}$ | Constant $R$, closed circuit | 4.3 |
| $F_{\text{mag}}$ | $F_{\text{mag}} = I\ell B$ | Magnetic force on a current-carrying rod | N | $\mathrm{kg\,m\,s^{-2}}$ | $\mathbf I\perp\mathbf B$ | 4.3 |
| $F_{\text{mag}}$ | $F_{\text{mag}} = B^2\ell^2 v/R$ | Lenz-braking force on the rod | N | $\mathrm{kg\,m\,s^{-2}}$ | Constant $B$, $R$; note the extra factor $B$ | 4.3 |
| $E$ | $E = vB$ | Charge-separation field inside a moving rod | V/m | $\mathrm{kg\,m\,s^{-3}\,A^{-1}}$ | Perpendicular motion, steady state | 4.3 |
| $\mathbf{E}$ | $\oint_C \mathbf{E}\cdot d\boldsymbol{\ell} = -d\Phi_m/dt$ | Non-conservative induced electric field | V | $\mathrm{kg\,m^2\,s^{-3}\,A^{-1}}$ | Closed path $C$ bounding $S$ | 4.4 |
| $E(r)$ | $E(r) = \tfrac{r}{2}\lvert dB/dt\rvert$, $r\le a$ | Induced field inside a circular region of changing field | V/m | $\mathrm{kg\,m\,s^{-3}\,A^{-1}}$ | Axial symmetry, uniform $dB/dt$ inside $r<a$, $B=0$ outside | 4.4 |
| $E(r)$ | $E(r) = \tfrac{a^2}{2r}\lvert dB/dt\rvert$, $r>a$ | Induced field outside that region | V/m | $\mathrm{kg\,m\,s^{-3}\,A^{-1}}$ | Same model, path outside the region | 4.4 |
| $E(r)$ | $E_{\text{out}} = \alpha\mu_0 n I_0 R^2 e^{-\alpha t}/(2r)$; $E_{\text{in}} = \alpha\mu_0 n I_0 r e^{-\alpha t}/2$ | Induced field of a solenoid with decaying current $I_0e^{-\alpha t}$ | V/m | $\mathrm{kg\,m\,s^{-3}\,A^{-1}}$ | Long solenoid, $B=\mu_0 n I$ inside, $B\approx0$ outside | 4.5 |
| $B$ | $B = \mu_0 I/(2R)$ | Field at the centre of a circular loop | T | $\mathrm{kg\,s^{-2}\,A^{-1}}$ | Loop radius $R$ much larger than the observation point | `sources-magnetic-field` |
| $B$ | $B = \mu_0 n I$ | Field inside a long solenoid | T | $\mathrm{kg\,s^{-2}\,A^{-1}}$ | Long solenoid, air core | `sources-magnetic-field` |
| $\varepsilon$ | $\varepsilon(t) = \varepsilon_0\sin\omega t$, $\varepsilon_0 = NBA\omega$ | Emf of a rotating coil | V | $\mathrm{kg\,m^2\,s^{-3}\,A^{-1}}$ | Uniform $B$, constant $A$, no self-inductance | 4.2 |
| $\tau$ | $\tau = N\lvert I A B\sin\theta\rvert$ | Torque on the rotating coil | N·m | $\mathrm{kg\,m^2\,s^{-2}}$ | Constant-field region, negligible friction | 4.6 |
| $\tau_z$ | $\tau_z = \dfrac{\pi^2 r^4 B^2\omega}{R_0}\sin^2(\omega t)$ | Instantaneous generator torque for a coil of radius $r$ | N·m | $\mathrm{kg\,m^2\,s^{-2}}$ | Coil of radius $r$, $I=\varepsilon/R_0$, field normal at $t=0$ | 4.6 |
| $P$ | $P_{\text{mech}} = I\varepsilon = I^2R$ | Mechanical power delivered to the circuit | W | $\mathrm{kg\,m^2\,s^{-3}}$ | Lossless coupling, Ohmic load | 2.6 |
| $P$ | $P = F_{\text{mag}} v = B^2\ell^2 v^2/R$ | Mechanical power removed from a moving conductor | W | $\mathrm{kg\,m^2\,s^{-3}}$ | Same as the row above | 2.6 |
| $\varepsilon$ | $\varepsilon = \dfrac{\pi d_S^2 N B v}{4\,d_M}$ | Emf in a solenoid of diameter $d_S$ while a magnet of diameter $d_M$ passes at speed $v$ | V | $\mathrm{kg\,m^2\,s^{-3}\,A^{-1}}$ | Magnet field constant over the solenoid cross-section; $\Phi$ changes from $+\,\Phi_{\max}$ to $-\,\Phi_{\max}$ during the passage | 4.7 |
| $B(z)$ | $B(z) = \dfrac{\mu_0 M h d_M^2}{8\left[(d_M/2)^2+(h/2)^2+z^2\right]^{3/2}}$ | On-axis field of a magnetised disc used in the dynamo exercise | T | $\mathrm{kg\,s^{-2}\,A^{-1}}$ | As printed on the week-6 solution sheet; see §12 for the reconstruction caveat | week-6 sheet |
| $d_{\text{Cu}}$ | $d_{\text{Cu}} = 2\sqrt{\dfrac{\rho L}{\pi R}}$ | Minimum copper wire diameter for the bicycle-light generator | m | $\mathrm{m}$ | Wire length $L$, resistivity $\rho=1.68\times10^{-8}\,\Omega\,\mathrm{m}$ | 4.7 |
| $\rho$ | $R = \rho L/A_{\text{wire}}$ | Resistance of the winding | $\Omega$ | $\mathrm{kg\,m^2\,s^{-3}\,A^{-2}}$ | Constant resistivity, uniform wire | 4.7 |
| $\omega$ | $\omega = 2\pi f$ | Angular speed from rotation frequency | rad/s | $\mathrm{s^{-1}}$ | Rigid rotation | 4.2 |

---

## 4. Derivations

### 4.1 Average emf from a flux change

**Starting point.** A loop of area $A$ sits in a uniform field that changes from $B_1$ to $B_2$ in time $\Delta t$, with $\mathbf B$ perpendicular to the loop throughout.

**Mathematical assumptions.** $B(t)$ linear over the interval; $A$ constant; single turn unless stated.

**Steps.**
1. $\Phi_m = BA\cos\theta$ with $\theta = 0 \Rightarrow \Phi_m = BA$.
2. $\Delta\Phi_m = A(B_2-B_1)$.
3. $\lvert\varepsilon_{\text{avg}}\rvert = N\lvert\Delta\Phi_m\rvert/\Delta t = NA\lvert B_2-B_1\rvert/\Delta t$.

**Final expression.** $\lvert\varepsilon_{\text{avg}}\rvert = NA\lvert B_2-B_1\rvert/\Delta t$.

**Physical interpretation.** Only the *change* of flux produces emf; a constant large field produces none.

**Where it breaks down.** If $B(t)$ is not linear, the average emf is $NA\langle \lvert dB/dt\rvert\rangle$, and one must integrate (see the exponential case, §4.8).

### 4.2 Faraday's law applied to a rotating coil

**Starting point.** $N$-turn coil, area $A$, rotating at angular speed $\omega$ in a uniform field $\mathbf B$; the coil normal makes angle $\theta = \omega t$ with $\mathbf B$ at $t=0$.

**Mathematical assumptions.** Rigid coil, uniform field, $\theta(0)=0$, no self-inductance, constant winding resistance $R_0$.

**Steps.**
1. $\Phi_m(t) = BA\cos(\omega t)$ per turn.
2. $\varepsilon = -N\,d\Phi_m/dt = -NBA(-\omega\sin\omega t) = NBA\omega\sin(\omega t)$.
3. $I(t) = \varepsilon(t)/R_0$.
4. The emf is zero at $\omega t = 0, \pi$ (flux extremum) and maximal at $\omega t = \pi/2$ (flux crosses zero fastest).

**Final expression.** $\varepsilon(t) = \varepsilon_0\sin\omega t$ with $\varepsilon_0 = NBA\omega$.

**Physical interpretation.** A generator converts rotation into an alternating voltage; the amplitude grows with turns, area and speed.

**Where it breaks down.** If the coil has appreciable inductance, the current lags the emf and $\varepsilon_0$ no longer fixes the delivered power; if $B$ varies with angle, the simple sine is replaced by the integral of $B\,\mathrm dA\,\mathrm d\theta$.

### 4.3 Motional emf: two independent routes

**Starting point.** A conducting rod of length $\ell$ slides with speed $v$ along rails in a uniform field $\mathbf B$; the rails are joined by a resistor $R$ far away.

**Route A — Lorentz force (as in Lecture 12, Kuhn).**
1. Each free charge in the rod has velocity $\mathbf v$ and feels $\mathbf F_B = q\,\mathbf v\times\mathbf B$ (magnitude $qvB$ when $\mathbf v\perp\mathbf B$).
2. Charges accumulate at the ends until the electric force $qE$ balances the magnetic force: $qE = qvB \Rightarrow E = vB$.
3. The end-to-end potential difference is $\varepsilon = E\ell = vB\ell$.

**Route B — Faraday's law on the changing-area loop.**
1. The closed loop formed by the rod and the rails has area $A(t) = \ell x(t)$, with $\dot x = v$.
2. $\Phi_m = B\ell x(t)$, so $d\Phi_m/dt = B\ell v$.
3. $\varepsilon = -d\Phi_m/dt = -B\ell v$; the sign follows from the chosen normal, the magnitude is $B\ell v$.

**Final expression (both routes).** $\varepsilon = B\ell v$; $I = B\ell v/R$; magnetic force on the rod $F = I\ell B = B^2\ell^2 v/R$; mechanical power removed $P = Fv = B^2\ell^2v^2/R = I\varepsilon = I^2R$.

**Physical interpretation.** The power taken out of the agent that drags the rod equals the power dissipated in $R$ — the energy statement that makes the whole topic consistent.

**Where it breaks down.** $F = B^2\ell^2v/R$ assumes $B$ and $R$ are constant and that the field is confined to the rod's region; if $R$ is speed dependent (eddy currents in a solid plate) the relation between force and speed is no longer linear and the terminal speed must be found from the full force balance.

### 4.4 Induced electric field of a circular region of changing field

**Starting point.** A circular region of radius $a$ carries a uniform, time-varying field $B(t)$ out of the page; $B=0$ outside. Find the induced field on a concentric circle of radius $r$.

**Mathematical assumptions.** Axial symmetry (so $E$ is tangential and constant along the circle); $B$ uniform over the region and zero outside; path of radius $r$ centred on the region.

**Steps.**
1. Faraday: $\oint_C \mathbf E\cdot d\boldsymbol{\ell} = E\cdot 2\pi r = -d\Phi_m/dt$.
2. For $r \le a$: $\Phi_m = \pi r^2 B$, so $2\pi r E = -\pi r^2 dB/dt \Rightarrow E = -\tfrac{r}{2}dB/dt$.
3. For $r > a$: $\Phi_m = \pi a^2 B$, so $2\pi r E = -\pi a^2 dB/dt \Rightarrow E = -\tfrac{a^2}{2r}dB/dt$.
4. At $r=a$ both give $E = \tfrac{a}{2}\lvert dB/dt\rvert$: the field is continuous at the boundary.
5. Scaling check: inside, $E\propto r$; outside, $E\propto 1/r$.

**Final expression.** $E(r) = \tfrac{r}{2}\lvert dB/dt\rvert$ for $r\le a$ and $E(r)=\tfrac{a^2}{2r}\lvert dB/dt\rvert$ for $r>a$.

**Physical interpretation.** The induced field is non-conservative: its circulation around a small loop strictly inside the region tends to zero as the loop shrinks, but the circulation around a large loop does not.

**Where it breaks down.** For a non-circular region or a non-uniform $B(r,t)$ the contour integral must be done directly; the result then depends on the path, which is exactly why the field cannot be written as $-\nabla V$.

### 4.5 Induced electric field of a solenoid with decaying current

**Starting point.** A long solenoid of radius $R$, $n$ turns per metre, carries $I(t) = I_0 e^{-\alpha t}$.

**Mathematical assumptions.** Long solenoid: $B_{\text{in}} = \mu_0 n I(t)$, $B_{\text{out}} \approx 0$; quasi-static fields; $R$ is the solenoid radius and $r$ the radius of the evaluation circle.

**Steps.**
1. $dB/dt = -\alpha\mu_0 n I_0 e^{-\alpha t} = -\alpha\mu_0 n I(t)$.
2. Inside ($r<R$): $\Phi_m = \pi r^2 B$, so $2\pi r E = \pi r^2 \alpha\mu_0 n I_0 e^{-\alpha t} \Rightarrow E = \tfrac{\alpha\mu_0 n I_0 r}{2}e^{-\alpha t}$.
3. Outside ($r>R$): $\Phi_m = \pi R^2 B$, so $2\pi r E = \pi R^2 \alpha\mu_0 n I_0 e^{-\alpha t} \Rightarrow E = \tfrac{\alpha\mu_0 n I_0 R^2}{2r}e^{-\alpha t}$.
4. At $r=R$ both agree.

**Final expression.** $E_{\text{in}} = \tfrac{1}{2}\alpha\mu_0 n I_0 r e^{-\alpha t}$; $E_{\text{out}} = \tfrac{\alpha\mu_0 n I_0 R^2}{2r}e^{-\alpha t}$.

**Physical interpretation.** The field decays exponentially with the current and varies as $r$ inside, $1/r$ outside — the same two regimes as §4.4, now driven by a decaying rather than a growing field.

**Where it breaks down.** Finite solenoid length (end effects), and the neglect of self-inductance of the loop that is being probed.

### 4.6 Generator torque

**Starting point.** The rotating coil of §4.2, of radius $r$, in a uniform field $\mathbf B$, loaded by $R_0$.

**Mathematical assumptions.** $\theta = \omega t$; $I(t) = \varepsilon(t)/R_0$ (no self-inductance); field direction constant; coil planar.

**Steps.**
1. Magnetic moment of the coil: $\mu = NIA = NI\pi r^2$, directed along the coil normal.
2. Torque magnitude: $\tau = \mu B\sin\theta = NI\pi r^2 B\sin(\omega t)$.
3. Substitute $I = \pi r^2 B\omega\sin(\omega t)/R_0$: $\tau_z = \dfrac{\pi^2 r^4 B^2\omega}{R_0}\sin^2(\omega t)$.
4. Mean torque over one revolution: $\bar\tau = \dfrac{1}{2}\dfrac{\pi^2 r^4 B^2\omega}{R_0}$ because $\langle\sin^2\rangle = 1/2$.

**Final expression.** $\tau_z(t) = \dfrac{\pi^2 r^4 B^2\omega}{R_0}\sin^2(\omega t)$.

**Physical interpretation.** The torque vanishes twice per revolution (at the flux extrema) and peaks twice; the external drive must always supply power, so the torque on the coil opposes the rotation (Lenz again).

**Where it breaks down.** The $\sin^2$ form assumes $I$ is in phase with $\varepsilon$; with inductance the current lags and the torque waveform is distorted (this is exactly why real machines are built in three phases).

### 4.7 Dynamo (bicycle-light) emf and winding design

**Starting point.** A solenoid of diameter $d_S$ and $N$ turns is fixed; a magnet of diameter $d_M$ and height $h$ with magnetisation $M$ passes through it at speed $v$. The magnet's field on the solenoid axis is $B(z)$ as given on the week-6 solution sheet.

**Mathematical assumptions.** $B$ constant over the solenoid cross-section; the flux changes sign during the passage; the passage time is $t_{\text{pass}} = d_M/v$.

**Steps.**
1. Flux at the deepest point: $\Phi_{\max} = N\cdot B\cdot(\pi d_S^2/4)$.
2. The flux goes from $+\Phi_{\max}$ to $-\Phi_{\max}$ in one passage: $\lvert\Delta\Phi\rvert = 2\Phi_{\max}$.
3. $\lvert\varepsilon_{\text{avg}}\rvert = 2\Phi_{\max}/t_{\text{pass}} = 2N B (\pi d_S^2/4) v/d_M = \dfrac{\pi d_S^2 N B v}{4 d_M}$.
4. The two LEDs of the bicycle light in series need 5.0 V in total, so at the magnet's full speed the winding may deliver at most $\varepsilon_{\max}-5.0\,\mathrm{V} = 8.7\,\mathrm{V}-5.0\,\mathrm{V} = 3.7\,\mathrm{V}$ across them at the rated current of 20 mA.
5. Maximum winding resistance: $R_{\max} = 3.7\,\mathrm{V}/0.020\,\mathrm{A} = 185\,\Omega$.
6. Winding length $L = N\pi d_S = 1000\pi\times0.010 = 31.4\,\mathrm{m}$; wire area $A_w = \rho L/R$ with $\rho = 1.68\times10^{-8}\,\Omega\,\mathrm{m}$, so $A_w = 1.68\times10^{-8}\times31.4/185 = 2.85\times10^{-9}\,\mathrm{m^2}$.
7. $d_{\text{Cu}} = 2\sqrt{A_w/\pi} = 2\sqrt{\rho L/(\pi R)} = 60\,\mu\mathrm{m}$.

**Final expression.** $\varepsilon_{\text{avg}} = \dfrac{\pi d_S^2 N B v}{4 d_M}$; $d_{\text{Cu}} = 2\sqrt{\rho L/(\pi R)}$.

**Physical interpretation.** The emf does not come from changing the field, only from changing the flux (a fixed ring, a moving magnet); the design is an optimisation between voltage drop in the diodes and resistive loss in the winding.

**Where it breaks down.** If the magnet's field varies appreciably over the solenoid cross-section, or if the magnet does not fully pass (partial insertion), the flux-change argument must be redone; the printed $B(z)$ itself carries an extraction caveat (§12).

### 4.8 Current in a loop with an exponentially saturating field

**Starting point.** A circular conductor of radius $a$ and resistance $R_0$ lies in a field that grows as $B(t) = B_0(1-e^{-t/t_0})$ (week-5 exercise 3).

**Mathematical assumptions.** Field uniform over the loop and normal to it; single turn; ohmic conductor; $B=0$ for $t<0$.

**Steps.**
1. $\Phi_m(t) = \pi a^2 B_0(1-e^{-t/t_0})$.
2. $\lvert\varepsilon\rvert = \pi a^2 B_0 \frac{e^{-t/t_0}}{t_0}$.
3. $I(t) = \dfrac{\pi a^2 B_0 e^{-t/t_0}}{R_0 t_0}$.
4. Numerical: $a = 0.200\,\mathrm{m}$, $B_0 = 0.100\,\mathrm{T}$, $t_0 = 2.00\times10^{-3}\,\mathrm{s}$, $R_0 = 10.0\,\Omega$ gives $I(0) = \pi(0.2)^2(0.1)/(10.0\times2.00\times10^{-3}) = 0.628\,\mathrm{A}$.

**Final expression.** $I(t) = \dfrac{\pi a^2 B_0}{R_0 t_0}e^{-t/t_0}$.

**Physical interpretation.** The current is largest at the moment of fastest change ($t=0$) and decays to zero even though the field keeps growing — an ideal exam question for separating "the field" from "the change of the field".

**Where it breaks down.** For $t<0$ the expression must be clipped to zero; the sign of the current is set by Lenz (clockwise for a growing field out of the page), which the formula above only gives in magnitude.
---

## 5. Problem categories

### 5.1 Direction of an induced current (Lenz's law)

**Recognition.** The question gives a field direction, its change, and a loop; it asks "clockwise or counterclockwise", "into or out of the page", or asks for the sign of the induced emf. Typically "Do not know" and a "both/no current" option are among the choices.

**Method.** Fix the positive normal $\hat{\mathbf n}$ of the loop (choose it so the answer is easiest to read), write $\Phi_m$ with that normal, determine the sign of $d\Phi_m/dt$, and apply $\varepsilon = -N\,d\Phi_m/dt$; translate the sign into a current direction with the right-hand rule.

**Solution steps.** (1) Draw the field and its arrow of change. (2) Ask: does the flux through the loop grow or shrink, and in which signed sense? (3) The induced current must create a field that opposes that change. (4) Right-hand rule for the loop field gives the current direction.

**Verification.** Check that the induced field opposes the *change*: for a growing field into the page, the induced current is clockwise; for a shrinking field into the page, it is counterclockwise.

**Common mistakes.** Using the direction of the external field instead of its change; forgetting that the answer depends on whether the field grows or decays; choosing a normal and then forgetting to keep it fixed for the whole circuit.

**Exam link.** December 2024 Q26 (three marked points, key C, E, G); June 2025 (course 10062) Q24 (key B, E, H); December 2025 Q23 (clockwise vs counterclockwise options).

**Worked example (official answer).** *Week-5 exercise 3a:* a circular conductor of radius $a = 20.0\,\mathrm{cm}$ and total resistance $R_0 = 10.0\,\Omega$ lies in a uniform field pointing out of the plane. Official solution: "an increasing magnetic field will induce a clockwise current, whereas a decreasing field will induce a counterclockwise current."

### 5.2 Flux change over a time interval → average emf

**Recognition.** The field (or the loop area, or the orientation) changes by a stated amount in a stated time; the question asks for an average emf, a voltage, or a charge.

**Method.** Compute $\Delta\Phi_m$ for the two end states, divide by $\Delta t$, multiply by $N$.

**Solution steps.** (1) $\Phi_{m,1} = B_1A\cos\theta_1$, $\Phi_{m,2} = B_2A\cos\theta_2$. (2) $\lvert\varepsilon_{\text{avg}}\rvert = N\lvert\Phi_{m,2}-\Phi_{m,1}\rvert/\Delta t$. (3) If a current is asked, $I = \varepsilon/R$.

**Verification.** Units: $\mathrm{Wb/s} = \mathrm{V}$. Sanity: no change of flux means no emf.

**Common mistakes.** Using $\Delta B$ but forgetting $\cos\theta$ changes; averaging instead of differentiating; using the instantaneous value where the average is asked.

**Exam link.** The December 2024 and June 2025 papers both use a graph of $B(t)$; the "average emf" form is the fallback when the graph is not linear.

**Worked example (official answer).** *Weekly problem set, 18 November 2026, opg. 29.2:* $B = 6\times10^{-5}\,\mathrm{T}$, loop area $A = 12\times10^{-4}\,\mathrm{m^2}$, $N = 200$ turns, $\Delta t = 0.04\,\mathrm{s}$. $\Phi_m = BA = 7.2\times10^{-8}\,\mathrm{Wb}$; $\lvert\varepsilon_{\text{avg}}\rvert = 200\times7.2\times10^{-8}/0.04 = 3.6\times10^{-4}\,\mathrm{V}$ (sheet's answer).

### 5.3 Time-dependent field → instantaneous emf and current

**Recognition.** $B(t)$ is given analytically (e.g. $B(t) = B_0(1+\omega t)$ or $B(t)=B_0e^{-t/t_0}$); the question asks for the emf or the induced current at a given instant.

**Method.** Differentiate $\Phi_m(t)$ — do not compute a "change over the whole interval" — then apply Ohm's law.

**Solution steps.** (1) $A = a^2$ for a square loop of side $a$. (2) $\varepsilon(t) = -NA\,dB/dt$. (3) $I(t) = \varepsilon(t)/R$.

**Verification.** Dimensional check: $A\,dB/dt$ has units $\mathrm{m^2\,T/s} = \mathrm{V}$. Limiting case: constant $B \Rightarrow dB/dt = 0 \Rightarrow$ no current.

**Common mistakes.** Confusing $B$ with $dB/dt$; using $\cos\theta$ where the field is normal to the loop; forgetting that the resistance, not the emf, sets the current.

**Exam link.** December 2025 Q23/Q24 (shared stem): square conductor of side $a = 10.0\,\mathrm{cm}$, $R = 35.0\,\mathrm{m\Omega}$, field into the page with $B(t) = (0.21\,\mathrm{T})(2+\omega t)$, $\omega = 6.0\,\mathrm{s^{-1}}$; Q24 asks for the induced current at $t = 1.00\,\mathrm{s}$. (No answer key was extracted for this paper, so the value below is derived, but it coincides with one of the printed options.)

**Worked example (derived value matching a printed option).** $dB/dt = 0.21\,\mathrm{T}\times6.0\,\mathrm{s^{-1}} = 1.26\,\mathrm{T/s}$; $A = (0.100\,\mathrm{m})^2 = 1.00\times10^{-2}\,\mathrm{m^2}$; $\lvert\varepsilon\rvert = 1.26\times1.00\times10^{-2} = 12.6\,\mathrm{mV}$; $I = 12.6\times10^{-3}/35.0\times10^{-3} = 0.360\,\mathrm{A} = 360\,\mathrm{mA}$ — one of the eight options of December 2025 Q24.

### 5.4 Motional emf on a moving rod or loop

**Recognition.** A rod slides on rails, a loop moves into or out of a field, or a magnet moves through a fixed coil; the question asks for an emf, a current or a force.

**Method.** Decide whether the *area* changes (use Faraday on the loop) or the *field* changes (also Faraday), or whether the conductor moves in a static field (use $\varepsilon = B\ell v$). Both routes must agree.

**Solution steps.** (1) Identify the circuit and the quantity that changes. (2) $\varepsilon = -N\,d\Phi_m/dt$, with $\Phi_m = \Phi_m(\text{area}, B, \theta)$. (3) $I = \varepsilon/R$; (4) force $F = I\ell B$ if the question asks for the force.

**Verification.** Dimensional check $B\ell v$: $\mathrm{T\,m\,m/s} = \mathrm{V}$. Limiting case: $v=0 \Rightarrow$ no emf; $B=0 \Rightarrow$ no emf.

**Common mistakes.** Forgetting the factor $N$ for multi-turn coils; using $F = I\ell B$ with the wrong $\ell$ (the length of the *rod*, not of the loop); forgetting that the magnetic force does no work on the charge but the emf still appears.

**Exam link.** December 2025 Q23 (options on how the emf scales with the side length: area scaling gives a factor 4, not 2, when the side is doubled); the moving-rod figure of Danish note 12.

**Worked example (official answer).** *Lecture 12 (Kuhn):* a metal rod of length $\ell = 0.40\,\mathrm{m}$ moves at $v = 3.0\,\mathrm{m/s}$ perpendicular to $B = 0.50\,\mathrm{T}$; $\varepsilon = B\ell v = 0.60\,\mathrm{V}$; with circuit resistance $R = 0.20\,\Omega$, $I = 3.0\,\mathrm{A}$.

### 5.5 Eddy currents, induced electric field and braking

**Recognition.** A magnet falls through a copper tube; a conductor moves in a field; a solenoid current decays; the question asks about a braking force, heating power, or the induced field at some radius.

**Method.** Write the emf around the relevant circuit (or the circulation of the induced field), then use $I=\varepsilon/R$, $F = I\ell B$, $P=I^2R$.

**Solution steps.** (1) $\Phi_m(t)$ through the relevant ring. (2) $\varepsilon = -d\Phi_m/dt$. (3) $I = \varepsilon/R$. (4) $F = I\ell B$; (5) $P = I\varepsilon$ and check $P_{\text{mech}} = Fv$.

**Verification.** Energy check $I\varepsilon = Fv$ — if these disagree, a factor is missing. For a magnet at terminal speed, $mg = F_{\text{brake}}$.

**Common mistakes.** Dropping a factor of $B$ in the braking force ($F = B^2\ell^2v/R$, not $B\ell^2v/R$); confusing the eddy current with the magnet's own field; assuming the magnet stops instead of reaching a terminal speed.

**Exam link.** Application questions rather than formula questions: the course "induction is everywhere" slide (brake, metal detector, maglev, metro brake, cryostat cooling, hand generator).

**Worked example (official answer).** *Weekly problem set, 26 November 2026, opg. 29.36 (statement reconstructed):* solenoid with $n = 900\,\mathrm{m^{-1}}$ and $dI/dt = 36\,\mathrm{A/s}$ (no unit given on the sheet); the induced field at $r = 0.5\,\mathrm{cm}$ is $E = \tfrac{1}{2}r\mu_0 n\,dI/dt = \tfrac{1}{2}(0.005)(4\pi\times10^{-7})(900)(36) = 1.02\times10^{-4}\,\mathrm{V/m}$ (sheet's answer).

### 5.6 Generator emf, torque and power

**Recognition.** A coil rotates in a field; a hand generator, a dynamo or a power-plant alternator is mentioned; the question asks for an emf amplitude, a frequency, a torque or a delivered power.

**Method.** $\Phi_m = BA\cos\omega t \Rightarrow \varepsilon_0 = NBA\omega$; $\varepsilon(t) = \varepsilon_0\sin\omega t$; $\tau = N\lvert IAB\sin\theta\rvert$; $P = I\varepsilon$.

**Solution steps.** (1) Identify $N$, $A$ (or $r$), $B$, $\omega = 2\pi f$. (2) $\varepsilon_0 = NBA\omega$. (3) $I(t) = \varepsilon(t)/R_0$. (4) Torque and power.

**Verification.** Halving the rotation speed halves $\varepsilon_0$ and the frequency; the average torque over a revolution is half the peak.

**Common mistakes.** Using revolutions per second instead of radians per second; using the peak instead of the rms value when a lamp or a grid frequency is mentioned; forgetting that $\varepsilon_0 \propto \omega$ but the torque of §4.6 also contains $\omega$.

**Exam link.** Handled mostly in `generators-motors`; in this topic the multiple-choice questions are typically "which quantity doubles when …".

**Worked example (official answers).** *Week-6 exercise 1 (hand generator):* $N = 200$, $B = 0.25\,\mathrm{T}$, $A = 20\,\mathrm{cm^2}$, $5.0\,\mathrm{rev/s}$ gives $\varepsilon_0 = NBA\omega = 200\times0.25\times2.0\times10^{-3}\times2\pi\times5.0 = 3.1\,\mathrm{V}$ (official answer). *Week-6 exercise 2 (bicycle light):* $\varepsilon_{\max} = 8.7\,\mathrm{V}$, minimum copper wire diameter $d_{\text{Cu}} = 60\,\mu\mathrm{m}$ (official answers).

### 5.7 Periodic or exponentially changing field: shape of the current

**Recognition.** The current in the loop is asked for as a function of time, or the phase between the driving current and the induced current is asked.

**Method.** Differentiate the *source* quantity (a current, a flux), not the field. Compare phases.

**Solution steps.** (1) Compute the source field or flux. (2) Differentiate. (3) Compare the phase with the driver.

**Verification.** The induced current is $90^\circ$ out of phase with a sinusoidal *flux*, and in phase with $d\Phi/dt$; for a sinusoidal driving current $I_0\cos\omega t$, the induced current is $\propto \sin\omega t$.

**Common mistakes.** Differentiating the driving current instead of the flux and then forgetting the chain rule through $B$; claiming the induced current is in phase with the driver.

**Exam link.** The June 2025 (course 10062) Q24 asks for the shape of $I(t)$ on a graph for a ring in a varying field (key B, E, H).

**Worked example (official answer).** *Week-5 exercise 3b:* $B(t) = B_0(1-e^{-t/t_0})$ gives $I(t) = \pi a^2B_0 e^{-t/t_0}/(R_0 t_0)$; with $a = 20.0\,\mathrm{cm}$, $B_0 = 0.1\,\mathrm{T}$, $t_0 = 2.00\,\mathrm{ms}$, $R_0 = 10.0\,\Omega$ the official answer is $I(0) = 0.628\,\mathrm{A}$, decaying with time constant $2.00\,\mathrm{ms}$ (official answer, matching `exercise-data.json` entry EMW5-EX3).

---

## 6. Common misconceptions and traps

1. **"The induced current opposes the external magnetic field."** Wrong: it opposes the *change* of the flux. If the external field is decaying, the induced current reinforces it. Correct statement: the induced current flows so that its own field opposes the change of flux that produced it.
2. **"emf is a force."** Wrong: emf is a voltage difference, the work per unit charge, $\varepsilon = W/q$; the Lecture 12 recap puts it exactly this way ("The emf – not a force, a voltage difference!"). Correct statement: emf is measured in volts and is a potential difference around the circuit.
3. **"The flux is $BA$."** Wrong: $\Phi_m = BA\cos\theta$; a loop whose normal is parallel to $\mathbf B$ has zero signed flux. Correct statement: flux is measured relative to a chosen surface normal.
4. **"A magnetic field produces an emf."** Wrong: only a *changing* flux does. Correct statement: a static field in a static circuit gives zero emf, however strong the field is.
5. **"The emf comes from the magnetic force pushing the electrons around the circuit."** Wrong: a static magnetic force is perpendicular to the velocity and does no work; it can only deflect charges (creating the charge separation that produces $E = vB$). Correct statement: the work around the circuit is done by the agent that moves the conductor or by the non-conservative induced electric field.
6. **"The minus sign in Faraday's law is a correction for the choice of normal."** Wrong: the sign of $\varepsilon$ does depend on the normal, but the minus sign itself is Lenz's law. Correct statement: the sign of the induced current opposes the change of flux; flipping the normal flips both the flux and the emf, leaving the physical direction unchanged.
7. **"The induced electric field needs a conductor."** Wrong: the field exists in empty space; a conductor only makes the current observable. Correct statement: $\oint\mathbf E\cdot d\boldsymbol{\ell} = -d\Phi_m/dt$ holds for any closed path.
8. **"Outside the changing region the induced field is zero because the field there is zero."** Wrong: the flux through the *whole* enclosed area still changes. Correct statement: outside, $E \propto 1/r$ with $E = a^2\lvert dB/dt\rvert/(2r)$.
9. **"The motional emf is $B\ell v$ always."** Wrong: the general form is $\varepsilon = (\mathbf v\times\mathbf B)\cdot\boldsymbol{\ell}$, and $B\ell v$ requires mutual perpendicularity. Correct statement: only the component of $\mathbf v$ perpendicular to $\mathbf B$ contributes.
10. **"The braking force on a moving rod is $I\ell B = B\ell^2v/R$."** Wrong: $I = B\ell v/R$, so $F = I\ell B = B^2\ell^2 v/R$; a factor of $B$ is missing in the shortened form. Correct statement: $F \propto v$ with the extra factor $B$ (this is exactly the slip flagged in the 26 November 2026 weekly problem set).
11. **"The magnet in the copper tube is stopped by the eddy currents."** Wrong: the braking force is finite and proportional to speed. Correct statement: the magnet reaches a terminal speed and then descends at nearly constant speed instead of free-falling.
12. **"A generator produces a constant emf."** Wrong: $\varepsilon(t) = \varepsilon_0\sin\omega t$, zero twice per revolution. Correct statement: the emf is maximal when the flux changes fastest, i.e. when the coil normal is perpendicular to $\mathbf B$.
13. **"More turns always means more useful power."** Wrong: more turns raise the emf but also raise the winding resistance and the wire length. Correct statement: the bicycle-light exercise optimises $\varepsilon_{\max}-V_{\text{LED}}$ against $I^2R$ loss, which is why the wire diameter has a lower bound.
14. **"Self-inductance should be included."** Not in this course's models: every official solution states that self-inductance is neglected ("vi ser bort fra selvinduktion"; "opgaven ser bort fra selvinduktion og viklingsmodstand"). Correct statement: state the assumption explicitly and use $I = \varepsilon/R_0$.
15. **"A graph of $B(t)$ tells you the emf."** Wrong: the graph tells you the *flux*; the emf is the slope (with the minus sign and the factor $N$). Correct statement: read the slope, not the height.
---

## 7. Calculator specifications

All five calculators use the `Phys.calculator(spec)` contract from `project/docs/CONVENTIONS.md`: `solve(v)` receives the field values and returns `{ result, steps, method, warning }` on success or `{ error, steps }` when the input is invalid or insufficient. Numeric results are formatted with `Phys.num(value, unit, digits)`. Displayed mathematics uses KaTeX-compatible LaTeX. Out-of-range input must return `{ error: "..." }` with the offending field named; the allowed range is repeated in the message.

### 7.1 `faraday-emf-flux-change` — Induced emf and current from a changing field

**Governing equation.** $\varepsilon = -N\,A\,\dfrac{dB}{dt}$, $I = \dfrac{\varepsilon}{R}$ (with the area normal to the field).

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `N` | Number of turns | – | 1 | 1 | 1 … 1000 (integer) |
| `B` | Field at the instant | T | 0.50 | 0.01 | 0 … 10 |
| `dBdt` | Rate of change of the field | T/s | 1.00 | 0.01 | −10⁴ … 10⁴ |
| `area` | Area of the loop | m² | 0.0100 | 0.0001 | 1×10⁻⁶ … 1 |
| `R` | Resistance of the circuit | Ω | 35.0 | 0.1 | 1×10⁻³ … 1×10⁶ |

**Unknown solved for.** The induced emf $\varepsilon$ (V), the induced current $I$ (A), and the direction of the induced current relative to the field (text).

**Solve algorithm.** (1) Reject non-integer or out-of-range `N`; reject `area <= 0` or `R <= 0`. (2) Compute $\Phi_m = B\cdot area$. (3) Compute $\varepsilon = -N\cdot area\cdot dBdt$; take the magnitude and record the sign. (4) Compute $I = \varepsilon/R$. (5) State the direction with Lenz's rule: the induced current's own field opposes the change, so for `dBdt > 0` into the page the current is clockwise, for `dBdt < 0` into the page it is counterclockwise.

**Validation rules.** `dBdt = 0` is legal and returns $\varepsilon = 0$ with the warning "A constant field induces no emf."; `area` below 1×10⁻⁶ m² or `R` outside its range returns `{ error: "Area must be between 1e-6 and 1 m^2." }` / `{ error: "Resistance must be between 1e-3 and 1e6 ohm." }`.

**Intermediate steps displayed.** $\Phi_m$ (Wb); $-N\,d\Phi_m/dt$ with the substituted numbers; $I = \varepsilon/R$.

**Explanation of method.** Faraday's law for a field that is uniform and perpendicular to the loop; the emf depends on the *rate* of change, not on the value of the field.

**Verification.** Dimensional check: $\mathrm{m^2\,T/s} = \mathrm{V}$. Limiting case: `dBdt = 0` gives zero emf and zero current; doubling `area` doubles the emf; doubling `N` doubles the emf.

**Worked test case.** `N = 1`, `B = 0.21`, `dBdt = 1.26`, `area = 0.0100`, `R = 35.0×10⁻³` → expected $\varepsilon = 12.6\,\mathrm{mV}$, $I = 360\,\mathrm{mA}$ (the December 2025 Q24 configuration).

### 7.2 `motional-emf-moving-rod` — Emf, current and force on a rod in a field

**Governing equation.** $\varepsilon = B\ell v$, $I = \dfrac{B\ell v}{R}$, $F = I\ell B = \dfrac{B^2\ell^2 v}{R}$, $P = Fv = I\varepsilon$.

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `B` | Field perpendicular to the motion | T | 0.50 | 0.01 | 0 … 10 |
| `length` | Length of the rod | m | 0.40 | 0.01 | 1×10⁻³ … 10 |
| `v` | Speed of the rod | m/s | 3.00 | 0.01 | 0 … 1×10⁴ |
| `R` | Total circuit resistance | Ω | 0.200 | 0.001 | 1×10⁻³ … 1×10⁶ |

**Unknown solved for.** $\varepsilon$ (V), $I$ (A), $F$ (N), $P$ (W).

**Solve algorithm.** (1) Validate ranges. (2) $\varepsilon = B\ell v$. (3) $I = \varepsilon/R$. (4) $F = I\ell B$. (5) $P = Fv$ and cross-check against $I^2R$; if the two differ by more than 1% report an internal error. (6) Note that the magnetic force opposes the motion (Lenz).

**Validation rules.** Any field outside its range returns `{ error: "<field> must be between <min> and <max> <unit>." }`; `R <= 0` is rejected separately because it would divide by zero.

**Intermediate steps displayed.** $\varepsilon = B\ell v$ with numbers; $I = \varepsilon/R$; $F = I\ell B$; the energy check $Fv = I\varepsilon$.

**Explanation of method.** The rod's charges are pushed by the magnetic part of the Lorentz force until the electric force $E = vB$ balances it; the resulting potential difference drives the current through the rails.

**Verification.** Dimensional check $B\ell v = \mathrm{V}$. Limiting cases: $v \to 0$ gives $\varepsilon \to 0$ and $F\to 0$; $B\to0$ likewise; $R\to\infty$ gives $F\to0$ with $\varepsilon$ unchanged (open circuit).

**Worked test case.** `B = 0.50`, `length = 0.40`, `v = 3.00`, `R = 0.200` → expected $\varepsilon = 0.60\,\mathrm{V}$, $I = 3.0\,\mathrm{A}$, $F = 0.60\,\mathrm{N}$, $P = 1.8\,\mathrm{W}$ (Lecture 12, Kuhn).

### 7.3 `lenz-braking-terminal-speed` — Eddy-current braking and terminal speed

**Governing equation.** $F_{\text{brake}} = \dfrac{B^2\ell^2 v}{R}$, terminal speed $v_t = \dfrac{mgR}{B^2\ell^2}$, dissipated power $P = mg\,v_t = Fv$.

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `B` | Field at the rod | T | 0.50 | 0.01 | 0 … 10 |
| `length` | Effective length of the conductor | m | 0.40 | 0.01 | 1×10⁻³ … 10 |
| `R` | Resistance of the conductor path | Ω | 0.200 | 0.001 | 1×10⁻³ … 1×10⁶ |
| `m` | Mass of the moving body | kg | 0.0500 | 0.0001 | 1×10⁻⁴ … 1×10⁴ |
| `g` | Gravitational acceleration | m/s² | 9.81 | 0.01 | 1 … 30 |

**Unknown solved for.** Terminal speed $v_t$ (m/s), braking force at $v_t$ (N), dissipated power (W), free-fall time over a given drop height $h$ (s) for comparison.

**Solve algorithm.** (1) Validate. (2) $F(v) = B^2\ell^2v/R$. (3) Set $mg = F(v_t)$ and solve for $v_t$. (4) $P = Fv_t$. (5) Compare with the free-fall time $\sqrt{2h/g}$ over $h = 1.7\,\mathrm{m}$ (the copper-tube experiment) and report the ratio.

**Validation rules.** If $B = 0$ the calculator returns `{ error: "Without a field there is no braking; the body free-falls." }`; $g$ is exposed so the student can test $g=0$ (space, no terminal speed).

**Intermediate steps displayed.** $F(v) = B^2\ell^2 v/R$; the balance $mg = B^2\ell^2 v_t/R$; $v_t$; $P = mg v_t$; free-fall comparison.

**Explanation of method.** Lenz's law plus energy conservation: the kinetic energy removed from the body appears as Joule heat in the conductor. The force grows linearly with speed, so a terminal speed exists.

**Verification.** Limiting case: $R\to\infty$ (insulator) gives $v_t\to\infty$ — the magnet free-falls, exactly as the plastic-tube experiment shows. Dimensional check: $mgR/(B^2\ell^2)$ is a speed.

**Worked test case.** `B = 0.50`, `length = 0.40`, `R = 0.200`, `m = 0.0500` → $F(v) = 0.20\,v$ N, $v_t = mg/0.20 = 2.45\,\mathrm{m/s}$, $P = 0.49\times2.45 = 1.20\,\mathrm{W}$.

### 7.4 `solenoid-induced-efield` — Induced electric field of a solenoid with decaying current

**Governing equation.** $I(t) = I_0 e^{-\alpha t}$, $E_{\text{in}} = \dfrac{\alpha\mu_0 n I_0 r}{2}e^{-\alpha t}$ for $r\le R$, $E_{\text{out}} = \dfrac{\alpha\mu_0 n I_0 R^2}{2r}e^{-\alpha t}$ for $r>R$; and $\lvert\varepsilon\rvert = 2\pi r E$ around a circle of radius $r$.

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `n` | Turns per unit length | m⁻¹ | 900 | 1 | 1 … 1×10⁵ |
| `I0` | Initial current | A | 10.0 | 0.1 | 0 … 1×10⁴ |
| `alpha` | Decay constant of the current | s⁻¹ | 36.0 | 0.1 | 0 … 1×10⁴ |
| `Rsol` | Radius of the solenoid | m | 0.0500 | 0.0001 | 1×10⁻⁴ … 10 |
| `r` | Radius of the evaluation circle | m | 0.00500 | 0.0001 | 1×10⁻⁴ … 10 |
| `t` | Time after switch-on | s | 0.000 | 0.001 | 0 … 1×10⁴ |

**Unknown solved for.** $E(r,t)$ (V/m), the branch used (inside/outside), $\lvert\varepsilon\rvert = 2\pi r E$ (V), and the magnetic field $B(t)$ (T).

**Solve algorithm.** (1) Validate; reject `r <= 0` and `Rsol <= 0`. (2) $B(t) = \mu_0 n I_0 e^{-\alpha t}$, $dB/dt = -\alpha\mu_0 n I_0 e^{-\alpha t}$. (3) Select the branch: `r <= Rsol` → inside formula, `r > Rsol` → outside formula. (4) Compute $E = \lvert dB/dt\rvert \times (r/2)$ or $\times (R^2/(2r))$. (5) $\lvert\varepsilon\rvert = 2\pi r E$. (6) If $\lvert r - Rsol\rvert/Rsol < 0.02$, add the warning "Close to the coil surface; both formulas agree there."

**Validation rules.** `alpha = 0` returns the warning "A constant current induces no field."; out-of-range values return `{ error: "<field> must be between <min> and <max> <unit>." }`.

**Intermediate steps displayed.** $I(t)$; $B(t)$; $\lvert dB/dt\rvert$; the chosen branch with the substituted formula; $2\pi r E$.

**Explanation of method.** The changing field inside the solenoid creates a circulating electric field whose strength is set by the flux change through the enclosed area — inside the coil the enclosed area grows with $r^2$, outside it is fixed.

**Verification.** Dimensional check: $\mu_0 n I \alpha r$ gives V/m. Continuity check at $r = R$: both branches give $\alpha\mu_0 n I_0 R e^{-\alpha t}/2$. Limiting case: $\alpha \to 0$ gives $E\to0$.

**Worked test case.** `n = 900`, `I0 = 10.0`, `alpha = 36.0`, `Rsol = 0.0500`, `r = 0.00500`, `t = 0` → expected $E = 1.02\times10^{-4}\,\mathrm{V/m}$ (the answer of the 26 November 2026 weekly problem set, opg. 29.36).

### 7.5 `generator-emf-and-torque` — Rotating-coil generator

**Governing equation.** $\varepsilon(t) = \varepsilon_0\sin\omega t$ with $\varepsilon_0 = NBA\omega$, $I(t) = \varepsilon(t)/R_0$, $\tau_z(t) = \dfrac{\pi^2 r^4 B^2\omega}{R_0}\sin^2(\omega t)$, $P(t) = I\varepsilon$.

**Input fields.**

| key | label | unit | default | step | allowed range |
|---|---|---|---|---|---|
| `N` | Number of turns | – | 200 | 1 | 1 … 10⁴ (integer) |
| `B` | Field in the gap | T | 0.25 | 0.01 | 0 … 10 |
| `r` | Radius of the coil | m | 0.0250 | 0.0001 | 1×10⁻³ … 1 |
| `f` | Rotation frequency | s⁻¹ (Hz) | 5.00 | 0.10 | 0.1 … 1×10⁴ |
| `R0` | Load resistance | Ω | 1.00 | 0.01 | 1×10⁻³ … 1×10⁶ |

**Unknown solved for.** $\varepsilon_0$ (V), $f_{\text{out}}$ (Hz), $I_0$ (A), $\tau_{z,\max}$ and $\bar\tau$ (N·m), mean electrical power (W).

**Solve algorithm.** (1) Validate; reject non-integer `N` and `r <= 0`. (2) $A = \pi r^2$, $\omega = 2\pi f$. (3) $\varepsilon_0 = NBA\omega$. (4) $I_0 = \varepsilon_0/R_0$. (5) $\tau_{z,\max} = \pi^2 r^4B^2\omega/R_0$; $\bar\tau = \tau_{z,\max}/2$. (6) Mean power $\bar P = \tfrac{1}{2}I_0\varepsilon_0$ (average of $I\varepsilon$ over a half cycle). (7) Report the curve samples $t = 0, T/8, T/4, T/8, T/2$ with $T = 1/f$ for the plot.

**Validation rules.** `f = 0` returns `{ error: "A stationary coil produces no emf." }`; out-of-range inputs return `{ error: "<field> must be between <min> and <max> <unit>." }`.

**Intermediate steps displayed.** $A$; $\omega$; $\varepsilon_0 = NBA\omega$; $I_0$; $\tau_z(t)$ expression; $\bar\tau$; $\bar P$.

**Explanation of method.** The coil's flux is $BA\cos\omega t$; Faraday's law turns the rate of change into a sinusoidal emf; the torque follows from the magnetic moment of the current loop and is always opposing the drive.

**Verification.** Dimensional check $NBA\omega$ gives V. Limiting cases: $\omega\to0$ gives zero emf; halving `f` halves $\varepsilon_0$ and the frequency; $\bar\tau = \tau_{\max}/2$ because $\langle\sin^2\rangle = 1/2$.

**Worked test case.** `N = 200`, `B = 0.25`, `r = 0.0250` ($A = 1.96\times10^{-3}\,\mathrm{m^2}$), `f = 5.00`, `R0 = 1.00` → expected $\varepsilon_0 = 3.1\,\mathrm{V}$ (official answer of the week-6 hand-generator exercise; the same emf is obtained with $A = 20\,\mathrm{cm^2}$ as given there).
---

## 8. Simulation specifications

These become `Phys.canvasStage` specifications on the topic website page. All three share the design-system classes from `CONVENTIONS.md`, draw on a responsive canvas, and offer a "show analytic solution" overlay so the student can compare the simulation with the closed-form result.

### 8.1 `rotating-coil-generator` — Flux and emf of a rotating coil

**Purpose.** Let the student see how the flux of a rotating coil becomes a sinusoidal emf, and why the emf is zero when the flux is maximal.

**Governing equations.** $\Phi_m(t) = BA\cos(\omega t)$; $\varepsilon(t) = -N\,d\Phi_m/dt = NBA\omega\sin(\omega t) = \varepsilon_0\sin\omega t$; $I(t) = \varepsilon(t)/R_0$; $\tau_z(t) = \dfrac{\pi^2 r^4 B^2\omega}{R_0}\sin^2(\omega t)$.

**Model assumptions.** Uniform $\mathbf B$; rigid planar coil of radius $r$ and $N$ turns; constant angular speed; no self-inductance, no winding resistance beyond $R_0$, no friction; the coil is drawn in the plane of the page with $\mathbf B$ into the page.

**Adjustable parameters (ranges).** `N` 1 … 500 (default 200); `B` 0 … 2 T (default 0.25); `r` 0.005 … 0.10 m (default 0.025); `f` 0.2 … 20 Hz (default 5.0); `R0` 0.1 … 100 Ω (default 1.0); play/pause and scrub over one revolution.

**Drawn on the canvas.** The coil as an ellipse in perspective with the rotation axis marked; $\mathbf B$ as a field of crosses (into the page) with a legend entry "B = 0.25 T"; the coil normal $\hat{\mathbf n}$ as a dashed arrow with the angle $\theta$ labelled between $\hat{\mathbf n}$ and the field; a curved rotation arrow with the angular speed $\omega$; the emf arrow drawn on the two active sides of the coil, pointing with the current, labelled "ε(t) = … V"; a live read-out of $\theta$, $\Phi_m$, $\varepsilon$ and $I$ beside the canvas.

**What is graphed.** Two stacked plots against time over two revolutions: (a) $\Phi_m(t)$ (Wb) and (b) $\varepsilon(t)$ (V) with $I(t)$ on a second axis; a third plot of $\tau_z(t)$ (N·m) that shows the $\sin^2$ shape and the two zero crossings per revolution.

**Analytic comparison.** The closed-form curves $\Phi_m = BA\cos\omega t$, $\varepsilon_0\sin\omega t$ and $\tau_z\propto\sin^2\omega t$ are drawn as thin overlay lines on the simulated traces, with the residual (simulation minus analytic) printed; the residual stays below 1% of $\varepsilon_0$.

**Interpretation text.** "The emf is largest when the flux changes fastest — when the coil normal is perpendicular to the field — and zero when the flux is extreme. Halving the rotation speed halves both the emf and the frequency. The torque follows $\sin^2$, so it never changes sign; the drive always has to supply power."

**Exercises and exam questions illustrated.** Week-6 exercise 1 (hand generator, $\varepsilon_0 = 3.1\,\mathrm{V}$); the torque part of the same exercise; the December 2025 Q23 options on how the emf scales with coil size; the "generator emf" concept of §2.7.

### 8.2 `motional-emf-rails` — A rod sliding on rails in a field

**Purpose.** Make the motional emf tangible: the charge separation inside the rod, the current in the rails, and the braking force that opposes the motion.

**Governing equations.** $\varepsilon = B\ell v$; $I = \dfrac{B\ell v}{R}$; $F = I\ell B = \dfrac{B^2\ell^2 v}{R}$; $P = Fv = I\varepsilon = I^2R$.

**Model assumptions.** Rigid rod of length $\ell$ on frictionless rails; uniform $\mathbf B$ perpendicular to the rails over the whole travel; constant $R$; neglect gravity and self-inductance; the rod starts at rest and is driven at a prescribed constant speed or under a constant applied force.

**Adjustable parameters (ranges).** `B` 0 … 2 T (default 0.50); `ell` 0.05 … 1.0 m (default 0.40); `v` 0 … 10 m/s (default 3.0); `R` 0.01 … 100 Ω (default 0.20); mode switch "constant speed" or "constant applied force" with `F_applied` 0 … 20 N (default 0.6).

**Drawn on the canvas.** Two horizontal rails with a resistor at the far end labelled "R = 0.20 Ω"; the sliding rod drawn as a thick bar with the ends labelled "−" and "+" according to the sign of $\mathbf v\times\mathbf B$; $\mathbf B$ as a field of crosses; the electron drift inside the rod as small dots moving towards the positive end; the conventional current as blue arrows around the circuit; a green force arrow on the rod labelled "F = 0.60 N" pointing opposite to the motion; a legend with the three vector colours.

**What is graphed.** $\varepsilon(t)$, $I(t)$ and $F(t)$ against time for the constant-speed mode; in the constant-force mode, $v(t)$ rising towards the terminal speed $v_t = F_{\text{applied}}R/(B^2\ell^2)$ and the velocity of the analytic solution overlaid.

**Analytic comparison.** Thin overlay lines for $\varepsilon = B\ell v$, $I = \varepsilon/R$, $F = I\ell B$; the energy balance $Fv = I\varepsilon$ is printed continuously as a residual (should stay at 0).

**Interpretation text.** "The magnetic force pushes charges to one end of the rod; the resulting electric field is $E = vB$ and the emf is $E\ell$. The magnetic force on the rod always opposes the motion, which is Lenz's law at work: the mechanical energy you supply appears as heat in the resistor."

**Exercises and exam questions illustrated.** Lecture 12 (Kuhn) rod example ($\varepsilon = 0.60\,\mathrm{V}$, $I = 3.0\,\mathrm{A}$); weekly problem set 26 November 2026, opg. 29.24 (braking force; the sheet's own value $6.48\times10^{-3}\,\mathrm{N}$ is flagged as inconsistent — see §12); June 2025 (course 10062) Q25, where a rectangle falls in an inhomogeneous field.

### 8.3 `eddy-current-braking-tube` — A magnet dropped through a copper tube

**Purpose.** Show that a conducting tube brakes a falling magnet while a plastic tube does not, and that the magnet approaches a terminal speed rather than being stopped.

**Governing equations.** $\varepsilon = -d\Phi_m/dt$; $I = \varepsilon/R$; $F_{\text{brake}} = \dfrac{B^2\ell^2 v}{R}$ (with the tube modelled as one effective loop of length $\ell$); $mg = F_{\text{brake}}$ at terminal speed; $P = I\varepsilon = I^2R$.

**Model assumptions.** The magnet is a point dipole moving along the axis of a vertical tube of finite conductivity; the tube is modelled as a single effective current loop at the magnet's height (the simplest eddy-current model); $B(z)$ on the axis of the magnet as given in the week-6 sheet; air drag neglected; for the plastic tube, $R\to\infty$.

**Adjustable parameters (ranges).** Tube material: copper / aluminium / plastic (default copper); tube resistivity $1\times10^{-8}$ … $1\times10^{-5}\,\Omega\,\mathrm{m}$ (default $1.7\times10^{-8}$); magnet moment $0.1$ … 10 A·m² (default 1.0); magnet mass $0.01$ … 1 kg (default 0.05); tube length $0.5$ … 3 m (default 1.7); drop height $0.5$ … 3 m (default 1.7).

**Drawn on the canvas.** A vertical cut-away of the tube; the magnet as a bar with its north pole marked, moving down; a coloured ring at the magnet's height representing the induced current loop, with arrows whose direction flips as the magnet passes (aerial view inset showing the ring seen from above with the current direction and the red dot / cross convention); a red upward arrow labelled "F = … N" above the magnet during the approach and below it during the departure; a twin "ghost" magnet in a plastic tube falling in parallel for comparison; a legend for the current arrows and the force arrows.

**What is graphed.** $v(t)$ for the conducting and the plastic tube on the same axes, with the free-fall reference $v = gt$ (using $g = 9.81\,\mathrm{m/s^2}$) and the terminal speed marked; $F_{\text{brake}}(v)$ as a straight line through the origin with the operating point highlighted; the dissipated power $P(t)$.

**Analytic comparison.** The free-fall curve and the terminal-speed line are overlaid on $v(t)$; the analytic $F(v)$ line is overlaid on the force plot; the residual between the simulated and the analytic velocity is printed.

**Interpretation text.** "The induced current always opposes the *change* of flux: while the magnet approaches, the ring repels it; while it leaves, the ring attracts it. Both forces point upwards, so the magnet loses energy the whole way through the tube, and that energy becomes heat in the tube. Because the braking force grows with speed, the magnet settles at a terminal speed instead of stopping. In a plastic tube the induced currents are too small to matter, and the magnet free-falls ($g = 9.81\,\mathrm{m/s^2}$)."

**Exercises and exam questions illustrated.** The Vevox question of the E26 11 lecture (magnet in a copper tube falls more slowly than in free fall — official answer: slower than free fall); Lecture 12 (Kuhn) copper-tube figures: 1.7 m free fall in 0.59 s (consistent with $g = 9.81\,\mathrm{m/s^2}$) against 22.9 s in the copper tube; the applications slide of the course ("Induktion er overalt": eddy-current brake, metal detector, maglev, metro brake, cryostat cooling).

---

## 9. Exercise index

| id | Description | Concept | Required equations | Method | Official answer | Source file |
|---|---|---|---|---|---|---|
| EMW5-EX3 | Induced current in a circular conductor ($a = 20.0\,\mathrm{cm}$, $R_0 = 10.0\,\Omega$) in a field growing as $B(t)=B_0(1-e^{-t/t_0})$ | 2.1, 2.2, 2.3 | $\varepsilon = -d\Phi_m/dt$; $I = \varepsilon/R_0$ | Faraday + Lenz | Clockwise for increasing $B$; $I(t)=\pi a^2B_0 e^{-t/t_0}/(R_0t_0)$, $I(0) = 0.628\,\mathrm{A}$ ($B_0=0.1\,\mathrm{T}$, $t_0=2.00\,\mathrm{ms}$) | `Exercises_and_Solutions_Exercises_EM_week5_solutions_pdf.txt` |
| EMW5-EX4 | Induced emf and current in a small loop ($r = 1.00\,\mathrm{cm}$) at the centre of a loop ($R = 1.00\,\mathrm{m}$) carrying $I_0\cos\omega t$ | 2.2, 2.4 | $\varepsilon = -\pi r^2 dB/dt$; $B = \mu_0 I/(2R)$ | Faraday; phase argument | $\varepsilon = \frac{\pi r^2\mu_0}{2R}I_0\omega\sin\omega t$; $I_i = \frac{\pi r^2\mu_0}{2R R_0}I_0\omega\sin\omega t$; $I_{i,\max} = 6.2\,\mu\mathrm{A}$ (derived from the sheet's expressions with $I_0=10\,\mathrm{A}$, $\omega = 2\pi\cdot50\,\mathrm{s^{-1}}$, $R_0=0.1\,\Omega$) | same |
| WPS-20261118-29.2 | Average emf in a 200-turn loop of area $12\times10^{-4}\,\mathrm{m^2}$ when $B$ rises from 0 to $6\times10^{-5}\,\mathrm{T}$ in $0.04\,\mathrm{s}$ | 2.1, 2.2 | $\varepsilon_{\text{avg}} = N\Delta\Phi_m/\Delta t$ | Flux change | $3.6\times10^{-4}\,\mathrm{V}$ | `opgave-transcripts/20261118__Opgaver_fra_forelsningen-2.md` (weekly problem set, full statement) |
| WPS-20261118-29.22 | Induced current in a conducting loop of radius $25\,\mathrm{mm}$ in the field $B(t) = 0.38\,t^3\,\mathrm{T}$ | 2.1, 2.2, 2.3 | $\varepsilon = -\pi r^2 dB/dt$; $I = \varepsilon/R$ | Faraday + Lenz | $I = 5.738\times10^{-3}t^2\,\mathrm{A}$; at $B = 1.33\,\mathrm{T}$ ($t = 1.518\,\mathrm{s}$): $I = 0.0132\,\mathrm{A}$. The sheet never states $R$; $R = 0.39\,\Omega$ is implied by the sheet's own working | `opgave-transcripts/20261118__Opgaver_fra_forelsningen-3.md` (weekly problem set, statement reconstructed) |
| WPS-20261126-29.24 | Braking force on a rod of length $15\,\mathrm{mm}$ moving at $3.0\,\mathrm{m/s}$ in a field of $2.4\,\mathrm{T}$ with $R = 0.6\,\Omega$ | 2.4, 2.6 | $\varepsilon = B\ell v$; $F = I\ell B$ | Motional emf + Lenz | $6.48\times10^{-3}\,\mathrm{N}$ **as written on the sheet**; the sheet is internally inconsistent (its intermediate formula omits a factor $B$; $2.7\times10^{-3}\,\mathrm{N}$ follows from its own data) | `opgave-transcripts/20261126__Opgaver_fra_forelsningen-1.md` (weekly problem set, statement reconstructed) |
| WPS-20261126-29.36 | Induced electric field of a solenoid ($n = 900\,\mathrm{m^{-1}}$) at radius $0.5\,\mathrm{cm}$ when $\mathrm{d}I/\mathrm{d}t = 36\,\mathrm{A/s}$ | 2.5 | $E = \tfrac{1}{2}r\mu_0 n\,\mathrm{d}I/\mathrm{d}t$ | Faraday on a circle | $1.02\times10^{-4}\,\mathrm{V/m}$ | `opgave-transcripts/20261126__Opgaver_fra_forelsningen-2.md` (weekly problem set, statement reconstructed) |
| EMW6-EX1 | Generator: flux, emf, current and torque of a rotating coil; how to raise the emf | 2.7, 2.6 | $\Phi_m = BA\cos\omega t$; $\varepsilon = NBA\omega\sin\omega t$; $\tau = N\lvert IAB\sin\theta\rvert$ | Faraday + torque on a current loop | $\varepsilon(t) = \varepsilon_0\sin\omega t$, $\varepsilon_0 = NBA\omega$; $\tau_z = \frac{\pi^2r^4B^2\omega}{R_0}\sin^2(\omega t)$; torque opposes the rotation | `Exercises_and_Solutions_Exercises_EM_week6_w_solutions_pdf.txt` |
| EMW6-EX2 | Bicycle-light dynamo: emf while a magnet passes, winding resistance and minimum copper wire diameter | 2.1, 2.7 | $\varepsilon = \pi d_S^2NBv/(4d_M)$; $R = \rho L/A_w$ | Flux change + design | $\varepsilon = 8.7\,\mathrm{V}$; $R_{\max} = 185\,\Omega$; $d_{\text{Cu,min}} = 60\,\mu\mathrm{m}$ | same |
| EMW6-EX3 | DC motor: torque, commutator and rotor induction | (belongs to `generators-motors`) | — | — | Listed here only to mark the boundary of this topic | same |
| EM-LECT12-ROD | Metal rod sliding on rails in a field | 2.4 | $\varepsilon = B\ell v$; $I = \varepsilon/R$ | Motional emf | $\varepsilon = 0.60\,\mathrm{V}$; $I = 3.0\,\mathrm{A}$ ($B=0.50\,\mathrm{T}$, $\ell=0.40\,\mathrm{m}$, $v=3.0\,\mathrm{m/s}$, $R=0.20\,\Omega$) | `Slides_Lecture_12_Electromagnetic_induction_pdf.txt` |
| EM-LECT12-HANDGEN | Hand generator: amplitude of the emf and the effect of speed | 2.7 | $\varepsilon_0 = NBA\omega$ | Faraday | $\varepsilon_0 = 3.1\,\mathrm{V}$ ($N=200$, $B=0.25\,\mathrm{T}$, $A=20\,\mathrm{cm^2}$, $5.0\,\mathrm{rev/s}$); halving the speed halves the emf and the peak count | same |
| EM-LECT12-TUBE | Magnet falling through a copper tube | 2.6 | $F = B^2\ell^2 v/R$; terminal speed | Eddy currents | 1.7 m free fall in 0.59 s ($g = 9.81\,\mathrm{m/s^2}$); about 22.9 s in the copper tube | same |
| EM-LECT12-CRYOSTAT | Eddy-current heating of a superconducting cryostat | 2.6 | $\varepsilon = A\,\mathrm{d}B/\mathrm{d}t$; $P = \varepsilon^2/R$ | Faraday + Joule | 140 µW of heating; 12 µW can be removed; $dB/dt$ must not exceed 0.3 T/min, so 12 T takes more than 40 min | same |
| NOTE12-EFIELD | Induced field in a circular region of changing field | 2.5 | $E = \tfrac{r}{2}\lvert dB/dt\rvert$; $E = \tfrac{a^2}{2r}\lvert dB/dt\rvert$ | Faraday on a circle | $E = 0.015\,\mathrm{V/m}$ and $\lvert\varepsilon\rvert \approx 2.8\,\mathrm{mV}$ for $a = 5.0\,\mathrm{cm}$, $dB/dt = 1.0\,\mathrm{T/s}$, $r = 3.0\,\mathrm{cm}$ | `..._1232026_624_PM_2_noter_12_generatorer_og_elektromotorer_v10_html.txt` |
| DEC2024-Q26 | Induced current at three marked points of a loop in a perpendicular, time-varying field | 2.3 | Lenz's law | Direction | Key C, E, G | `10060_..._202412_Exam_pdf.txt` + answers |
| DEC2025-Q23 | Square loop in a growing field: direction of the current, scaling of the emf with the side length, effect of changing the resistance | 2.1, 2.2, 2.3 | $\varepsilon = NA\,\mathrm{d}B/\mathrm{d}t$; $I = \varepsilon/R$ | Faraday | Direction clockwise/counterclockwise as in the stem; doubling the side multiplies the emf by 4 (area, not length); no answer key extracted for this paper | `10060_..._20251222_pdf.txt` |
| DEC2025-Q24 | Induced current in the same loop at $t = 1.00\,\mathrm{s}$ | 2.2 | $I = \varepsilon/R$ | Faraday | 360 mA (derived; coincides with one of the eight printed options; no key extracted) | same |
| JUN2025-10062-Q24 | Conductive ring in a spatially uniform but time-varying field: shape of $I(t)$ and direction of the field | 2.2, 2.3 | $I = \varepsilon/R$; Lenz | Faraday | Key B, E, H | `10060_..._202506_Exam_Copy_pdf.txt` + answers |
| JUN2025-10062-Q25 | Conducting rectangle falling in an inhomogeneous field | 2.4 | $F = ILaB$ | Motional emf + force | Key B, D | same |

### 9.1 Worked solution guide — basic (EMW5-EX3 and WPS-20261118-29.2)

**EMW5-EX3.** *Recognition:* a field that grows with time in a fixed loop. *Method:* Faraday, then Ohm. *Steps:* (1) The flux per turn is $\Phi_m(t) = \pi a^2 B_0(1-e^{-t/t_0})$; (2) $\lvert\varepsilon\rvert = \pi a^2 B_0 e^{-t/t_0}/t_0$; (3) $I(t) = \pi a^2B_0 e^{-t/t_0}/(R_0t_0)$; (4) numbers: $\pi(0.200)^2(0.100)/(10.0\times2.00\times10^{-3}) = 0.628\,\mathrm{A}$ at $t=0$, falling with a $2.00\,\mathrm{ms}$ time constant. *Verification:* the current is largest where $|dB/dt|$ is largest, i.e. at $t=0$, even though $B$ keeps growing. *Official answer:* clockwise for an increasing field out of the page; $I(0) = 0.628\,\mathrm{A}$.

**WPS-20261118-29.2.** *Steps:* (1) $\Phi_m = BA = 6\times10^{-5}\times12\times10^{-4} = 7.2\times10^{-8}\,\mathrm{Wb}$; (2) $\lvert\varepsilon_{\text{avg}}\rvert = 200\times7.2\times10^{-8}/0.04 = 3.6\times10^{-4}\,\mathrm{V}$; (3) the emf is constant only if $B$ rises linearly — otherwise use the derivative. *Official answer:* $3.6\times10^{-4}\,\mathrm{V}$.

### 9.2 Worked solution guide — standard (WPS-20261126-29.36 and EM-LECT12-ROD)

**WPS-20261126-29.36.** *Steps:* (1) A circle of radius $r$ inside the solenoid encloses the flux $\pi r^2 B$; (2) $2\pi r E = -d\Phi_m/dt = -\pi r^2\mu_0 n\,dI/dt$; (3) $E = \tfrac{1}{2}r\mu_0 n\,dI/dt$; (4) numbers: $\tfrac{1}{2}(0.005)(4\pi\times10^{-7})(900)(36) = 1.02\times10^{-4}\,\mathrm{V/m}$. *Verification:* the $1/2$ is required — the same law with the solenoid's own radius instead of $r$ gives the outside-the-coil answer, and the sheet's own value fixes the interpretation. *Official answer:* $1.02\times10^{-4}\,\mathrm{V/m}$.

**EM-LECT12-ROD.** *Steps:* (1) $\varepsilon = B\ell v = 0.50\times0.40\times3.0 = 0.60\,\mathrm{V}$; (2) $I = \varepsilon/R = 0.60/0.20 = 3.0\,\mathrm{A}$; (3) the force on the rod is $F = I\ell B = 3.0\times0.40\times0.50 = 0.60\,\mathrm{N}$, opposing the motion. *Verification:* $Fv = 1.8\,\mathrm{W}$ equals $I\varepsilon = I^2R = 1.8\,\mathrm{W}$. *Official answer:* $\varepsilon = 0.60\,\mathrm{V}$, $I = 3.0\,\mathrm{A}$.

### 9.3 Worked solution guide — hard (EMW6-EX2 and WPS-20261118-29.22)

**EMW6-EX2 (bicycle light).** *Recognition:* a magnet moves through a fixed solenoid, so the field is constant in space and the *flux* changes. *Steps:* (1) The magnet's field on the solenoid axis is $B(z)$ (given on the sheet); at $z = 2.5\,\mathrm{mm}$ the sheet gives $B = 0.22\,\mathrm{T}$; (2) the flux is maximal when the magnet is centred, $\Phi_{\max} = N B(\pi d_S^2/4) = 1000\times0.22\times\pi(0.010)^2/4 = 1.73\times10^{-2}\,\mathrm{Wb}$; (3) during the passage the flux swings from $+\Phi_{\max}$ to $-\Phi_{\max}$ in $t_{\text{pass}} = d_M/v = 0.010/5.0 = 2.0\,\mathrm{ms}$, so $\lvert\varepsilon\rvert = 2\Phi_{\max}/t_{\text{pass}} = 8.7\,\mathrm{V}$; (4) the two LEDs need 5.0 V, so the winding may deliver $3.7\,\mathrm{V}$ at 20 mA, giving $R_{\max} = 185\,\Omega$; (5) $L = N\pi d_S = 31.4\,\mathrm{m}$, $A_w = \rho L/R = 1.68\times10^{-8}\times31.4/185 = 2.85\times10^{-9}\,\mathrm{m^2}$, $d_{\text{Cu}} = 2\sqrt{A_w/\pi} = 60\,\mu\mathrm{m}$. *Verification:* if the magnet passes twice as slowly, the emf halves; the copper volume scales as $1/R$. *Official answers:* $8.7\,\mathrm{V}$, $185\,\Omega$, $60\,\mu\mathrm{m}$.

**WPS-20261118-29.22.** *Recognition:* a field with a strong time dependence ($B \propto t^3$) in a small loop. *Steps:* (1) $dB/dt = 3\times0.38\,t^2 = 1.14\,t^2\,\mathrm{T/s}$; (2) $\lvert\varepsilon\rvert = \pi r^2\lvert dB/dt\rvert$ — the sheet writes $2.238\times10^{-3}t^2\,\mathrm{V}$ (see §12 for the reconstruction caveat); (3) $I = \varepsilon/R$; (4) at $B = 1.33\,\mathrm{T}$: $t = (1.33/0.38)^{1/3} = 1.518\,\mathrm{s}$, giving $I = 0.0132\,\mathrm{A}$. *Verification:* the induced current grows as $t^2$ while the field grows as $t^3$ — the derivative, not the field, sets the emf. *Official answer:* $I = 0.0132\,\mathrm{A}$ (with the sheet's unstated $R = 0.39\,\Omega$).
---

## 10. Notebook plan

**Status.** `topic-sources.json` lists `notebooks: []` for this slug and the reserved directory `project/notebooks/Electromagnetism/` (shared by the six electromagnetism topics) currently holds no notebook, so there is no existing course notebook for induction and none to reuse as a template. The plan below therefore creates a new, self-contained notebook; anything genuinely shared with the sibling EM notebooks (for example the magnetic-field helpers) should be placed in `project/notebooks/Shared Utilities/` when those notebooks appear.

**File.** `project/notebooks/Electromagnetism/Electromagnetic-Induction.ipynb`

**Sections (in order) and cells.**

1. **Setup and constants.** `mu0 = 4*np.pi*1e-7`, `eps0 = 8.854e-12`, `g = 9.81` (declared and used *only* for the free-fall reference in the eddy-current section), `import numpy as np, matplotlib.pyplot as plt`. Short markdown note: the topic uses the right-hand rule with a fixed positive surface normal; self-inductance is neglected throughout.
2. **Flux.** `flux_uniform(B, A, theta_deg)` and `flux_disc(B, r)`; plot $\Phi_m(\theta)$ for a fixed $BA$ to show the $\cos\theta$ dependence; mark the two values where the flux is zero.
3. **Faraday's law.** `emf_from_flux(t, Phi, N)` (numeric derivative via `np.gradient`) and `emf_from_field(t, B, A, N)`; comparison of the numeric derivative with the analytic one on a linear and on an exponential $B(t)$.
4. **Lenz's law.** `induced_direction(dBdt, n_hat)` returning a textual direction ("clockwise"/"counterclockwise" for a field into the page, "out of the page"/"into the page" for a field in the plane), plus the worked week-5 exercise 3 and the December 2024 Q26 configuration.
5. **Motional emf.** `emf_motional(B, l, v)`, `current_motional(B, l, v, R)`, `force_motional(B, l, v, R)`, `power_balance(...)`; plot $F(v)$ (straight line) and the velocity of a rod driven by a constant force towards its terminal speed.
6. **Induced electric field.** `E_inside(r, dBdt)`, `E_outside(r, a, dBdt)`, `E_solenoid(r, R, n, I0, alpha, t)`; plot $E(r)$ showing the linear branch inside $a$ and the $1/r$ tail outside, with the kink at $r=a$.
7. **Eddy currents and Lenz braking.** `braking_force(v, B, l, R)`, `terminal_speed(B, l, R, m)`, and an Euler integration of a magnet falling through a tube; plot $v(t)$ against the free-fall curve and the terminal-speed line; also the solenoid/heating example of the cryostat (140 µW).
8. **Rotating-coil generator.** `generator_emf(t, N, B, A, omega)`, `generator_current(...)`, `generator_torque(t, N, B, r, omega, R0)`, `mean_torque(...)`; plots of $\Phi_m$, $\varepsilon$, $I$ and $\tau_z$ over two revolutions, with the analytic overlays.
9. **Exam-style problems.** The five exam questions of §11 restated numerically (December 2024 Q26; December 2025 Q23/Q24; June 2025 Q24/Q25), each with the official key where one exists.
10. **Self-checks.** The assertions listed below.

**Reusable helper functions (signatures).** `flux_uniform(B, A, theta_deg)`, `flux_disc(B, r)`, `emf_from_flux(t, Phi, N)`, `emf_from_field(t, B, A, N)`, `induced_direction(dBdt, n_hat)`, `emf_motional(B, l, v)`, `current_motional(B, l, v, R)`, `force_motional(B, l, v, R)`, `E_inside(r, dBdt)`, `E_outside(r, a, dBdt)`, `E_solenoid(r, R, n, I0, alpha, t)`, `braking_force(v, B, l, R)`, `terminal_speed(B, l, R, m)`, `generator_emf(t, N, B, A, omega)`, `generator_torque(t, N, B, r, omega, R0)`, `power_balance(v, B, l, R)`. All are pure functions of their arguments (no hidden state), return SI units, and are safe to import from a shared module later.

**Plots.** (1) $\Phi_m$ versus $\theta$; (2) $\varepsilon(t)$ for a linear and an exponential field with the analytic overlay; (3) $F(v)$ and $v(t)$ for the moving rod; (4) $E(r)$ inside/outside the changing region; (5) $v(t)$ for the magnet in the tube against free fall; (6) $\Phi_m(t)$, $\varepsilon(t)$, $I(t)$, $\tau_z(t)$ for the generator.

**Self-check assertions with expected values.**

```python
assert abs(flux_uniform(0.50, 0.0100, 0.0) - 5.0e-3) < 1e-12          # Wb
assert abs(flux_uniform(0.50, 0.0100, 90.0)) < 1e-12                  # zero flux at theta = 90 deg
assert abs(emf_avg(29.2) - 3.6e-4) < 1e-6                             # V, weekly problem set 18 Nov
assert abs(current_week5_ex3(0.0) - 0.628) < 1e-3                     # A, week-5 exercise 3
assert abs(emf_motional(0.50, 0.40, 3.0) - 0.60) < 1e-9              # V, Lecture 12 (Kuhn)
assert abs(current_motional(0.50, 0.40, 3.0, 0.20) - 3.0) < 1e-9      # A
assert abs(power_balance(3.0, 0.50, 0.40, 0.20)) < 1e-9               # Fv - I*eps = 0
assert abs(E_inside(0.05, 1.0) - E_outside(0.05, 0.05, 1.0)) < 1e-12  # continuity at r = a
assert abs(E_solenoid(0.005, 0.05, 900, 10.0, 36.0, 0.0) - 1.02e-4) < 1e-6   # V/m, weekly problem set 26 Nov
assert abs(E_inside(0.030, 1.0) - 0.015) < 1e-12                      # V/m, Danish note 12
assert abs(eps0_generator(200, 0.25, 2.0e-3, 2*np.pi*5.0) - 3.1) < 0.05      # V, hand generator
assert abs(mean_torque(...) - 0.5 * tau_max) < 1e-12                 # <sin^2> = 1/2
assert abs(dec2025_q24_current(1.00) - 0.360) < 1e-3                  # A, December 2025
assert terminal_speed(0.50, 0.40, 0.20, 0.050) > 0 and \
       np.isinf(terminal_speed(0.50, 0.40, np.inf, 0.050))            # insulator: no terminal speed
```

---

## 11. Examination relevance

**Course format.** The course overview states: *"4 timers eksamen, multiple choice spørgsmål i stof fra hele kurset (både forår og efterår)"* — a four-hour multiple-choice examination covering the whole course, spring and autumn semesters alike. `CONVENTIONS.md` §3 adds the operational details: multiple-choice questions answered in an online task module and judged as a whole (CampusNet in the two 2017 papers, the DTU Inside task module in 2019 and 2020), an item count that **varies from 14 to 26** across the eight graded sittings, a duration of 2 h for the two summer sittings and 4 h for every other graded sitting, all aids permitted except the internet, shared stems with follow-up questions, a neutral "Do not know" option **on the papers up to and including Summer 2024 only**, and negative marking **in those same papers but not from Summer 2025 on**. Induction is therefore never examined on its own: it appears as two or three statements inside one question.

**Papers that contain induction questions (counted from the exam texts themselves).**

| Paper | Questions in the paper | Induction questions | Which |
|---|---|---|---|
| December 2024 exam (`10060 ... 202412_Exam`, 14 December 2024) | 26 | 1 | Q26 — induced current at points A, B, C; key **C, E, G** |
| December 2025 exam (`10060 ... 20251222`, 22 December 2025) | 24 | 2 | Q23 (direction and scaling) and Q24 (current at $t = 1.00\,\mathrm{s}$), shared stem; no answer key extracted |
| June 2025 exam, course 10062 version (`10060 ... 202506 - Exam - Copy`, 2 June 2025) | 25 | 2 | Q24 — conductive ring in a varying field, key **B, E, H**; Q25 — rectangle falling in an inhomogeneous field, key **B, D** |
| June 2025 exam, course 10060 version (`Exams_10060_Fysik_PG_Physics_PF_20250602_Copy`, 2 June 2025, 2 h) | 15 | 0 | — |
| Summer 2024 examination | 14 | 0 | — |
| Summer 2025 examination | — | 0 | — |
| May 2017, August 2017, May 2019, December 2020 (combined exam-and-answer compilation) | — | 0 | — |
| Exam training sets, December 2024 and December 2025, and the 10062 training paper | — | 0 | — |
| Course quizzes | — | 0 | — |

Total: **5 questions across 3 of the 12 course papers examined** (Q25 of the June 2025 paper is counted as touching the topic because its induced current in a falling conductor is the central mechanism; the remaining June 2025 Q23, about an electron travelling parallel to a current-carrying wire, is a magnetic-fields question). No frequency beyond these counts is claimed.

**Recurring question types.**

1. *Direction of the induced current* from a described field change, answered with a pair of clockwise/counterclockwise options (December 2025 Q23; June 2025 Q24; week-5 exercise 3).
2. *Scaling options* attached to the same stem: doubling the side of the loop (emf ×2 or ×4 — the area gives ×4), doubling the resistance (emf unchanged, current ÷2), doubling the number of turns (emf ×2).
3. *Read the slope, not the height*: a linear $B(t)$ or a graph of $B$ against time, then emf and current at a specified instant (December 2025 Q24; December 2024 Q26; June 2025 Q24 with a graph of $I(t)$).
4. *Motional emf*: a conductor moving in an inhomogeneous field, where the induced current interacts with the field (June 2025 Q25).
5. *Conceptual application*: which of several physical effects (eddy-current braking, magnet in a copper tube, transformer, generator) explains a described slowing down.

**Traps seen in these papers.**

- Reading the *field* instead of its *time derivative* — the most common error.
- Confusing the linear dimension with the area when scaling the emf.
- Giving the direction of the induced current as "opposite to the field" instead of "opposing the change of the field", which is wrong whenever the field is decaying.
- Answering the emf when the question asks for the current (or the reverse): the resistance is in the stem, so the intended step is $\varepsilon = NA\,dB/dt$ then $I = \varepsilon/R$.
- Leaving "Do not know" blank on a negatively marked paper.

**What to revise first, in order.** (1) The Lenz procedure with the right-hand rule (four steps, from the course booklet) — it is the answer to every direction question. (2) Faraday's law applied to a given $B(t)$, including the $\cos\theta$ factor. (3) The area-versus-length scaling trap. (4) Motional emf and the $\mathbf F = I\boldsymbol{\ell}\times\mathbf B$ force. (5) The induced-field formulas $E = r\,dB/dt/2$ and $E = a^2dB/dt/(2r)$. (6) The generator identities $\varepsilon_0 = NBA\omega$ and $\tau \propto \sin^2\omega t$. (7) Only then the applications (braking, cryostat, dynamo).

**Data-hygiene note.** In `project/docs/exercise-data.json` the counter `perTopicCount` gives **0** for `electromagnetic-induction`, while the induction problems EMW5-EX3, EMW5-EX4, DEC2024-Q26, JUN2025-10062-Q24 and JUN2025-10062-Q25 are currently tagged `sources-magnetic-field`. The exercise index in §9 should be used to re-tag those five entries and to add the December 2025 pair and the weekly-problem-set entries; that file is owned by another agent, so this brief only records the recommendation.

---

## 12. Uncertainties and open questions

1. **The magnet's on-axis field $B(z)$ in the week-6 bicycle-light solution is mangled by the text extraction.** The reconstruction used here is $B(z) = \mu_0 M h d_M^2/\bigl[8\bigl((d_M/2)^2+(h/2)^2+z^2\bigr)^{3/2}\bigr]$, which gives about $0.20\,\mathrm{T}$ at $z = 2.5\,\mathrm{mm}$ with $M = 10^6\,\mathrm{A/m}$, $h = 5\,\mathrm{mm}$, $d_M = 10\,\mathrm{mm}$, whereas the sheet states **0.22 T** and an emf of **8.7 V** (the 8.7 V is consistent with 0.22 T). The official numbers are quoted throughout this brief; the exact bracketing of the denominator in the printed formula could not be settled from the extracted text.
2. **Weekly problem set, 26 November 2026, opg. 29.24 is internally inconsistent.** The sheet writes the intermediate formula $F_B = ILB = vB\ell^2/R$ (missing a factor $B$) and the final value $6.48\times10^{-3}\,\mathrm{N}$; its own data ($v = 3.0\,\mathrm{m/s}$, $B = 2.4\,\mathrm{T}$, $\ell = 15\,\mathrm{mm}$, $R = 0.6\,\Omega$) give $2.7\times10^{-3}\,\mathrm{N}$. The sheet's value is quoted as written and the inconsistency is flagged in `opgave-transcription-notes.md` as well.
3. **Weekly problem set, 18 November 2026, opg. 29.22: the sheet never states $R$, and prints the emf coefficient with the wrong unit.** $R = 0.39\,\Omega$ is implied by the sheet's own working ($2.238\times10^{-3}/5.739\times10^{-3}$), and the sheet writes the coefficient as $2.238\times10^{-3}\,\mathrm{V/s}\cdot t^2$ where $\mathrm{V/s^2}$ is meant ($|\mathcal E|=\pi r^2\,\mathrm{d}B/\mathrm{d}t$). The coefficient **is** consistent with the stated radius: $\pi(0.025\,\mathrm{m})^2\cdot0.38\,\mathrm{T/s}\cdot3 = 2.238\times10^{-3}$, where the factor 3 comes from $\mathrm{d}(t^3)/\mathrm{d}t = 3t^2$. Statement reconstructed by transcription; the sheet's values are quoted unchanged.
4. **Weekly problem set, 26 November 2026, opg. 29.36: two notation problems.** $\mathrm{d}I/\mathrm{d}t = 36$ is written without a unit, and the answer $1.02\times10^{-4}\,\mathrm{V/m}$ only reproduces if it means $36\,\mathrm{A/s}$; the prose calls the solenoid radius $R$ while the working uses $r$ for the integration radius. The reconstruction assumes $r = 0.5\,\mathrm{cm}$ and $n = 900\,\mathrm{m^{-1}}$.
5. **The factor $\tfrac{1}{2}$ in the solenoid induced field.** The course formula booklet's extracted text shows the solenoid field without an unambiguous $\tfrac{1}{2}$, while the weekly problem set reproduces $1.02\times10^{-4}\,\mathrm{V/m}$ only with the factor. This brief uses the factor $1/2$ throughout (it is also required by Faraday's law); whether the printed booklet shows it could not be verified from the text extraction.
6. **The 18 November 2026 sheet for opg. 29.22 carries the date header "10/24"** although the transcript file is dated 2026-11-18; the true date of that sheet is uncertain. A related middle term on the same sheet ($ \Phi_{-Bi}$) was flagged illegible by the transcriber.
7. **No answer key exists in the extracted material for the December 2025 paper.** The values $12.6\,\mathrm{mV}$ and $360\,\mathrm{mA}$ are derived here and coincide with printed options, but no option letter is asserted.
8. **Two different June 2025 papers exist** — a 15-question, 2-hour paper for course 10060 and a 25-question paper for course 10062 (the one carrying the induction questions). Which of the two the 10060 students sat is not established from the extracted text.
9. **The date of the week-11 induction lecture is inferred, not stated.** The E26 11 deck (Alexander Simon Thrysøe) carries no date; it is placed in the week of 18 November 2026 because the weekly problem set of that date contains the induction problems, while the week-12 deck is explicitly dated 24 November 2026 (Luise Theil Kuhn).
10. **The 22.9 s descent time of the magnet in the copper tube** is an experimental value in the Lecture 12 deck; the tube's conductivity and wall thickness are not given, so the number cannot be reproduced from the model and is quoted only as a comparison with the 0.59 s free fall (consistent with $g = 9.81\,\mathrm{m/s^2}$).
11. **The hand-generator geometry is given two ways.** The deck states $A = 20\,\mathrm{cm^2}$; the calculator test case in §7.5 uses $r = 25\,\mathrm{mm}$ ($A = 1.96\times10^{-3}\,\mathrm{m^2}$) to reach the same $\varepsilon_0 = 3.1\,\mathrm{V}$. Both are quoted as course material; the difference is within the rounding of the deck's numbers.
12. **The textbook identity is not entirely settled.** The reading guide and the Danish note both name *OpenStax University Physics, Volume 2*, sections 13.1–13.4, while the lecture decks and the week-6 solution sheet use Halliday-style chapter and equation numbers (ch. 10.1, 13.1–13.4; "textbook equation 11.22", "12.18"). The brief lists both so that a student holding either book can find the material, but the primary reading is OpenStax Volume 2.
13. **The topic's own notebook does not exist yet** (`notebooks: []` in `topic-sources.json`); §10 is therefore a plan, not a description of existing material, and must be re-checked against `project/notebooks/Electromagnetism/` at build time.
14. All quotations in this brief come from the extracted plain-text mirrors in `project/extracted/text/`; no PDF was opened, and no numerical answer in this brief was taken from memory — each one was checked against the official solutions, the answer keys, or the weekly problem sheets listed in the header table.
