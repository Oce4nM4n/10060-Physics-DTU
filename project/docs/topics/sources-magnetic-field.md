# Sources of Magnetic Fields - Topic Brief

| Field | Value |
|---|---|
| **Slug** | `sources-magnetic-field` |
| **Title** | Sources of Magnetic Fields |
| **Notebook directory** | `Electromagnetism` (file prefix `sources-magnetic-field_`) |
| **Website directory** | `project/web/topics/sources-magnetic-field/` |
| **Priority** | HIGH |
| **Lectures** | **Lecture 10 (E26 10)** — *Magnetic Fields from Electric Currents*, Alexander Simon Thrysøe (Technical University of Denmark), autumn 2026, week 10. Covers the Hall probe, the velocity selector, the mass spectrometer, the cyclotron, fusion energy, the Biot–Savart law, the field of a long straight wire and the force between two wires. The deck itself carries no printed date; the weekly problem set that follows it is dated **2026-11-11**. **Lecture 11** — *Sources of magnetic fields (12.4, 12.6–7)*, **17 November 2026**, **Luise Theil Kuhn (DTU Energy)**, "10060 Physics (PG), EM5, Week 11 Electromagnetism part 5". Covers the Biot–Savart field of a current loop, solenoids and toroids, magnetism in matter (paramagnetism, diamagnetism, ferromagnetism, hysteresis), electromotive force, Faraday's law and Lenz's law. Weekly problem set dated **2026-11-18**. |
| **Textbook chapters** | Stated pensum (note 10): **OpenStax *University Physics* vol. 2, §§ 11.6–11.7 and 12.1–12.3** — the note itself is explicitly *not* pensum. The course problem sheets use chapter numbering **27 "Magnetic Fields"** (Hall voltage), **28 "Sources of Magnetic Fields"** (Biot–Savart, long wire, loop, solenoid) and **29 "Electromagnetic Induction"**, i.e. the numbering of *Fundamentals of Physics* (Halliday/Resnick/Walker), the textbook the other course sheets use. Lecture 11's own slide list is: 12.4 magnetic field of a current loop, 12.6 solenoids and toroids, 12.7 magnetism in matter, 10.1 electromotive force, 13.1 Faraday's law, 13.2 Lenz' law. |
| **Formula-booklet chapter** | **Chapter 16 "Sources of magnetic field"** (`Notebooks/FormulaBooklet.pdf`, 15 pp.), supported by Chapter 15 "Application of magnetic field and forces" (Hall potential, Biot–Savart, long straight wire, force between two parallel currents). |
| **Block** | Electromagnetism |
| **Prerequisites** | `magnetic-fields-forces` (Lorentz force $\vec F_B = q\vec v \times \vec B$, force on a current-carrying conductor $\vec F = I\vec l \times \vec B$, right-hand rules), `electric-potential-currents` (current, drift velocity, charge density $n$, resistance), `electric-charges-fields` (superposition of vector fields), `kinematics-2d` (circular motion, radius $r = mv/qB$), `rotation` (magnetic moment of a loop, torque $\vec\tau = \vec\mu \times \vec B$) |
| **Leads to** | `electromagnetic-induction` (Faraday, Lenz, $\varepsilon = -d\Phi/dt$), `generators-motors` (motional emf, back emf), `magnetic-fields-forces` (return) |
| **Source files (read)** | `project/extracted/text/Slides_E26_10_magnetic_fields_from_electric_currents_10060_alec_pdf.txt`; `project/extracted/text/Slides_Lecture_11_Sources_of_Magnetic_Fields_pdf.txt`; `project/extracted/text/allSlides_E26_10_magnetfeler_fra_elektriske_str_mme_10060_alec_pdf.txt`; `project/extracted/text/allSlides_noter_10_magnetfeltet_fra_en_stroem_v2_html.txt` (Danish note 10, LaTeX intact — the preferred source for formulas); `project/extracted/text/Exercises_and_Solutions_Exercises_EM_week5_pdf.txt`; `project/extracted/text/Exercises_and_Solutions_Exercises_EM_week5_solutions_pdf.txt`; `project/extracted/text/Notebooks_FormulaBooklet_pdf.txt`; weekly problem sets `project/extracted/text/opgave-transcripts/20261111__Opgaver_fra_forelsningen-{1,2}.md` and `20261118__Opgaver_fra_forelsningen-{1,2,3}.md`; exam papers `..._202412_Exam_pdf.txt`, `..._202506_Exam_Copy_pdf.txt`, `..._10060_Fysik_PG_Physics_PF_20251222_pdf.txt`, `Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt`, `examTraining_Exam_training_Physics_PF_10060_2025_pdf.txt`, `examTraining_Exam_training_Physics_PF_10062_2025_solutions_pdf.txt`, `fallContent_eksamentr_ning_10060_2024_pdf.txt`; answer keys `..._202412_Answers_pdf.txt`, `..._202506_Answers_pdf.txt` |

**Source-of-truth rule.** Every numerical result quoted in this brief was checked against the official solutions (`Exercises_and_Solutions_Exercises_EM_week5_solutions_pdf.txt`, `examTraining_Exam_training_Physics_PF_10062_2025_solutions_pdf.txt`) or re-derived from first principles and cross-checked against those solutions. Where the official solution and its own algebra disagree, the official value is quoted and the discrepancy is recorded in §12. No PDF was opened; all text comes from `project/extracted/text/`.

---

## 1. Topic identity and scope

This topic answers the question the previous electromagnetism topic deliberately left open: **where does a magnetic field come from?** `magnetic-fields-forces` teaches what a magnetic field *does* (the Lorentz force on a charge, the force on a current-carrying conductor, circular motion, the velocity selector, the mass spectrometer). This topic teaches the inverse: given a current distribution, what field does it produce?

The course's own framing is explicit. Lecture 10 (E26 10, Alexander Simon Thrysøe) opens with the recall question "What did I learn last time?" and lists the electric field ($F_E = qE$, field lines start and end on charges) against the magnetic field ($F_B = q\vec v\times\vec B$, field lines form **closed loops**). Its "What will I learn today?" slide lists four items:

1. Describe how a Hall probe works and do calculations with the Hall potential.
2. Know other applications of magnetism, e.g. in mass spectrometry and fusion energy.
3. Understand the relation between the current in a conductor and the resulting magnetic field through the **Biot–Savart law**.
4. **Apply the Biot–Savart law to calculate the magnetic field from a thin straight wire, and use it to find the force between two wires.**

Lecture 11 (17 Nov 2026, Luise Theil Kuhn) carries the same material for the current-loop case and adds solenoids, toroids and magnetism in matter.

The note's own "Four typical mistakes" (§7 of note 10) is the syllabus in one line: *using the radius instead of the diameter when finding where an ion lands in a mass spectrometer; believing a cyclotron must switch its voltage faster as the particle speeds up; drawing the field of a wire as arrows pointing away from the wire instead of circles around it; and believing that equal currents repel each other like equal charges.*

**What this brief covers.** Biot–Savart; the field of a long straight wire (and the finite-wire correction); superposition of the fields of several wires; the field of a circular current loop on its axis and the magnetic dipole moment; solenoids, toroids and Ampère's law; the force per unit length between two parallel currents; the Hall effect and Hall probes. Seven problem categories plus one adjacent induction category, eight derivations, 32 catalogue equations (plus 8 further rearrangements the exercise sheets ask for), 7 concepts, five calculators, three simulations.

**What is NOT covered here (so the website agent does not drift).**

- **The Lorentz force, circular motion of a charge, the velocity selector and the mass spectrometer** belong to `magnetic-fields-forces`. They appear below only as *applications* that consume a known $B$; the derivation of $r = mv/(qB)$ is not repeated here.
- **Faraday's law, Lenz's law, motional emf, self-inductance, AC circuits and generators/motors** belong to `electromagnetic-induction` and `generators-motors`. EM week 5 Exercises 3 and 4 are induction problems that *use* a source-field formula ($B$ at the centre of a loop); they are indexed in §9 as adjacent, not as core.
- **Magnetism in matter** (paramagnetism, diamagnetism, ferromagnetism, hysteresis, $\chi$, $\mu$) is *announced* in Lecture 11 but is not developed in any exercise sheet or exam paper; it appears here only as context in §2.7 and §4.7. It has no calculator, no simulation and no exam question.
- **The cyclotron** is treated as an application only (note 10, Example 2 and Exercise B). No cyclotron problem appears in any course exercise sheet for this topic.
- **Electric and magnetic fields in matter / dielectric and magnetic permeability** beyond $\mu_0$.

**Notation used throughout.** $I$ current (A), $\mu_0 = 4\pi\times10^{-7}\,\mathrm{T\,m/A}$ the vacuum permeability, $\mathrm d\vec l$ a current element pointing along the current, $\vec r$ the vector from the current element to the field point, $r = |\vec r|$, $\hat r = \vec r/r$, $\theta$ the angle between $\mathrm d\vec l$ and $\hat r$, $R$ the radius of a loop or the distance from a straight wire, $a$ the radius of a small loop, $b$ the radius of a large loop, $n$ the number of carriers per unit volume in the Hall effect and also the number of turns per unit length in a solenoid (context decides; the two are never used together), $N$ the number of turns, $L$ the length of a solenoid, $\ell$ the length of a wire segment, $t$ the thickness of a Hall ribbon along $\vec B$, $w$ its width across $\vec B$, $v_d$ the drift velocity of the carriers, $V_H$ the Hall voltage, $\mu$ the magnetic moment of a current loop, $\vec B$ the magnetic field (T), $g = 9.81\,\mathrm{m/s^2}$ — the note 10 worked example on two lamp-cable conductors uses $g = 9.82\,\mathrm{m/s^2}$ and says so explicitly.

---

## 2. Concepts

Ordered so that each concept uses only earlier ones. Concepts marked **(Bridge)** are borrowed from a neighbouring topic and are needed here but developed there.

### 2.1 The Biot–Savart law: a current element produces a field

**Principle.** A steady current $I$ in a conductor can be decomposed into infinitesimal **current elements** $I\,\mathrm d\vec l$, each of which acts as a magnetic dipole source. The magnetic field at a point $P$ is the vector sum of the contributions of all elements. This is the magnetic analogue of Coulomb's law for charges — the contribution of one element falls off as $1/r^2$ — but the **direction** is different: the cross product makes the contribution perpendicular to *both* the current and the line to $P$, which is why magnetic field lines close on themselves and circle the wire.

**Governing equations.**

$$\mathrm d\vec B = \frac{\mu_0}{4\pi}\,\frac{I\,\mathrm d\vec l \times \hat r}{r^2} \qquad \text{(FUNDAMENTAL LAW: Biot–Savart)}$$
$$B = \frac{\mu_0}{4\pi}\int_{\text{wire}} \frac{I\,\mathrm d l\,\sin\theta}{r^2} \qquad \text{(MAGNITUDE FORM)}$$
$$\mathrm d B = \frac{\mu_0}{4\pi}\,\frac{I\,\mathrm d l\,\sin\theta}{r^2} \qquad \text{(contribution of one element)}$$

**Definitions.** $\mu_0$ vacuum permeability, $4\pi\times10^{-7}\,\mathrm{T\,m/A}$ (dimension $MLT^{-2}I^{-2}$); $I$ current (A); $\mathrm d\vec l$ current-element vector, points along the current (m); $\vec r$ from the element to $P$ (m); $r = |\vec r|$ (m); $\hat r$ unit vector from the element to $P$ (dimensionless); $\theta$ angle between $\mathrm d\vec l$ and $\hat r$ (rad); $\mathrm d\vec B$ field contribution (T).

**Assumptions and validity.** The current must be **steady** (otherwise the retarded fields of Maxwell's equations apply) and the wire must be thin and its current distribution known. The law computes the **magnetostatic** field only; it says nothing about the electric field that accompanies a varying current. In the note's formulation the current element must be short compared with the distance to $P$ for the "single element" treatment to be legitimate (note 10, Example 5: $2.0\,\mathrm{mm}$ element at $3.0\,\mathrm{cm}$).

**Common misconception.** "The magnetic field of a current element points *towards* or *away from* the wire." It points **tangentially**, i.e. perpendicular to both the current direction and the line to the observation point, so that the field circles the wire. The note's own summary lists this as one of the four typical mistakes.

**Exam note.** The course's official solution strategy for the Biot–Savart integral (Lecture 10, slide 20) is: *do not solve the integral of the cross product directly*; (1) find the direction with the right-hand rule; (2) use $B = \int \frac{\mu_0 I \sin\theta}{4\pi r^2}\,\mathrm dl$ and add magnitudes. The weekly problem set of 2026-11-11 (Exercise 28.12) is exactly this: a $\mathrm dB$ from a 12.0 A segment, then twice that from a 24 A wire, because both point into the page.

### 2.2 The field of a long straight wire

**Principle.** Integrating Biot–Savart along an infinitely long straight wire gives a field that circles the wire and falls off as $1/r$ — *slower* than the $1/r^2$ of a point charge. The reason is geometric: as the observation point moves away, the length of wire that "counts" grows at the same rate as the distance, and the two effects cancel one power of $r$.

**Governing equations.**

$$B = \frac{\mu_0 I}{2\pi r} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS: infinitely long thin straight wire)}$$
$$B_{\text{finite}} = \frac{\mu_0 I}{2\pi r}\,\frac{L}{\sqrt{L^2+r^2}} \qquad \text{(DERIVED FORMULA: straight segment of length }L,\text{ point on the perpendicular bisector)}$$
$$B = \frac{\mu_0 I}{4\pi r}\left(\sin\alpha_1 + \sin\alpha_2\right) \qquad \text{(DERIVED FORMULA: segment with end angles }\alpha_1,\alpha_2\text{)}$$

**Definitions.** $r$ perpendicular distance from the wire to the field point (m); $I$ current (A); $L$ length of the wire segment (m); $\alpha_1,\alpha_2$ the angles subtended by the two ends at the field point, measured from the perpendicular (rad).

**Assumptions and validity.** $B = \mu_0 I/(2\pi r)$ requires $L \gg r$ (a "long" wire). The Danish note states the criterion operationally: a wire running $3r$ to each side of the point directly opposite $P$ already gives **95 %** of the infinite-wire value, because $\frac{L}{\sqrt{L^2+r^2}} = \frac{3r}{\sqrt{10}\,r} = 0.95$. The wire must be thin compared with $r$; the field is independent of the wire's material.

**Common misconception.** "A straight wire's field falls off like $1/r^2$, like a charge." It falls as $1/r$. And: "the field points radially outward from the wire." It points *along circles* around the wire.

**Exam note.** Note 10, Example 4 (the Ørsted compass) is the canonical course calculation: a 2.0 A wire gives **40 µT at 1.0 cm** and **4.0 µT at 10 cm**; with the horizontal component of the Earth's field in Denmark taken as **17 µT**, the needle deflects by $\arctan(40/17) = 67°$ at 1.0 cm and $\arctan(4.0/17) = 13°$ at 10 cm. The December 2025 exam (Q20) asks for the current in a fourth straight wire that makes the field zero at the centre of a square of four wires — the same superposition skill, applied to four wires.

### 2.3 Superposition of wire fields, and the return conductor

**Principle.** The field at a point is the **vector sum** of the fields of all the currents present. Because each wire's field is tangential to a circle around that wire, the contributions generally point in different directions and must be added as vectors, component by component. The single most practically important consequence is the **return conductor**: a two-core cable carries equal and opposite currents in adjacent conductors, so far from the cable the two nearly equal and opposite fields cancel.

**Governing equations.**

$$\vec B_{\text{total}} = \sum_i \vec B_i \qquad \text{(MATHEMATICAL IDENTITY / superposition principle)}$$
$$B_{\text{cable}} = \frac{\mu_0 I}{2\pi}\left(\frac{1}{r_1}-\frac{1}{r_2}\right) \qquad \text{(DERIVED FORMULA: two opposite parallel wires, point on the line of the two)}$$
$$B_{\text{cable}} \simeq \frac{\mu_0 I s}{2\pi r^2} \qquad \text{(APPROXIMATION: }r \gg s,\ \text{ far field of a two-wire cable, }s=\text{separation)}$$

**Definitions.** $r_1, r_2$ distances from the two wires to the observation point (m); $s$ separation of the two wires (m); $r$ distance from the cable axis to the observation point (m).

**Assumptions and validity.** The far-field approximation needs $r \gg s$ (note 10, Exercise F uses $r = 1.000\,\mathrm{m}$ and $r_2 = 1.004\,\mathrm{m}$). Both wires must be long compared with the distances involved.

**Common misconception.** "A cable carries a current of 2 A, so it produces twice the field of a single 2 A wire." The *conductor* carries 2 A, but the *cable* carries 2 A out and 2 A back; the cable's external field is far smaller. Note 10: at 1.0 m the two-conductor cable gives **1.6 nT**, whereas a single 2.0 A wire gives **400 nT** at the same distance — a factor of 250.

**Exam note.** The VevoX poll in Lecture 10 asks the order of the solution steps for "magnetic field from several wires", and the course's answer is: **find the direction for each wire → calculate the magnitude for each wire → add the vectors → take the magnitude of the total.** Doing the magnitude sum first is the standard student error.

### 2.4 Force between two parallel currents

**Principle.** A current-carrying wire lying in the field of another current-carrying wire feels the force $\vec F = I\vec l \times \vec B$. Two wires carrying current in the **same** direction **attract**; opposite directions **repel**. This is the exact opposite of the behaviour of two like charges, and it is the reason the ampere (the unit of current) was, until 2019, *defined* through the force between two wires.

**Governing equations.**

$$\frac{F}{\ell} = \frac{\mu_0 I_1 I_2}{2\pi r} \qquad \text{(DERIVED FORMULA UNDER ASSUMPTIONS: two long parallel wires)}$$
$$F = \frac{\mu_0 I_1 I_2\,\ell}{2\pi r} \qquad \text{(force on a segment of length }\ell\text{)}$$
$$\vec F = I\,\vec l \times \vec B \qquad \text{(FUNDAMENTAL LAW, from } \texttt{magnetic-fields-forces}\text{)}$$

**Definitions.** $I_1, I_2$ the two currents (A); $r$ the distance between the wires (m); $\ell$ the length of the wire segment considered (m); $F/\ell$ force per unit length (N/m).

**Assumptions and validity.** Long parallel wires, both straight and thin, $r$ measured centre to centre, the field from wire 1 treated as uniform across wire 2. The forces on the two wires are equal and opposite (Newton's third law).

**Common misconception.** "Parallel currents attract, like parallel current loops" versus "equal currents repel, like equal charges". The note lists the latter as one of the four typical mistakes. The *correct* statement is that **equal (same-direction) currents attract**; the pair of opposite currents in a two-core cable repel each other, which is why cables fly apart when they carry large fault currents.

**Exam note.** The 2025 exam-training paper (course 10060/10062) Q19 is the classic: a square loop ($a = 30.0\,\mathrm{cm}$, $i = 3.00\,\mathrm{A}$) sitting $h = 10.0\,\mathrm{cm}$ above a long straight wire carrying $I = 7.00\,\mathrm{A}$. The official solution gives a net force of **$9.45\times10^{-6}\,\mathrm{N}$, downward (answer D)**, obtained as $F = \frac{\mu_0 i I}{2\pi}\left(\frac{1}{h}-\frac{1}{h+a}\right)$ — the two vertical sides cancel, the near horizontal side is pushed down more strongly than the far one is pushed up.

### 2.5 The field of a current loop and the magnetic dipole moment (Bridge)

**Principle.** A single current loop has a well-defined **magnetic dipole moment** $\vec\mu = I\,\vec A$ (by the right-hand rule), and produces a field that is, along its axis, that of a dipole. Off the axis the loop's field is *not* a dipole field, but on the axis it is exactly the axial dipole field.

**Governing equations.**

$$\vec\mu = I\,A\,\hat n = I\pi R^2\,\hat n \qquad \text{(DERIVED FORMULA: magnetic moment of a planar loop)}$$
$$B_{\text{axis}}(y) = \frac{\mu_0 I R^2}{2(R^2+y^2)^{3/2}} \qquad \text{(DERIVED FORMULA: circular loop, point on the axis at distance }y\text{)}$$
$$B_{\text{centre}} = \frac{\mu_0 I}{2R} \qquad \text{(DERIVED FORMULA: loop, field at the centre)}$$
$$B_{\text{axis}}(y) \simeq \frac{\mu_0 I R^2}{2y^3} = \frac{\mu_0}{4\pi}\,\frac{2\mu}{y^3} \qquad \text{(APPROXIMATION: }y \gg R,\ \text{dipole far field)}$$
$$B_{\text{flat coil}} = \frac{\mu_0 n I}{2R} \qquad \text{(DERIVED FORMULA: } n \text{ turns of radius } R \text{ in one plane)}$$

**Definitions.** $A$ the area enclosed by the loop (m²); $R$ the loop radius (m); $y$ the axial distance from the centre (m); $\hat n$ the unit normal given by the right-hand rule; $\mu$ the magnetic moment (A·m² = J/T).

**Assumptions and validity.** Thin circular loop, quasi-static current, observation point on the axis. The far-field limit requires $y \gg R$; the formula-booklet line "y ≫ R" is a stacked fraction whose denominator is mangled by `pdftotext` (see §12).

**Common misconception.** "The field of a current loop at its centre is $\mu_0 I/(2R)$ but on the axis it is $\mu_0 I/(2\pi R)$." No: at the centre it is $\mu_0 I/2R$; on the axis it is $\mu_0 I R^2/[2(R^2+y^2)^{3/2}]$, and the two agree at $y = 0$.

**Exam note.** EM week 5 Exercise 1 is a pure statement-selection question about a loop of radius $R$ perpendicular to the $x$-axis with a counterclockwise current seen from $+x$. The official solution uses "Eq. (12.15) in the textbook", $B_x = \dfrac{\mu_0 I R^2}{2(x^2+R^2)^{3/2}}$, and concludes: **A and E are correct** (the field points along $+x$ everywhere on the axis; at $x = 0$ the magnitude is $\mu_0 I/2R$, proportional to $1/R$), while **B, C, D, F are wrong** (the field does not reverse with the sign of $x$; it is along the axis, not perpendicular; it is not zero at the centre; and for $|x|\gg R$ it falls as $1/x^3$, **not** $1/x^2$).

### 2.6 Solenoids, toroids and Ampère's law (Bridge)

**Principle.** Ampère's law turns the Biot–Savart integral into a one-line result for shapes with enough symmetry: the circulation of $\vec B$ around any closed loop equals $\mu_0$ times the current it encloses. A solenoid is a stack of loops, so its interior field is $\mu_0 n I$ with $n$ the number of turns per unit length; a toroid bends that stack into a ring.

**Governing equations.**

$$\oint \vec B \cdot \mathrm d\vec l = \mu_0 I_{\text{enc}} \qquad \text{(FUNDAMENTAL LAW: Ampère's law, magnetostatics)}$$
$$B_{\text{solenoid}} = \mu_0 n I = \mu_0 \frac{N}{L} I \qquad \text{(DERIVED FORMULA: long solenoid, interior)}$$
$$B_{\text{toroid}} = \frac{\mu_0 N I}{2\pi r} \qquad \text{(DERIVED FORMULA: toroid, at radius } r \text{ inside the winding)}$$
$$B_{\text{flat coil}} = \frac{\mu_0 n I}{2R} \qquad \text{(DERIVED FORMULA: } n \text{ coplanar turns of radius } R\text{)}$$

**Definitions.** $I_{\text{enc}}$ the current threading the Amperian loop (A); $n = N/L$ turns per unit length (m⁻¹); $N$ the number of turns; $L$ the length of the solenoid (m); $r$ the radial distance from the centre of a toroid (m).

**Assumptions and validity.** The solenoid must be long compared with its diameter ($L \gg 2R$); end effects are then negligible and the field outside is approximately zero. The toroid result holds at radii between the inner and outer winding radius.

**Common misconception.** "The field of a solenoid outside is not zero because the wire is there." For a long solenoid the outside field is negligible because the contributions from the near and far halves of the winding very nearly cancel — the field lines close outside exactly as they do for a bar magnet.

**Exam note.** December 2024 exam Q22 asks about **two solenoids of equal radius on a common axis**: what can be said about the total field at the midpoint between them? The official answer is **E — "The direction of the total field depends on the ratio between I1 and I2"**, which is exactly the discrimination the exam wants: the midpoint field of each solenoid points along $\pm x$ depending on the winding sense, and the net is their difference.

### 2.7 The Hall effect and Hall probes (Bridge)

**Principle.** In a current-carrying conductor placed in a transverse magnetic field, the magnetic force pushes the mobile charge carriers to one side of the conductor. Charge accumulates there until the resulting **Hall electric field** exerts a force exactly balancing the magnetic one. The Hall voltage across the conductor is therefore a direct measure of $B$ — or, if $B$ is known, of the carrier density and sign.

**Governing equations.**

$$|q| E_H = |q| v_d B \quad\Longrightarrow\quad v_d = \frac{E_H}{B} \qquad \text{(FUNDAMENTAL LAW + DERIVED FORM: force balance)}$$
$$I = n\,|q|\,v_d\,A \qquad \text{(FUNDAMENTAL LAW: definition of current)}$$
$$V_H = E_H w = v_d B w = \frac{I B}{n\,|q|\,t} \qquad \text{(DERIVED FORMULA: Hall potential)}$$
$$V_H = \frac{I B l}{n\,e A} \qquad \text{(equivalent form used in Lecture 10, with } A = l\,t\text{)}$$

**Definitions.** $E_H$ the Hall electric field across the conductor (V/m); $v_d$ the drift velocity of the carriers (m/s); $n$ the number density of carriers (m⁻³); $|q| = e = 1.602\times10^{-19}\,\mathrm{C}$ the elementary charge; $t$ the thickness of the ribbon measured **along** $\vec B$ (m); $w$ the width of the ribbon measured **across** $\vec B$ (m); $A$ the cross-sectional area perpendicular to the current (m²); $V_H$ the Hall voltage (V).

**Assumptions and validity.** One dominant carrier type (electrons *or* holes, not both appreciably); the field is uniform and perpendicular to the current; the carrier velocity is small compared with $c$; the classical model applies.

**Common misconception.** "The Hall voltage's sign tells you the sign of the carrier charge." It tells you the sign of the **carrier**, because electrons and holes are pushed to the *same* edge — both the charge $q$ and the drift velocity $v_d$ change sign. Note 10, Exercise D makes this the whole point of the exercise: the measured $V_{\text{top}} - V_{\text{bottom}} = -2.5\,\mathrm{mV}$ identifies the carriers as **holes**.

**Exam note.** The Hall voltage is the *inverted* use of the Biot–Savart result: it measures a field rather than producing one, and it is the bridge to the mass spectrometer. The weekly problem set of 2026-11-11 (Exercise 27.46) is a Hall-density calculation: $I = 78\,\mathrm{A}$, $B = 2.29\,\mathrm{T}$, $V = 131\times10^{-6}\,\mathrm{V}$, $h = 0.23\,\mathrm{mm}$ give **$n = 3.7\times10^{28}$ electrons/m³**.

---

## 3. Equation catalogue

| Symbol | Equation | Physical meaning | SI unit | SI dimension | Validity condition | Derived in |
|---|---|---|---|---|---|---|
| $\mathrm d\vec B$ | $\mathrm d\vec B = \dfrac{\mu_0}{4\pi}\dfrac{I\,\mathrm d\vec l\times\hat r}{r^2}$ | Field contribution of one current element | T | $M T^{-2} I^{-1}$ | Steady current; thin wire; magnetostatics | §4.1 (statement), §4.7 (integration) |
| $\mathrm dB$ | $\mathrm dB = \dfrac{\mu_0}{4\pi}\dfrac{I\,\mathrm dl\,\sin\theta}{r^2}$ | Magnitude of the same contribution | T | $M T^{-2} I^{-1}$ | As above; $\theta$ = angle between $\mathrm d\vec l$ and $\hat r$ | §4.1 |
| $B$ (wire) | $B = \dfrac{\mu_0 I}{2\pi r}$ | Field of a long straight wire at distance $r$ | T | $M T^{-2} I^{-1}$ | $L \gg r$; wire thin | §4.1 |
| $B_{\text{finite}}$ | $B = \dfrac{\mu_0 I}{2\pi r}\dfrac{L}{\sqrt{L^2+r^2}}$ | Field of a straight segment at the perpendicular bisector | T | $M T^{-2} I^{-1}$ | Point on the perpendicular bisector | §4.1 |
| $B_{\text{segment}}$ | $B = \dfrac{\mu_0 I}{4\pi r}\left(\sin\alpha_1+\sin\alpha_2\right)$ | Field of a segment seen from an arbitrary point | T | $M T^{-2} I^{-1}$ | Angles measured from the perpendicular | §4.1 |
| $\vec B_{\text{tot}}$ | $\vec B_{\text{tot}} = \vec B_1+\vec B_2+\cdots$ | Superposition of wire fields | T | $M T^{-2} I^{-1}$ | Always (linear magnetostatics) | §2.3 |
| $B_{\text{cable}}$ | $B = \dfrac{\mu_0 I}{2\pi}\left(\dfrac{1}{r_1}-\dfrac{1}{r_2}\right)$ | Field of two opposite parallel wires on the line joining them | T | $M T^{-2} I^{-1}$ | Long wires; point on the line of the two | §4.8 |
| $B_{\text{cable,far}}$ | $B \simeq \dfrac{\mu_0 I s}{2\pi r^2}$ | Far field of a two-wire cable | T | $M T^{-2} I^{-1}$ | $r \gg s$ | §4.8 |
| $F/\ell$ | $\dfrac{F}{\ell} = \dfrac{\mu_0 I_1 I_2}{2\pi r}$ | Force per unit length between two parallel currents | N/m | $M T^{-2}$ | Long parallel thin wires | §4.4 |
| $F$ (parallel) | $F = \dfrac{\mu_0 I_1 I_2\,\ell}{2\pi r}$ | Force on a wire segment of length $\ell$ | N | $M L T^{-2}$ | Segment perpendicular to $\vec B_1$ | §4.4 |
| $F$ (loop near wire) | $F = \dfrac{\mu_0 i I}{2\pi}\left(\dfrac{1}{h}-\dfrac{1}{h+a}\right)$ | Net force on a square loop of side $a$ at distance $h$ from a straight wire | N | $M L T^{-2}$ | Loop small compared with the wire distances | §5.4 |
| $\vec\mu$ | $\vec\mu = I\,\pi R^2\,\hat n$ | Magnetic moment of a current loop | A·m² (J/T) | $I L^2$ | Planar loop; $I$ uniform | §4.2 |
| $B_{\text{loop,axis}}$ | $B(y) = \dfrac{\mu_0 I R^2}{2(R^2+y^2)^{3/2}}$ | On-axis field of a circular loop | T | $M T^{-2} I^{-1}$ | Point on the axis | §4.2 |
| $B_{\text{loop,centre}}$ | $B = \dfrac{\mu_0 I}{2R}$ | Field at the centre of a loop | T | $M T^{-2} I^{-1}$ | $y = 0$ | §4.2 |
| $B_{\text{loop,far}}$ | $B \simeq \dfrac{\mu_0 I R^2}{2y^3} = \dfrac{\mu_0}{4\pi}\dfrac{2\mu}{y^3}$ | Far field on the axis of a loop | T | $M T^{-2} I^{-1}$ | $y \gg R$ | §4.3 |
| $B_{\text{flat coil}}$ | $B = \dfrac{\mu_0 n I}{2R}$ | Field at the centre of $n$ coplanar turns of radius $R$ | T | $M T^{-2} I^{-1}$ | Turns in one plane, same current | §4.2 |
| $E_{\text{pot}}$ | $E_{\text{pot}} = -\vec\mu\cdot\vec B$ | Potential energy of a magnetic dipole in a field | J | $M L^2 T^{-2}$ | External field; rigid dipole | §4.5 |
| $W_{\text{rot}}$ | $W = \Delta E_{\text{pot}} = 2\mu B$ | External work to turn a dipole by $180°$ | J | $M L^2 T^{-2}$ | Field uniform over the loop | §4.5 |
| $\oint\vec B\cdot\mathrm d\vec l$ | $\oint \vec B \cdot \mathrm d\vec l = \mu_0 I_{\text{enc}}$ | Ampère's law | T·m | $M L T^{-1} I^{-1}$ | Steady currents; magnetostatics | §4.6 |
| $B_{\text{solenoid}}$ | $B = \mu_0 n I = \mu_0 \dfrac{N I}{L}$ | Interior field of a long solenoid | T | $M T^{-2} I^{-1}$ | $L \gg 2R$ (long) | §4.6 |
| $B_{\text{toroid}}$ | $B = \dfrac{\mu_0 N I}{2\pi r}$ | Field inside a toroid | T | $M T^{-2} I^{-1}$ | $r$ between inner and outer winding radius | §4.6 |
| $B_{\text{dipole}}$ | $B = \dfrac{\mu_0}{4\pi}\dfrac{2\mu}{r^3}$ | Axial field of a point dipole | T | $M T^{-2} I^{-1}$ | $r \gg$ loop size | §4.3 |
| $v_d$ | $v_d = \dfrac{E_H}{B}$ | Drift velocity of Hall carriers | m/s | $L T^{-1}$ | Hall equilibrium reached | §4.7 |
| $V_H$ | $V_H = \dfrac{I B}{n\,\lvert q\rvert\,t}$ | Hall voltage across a ribbon | V | $M L^2 T^{-3} I^{-1}$ | One carrier type; $\vec B \perp \vec I$ | §4.7 |
| $V_H$ (alt.) | $V_H = \dfrac{I B l}{n\,e\,A}$ | Same, with $A = l\,t$ (Lecture 10 form) | V | $M L^2 T^{-3} I^{-1}$ | As above | §4.7 |
| $n$ (Hall) | $n = \dfrac{I B}{e\,t\,\lvert V_H\rvert}$ | Carrier density from a Hall measurement | m⁻³ | $L^{-3}$ | As above | §4.7 |
| $B$ (from Hall) | $B = \dfrac{n\,e\,t\,V_H}{I}$ | Field from a Hall measurement | T | $M T^{-2} I^{-1}$ | As above | §4.7 |
| $v_{\text{sel}}$ | $v = \dfrac{E}{B}$ | Velocity-selector speed (crossed fields) | m/s | $L T^{-1}$ | $\vec E \perp \vec B \perp \vec v$ | §2.7 (from `magnetic-fields-forces`) |
| $r_{\text{ms}}$ | $r = \dfrac{m v}{\lvert q\rvert B_0}$ | Radius of a charged particle in a magnetic field | m | $L$ | Non-relativistic; $\vec v \perp \vec B$ | `magnetic-fields-forces` |
| $\mu_0$ | $\mu_0 = 4\pi\times10^{-7}\,\mathrm{T\,m/A}$ | Vacuum permeability | T·m/A | $M L T^{-2} I^{-2}$ | Since SI 2019 a *measured* constant, within $10^{-9}$ of this value | §2.1 |
| $e$ | $e = 1.602\times10^{-19}\,\mathrm{C}$ | Elementary charge | C | $I T$ | Exact by definition (SI 2019) | — |
| $u$ | $u = 1.661\times10^{-27}\,\mathrm{kg}$ | Atomic mass unit | kg | $M$ | Approximate | — |

**Rearrangements the exercise sheets actually ask for.**

| Asked for | Rearrangement | Where it occurs |
|---|---|---|
| $I$ from a long-wire field | $I = \dfrac{2\pi r B}{\mu_0}$ | Weekly problem set 2026-11-18, Opg. 28.45(a) |
| $I$ from a loop field | $I = \dfrac{2 R B}{N \mu_0}$ | Weekly problem set 2026-11-18, Opg. 28.45(b) |
| $I$ from a solenoid field | $I = \dfrac{B L}{\mu_0 N}$ | Weekly problem set 2026-11-18, Opg. 28.45(c) |
| $n$ from a Hall voltage | $n = \dfrac{I B}{e\,t\,\lvert V_H\rvert}$ | Weekly problem set 2026-11-11, Exercise 27.46 |
| $B$ from a Hall voltage | $B = \dfrac{n\,e\,t\,V_H}{I}$ | Lecture 10 Hall-probe worked example |
| $\mu$ of a loop | $\mu = \pi a^2 I$ | EM week 5, Exercise 5 |
| $r$ from a loop field on the axis | $R^2+y^2 = \left(\dfrac{\mu_0 I R^2}{2B}\right)^{2/3}$ | (implicit in lecture treatment) |
| $\Delta r$ in a mass spectrometer | $\Delta r = r\,\dfrac{\Delta m}{m}$ | Note 10, Exercise C |

**Dimensional check of the load-carrying formulas.** $[\mu_0] = \mathrm{T\,m/A} = \mathrm{kg\,m\,s^{-2}\,A^{-2}}$; then $[\mu_0 I/(2\pi r)] = \mathrm{kg\,s^{-2}A^{-1}} = \mathrm{T}$ ✓; $[\mu_0 I_1 I_2/(2\pi r)] = \mathrm{kg\,m\,s^{-2}} = \mathrm{N/m}$ ✓; $[\mu_0 I R^2/(2(R^2+y^2)^{3/2})] = \mathrm{T}$ ✓; $[\mu_0 I/(4\pi r)\cdot \sin\alpha] = \mathrm{T}$ ✓; $[I B/(n e t)] = \mathrm{A\,T}/(\mathrm{m^{-3}C\,m}) = \mathrm{V}$ ✓.

---

## 4. Derivations

### 4.1 Field of a long straight wire from the Biot–Savart law

**Starting point.** Biot–Savart: $\mathrm dB = \dfrac{\mu_0}{4\pi}\dfrac{I\,\mathrm dl\,\sin\theta}{r^2}$, with $\mathrm d\vec B \perp \mathrm d\vec l$ and $\perp \hat r$.

**Mathematical assumptions.** (i) The wire is straight, thin, and lies along the $x$-axis from $-L$ to $+L$; (ii) the observation point $P$ is at perpendicular distance $r$ from the wire, at $x=0$; (iii) the current $I$ is steady and uniform along the wire; (iv) every element's contribution points in the same direction, so magnitudes may be added. Assumption (iv) holds because $\mathrm d\vec l \parallel \hat x$ and $\hat r$ always lies in the $xy$-plane, so $\mathrm d\vec l \times \hat r \parallel \hat z$ for every element.

**Step-by-step algebra.**

1. Distance from the element at $x$ to $P$:
$$r_{\text{elem}} = \sqrt{x^2+r^2}$$
2. Angle between $\mathrm d\vec l = \mathrm dx\,\hat x$ and $\hat r = (-x\,\hat x + r\,\hat y)/r_{\text{elem}}$: the axial component of $\hat r$ gives
$$\sin\theta = \frac{r}{\sqrt{x^2+r^2}}$$
3. Insert into Biot–Savart:
$$\mathrm dB = \frac{\mu_0 I}{4\pi}\,\frac{\mathrm dx\,\sin\theta}{r_{\text{elem}}^2} = \frac{\mu_0 I}{4\pi}\,\frac{r\,\mathrm dx}{(x^2+r^2)^{3/2}}$$
4. Integrate:
$$B = \frac{\mu_0 I}{4\pi}\int_{-L}^{L}\frac{r\,\mathrm dx}{(x^2+r^2)^{3/2}}$$
5. Antiderivative: since
$$\frac{\mathrm d}{\mathrm dx}\left[\frac{x}{r\sqrt{x^2+r^2}}\right] = \frac{1}{r}\,\frac{r^2}{(x^2+r^2)^{3/2}} = \frac{r}{(x^2+r^2)^{3/2}},$$
we get
$$\int_{-L}^{L}\frac{r\,\mathrm dx}{(x^2+r^2)^{3/2}} = \left[\frac{x}{r\sqrt{x^2+r^2}}\right]_{-L}^{L} = \frac{2L}{r\sqrt{L^2+r^2}}$$
6. Therefore
$$B = \frac{\mu_0 I}{4\pi}\cdot\frac{2L}{r\sqrt{L^2+r^2}} = \frac{\mu_0 I}{2\pi r}\,\frac{L}{\sqrt{L^2+r^2}}$$
7. Limit $L\to\infty$: $L/\sqrt{L^2+r^2}\to 1$, so
$$\boxed{B = \frac{\mu_0 I}{2\pi r}}$$

**Physical interpretation.** The field is independent of the wire's material and of its total length (once the length is long enough) and falls off as $1/r$ — the field lines are concentric circles around the wire. For a *finite* wire the factor $L/\sqrt{L^2+r^2}$ is the geometric "shortening": with $L = 3r$ it is 0.95, i.e. a wire running $3r$ to each side of the point already supplies 95 % of the infinite-wire field (note 10, Figure 10.9).

**Where it breaks down.** (i) If the wire is not straight, the symmetry that makes all contributions parallel fails and the integral must be done element by element. (ii) If the current varies along the wire, Biot–Savart does not apply (it is a magnetostatic law). (iii) At distances comparable to the wire's radius, the "thin wire" assumption fails and the field of a finite-radius conductor differs. (iv) The $1/r$ result is specific to an *isolated* wire; a return conductor changes the geometry (§4.8).

### 4.2 Field of a circular current loop on its axis

**Starting point.** Biot–Savart, integrated around a circular loop of radius $R$ carrying current $I$, evaluated at a point $P$ on the loop's axis at distance $y$ from the centre.

**Mathematical assumptions.** (i) The loop is circular, planar, thin, and carries a uniform current $I$; (ii) $P$ is on the axis; (iii) the loop's own magnetic moment is rigid (no induced effects).

**Step-by-step algebra.**

1. By rotational symmetry about the axis, every element is equivalent: the distance from any element to $P$ is the same,
$$r_{\text{elem}} = \sqrt{R^2+y^2} \equiv r$$
2. The element $\mathrm d\vec l$ is tangential to the loop and the vector from the element to $P$ lies in the plane containing the axis and the element, so $\mathrm d\vec l \perp \hat r$ and **$\sin\theta = 1$ for every element**:
$$\mathrm dB = \frac{\mu_0 I}{4\pi}\frac{\mathrm dl}{r^2}$$
3. The direction of $\mathrm d\vec B$ is $\mathrm d\vec l \times \hat r$. All the components perpendicular to the axis cancel pairwise (the element diametrically opposite contributes the opposite transverse component), leaving only the axial component. The axial component of each element is reduced by the factor
$$\cos\phi = \frac{R}{\sqrt{R^2+y^2}} = \frac{R}{r}$$
so
$$\mathrm dB_{\parallel} = \frac{\mu_0 I}{4\pi}\frac{\mathrm dl}{r^2}\cdot\frac{R}{r}$$
4. Integrate around the loop, $\oint \mathrm dl = 2\pi R$:
$$B = \frac{\mu_0 I}{4\pi}\cdot\frac{2\pi R\cdot R}{r^3} = \frac{\mu_0 I R^2}{2(R^2+y^2)^{3/2}}$$
5. At the centre ($y=0$):
$$\boxed{B_{\text{centre}} = \frac{\mu_0 I}{2R}}$$
6. For $n$ coplanar turns of the same radius in the same plane the fields simply add:
$$\boxed{B_{\text{flat coil}} = \frac{\mu_0 n I}{2R}}$$

**Physical interpretation.** The loop acts as a *magnetic dipole* with moment $\vec\mu = I\,\pi R^2\,\hat n$ (right-hand rule). On the axis the field points along $+\vec\mu$ on *both* sides of the loop — the same field pattern as a bar magnet on its axis; the direction is set by the current sense, not by which side of the loop the probe sits on.

**Where it breaks down.** Off the axis the transverse components no longer cancel and the field is *not* the dipole field; the full off-axis loop field is elliptical-integral territory and is outside this course. At $y=0$ the formula is exact, but the flat-coil formula assumes all turns lie in one plane.

### 4.3 Far field of a loop → magnetic dipole field

**Starting point.** The on-axis loop field, $B(y) = \dfrac{\mu_0 I R^2}{2(R^2+y^2)^{3/2}}$.

**Mathematical assumption.** $y \gg R$, so that $(R^2+y^2)^{3/2} \approx y^3(1+R^2/y^2)^{3/2}\approx y^3$.

**Step-by-step algebra.**

$$B \approx \frac{\mu_0 I R^2}{2y^3}$$
Insert $\mu = I\pi R^2$, so $I R^2 = \mu/\pi$:
$$B \approx \frac{\mu_0}{2\pi}\frac{\mu}{y^3} = \frac{\mu_0}{4\pi}\,\frac{2\mu}{y^3}$$

**Physical interpretation.** This is exactly the axial field of a **point magnetic dipole** of moment $\mu$ — the same functional form as the electric field of a point dipole, with $\mu_0/4\pi$ in place of $1/4\pi\varepsilon_0$. A current loop far away is indistinguishable from a tiny bar magnet of moment $\mu$.

**Where it breaks down.** For $y \lesssim R$ the exact loop field of §4.2 must be used. The far-field *axial* result is not the full dipole field: off-axis the dipole field contains an extra factor $(3\cos^2\theta - 1)$ that the loop only approaches in the far limit.

### 4.4 Force per unit length between two parallel currents

**Starting point.** The force on a current-carrying conductor in a magnetic field, $\vec F = I\vec l \times \vec B$ (from `magnetic-fields-forces`), combined with the long-wire field from §4.1.

**Mathematical assumptions.** (i) Two long, straight, thin, parallel wires separated by $r$; (ii) the field of wire 1 is uniform across the cross-section of wire 2; (iii) $\vec l_2 \perp \vec B_1$ (true for parallel wires).

**Step-by-step algebra.**

1. Field of wire 1 at the location of wire 2:
$$B_1 = \frac{\mu_0 I_1}{2\pi r}$$
Its direction is tangential to the circle around wire 1, i.e. perpendicular to both wires.
2. Force on a segment of wire 2 of length $\ell$:
$$F_2 = I_2\,\ell\,B_1 \quad (\text{since } \vec l_2 \perp \vec B_1)$$
3. Therefore
$$\boxed{\frac{F_2}{\ell} = \frac{\mu_0 I_1 I_2}{2\pi r}},\qquad F_2 = \frac{\mu_0 I_1 I_2\,\ell}{2\pi r}$$
4. By Newton's third law, wire 1 feels an equal and opposite force.
5. **Direction.** Both currents out of the page: $\vec B_1$ at wire 2 points *up* (right-hand rule), and $\vec l_2$ points out of the page, so $\vec F_2 = I_2\vec l_2 \times \vec B_1$ points *towards* wire 1 → **attraction**. Opposite currents give $\vec B_1$ reversed → **repulsion**.
6. **Pre-2019 definition check.** With $I_1 = I_2 = 1\,\mathrm{A}$ and $r = 1\,\mathrm{m}$:
$$\frac{F}{\ell} = \frac{4\pi\times10^{-7}\times 1\times 1}{2\pi\times 1} = 2\times10^{-7}\,\mathrm{N/m}$$
which is exactly the 2019-and-earlier definition of the ampere, and the reason $\mu_0$ was *exactly* $4\pi\times10^{-7}\,\mathrm{T\,m/A}$. Since the 2019 SI redefinition, the ampere is fixed by the elementary charge and $\mu_0$ is measured (it still differs from $4\pi\times10^{-7}$ by less than $10^{-9}$).

**Physical interpretation.** This is the "pinch effect" that keeps a lightning channel or a plasma column thin, and the mechanism by which solar plasma is confined. In everyday cables the effect is tiny: note 10, Example 6 finds $F/\ell = 2.0\times10^{-4}\,\mathrm{N/m}$ for a lamp cable carrying 2.0 A with 4.0 mm separation, which is **0.2 %** of the weight of a metre of the 1.0 mm² copper conductor ($0.088\,\mathrm{N/m}$ using $\rho_m = 8.96\times10^3\,\mathrm{kg/m^3}$ and $g = 9.82\,\mathrm{m/s^2}$). At a 1.0 kA fault current the force is $500^2$ times larger, i.e. **50 N/m**, nearly 600 times the weight of the conductor.

**Where it breaks down.** Wires that are not parallel, not long, or not straight need the full Biot–Savart–Lorentz treatment. The formula assumes the currents are steady; if they are alternating the time-averaged force is zero (and the mechanical force is what caused the hum of a transformer in the first place).

### 4.5 Energy of a magnetic dipole in an external field, and the work of a 180° turn

**Starting point.** The magnetic moment of a current loop, $\vec\mu = I A \hat n$, and the torque on it in an external field, $\vec\tau = \vec\mu \times \vec B$ (from `rotation`).

**Mathematical assumption.** The external field is **uniform** over the area of the loop (equivalently, the loop is small compared with the field's variation length).

**Step-by-step algebra.**

1. For an infinitesimal rotation $\mathrm d\theta$, the external agent does work
$$\mathrm dW = -\tau\,\mathrm d\theta = -\mu B\sin\theta\,\mathrm d\theta$$
2. Integrate from a reference orientation $\theta=0$ (moment parallel to $\mathbf B$):
$$W(\theta) = \int_0^\theta -\mu B\sin\theta'\,\mathrm d\theta' = \mu B(\cos\theta - 1)$$
3. Choosing $U(0) = -\mu B$ gives the potential energy
$$\boxed{U(\theta) = -\mu B\cos\theta = -\vec\mu\cdot\vec B}$$
4. Flipping by $180°$ ($\theta: 0\to\pi$):
$$W = U(\pi) - U(0) = +\mu B - (-\mu B) = \boxed{2\mu B}$$
5. **Numerical check (EM week 5, Exercise 5).** Inner loop radius $a = 1.00\,\mathrm{cm}$ carrying $I_2 = 5.00\,\mathrm{A}$; outer loop radius $b = 2.00\,\mathrm{m}$ carrying $I_1 = 2.00\,\mathrm{A}$; the field of the outer loop is taken constant over the inner loop and equals the outer loop's centre field
$$B = \frac{\mu_0 I_1}{2b}$$
The inner loop's moment is $\mu = \pi a^2 I_2$. Hence
$$W = 2\mu B = 2\cdot\pi a^2 I_2\cdot\frac{\mu_0 I_1}{2b} = \frac{\pi a^2\mu_0 I_1 I_2}{b}$$
$$W = \frac{\pi(1.00\times10^{-2})^2(4\pi\times10^{-7})(2.00)(5.00)}{2.00} = 1.974\times10^{-9}\,\mathrm{J} \approx 1.97\,\mathrm{nJ}$$
The official answer is **F) $W = 1.97\,\mathrm{nJ}$** (positive, because the initial orientation shown in the figure has $\vec\mu$ parallel to $\vec B$, which is the *minimum*-energy orientation, so turning it over must *increase* the energy).
6. **Numerical check (EM week 5, Exercise 2).** A proton dipole $\mu_p = 1.41\times10^{-26}\,\mathrm{J/T}$ in the middle of a long coil with $n = 500\,\mathrm{m^{-1}}$ and $I = 12.0\,\mathrm{A}$:
$$B = \mu_0 n I = (4\pi\times10^{-7})(500)(12.0) = 7.540\times10^{-3}\,\mathrm{T}$$
The two orientations are antiparallel, so
$$E_A - E_B = 2\mu_p B = 2(1.41\times10^{-26})(7.540\times10^{-3}) = 2.126\times10^{-28}\,\mathrm{J} \approx 2.13\times10^{-28}\,\mathrm{J}$$
The official answer is **A)**.

**Physical interpretation.** A dipole in a field "wants" to be parallel to it. The energy difference between the two orientations of a proton in a coil field is about $2\times10^{-28}\,\mathrm{J}$ — an utterly negligible thermal energy compared with $k_BT \approx 4\times10^{-21}\,\mathrm{J}$ at room temperature, which is exactly why molecular alignment in a strong field needs strong fields.

**Where it breaks down.** If the external field is not uniform over the loop, the simple $-{\vec\mu}\cdot\vec B$ expression must be replaced by an integral over the area; if the loop is superconducting or the current is not held constant, the energy accounting changes (the current source does work). Note that $\mu = IA$ holds only for a loop in which the current is fixed by an external source.

### 4.6 Ampère's law → solenoid and toroid fields

**Starting point.** Ampère's law, $\oint \vec B \cdot \mathrm d\vec l = \mu_0 I_{\text{enc}}$.

**Mathematical assumptions.** (i) Steady currents; (ii) for the solenoid, the solenoid is long enough that end effects are negligible and the field inside is uniform while the field outside is approximately zero; (iii) for the toroid, the toroid is tightly wound and $r$ is between the inner and outer winding radius.

**Step-by-step algebra — solenoid.**

1. Choose a rectangular Amperian loop of length $\ell$ parallel to the axis, entirely inside the solenoid.
2. By symmetry $\vec B$ is parallel to the axis inside and zero outside, so
$$\oint \vec B\cdot\mathrm d\vec l = B\,\ell$$
3. The current enclosed: the loop crosses $n\ell$ turns, each carrying $I$, so
$$I_{\text{enc}} = n\ell I$$
4. Hence
$$\boxed{B_{\text{solenoid}} = \mu_0 n I = \mu_0\frac{N I}{L}}$$

**Step-by-step algebra — toroid.**

1. Choose a circular Amperian loop of radius $r$ inside the toroid, concentric with it.
2. By symmetry $\vec B$ is tangential and constant along the loop, so
$$\oint \vec B\cdot\mathrm d\vec l = B\,2\pi r$$
3. The enclosed current is the total $NI$ of the windings that thread the surface:
$$I_{\text{enc}} = NI$$
4. Hence
$$\boxed{B_{\text{toroid}} = \frac{\mu_0 N I}{2\pi r}}$$

**Physical interpretation.** The field inside a long solenoid is uniform; outside it is nearly zero, because the contributions of the near and far halves of the winding cancel almost exactly. A solenoid is therefore magnetically equivalent to a bar magnet of moment $\mu = N I \pi R^2$.

**Where it breaks down.** For a short solenoid the field is not uniform inside and the field outside is not negligible; the "ideal solenoid" formula then fails. The toroid result fails outside the winding. Ampère's law itself always holds for steady currents — it is the *symmetry* that makes the integral trivial, and that symmetry is what breaks down.

### 4.7 The Hall potential from force balance

**Starting point.** The magnetic Lorentz force on a moving carrier, $\vec F_B = q\vec v_d \times \vec B$, and the definition of current, $I = n|q|v_d A$.

**Mathematical assumptions.** (i) One dominant carrier species; (ii) $\vec B$ uniform and perpendicular to the current; (iii) the carriers reach a steady state (charge accumulates until the Hall field balances the magnetic force); (iv) the classical model of conduction (no quantum Hall effects).

**Step-by-step algebra.**

1. Force balance in the transverse direction once the Hall field has built up:
$$|q|E_H = |q|v_d B \quad\Longrightarrow\quad v_d = \frac{E_H}{B}$$
2. Express the drift velocity through the current, with $A = w\,t$ the cross-section perpendicular to the current:
$$I = n|q|v_d A = n|q|v_d w t \quad\Longrightarrow\quad v_d = \frac{I}{n|q|wt}$$
3. The Hall voltage is the Hall field times the width across which it is measured:
$$V_H = E_H w = v_d B w$$
4. Substitute $v_d$:
$$V_H = \frac{I}{n|q|wt}\cdot B\,w = \boxed{\frac{I B}{n\,|q|\,t}}$$
With $A = l\,t$ (Lecture 10's notation, where $l$ is the width across the Hall voltage), this is equivalently
$$V_H = \frac{I B l}{n\,e\,A}$$
5. **Inverted forms used in the course material.**
$$n = \frac{I B}{e\,t\,|V_H|} \qquad\text{(Hall-voltage density)}\qquad B = \frac{n\,e\,t\,V_H}{I} \qquad\text{(Hall-probe field)}
$$
6. **Worked check (weekly problem set, 2026-11-11, Exercise 27.46).** $I = 78\,\mathrm{A}$, $B = 2.29\,\mathrm{T}$, $V_H = 131\times10^{-6}\,\mathrm{V}$, $e = 1.6\times10^{-19}\,\mathrm{C}$, $h = 0.23\,\mathrm{mm}$:
$$n = \frac{78\times 2.29}{(131\times10^{-6})(1.6\times10^{-19})(0.23\times10^{-3})} = \frac{178.62}{4.8208\times10^{-27}} = 3.71\times10^{28}\,\mathrm{m^{-3}}$$
The sheet's answer is **$n = 3.7\times10^{28}$ electrons/m³**. ✓
7. **Worked check (note 10, Example 3 — Hall sensor in a brushless motor).** $I = 1.0\,\mathrm{mA}$, $B = 40\,\mathrm{mT}$, $n = 1.0\times10^{22}\,\mathrm{m^{-3}}$, $t = 2.0\,\mu\mathrm{m}$:
$$V_H = \frac{(1.0\times10^{-3})(0.040)}{(1.0\times10^{22})(1.602\times10^{-19})(2.0\times10^{-6})} = 1.251\times10^{-2}\,\mathrm{V} \approx 12\,\mathrm{mV}$$
and in the Earth's field ($50\,\mu\mathrm{T}$, i.e. 800× weaker): $V_H = 12.5\,\mathrm{mV}/800 = 16\,\mu\mathrm{V}$.
8. **Worked check (Lecture 10 Hall-probe example — silver ribbon).** Cross-section $1.0\,\mathrm{cm}\times0.20\,\mathrm{cm}$, $I = 100\,\mathrm{A}$, $n = 5.9\times10^{28}\,\mathrm{m^{-3}}$, $V_H = 7.9\times10^{-6}\,\mathrm{V}$; the field is perpendicular to the ribbon, so $t = 0.20\,\mathrm{cm} = 2.0\times10^{-3}\,\mathrm{m}$:
$$B = \frac{n e t V_H}{I} = \frac{(5.9\times10^{28})(1.602\times10^{-19})(2.0\times10^{-3})(7.9\times10^{-6})}{100} = 1.49\,\mathrm{T}$$
(The deck poses the question but prints no answer; the value $B\approx1.5\,\mathrm{T}$ is derived here and is the only place in this brief where a number is not taken from an official solution — see §12.)

**Physical interpretation.** The Hall voltage is proportional to $B$ with everything else fixed, which is why Hall sensors are used as field probes in brushless motors, wheel-speed sensors and phone compasses. The *sign* of $V_H$ identifies the carrier type, because for electrons both $q$ and $v_d$ are negative while for holes both are positive, so both species are pushed to the *same* edge.

**Where it breaks down.** With two significant carrier species the simple formula fails (one must fit both). The classical formula fails in the quantum Hall regime. It also fails if $\vec B$ is not perpendicular to the current (a geometric factor enters) or if the carriers are not in local equilibrium.

### 4.8 Why the field of a wire falls as $1/r$, and why a cable is quiet

**Starting point.** Biot–Savart plus the cable geometry of note 10.

**Part A — the scaling argument for $1/r$.** Double all lengths in the geometry: $P$ is now twice as far from the wire, and each "corresponding" piece of wire is twice as long and twice as far away. The angle $\theta$ is unchanged. In Biot–Savart the numerator ($\mathrm dl$) doubles while the denominator ($r^2$) quadruples, so each corresponding contribution is halved. But an infinite wire remains infinite after the doubling, so there are exactly twice as many contributing elements along the relevant portion. Net effect: the total field is halved, i.e. $B \propto 1/r$. A point charge has no such compensating growth in "how much source counts", which is why it falls as $1/r^2$. This is the same argument the note uses for the electric field of a long charged thread.

**Part B — the two-wire cable.** Two parallel wires with opposite currents $I$, separated by $s$. At a point on the line through both wires at distance $r_1$ and $r_2$ from them, the two fields are equal in magnitude but opposite in direction (right-hand rule), so
$$B = \frac{\mu_0 I}{2\pi}\left(\frac{1}{r_1}-\frac{1}{r_2}\right)$$
**Numerical check (note 10, Exercise F).** $I = 2.0\,\mathrm{A}$, $r_1 = 1.000\,\mathrm{m}$, $r_2 = 1.004\,\mathrm{m}$:
$$B = (4.0\times10^{-7}\,\mathrm{T\,m})\left(\frac{1}{1.000}-\frac{1}{1.004}\right) = (4.0\times10^{-7})(3.984\times10^{-3}) = 1.59\times10^{-9}\,\mathrm{T} \approx 1.6\,\mathrm{nT}$$
A single 2.0 A conductor at 1.0 m would give $4.0\times10^{-7}\,\mathrm{T} = 400\,\mathrm{nT}$ — **250 times larger**. And $1.6\,\mathrm{nT}$ is about $10\,000$ times smaller than the horizontal component of the Earth's field in Denmark ($17\,\mu\mathrm{T}$), so the compass does not move.

**Part C — the far-field asymptote.** For $r \gg s$,
$$\frac{1}{r_1}-\frac{1}{r_2} = \frac{r_2-r_1}{r_1 r_2} \simeq \frac{s}{r^2}\quad\Longrightarrow\quad B \simeq \frac{\mu_0 I s}{2\pi r^2}$$
so the cable's external field falls as $1/r^2$, not $1/r$. The residual $1/r^2$ field is what is left of the dipole field of the pair.

**Physical interpretation.** This is the whole reason mains and network cables are twisted and closely paired: the cancellation works only in the far field and only if the two conductors stay close together. It also explains the note's observation that a single lamp cable with its return conductor only 4 mm away is "quiet" at 1 m, while a single bare conductor of the same current at the same distance would give a visible $1°$ deflection of a compass.

**Where it breaks down.** Close to the cable ($r \lesssim s$) the fields do not cancel and the full $1/r_1 - 1/r_2$ expression must be used; note 10, Figure 10.7 shows this regime, where $B_1 = 133\,\mu\mathrm{T}$ and $B_2 = 80\,\mu\mathrm{T}$ at $P$ and the sum is $107\,\mu\mathrm{T}$, i.e. twice the Earth's field, so the compass *does* move right next to a cable.

---

## 5. Problem categories

Six distinct types occur in the course material (plus one adjacent induction type). Each is given with its recognition signature, method, worked solution, verification and exam link. All numbers are taken from the official solutions or re-derived from them.

### 5.1 Field of a long straight wire

**Recognition.** The statement contains a straight wire (or "long thin wire"), a current $I$, and a perpendicular distance $r$ to a point $P$; it asks for the field magnitude, the field direction, or the current.

**Method.** Use $B = \mu_0 I/(2\pi r)$ (derived in §4.1) if the wire is long compared with $r$; use $B = \dfrac{\mu_0 I}{2\pi r}\dfrac{L}{\sqrt{L^2+r^2}}$ if a length is given. Direction by the right-hand **grip** (thumb along the current, fingers curl in the direction of $\vec B$), *not* by the right-hand rule for $\vec F = q\vec v \times \vec B$ — the field is *tangential* to the circle around the wire. Analytic; no integration needed if the long-wire condition holds.

**Solution steps (worked example — standard).** *Note 10, Exercise E(a): the auroral electrojet is modelled as a long straight current of $5.0\times10^{5}\,\mathrm{A}$ flowing west at a height of 110 km; find the field at a station directly below.*

1. Identify $I = 5.0\times10^{5}\,\mathrm{A}$ and $r = 1.10\times10^{5}\,\mathrm{m}$ (110 km).
2. Check the long-wire condition: the current is hundreds of km long, $r = 110\,\mathrm{km}$ — satisfied.
3. Substitute:
$$B = \frac{(4\pi\times10^{-7}\,\mathrm{T\,m/A})(5.0\times10^{5}\,\mathrm{A})}{2\pi(1.10\times10^{5}\,\mathrm{m})} = 9.09\times10^{-7}\,\mathrm{T}$$
4. Round: $B = 9.1\times10^{-7}\,\mathrm{T} = 910\,\mathrm{nT}$. **Official value: 910 nT.**
5. Direction: thumb pointing west (the current direction) → the field directly below the current points **horizontally south**.

**Verification.** (i) Dimensional: $[\mu_0 I/r] = \mathrm{T}$ ✓. (ii) Plausibility: 910 nT is $1.8\,\%$ of the Earth's field (~50 µT) but a thousand times larger than the magnetometers' 1 nT resolution — the note's statement. (iii) Limiting case: $r\to\infty$ gives $B\to 0$ ✓; $I\to0$ gives $B\to0$ ✓.

**Common mistakes.** Using $1/r^2$ (the point-charge law). Pointing the field radially. Forgetting the factor $2\pi$ (i.e. using $\mu_0 I/(\pi r)$). Treating $r$ as the distance along the wire rather than the perpendicular distance.

**Exam link.** December 2025 exam Q20 (four wires, zero net field at the centre of a square) is the superposition version of this formula. Weekly problem set 2026-11-18, Opg. 28.45(a) is the inverse version.

**Inverse example (basic).** *Weekly problem set 2026-11-18, Opg. 28.45(a): the field of a long straight wire is $B = 91.4\,\mathrm{T}$ at $r = 0.02\,\mathrm{m}$; find the current.*
$$B = \frac{\mu_0 I}{2\pi r}\quad\Longrightarrow\quad I = \frac{2\pi r B}{\mu_0} = \frac{2\pi(0.02)(91.4)}{4\pi\times10^{-7}} = 9.14\times10^{6}\,\mathrm{A}$$
**Sheet answer: $I_a = 9.14\times10^{6}\,\mathrm{A}$.**

### 5.2 Contribution of a single current element (Biot–Savart)

**Recognition.** The problem gives a *short piece* of wire (a length $dl$, a "segment", "a piece of conductor"), a current, a distance $r$ to a point, and an angle $\theta$ between the current and the line to the point. It asks for the *contribution* of that piece, or the total from a few pieces that point the same way.

**Method.** $\mathrm dB = \dfrac{\mu_0}{4\pi}\dfrac{I\,\mathrm dl\,\sin\theta}{r^2}$. Analytic, no integration: treat the piece as one element. If several pieces contribute in the same direction, add magnitudes; if not, resolve into components.

**Solution steps (worked example — hard, with the official numbers).** *Weekly problem set, 2026-11-11, Exercise 28.12: a 12.0 A current element of length $dl = 1.5\,\mathrm{mm}$ sits in a field point at $r = 0.08\,\mathrm{m}$; the angle between the current direction and the line to the point has $\sin\theta = 2.90/8.00$. A second, 24 A wire contributes a field in the same direction (both into the page). Find the total field.*
1. $\mu_0/4\pi = 1.0\times10^{-7}\,\mathrm{T\,m/A}$.
2. $\sin\theta = 2.90\,\mathrm{cm}/8.00\,\mathrm{cm} = 0.3625$.
3. Contribution of the 12.0 A element:
$$\mathrm dB_1 = (1.0\times10^{-7})\frac{(12.0)(0.0015)(0.3625)}{(0.08)^2} = 1.019\times10^{-7}\,\mathrm{T}$$
**Sheet value: $1.02\times10^{-7}\,\mathrm{T}$.**
4. The 24 A wire carries twice the current, so it contributes twice as much: $\mathrm dB_2 = 2\,\mathrm dB_1$.
5. Both point **into the page** (right-hand rule), so the magnitudes add:
$$B = 3\,\mathrm dB_1 = 3.06\times10^{-7}\,\mathrm{T}$$
**Sheet answer: $B = 3.06\times10^{-7}\,\mathrm{T}$.**

**Verification.** (i) If the element were replaced by a point charge the answer would be $\propto 1/r^2$; halving $r$ should quadruple $\mathrm dB$. (ii) Sanity: $\mathrm dB \ll B_{\text{wire}}$ for a long wire at the same distance ($B = \mu_0 I/2\pi r = 3.0\times10^{-5}\,\mathrm{T}$ for $I=12\,\mathrm{A}$ at $0.08\,\mathrm{m}$), as it must be, because the element is only 1.5 mm of a long wire. (iii) $\theta = 0$ (element pointing straight at $P$) gives zero — correct, the contribution is then parallel to $\vec r$ and the cross product vanishes.

**Common mistakes.** Using $\cos\theta$ instead of $\sin\theta$. Using the angle between the current and the *wire-to-P perpendicular* instead of the current and $\hat r$. Forgetting $\mu_0/4\pi$ and writing $\mu_0$. Adding magnitudes when the contributions point in opposite directions.

**Exam link.** This is the mechanism behind every Biot–Savart exam question; the 2026-11-11 weekly problem set is the course's own instance of it. The skill also underpins §5.3.

**Simpler instance (basic).** *Note 10, Example 5: a 2.0 mm piece of a 2.0 A wire points upward; $P$ is 3.0 cm away at 30° to the current. Find the contribution and its direction.*
$$\mathrm dB = (1.0\times10^{-7})\frac{(2.0)(2.0\times10^{-3})(0.50)}{(3.0\times10^{-2})^2} = 2.2\times10^{-7}\,\mathrm{T} = 0.22\,\mu\mathrm{T}$$
Direction: $\mathrm d\vec l \times \hat r$ points **into the page**; at $\theta = 90°$ it would be twice as large, at $\theta=0$ zero.

### 5.3 Superposition of the fields of several wires

**Recognition.** Two or more currents, one observation point, and a request for the field there — or a request to make the field zero at a point.

**Method.** (1) For **each** wire find the field direction by the right-hand grip; (2) find the field magnitude with $B = \mu_0 I/(2\pi r)$; (3) add the vectors; (4) take the magnitude of the sum. Resolve into $x$ and $y$ components when the directions are not along one axis. This is exactly the VevoX poll answer in Lecture 10, slide 28.

**Solution steps (worked example — standard).** *Note 10: a two-core lamp cable carries 2.0 A out of the page in conductor 1 and 2.0 A into the page in conductor 2; the conductors are 4.0 mm apart. Point $P$ is 3.0 mm directly above conductor 1 (hence 5.0 mm from conductor 2). Find the field at $P$.*
1. $B_1 = \dfrac{\mu_0 I}{2\pi r_1} = \dfrac{(4\pi\times10^{-7})(2.0)}{2\pi(3.0\times10^{-3})} = 133\,\mu\mathrm{T}$, directed **left** (perpendicular to the line from conductor 1 to $P$).
2. $B_2 = \dfrac{(4\pi\times10^{-7})(2.0)}{2\pi(5.0\times10^{-3})} = 80\,\mu\mathrm{T}$, perpendicular to the line from conductor 2 to $P$.
3. The 3-4-5 triangle gives the components of $\vec B_2$: $0.60\,B_2$ to the right and $0.80\,B_2$ upward.
4. Sum:
$$B_x = -133 + 0.60\times80 = -85\,\mu\mathrm{T},\qquad B_y = 0.80\times80 = 64\,\mu\mathrm{T}$$
$$B = \sqrt{85^2+64^2}\,\mu\mathrm{T} = 107\,\mu\mathrm{T}$$
**Official values: $B_1 = 133\,\mu\mathrm{T}$, $B_2 = 80\,\mu\mathrm{T}$, $B = 107\,\mu\mathrm{T}$**, pointing up and to the left — about twice the Earth's field, so the compass does move right next to a cable.
5. Far away (Exercise F, $r = 1.000\,\mathrm{m}$ and $r_2 = 1.004\,\mathrm{m}$): $B = 1.6\,\mathrm{nT}$, versus 400 nT for a single conductor.

**Verification.** (i) The result must be a vector sum, so $B \le B_1+B_2 = 213\,\mu\mathrm{T}$ ✓ and $B \ge |B_1-B_2| = 53\,\mu\mathrm{T}$ ✓. (ii) Dimensional: each term is a field ✓. (iii) Rotating the whole configuration by 90° rotates the answer by 90° — a good mental check.

**Common mistakes.** Adding magnitudes of fields that point in different directions. Forgetting that *each* wire's field direction is perpendicular to *its own* radius, not to the same radius. Not checking whether the currents are parallel or antiparallel.

**Exam link.** **December 2025 exam, Q20**: four long straight wires at the corners of a square, three of them carrying stated currents; find the magnitude and direction of the current in wire 4 that makes the field zero at the centre of the square (marked "x"). Method: all four wires are equidistant from the centre, so each contributes the same magnitude factor $\mu_0/(2\pi r)$ (the square's half-diagonal); the requirement $\sum \vec B_i = 0$ becomes a vector equation in the two axes, giving one magnitude and one sign for $I_4$. The answer key for this paper is not in the workspace (see §12), and the figure is required to fix the current directions — the brief records the method, not a guessed answer.

### 5.4 Force between two parallel currents

**Recognition.** Two parallel wires with currents $I_1$, $I_2$ separated by $r$; or a current loop placed near a straight wire. The question asks for the force, the force per unit length, or whether the wires attract or repel.

**Method.** $F/\ell = \mu_0 I_1 I_2/(2\pi r)$, direction from $\vec F = I\vec l \times \vec B$ with $\vec B$ the field of the *other* wire. For a loop near a wire, resolve the loop into the segments that feel a net force and integrate $I\,\mathrm dl\times\vec B$ along each.

**Solution steps (worked example — hard, official answer).** *Exam-training paper 2025 (courses 10060/10062), Q19: a square loop of side $a = 30.0\,\mathrm{cm}$ carrying $i = 3.00\,\mathrm{A}$ is placed in the plane of the paper, $h = 10.0\,\mathrm{cm}$ above a long straight wire carrying $I = 7.00\,\mathrm{A}$, with two sides parallel to the wire. Find the net force on the loop.*
1. The field of the wire at the lower and upper horizontal sides:
$$B_{\text{lower}} = \frac{\mu_0 I}{2\pi h},\qquad B_{\text{upper}} = \frac{\mu_0 I}{2\pi (h+a)}$$
both perpendicular to the paper, both pointing the same way (above a straight current the field is out of the paper), so the near side is pushed **down** and the far side **up**.
2. The two vertical sides are parallel to the wire; the field there is in the plane of the paper, so $\vec F = I\vec l\times\vec B$ is along the wire — the left and right forces are equal and opposite and cancel.
3. Net force:
$$F = i\,a\left(B_{\text{lower}}-B_{\text{upper}}\right) = \frac{\mu_0 i I}{2\pi}\left(\frac{1}{h}-\frac{1}{h+a}\right)$$
4. Substitute:
$$F = (2.0\times10^{-7})\frac{(3.00)(7.00)}{}\left(\frac{1}{0.100}-\frac{1}{0.400}\right) = (2.0\times10^{-7})(21.0)(7.50) = 3.15\times10^{-5}\,\mathrm{N}$$
Wait — the official evaluation writes $F = \dfrac{3.00\,\mathrm{A}\times0.300\,\mathrm{m}}{2\pi}\dfrac{4\pi\times10^{-7}}{1\,\mathrm{A}}(7.00\,\mathrm{A})\left(\dfrac{1}{0.100\,\mathrm{m}}-\dfrac{1}{0.400\,\mathrm{m}}\right)$, i.e. with the length $a = 0.300\,\mathrm{m}$ present:
$$F = \frac{\mu_0 i I a}{2\pi}\left(\frac{1}{h}-\frac{1}{h+a}\right) = (2.0\times10^{-7})(3.00)(7.00)(0.300)(7.50) = 9.45\times10^{-6}\,\mathrm{N}$$
5. Direction: **downwards**, towards the wire (the near side is pushed down more strongly than the far side is pushed up).
**Official answer: D) $9.45\times10^{-6}\,\mathrm{N}$, down.** ✓

**Verification.** (i) As $h \to 0$ the force diverges — the model of an ideal thin wire breaks down, as it must. (ii) As $a \to 0$ the force vanishes ✓. (iii) The sign of the answer is set by the current senses in the figure; reversing one current reverses the force.

**Common mistakes.** Omitting the length $a$ of the horizontal sides (this produces $3.15\times10^{-5}\,\mathrm{N}$, which is exactly option C in the paper — a deliberate distractor). Forgetting that the vertical sides produce forces *along* the wire that cancel. Confusing the attraction rule: **parallel currents attract**, antiparallel repel.

**Exam link.** Exam-training paper 2025 Q19 (and the same problem as Q19 in the 2024 training paper); December 2024 exam Q24 (a current loop on a pulley system in a magnetic field, asking for the current $I$ needed for equilibrium, official answer **B) $I = 2mg/(Bl)$** (balance $BIl = 2mg$, because the lower pulley carries two strands)).

### 5.5 Field of a current loop, and inverting for the current

**Recognition.** A circular loop of radius $R$ (or $n$ turns) carrying current $I$, and a point on its axis or at its centre; the question asks for the field there, or (as in the weekly problem set) gives $B$ and asks for $I$.

**Method.** $B(y) = \dfrac{\mu_0 I R^2}{2(R^2+y^2)^{3/2}}$ on the axis; $B = \mu_0 I/(2R)$ at the centre; $B = \mu_0 n I/(2R)$ at the centre of a flat coil of $n$ turns. The EM week 5 official solution refers to this as "Eq. (12.15) in the textbook", $B_x = \dfrac{\mu_0 I R^2}{2(x^2+R^2)^{3/2}}$, with the axis taken as the $x$-axis.

**Solution steps (worked example — basic, statement-selection).** *EM week 5, Exercise 1: a loop of radius $R$ perpendicular to the $x$-axis, $x=0$ in the plane of the loop, current counterclockwise seen from $+x$; which statements about $\vec B$ on the $x$-axis are correct?*
1. Direction: the right-hand rule gives $\vec B$ along $+x$ **everywhere** on the axis — it does not reverse at $x=0$. → **A is correct**, B and C are wrong.
2. At $x=0$: $B_x = \dfrac{\mu_0 I R^2}{2R^3} = \dfrac{\mu_0 I}{2R}$, which is proportional to $1/R$ and is **not zero**. → **D is wrong, E is correct**.
3. For $|x|\gg R$: $(x^2+R^2)^{3/2}\approx |x|^3$, so $B\propto 1/x^3$, **not** $1/x^2$. → **F is wrong**.
**Official answer: A and E are correct** (so "G) none of the above" is wrong).

**Solution steps (worked example — hard, inverse).** *Weekly problem set 2026-11-18, Opg. 28.45(b): a coil of $N = 100$ turns of radius $R = 0.42\,\mathrm{m}$ produces $B = 91.4\,\mathrm{T}$; find $I$.*
$$B = \frac{\mu_0 N I}{2R}\quad\Longrightarrow\quad I = \frac{2RB}{N\mu_0} = \frac{2(0.42)(91.4)}{100(4\pi\times10^{-7})} = 6.11\times10^{5}\,\mathrm{A}$$
**Sheet answer: $I_b = 6.11\times10^{5}\,\mathrm{A}$.**

**Verification.** (i) At $y=0$ the axis formula must reduce to $\mu_0 I/2R$ ✓. (ii) For $y\gg R$ it must reduce to the dipole field $\mu_0 I R^2/2y^3$ ✓. (iii) The field of $n$ turns is $n$ times the field of one turn ✓.

**Common mistakes.** Writing $\mu_0 I/(2\pi R)$ for the centre field (that is the straight-wire formula). Forgetting that the field on the axis *does not* change sign when $x$ changes sign — the field direction is set by the current sense, and the formula $B_x = \mu_0 I R^2/2(x^2+R^2)^{3/2}$ is a signed axial component.

**Exam link.** EM week 5 Exercise 1 (as above). December 2024 exam Q22 (two solenoids, official answer **E**: the direction of the total field depends on the ratio $I_1/I_2$).

### 5.6 Solenoids, toroids and Ampère's law

**Recognition.** "A long solenoid", "a coil of $N$ turns and length $L$", "a toroid of $N$ turns and mean radius $r$", or any problem asking for a field inside a current-carrying coil, or asking for the current that produces a given field.

**Method.** $B = \mu_0 n I = \mu_0 NI/L$ inside a long solenoid; $B = \mu_0 NI/(2\pi r)$ inside a toroid. Invert for $I$ when $B$ is given.

**Solution steps (worked example — standard).** *Weekly problem set 2026-11-18, Opg. 28.45(c): a solenoid with $N = 40\,000$ turns and length $L = 0.32\,\mathrm{m}$ has an interior field $B = 91.4\,\mathrm{T}$; find $I$.*
$$B = \mu_0\frac{N}{L}I\quad\Longrightarrow\quad I = \frac{BL}{\mu_0 N} = \frac{(91.4)(0.32)}{(4\pi\times10^{-7})(40\,000)} = 5.82\times10^{2}\,\mathrm{A}$$
**Sheet answer: $I_c = 582\,\mathrm{A}$.**

**Verification.** (i) Dimensional: $[\mu_0 N I/L] = \mathrm{T}$ ✓. (ii) $n = N/L = 1.25\times10^{5}\,\mathrm{m^{-1}}$; $B = \mu_0 n I = (1.2566\times10^{-6})(1.25\times10^5)(582) = 91.4\,\mathrm{T}$ ✓. (iii) Note that the same $B$ requires $9.14\times10^6\,\mathrm{A}$ in a bare wire, $6.11\times10^5\,\mathrm{A}$ in a 100-turn loop and only $582\,\mathrm{A}$ in the solenoid — winding many turns is how large fields are made economically. That contrast *is* the point of the exercise.

**Common mistakes.** Using $n$ for the total number of turns instead of turns per unit length. Using the straight-wire formula for a solenoid. Forgetting that the solenoid field is only valid *inside* and for a solenoid long compared with its diameter.

**Exam link.** December 2024 exam Q22 (two solenoids on a common axis; official answer E).

### 5.7 The Hall effect: measuring a field, a density or a carrier sign

**Recognition.** A current-carrying ribbon or slab, a magnetic field perpendicular to it, a measured voltage across its edges; the question asks for $B$, for $n$, or asks whether the carriers are electrons or holes.

**Method.** $V_H = \dfrac{IB}{n|q|t}$. The thickness $t$ is measured **along** $\vec B$; the width $w$ across which the voltage is measured cancels. Sign of $V_H$ → carrier type.

**Solution steps (worked example — standard).** *Note 10, Exercise D: a doped-silicon slab is 5.0 mm wide and 0.50 mm thick; a 1.0 mA current flows to the right; $B = 0.50\,\mathrm{T}$ points out of the paper; the measured $V_{\text{top}}-V_{\text{bottom}} = -2.5\,\mathrm{mV}$. Are the carriers electrons or holes, and how many are there per cubic metre?*
1. **Direction.** Assume positive carriers: they drift right, $q\vec v_d\times\vec B$ with $\vec v_d$ right and $\vec B$ out of the paper points **down**, so positive charge collects at the bottom edge, the bottom is at the higher potential, and $V_{\text{top}}-V_{\text{bottom}} < 0$. That matches the measurement — but the carriers are *not* positive. For electrons, $\vec v_d$ is to the **left** (opposite to the current) and $q$ is negative, so the product $q\vec v_d$ has the same sign as for positive carriers: electrons are also pushed **down**. The bottom edge becomes *negative*, so the top is at the higher potential and $V_{\text{top}}-V_{\text{bottom}} > 0$. The measurement is negative, so the carriers are **holes**. (This is the note's key point: electrons and holes are pushed to the *same* edge.)
2. **Density.** With $|q| = e$:
$$n = \frac{IB}{e\,t\,|V_H|} = \frac{(1.0\times10^{-3})(0.50)}{(1.602\times10^{-19})(0.50\times10^{-3})(2.5\times10^{-3})} = 2.5\times10^{21}\,\mathrm{m^{-3}}$$
**Official value: $n = 2.5\times10^{21}\,\mathrm{m^{-3}}$.**
3. **Independent check.** The mobile charge per metre of ribbon is $newt = (2.5\times10^{21})(1.602\times10^{-19})(5.0\times10^{-3})(5.0\times10^{-4}) = 1.0\times10^{-3}\,\mathrm{C/m}$, so the drift velocity is $v_d = I/(newt) = 1.0\,\mathrm{m/s}$; the Hall field is $E_H = v_d B = 0.50\,\mathrm{V/m}$ and $E_H w = (0.50)(5.0\times10^{-3}) = 2.5\,\mathrm{mV}$ ✓ — exactly the measured voltage.
4. **Interpretation.** With $5.0\times10^{28}$ atoms/m³, there is one hole per ~20 million atoms; the holes come from deliberate doping.

**Verification.** (i) $V_H$ must be independent of the ribbon *width* $w$ — changing $w$ changes $E_H$ and the distance over which it acts in exactly compensating ways. (ii) Reversing $B$ reverses the sign of $V_H$; reversing $I$ does too. (iii) Halving $t$ doubles $V_H$.

**Common mistakes.** Using the ribbon width where the thickness belongs. Believing the sign of $V_H$ gives the sign of the carrier charge (it gives the carrier *type*). Forgetting that $\mu_0$ does not appear here at all.

**Exam link.** The Hall effect is the bridge to the mass spectrometer and the velocity selector, which are examined in `magnetic-fields-forces`. Weekly problem set 2026-11-11 (Exercise 27.46) is the course's own Hall-density problem; the 2026-11-18 sheet and the EM week 5 sheet contain no Hall question.

### 5.8 (Adjacent) Induced current in a loop driven by a known source field

**Recognition.** A loop of known geometry in a *changing* field; the loop's own resistance is given; the question asks for the induced emf or current. This is Faraday/Lenz content, but the source-field formula is needed and the exercise sheet for this topic contains two such problems.

**Method.** $\varepsilon = -\mathrm d\Phi/\mathrm dt$ with $\Phi = B\,\pi r^2$, and $I = \varepsilon/R$. For a field produced by a loop, use $B_{\text{centre}} = \mu_0 I_0/(2R)$.

**Worked example (EM week 5, Exercise 3).** *A circular conductor of radius $a = 20.0\,\mathrm{cm}$ and total resistance $R_0 = 10.0\,\Omega$ sits in a uniform field out of the plane. $B(t) = B_0(1-e^{-t/t_0})$ for $t>0$, with $B_0 = 0.1\,\mathrm{T}$, $t_0 = 2.00\,\mathrm{ms}$. Find the induced current and its direction.* Official solution:
$$|\varepsilon| = \left|\frac{\mathrm d\Phi}{\mathrm dt}\right| = \pi a^2\frac{B_0 e^{-t/t_0}}{t_0},\qquad I(t) = \frac{\pi a^2 B_0}{R_0 t_0}e^{-t/t_0}$$
Peak current: $I(0) = \pi(0.20)^2(0.1)/(10.0\times0.002) = 0.628\,\mathrm{A}$, decaying with time constant $2.00\,\mathrm{ms}$. Direction: the field is *increasing*, so by Lenz's law the induced current is **clockwise** (creating a field into the plane). The official answer says exactly this.

**Worked example (EM week 5, Exercise 4).** *A loop of radius $R$ carries $I(t)=I_0\cos\omega t$; a small loop of radius $r\ll R$ and resistance $R_0$ sits at its centre.* Official solution:
$$\varepsilon = -\pi r^2\frac{\mathrm dB}{\mathrm dt},\qquad B = \frac{\mu_0 I}{2R}\quad\Longrightarrow\quad \varepsilon = \frac{\pi r^2\mu_0 I_0\omega}{2R}\sin(\omega t)$$
$$I_i(t) = \frac{\varepsilon}{R_0} = \frac{\pi r^2\mu_0 I_0\omega}{2R R_0}\sin(\omega t)$$
With $R=1.00\,\mathrm{m}$, $r=1.00\,\mathrm{cm}$, $I_0=10\,\mathrm{A}$, $\omega = 2\pi\times50\,\mathrm{s^{-1}}$, $R_0 = 0.1\,\Omega$: amplitude of $I_i$ = **$6.2\,\mu\mathrm{A}$**, in quadrature (90° out of phase) with $I(t)$, positive when $I$ decreases — Lenz's law again. Part (c) asks how good the "neglect self-induction" approximation is; the official solution compares $B_i$ with $B_{\text{outer}}$ and concludes the ratio is $\pi r\mu_0\omega/R_0 \approx 1.24\times10^{-4}$, "a good approximation", while noting that a smaller $R_0$ or a larger $\omega$ could invalidate it. (See §12: the official solution drops a factor of 2 in this ratio; see the note there.)

### 5.9 Worked numerical examples at three difficulty levels — quick index

| Level | Problem | Source | Official answer |
|---|---|---|---|
| Basic | Field of a 2.0 A wire at 1.0 cm | Note 10, Example 4 | $40\,\mu\mathrm{T}$; compass deflects $67°$ |
| Basic | Field at the centre of a loop; which statements are correct | EM week 5, Ex. 1 | A and E |
| Basic | Contribution of one 12.0 A element | Weekly set 2026-11-11, Ex. 28.12 | $1.02\times10^{-7}\,\mathrm{T}$ |
| Standard | Field of the auroral electrojet below | Note 10, Ex. E(a) | $910\,\mathrm{nT}$, horizontal, south |
| Standard | Field of the electrojet 200 km north, with components | Note 10, Ex. E(b) | $438\,\mathrm{nT}$; $211\,\mathrm{nT}$ horizontal, $384\,\mathrm{nT}$ vertical |
| Standard | Field at a point next to a two-core cable | Note 10, Fig. 10.7 | $107\,\mu\mathrm{T}$ (components $-85$, $+64\,\mu\mathrm{T}$) |
| Standard | Current in a solenoid producing $91.4\,\mathrm{T}$ | Weekly set 2026-11-18, Opg. 28.45(c) | $582\,\mathrm{A}$ |
| Standard | Carrier density from a Hall voltage | Note 10, Ex. D | $n = 2.5\times10^{21}\,\mathrm{m^{-3}}$, carriers are holes |
| Standard | Carrier density from a Hall voltage | Weekly set 2026-11-11, Ex. 27.46 | $n = 3.7\times10^{28}\,\mathrm{m^{-3}}$ |
| Hard | Net force on a square loop near a straight wire | Exam training 2025, Q19 | $9.45\times10^{-6}\,\mathrm{N}$, down (D) |
| Hard | Current in a 100-turn loop producing $91.4\,\mathrm{T}$ | Weekly set 2026-11-18, Opg. 28.45(b) | $6.11\times10^{5}\,\mathrm{A}$ |
| Hard | Current in a straight wire producing $91.4\,\mathrm{T}$ at 2 cm | Weekly set 2026-11-18, Opg. 28.45(a) | $9.14\times10^{6}\,\mathrm{A}$ |
| Hard | Work to turn a loop 180° | EM week 5, Ex. 5 | $W = 1.97\,\mathrm{nJ}$ (F) |
| Hard | Dipole energy difference in a long coil | EM week 5, Ex. 2 | $E_A-E_B = 2.13\times10^{-28}\,\mathrm{J}$ (A) |

---

## 6. Common misconceptions and traps

1. **"The field of a current element points towards or away from the wire."** *Wrong:* the contribution $\mathrm d\vec B \propto \mathrm d\vec l \times \hat r$ is perpendicular to both the current and the line to the point, so the field **circles** the wire. *Correct:* use the right-hand grip — thumb along the current, fingers curl in the direction of $\vec B$. The note lists this as one of the four typical mistakes.

2. **"A straight wire's field falls off as $1/r^2$, like a charge."** *Wrong:* Coulomb's $1/r^2$ is the law for a *point* source. *Correct:* a long straight wire gives $B = \mu_0 I/(2\pi r)$, i.e. $1/r$, because the length of wire that contributes grows at the same rate as the distance (§4.8).

3. **"Equal currents repel each other, like equal charges."** *Wrong:* the behaviour of charges and currents is opposite. *Correct:* **parallel currents attract, antiparallel currents repel.** The pair of opposite currents inside a two-core cable repel — which is why cables fly apart during a short circuit.

4. **"A cable carrying 2 A makes twice the field of a single 2 A wire."** *Wrong:* the cable carries 2 A *out and 2 A back*. *Correct:* far from the cable the two nearly equal and opposite fields cancel; at 1.0 m a 2.0 A lamp cable gives **1.6 nT** against **400 nT** for a single conductor, a factor of 250 (note 10, Exercise F).

5. **"The field of a current loop at its centre is $\mu_0 I/(2\pi R)$."** *Wrong:* that is the straight-wire formula. *Correct:* $B_{\text{centre}} = \mu_0 I/(2R)$, and on the axis $B(y) = \mu_0 I R^2/[2(R^2+y^2)^{3/2}]$, which reduces to the centre value at $y=0$ and to the dipole field $\mu_0 I R^2/2y^3$ for $y\gg R$.

6. **"The field on the axis of a loop points one way for $x>0$ and the other way for $x<0$."** *Wrong:* the field direction is set by the current sense, not by the sign of $x$. *Correct:* for a counterclockwise current seen from $+x$, $\vec B$ points along **$+x$ everywhere on the axis**, and the magnitude is $\mu_0 I R^2/2(x^2+R^2)^{3/2}$, which is even in $x$ and non-zero at $x=0$. This is EM week 5 Exercise 1 options B, C and D.

7. **"The field of a loop far away falls as $1/x^2$."** *Wrong:* $1/x^2$ is the *element* law; the *total* field of a loop far away falls as $1/x^3$ on the axis (EM week 5 Exercise 1, option F, which the official solution rejects).

8. **"The Hall voltage's sign tells you the sign of the carrier charge."** *Wrong:* electrons and holes are pushed to the **same** edge (both $q$ and $v_d$ change sign). *Correct:* the sign of $V_H$ identifies the carrier **type** — negative $V_H$ in the geometry of note 10 Exercise D means holes.

9. **"The Hall voltage depends on the width of the ribbon."** *Wrong:* the width $w$ cancels between $E_H = V_H/w$ and $v_d = I/(newt)$. *Correct:* $V_H = IB/(n|q|t)$ depends only on the **thickness along $\vec B$**, the current, the field and the carrier density.

10. **"The sign of the Hall voltage tells you which way the field points."** *Wrong:* the sign of $V_H$ depends on the *relative* orientation of $\vec I$, $\vec B$ and the measurement terminals. *Correct:* reverse $\vec B$ or reverse $\vec I$ and the sign flips; fix a convention (current along $+x$, $\vec B$ out of the page) before interpreting.

11. **"The magnetic field does no work, so it cannot change the energy of anything."** *Wrong:* the field does no work on a *point charge* moving along its path, but it does exert a torque on a current loop. *Correct:* the loop's potential energy is $U = -\vec\mu\cdot\vec B$, and turning a loop from parallel to antiparallel costs $2\mu B$ — the EM week 5 Exercise 5 answer, $1.97\,\mathrm{nJ}$.

12. **"A solenoid's field outside is zero because the wire stops there."** *Wrong:* it is zero because the near and far halves of the winding contribute almost equal and opposite fields. *Correct:* the field lines of a long solenoid close outside it exactly as for a bar magnet, and the ideal-solenoid result requires $L \gg 2R$.

13. **"More turns always means more current, so more turns means a proportionally stronger field."** *Wrong:* the solenoid field is $B = \mu_0 (N/L) I$ — it is turns **per unit length** that matter. *Correct:* doubling $N$ at fixed $L$ doubles $B$; doubling $N$ and $L$ together changes nothing. Weekly set Opg. 28.45 makes this concrete: the same $91.4\,\mathrm{T}$ needs $9.14\times10^6\,\mathrm{A}$ in a bare wire but only $582\,\mathrm{A}$ in the solenoid.

14. **"When finding where an ion lands in a mass spectrometer, use the radius $r$."** *Wrong:* the ion travels a **half circle**, so it lands a distance $2r$ from the slit. *Correct:* the landing distance is $2r$, and the separation of two mass lines is $2\Delta r = 2\Delta m\,v/(eB_0)$ (note 10, Exercise C). The note lists this as its first typical mistake.

15. **"A cyclotron must reverse its voltage more and more often as the particle speeds up."** *Wrong:* the period $T = 2\pi m/(|q|B)$ is independent of speed (non-relativistically). *Correct:* the oscillator runs at a **fixed** frequency $f = |q|B/(2\pi m)$; relativistic mass increase is the only reason the real machine needs a different field at the edge.

16. **"Applying Biot–Savart means integrating a cross product."** *Wrong:* the course explicitly advises against it (Lecture 10, slide 20). *Correct:* find the **direction** by the right-hand rule first, then integrate the **magnitude** $\int \mu_0 I\sin\theta\,\mathrm dl/(4\pi r^2)$, adding magnitudes because all contributions point the same way in the symmetric geometries the course examines.

17. **"The magnetic field of a wire depends on the material of the wire."** *Wrong:* for a given current, the field is fixed by geometry and $\mu_0$. *Correct:* the material affects the *current* (through the resistance), not the field of a given current.

18. **"A long wire's field at distance $r$ is the same whether the wire carries the current out of or into the page near $P$."** *Wrong:* the *magnitude* is the same, the *direction* is opposite. *Correct:* the direction is set by the right-hand grip; in MCQ papers this is often the only difference between two otherwise identical options.

---

## 7. Calculator specifications

Five calculators, built with `Phys.calculator(spec)` (see `CONVENTIONS.md` §6). Every one follows the shared contract: validation lives **inside** `solve()`, the first numeric field is a quantity whose negative value is physically impossible (the headless harness probes it with `-123456789`), the result carries its unit, the steps include a verification line, and `warning` is used when an approximation has a stated validity limit.

### 7.1 `biot-savart-element` — Contribution of a current element

- **Title.** Biot–Savart: field of one current element
- **Governing equation.** $\mathrm dB = \dfrac{\mu_0}{4\pi}\dfrac{I\,\mathrm dl\,\sin\theta}{r^2}$, with $\mathrm d\vec B \parallel \mathrm d\vec l\times\hat r$
- **Unknown solved for.** the magnitude $\mathrm dB$ (and the direction class: into / out of the plane)
- **Input fields.**

  | key | label | unit | default | step | allowed range |
  |---|---|---|---|---|---|
  | `distance` | Distance from element to field point $r$ | m | 0.080 | 0.001 | $1\times10^{-4}$ … $10^{3}$ |
  | `current` | Current $I$ | A | 12.0 | 0.1 | $-10^{4}$ … $10^{4}$ (sign = direction) |
  | `dlength` | Element length $\mathrm dl$ | m | 0.0015 | 0.0001 | $1\times10^{-5}$ … $10$ |
  | `theta` | Angle between current and line to point $\theta$ | deg | 21.3 | 0.1 | $0$ … $180$ |

  Literal spec: `[{key:"distance",label:"Distance r",unit:"m",value:0.080,step:0.001,min:1e-4,max:1e3},{key:"current",label:"Current I",unit:"A",value:12.0,step:0.1,min:-1e4,max:1e4},{key:"dlength",label:"Element length dl",unit:"m",value:0.0015,step:0.0001,min:1e-5,max:10},{key:"theta",label:"Angle theta",unit:"deg",value:21.3,step:0.1,min:0,max:180}]`
- **Validation rules (returned as `{error: "..."}`).**
  - `!isFinite(v.distance) || v.distance <= 0` → `"Distance from the element must be a positive number."`
  - `!isFinite(v.dlength) || v.dlength <= 0` → `"Element length must be a positive number."`
  - `!isFinite(v.current)` → `"Current must be a finite number."`
  - `!isFinite(v.theta) || v.theta < 0 || v.theta > 180` → `"The angle theta must lie between 0 and 180 degrees."`
  - Out-of-range warning (not an error): if `dlength > 0.1 * distance` → `warning: "The element is no longer short compared with r; a single-element answer is not valid here."`
- **Solve algorithm.** Convert $\theta$ to radians; evaluate $\sin\theta$; return $\mathrm dB = (\mu_0/4\pi)\,I\,\mathrm dl\,\sin\theta/r^2$ with $\mu_0 = 4\pi\times10^{-7}\,\mathrm{T\,m/A}$. Direction: with the element along $+x$ and the field point in the plane, the sign of the cross product sets "into the page"/"out of the page"; the step text states the right-hand-rule procedure rather than assuming a figure.
- **Intermediate steps displayed.**
  1. `$\sin\theta = \sin(21.3^\circ) = 0.363$`
  2. `$\mathrm dB = (1.0\times10^{-7})\frac{(12.0)(0.0015)(0.363)}{(0.080)^2}$` (the current is entered as a magnitude; a negative $I$ reverses the direction, not the size)
  3. `$\mathrm dB = 1.02\times10^{-7}\ \mathrm{T}$` (magnitude)
  4. *Direction:* "$\mathrm d\vec l\times\hat r$ points into the page (right-hand rule)."
  5. *Verification:* "$\mathrm dB$ scales as $1/r^2$: doubling $r$ quarters the result." — plus the actual ratio when $r$ is doubled internally.
- **Explanation of method (`method`).** "Biot–Savart gives the field contributed by one short piece of wire. The element acts as a point source at distance $r$; the angle $\theta$ is measured between the current direction and the line from the element to the field point, so the projection factor is $\sin\theta$, not $\cos\theta$."
- **Worked test case.** `distance = 0.080`, `current = 12.0`, `dlength = 0.0015`, `theta = 21.3°` ($\sin\theta = 2.90/8.00$) → **$\mathrm dB = 1.02\times10^{-7}\,\mathrm{T}$**, matching the official weekly-problem-set sheet (2026-11-11, Exercise 28.12).

### 7.2 `long-straight-wire-field` — Field of a long straight wire

- **Title.** Field of a long straight wire
- **Governing equation.** $B = \dfrac{\mu_0 I}{2\pi r}\cdot\dfrac{L}{\sqrt{L^2+r^2}}\;\xrightarrow{\,L\gg r\,}\; B = \dfrac{\mu_0 I}{2\pi r}$
- **Unknown solved for.** $B$ at a perpendicular distance $r$; a separate mode solves for $I$ from a given $B$.
- **Input fields.**

  | key | label | unit | default | step | allowed range |
  |---|---|---|---|---|---|
  | `distance` | Perpendicular distance $r$ | m | 0.010 | 0.001 | $1\times10^{-5}$ … $10^{3}$ |
  | `current` | Current $I$ | A | 2.0 | 0.1 | $-10^{5}$ … $10^{5}$ |
  | `wireLength` | Finite wire length $L$ (each side) | m | 1000 | 10 | $0$ (∞) … $10^{6}$ |
  | `mode` | Solve for | — | `B` | — | `B` or `I` (select) |

  Literal spec: `[{key:"distance",label:"Distance r",unit:"m",value:0.010,step:0.001,min:1e-5,max:1e3},{key:"current",label:"Current I",unit:"A",value:2.0,step:0.1,min:-1e5,max:1e5},{key:"wireLength",label:"Half-length L (0 = infinite)",unit:"m",value:1000,step:10,min:0,max:1e6},{key:"mode",label:"Solve for",unit:"",value:"B",type:"select",options:["B","I"]}]`
- **Validation rules.**
  - `!isFinite(v.distance) || v.distance <= 0` → `"Distance from the wire must be a positive number."`
  - `!isFinite(v.current)` → `"Current must be a finite number."`
  - `!isFinite(v.wireLength) || v.wireLength < 0` → `"Wire length must be zero (infinite wire) or positive."`
  - In `mode === "I"`: `!isFinite(v.targetB) || v.targetB <= 0` → `"A target field must be a positive number when solving for the current."`
- **Solve algorithm.** `mu0 = 4*Math.PI*1e-7`; factor `f = L/sqrt(L^2+r^2)` with `f = 1` when `L === 0`; `B = mu0*I*f/(2*Math.PI*r)`; for `mode === "I"` invert as `I = 2*Math.PI*r*B/(mu0*f)`. The sign of `current` carries the current direction.
- **Intermediate steps displayed.**
  1. `$\mu_0 I = (1.2566\times10^{-6})(2.0) = 2.51\times10^{-6}\ \mathrm{T\,m}$`
  2. `$\frac{L}{\sqrt{L^2+r^2}} = \frac{1000}{\sqrt{1000^2+0.010^2}} = 1.000$` (and "$\approx 1$ since $L \gg r$")
  3. `$B = \frac{2.51\times10^{-6}}{2\pi(0.010)} = 4.0\times10^{-5}\ \mathrm{T} = 40\ \mu\mathrm{T}$`
  4. *Verification:* "Halving $r$ doubles $B$ (the $1/r$ law)." — computed internally and displayed.
  5. *Check against the Earth's field:* "The Earth's field is $\approx 50\ \mu\mathrm{T}$, so this wire's field is comparable to it." (only when $B$ falls in $1\ \mu\mathrm{T}$–$1\ \mathrm{mT}$)
- **Explanation of method.** "A long straight wire gives a field that circles the wire and falls as $1/r$ — the same $1/r$ law as the electric field of a long charged line, and *not* $1/r^2$. Use the finite-length factor when the wire is not long compared with $r$; at $L = 3r$ the factor is 0.95, i.e. 95 % of the infinite-wire value."
- **Worked test case.** `distance = 0.010`, `current = 2.0`, `wireLength = 1000` → **$B = 4.0\times10^{-5}\,\mathrm{T} = 40\,\mu\mathrm{T}$**, the value printed in note 10 (§10.6). A second test with `mode = "I"`, `distance = 0.020`, `targetB = 91.4` → **$I = 9.14\times10^{6}\,\mathrm{A}$**, matching the 2026-11-18 weekly problem set, Opg. 28.45(a).

### 7.3 `parallel-wires-force` — Force between two parallel currents

- **Title.** Force between two parallel currents
- **Governing equation.** $\dfrac{F}{\ell} = \dfrac{\mu_0 I_1 I_2}{2\pi r}$
- **Unknown solved for.** the force per unit length (N/m), with the sense (attract / repel) and the equivalent total force over a chosen length.
- **Input fields.**

  | key | label | unit | default | step | allowed range |
  |---|---|---|---|---|---|
  | `separation` | Distance between the wires $r$ | m | 0.0040 | 0.0001 | $1\times10^{-5}$ … $10^{2}$ |
  | `current1` | Current in wire 1 $I_1$ | A | 2.0 | 0.1 | $-10^{4}$ … $10^{4}$ |
  | `current2` | Current in wire 2 $I_2$ | A | -2.0 | 0.1 | $-10^{4}$ … $10^{4}$ |
  | `length` | Length of wire to include $\ell$ | m | 1.00 | 0.1 | $10^{-3}$ … $10^{4}$ |

  Literal spec: `[{key:"separation",label:"Separation r",unit:"m",value:0.0040,step:0.0001,min:1e-5,max:100},{key:"current1",label:"Current I1",unit:"A",value:2.0,step:0.1,min:-1e4,max:1e4},{key:"current2",label:"Current I2",unit:"A",value:-2.0,step:0.1,min:-1e4,max:1e4},{key:"length",label:"Length l",unit:"m",value:1.00,step:0.1,min:1e-3,max:1e4}]`
- **Validation rules.**
  - `!isFinite(v.separation) || v.separation <= 0` → `"The separation between the wires must be a positive number."`
  - `!isFinite(v.current1) || !isFinite(v.current2)` → `"Both currents must be finite numbers."`
  - `!isFinite(v.length) || v.length <= 0` → `"The wire length must be a positive number."`
  - If `|current1| * |current2| < 1e-6` → `warning: "With one current this small the magnetic force is negligible."`
- **Solve algorithm.** `f = mu0*I1*I2/(2*Math.PI*r)`; **the sign of $I_1I_2$ is the sign of the interaction**: same sign → attraction (product positive), opposite sign → repulsion (product negative). Display $F/\ell = |f|$ and $F = |f|\,\ell$, plus the direction word.
- **Intermediate steps displayed.**
  1. `$\mu_0 I_1 I_2 = (1.2566\times10^{-6})(2.0)(-2.0) = -5.03\times10^{-6}\ \mathrm{N}$` — the signed product; its *magnitude* $5.03\times10^{-6}\ \mathrm{N}$ enters the force, and the sign of $I_1I_2$ decides attraction vs. repulsion.
  2. `$\frac{F}{\ell} = \frac{\left|-5.03\times10^{-6}\right|}{2\pi(0.0040)} = 2.0\times10^{-4}\ \mathrm{N/m}$` (the magnitude)
  3. `$F = (2.0\times10^{-4})(1.00) = 2.0\times10^{-4}\ \mathrm{N}$ over 1.00 m`
  4. *"Sense: the currents are antiparallel, so the wires **repel**."* (or attract)
  5. *Verification:* "$\dfrac{F}{\ell}$ is proportional to $I_1I_2$: at $I_1 = I_2 = 1000\ \mathrm{A}$ the value is $2.5\times10^{5}$ times larger." and "Pre-2019 definition check: with $I_1=I_2=1\ \mathrm{A}$ and $r = 1\ \mathrm{m}$ this gives $2.0\times10^{-7}\ \mathrm{N/m}$, the value that used to define the ampere."
- **Explanation of method.** "Two parallel currents in the same direction attract; opposite directions repel. The force per unit length is independent of the wire material and of the wire's own length, provided the wires are long compared with their separation."
- **Worked test case.** `separation = 0.0040`, `current1 = 2.0`, `current2 = -2.0`, `length = 1.00` → **$F/\ell = 2.0\times10^{-4}\,\mathrm{N/m}$, repulsive**, the value printed in note 10 (Example 6). With `current1 = current2 = 1000` → **$F/\ell = 50\,\mathrm{N/m}$**, the short-circuit value in the same example.

### 7.4 `current-loop-axis-field` — Field on the axis of a circular loop

- **Title.** Field on the axis of a current loop
- **Governing equation.** $B(y) = \dfrac{\mu_0 I R^2}{2(R^2+y^2)^{3/2}}$, with $B(0) = \dfrac{\mu_0 I}{2R}$ and $B(y\gg R) \to \dfrac{\mu_0 I R^2}{2y^3}$
- **Unknown solved for.** $B$ on the axis at a chosen distance $y$; the same calculator can invert for $I$.
- **Input fields.**

  | key | label | unit | default | step | allowed range |
  |---|---|---|---|---|---|
  | `radius` | Loop radius $R$ | m | 0.0200 | 0.0005 | $1\times10^{-4}$ … $10^{2}$ |
  | `current` | Current $I$ | A | 1.00 | 0.01 | $-10^{4}$ … $10^{4}$ |
  | `axisPos` | Distance along the axis $y$ | m | 0.000 | 0.001 | $-10^{3}$ … $10^{3}$ |
  | `turns` | Number of turns $N$ | — | 1 | 1 | $1$ … $10^{4}$ |
  | `mode` | Solve for | — | `B` | — | `B` or `I` |

  Literal spec: `[{key:"radius",label:"Loop radius R",unit:"m",value:0.0200,step:0.0005,min:1e-4,max:100},{key:"current",label:"Current I",unit:"A",value:1.00,step:0.01,min:-1e4,max:1e4},{key:"axisPos",label:"Axis position y",unit:"m",value:0.000,step:0.001,min:-1000,max:1000},{key:"turns",label:"Turns N",unit:"",value:1,step:1,min:1,max:1e4},{key:"mode",label:"Solve for",unit:"",value:"B",type:"select",options:["B","I"]}]`
- **Validation rules.**
  - `!isFinite(v.radius) || v.radius <= 0` → `"The loop radius must be a positive number."`
  - `!isFinite(v.current)` → `"Current must be a finite number."`
  - `!isFinite(v.axisPos)` → `"The axis position must be a finite number."`
  - `!Number.isInteger(v.turns) || v.turns < 1` → `"The number of turns must be a positive whole number."`
  - In `mode === "I"`: `!isFinite(v.targetB) || v.targetB <= 0` → `"A target field must be a positive number when solving for the current."`
- **Solve algorithm.** `denom = 2*Math.pow(radius^2 + axisPos^2, 1.5)`; `B = N*mu0*current*radius^2/denom`; the sign of `axisPos` does **not** flip the field — state explicitly that the field direction is set by the current sense, and use `|axisPos|` in the magnitude. In `mode === "I"`: `I = B*denom/(N*mu0*radius^2)`.
- **Intermediate steps displayed.**
  1. `$R^2+y^2 = (0.0200)^2 + 0 = 4.00\times10^{-4}\ \mathrm{m^2}$`
  2. `$B = \frac{(1.2566\times10^{-6})(1.00)(0.0200)^2}{2(4.00\times10^{-4})^{3/2}} = 1.257\times10^{-4}\ \mathrm{T}$`
  3. *"Centre value check: $B(0) = \mu_0 I/2R = 3.14\times10^{-5}\ \mathrm{T}$."*
  4. *"Far-field check:* for $|y| \gg R$ the expression tends to $\mu_0 I R^2/2y^3$, the point-dipole field." — with the numerical ratio $\left(B(y)/B_{\text{dip}}(y)\right)$ displayed.
  5. *Verification:* "The field is even in $y$: $B(+y) = B(-y)$."
- **Explanation of method.** "The field on the axis of a circular loop is the textbook's Eq. (12.15). It is *not* the field of a straight wire ($1/r$) and it does *not* reverse direction when the observation point moves to the other side of the loop; the axial component falls as $1/y^3$ far away."
- **Worked test case.** `radius = 0.0200`, `current = 1.00`, `axisPos = 0` → **$B = 1.257\times10^{-4}\,\mathrm{T} = \mu_0 I/2R$**. In `mode = "I"`, `radius = 0.42`, `turns = 100`, `targetB = 91.4` → **$I = 6.11\times10^{5}\,\mathrm{A}$**, matching the 2026-11-18 weekly problem set, Opg. 28.45(b).

### 7.5 `hall-potential` — Hall potential from a current-carrying slab

- **Title.** Hall potential of a current-carrying slab
- **Governing equation.** $V_H = \dfrac{IB}{n|q|t}$, with $n = \dfrac{IB}{|q|\,t\,|V_H|}$ and $B = \dfrac{n|q|t\,V_H}{I}$
- **Unknown solved for.** the Hall voltage $V_H$ (mode `VH`), the carrier density $n$ (mode `n`), or the field $B$ (mode `B`).
- **Input fields.**

  | key | label | unit | default | step | allowed range |
  |---|---|---|---|---|---|
  | `current` | Current $I$ | A | 0.0100 | 0.0005 | $1\times10^{-6}$ … $10^{3}$ |
  | `field` | Magnetic field $B$ (perpendicular) | T | 0.040 | 0.001 | $0$ … $10^{3}$ |
  | `density` | Carrier density $n$ | m⁻³ | 1.0e22 | 1e21 | $1\times10^{20}$ … $10^{30}$ |
  | `thickness` | Slab thickness along $B$, $t$ | m | 2.0e-6 | 1e-7 | $1\times10^{-8}$ … $10^{-1}$ |
  | `charge` | Elementary charge $e$ | C | 1.602e-19 | 0.001e-19 | $1\times10^{-20}$ … $10^{-15}$ |
  | `mode` | Solve for | — | `VH` | — | `VH`, `n`, `B` |

  Literal spec: `[{key:"current",label:"Current I",unit:"A",value:0.0100,step:0.0005,min:1e-6,max:1e3},{key:"field",label:"Field B",unit:"T",value:0.040,step:0.001,min:0,max:1e3},{key:"density",label:"Carrier density n",unit:"m^-3",value:1.0e22,step:1e21,min:1e20,max:1e30},{key:"thickness",label:"Thickness t",unit:"m",value:2.0e-6,step:1e-7,min:1e-8,max:0.1},{key:"charge",label:"Elementary charge e",unit:"C",value:1.602e-19,step:0.001e-19,min:1e-20,max:1e-15},{key:"mode",label:"Solve for",unit:"",value:"VH",type:"select",options:["VH","n","B"]}]`
- **Validation rules.**
  - `!isFinite(v.current) || v.current <= 0` → `"The current must be a positive number."`
  - `!isFinite(v.thickness) || v.thickness <= 0` → `"The slab thickness must be a positive number."`
  - `!isFinite(v.density) || v.density <= 0` → `"The carrier density must be a positive number."`
  - `!isFinite(v.field) || v.field < 0` → `"The field magnitude cannot be negative."`
  - `!isFinite(v.charge) || v.charge <= 0` → `"The charge magnitude must be a positive number."`
  - In `mode === "B"`: the current and the thickness are still needed; a zero field is allowed and yields $B = 0$.
- **Solve algorithm.** `VH = current*field/(density*charge*thickness)`; `n = current*field/(charge*thickness*|VH|)`; `B = density*charge*thickness*|VH|/current`. All results are magnitudes; the sign of the measured voltage carries the carrier type and is reported as a separate remark (a negative $V_H$ in the standard geometry means **holes**).
- **Intermediate steps displayed.**
  1. `$n e t = (1.0\times10^{22})(1.602\times10^{-19})(2.0\times10^{-6}) = 3.204\times10^{-3}\ \mathrm{C/m^2}$`
  2. `$V_H = \frac{(0.0100)(0.040)}{3.204\times10^{-3}} = 1.25\times10^{-2}\ \mathrm{V} = 12.5\ \mathrm{mV}$`
  3. *"The voltage is independent of the width of the slab."*
  4. *"In the Earth's field ($50\ \mu\mathrm{T}$) the same slab would give $V_H = 16\ \mu\mathrm{V}$."*
  5. *Verification:* "Halving the thickness doubles $V_H$." — computed internally.
- **Explanation of method.** "The Hall voltage is the balance between the magnetic force on the moving carriers and the electrostatic force from the accumulated charge: $qE_H = qv_dB$. The carriers' drift velocity follows from $I = n|q|v_d A$, and $E_H = V_H/w$, so the width cancels and only the thickness along $\vec B$ survives."
- **Worked test case.** `current = 0.0100`, `field = 0.040`, `density = 1.0e22`, `thickness = 2.0e-6` → **$V_H = 12.5\,\mathrm{mV}$** (note 10, Example 3), and $16\ \mu\mathrm{V}$ in the Earth's field. In `mode = "n"` with `current = 78`, `field = 2.29`, `thickness = 0.23e-3`, `VH = 131e-6` → **$n = 3.7\times10^{28}\,\mathrm{m^{-3}}$**, matching the official weekly-problem-set sheet (2026-11-11, Exercise 27.46).

### 7.6 Shared calculator rules

- No calculator returns a stored answer; every number is computed from the entered values.
- `result` is plain text via `Phys.num(x, "unit", digits)`; `steps` entries are HTML fragments and may carry inline `$...$` math.
- Each calculator exposes exactly one `Phys.calculator` node appended to the page's calculator slot; the page script binds Enter in the inputs to re-solve.
- Where a formula has a validity limit (long-wire vs finite wire; point-element vs extended element; ideal solenoid vs real coil), the limit is stated in a `warning` and repeated in the `method` text.
- Every calculator's `steps` end with a **verification** line: a limiting case, a scaling law, or an independent-formula cross-check.

---

## 8. Simulation specifications

Three simulations, each built on `Phys.canvasStage(canvas, opts)` (see `CONVENTIONS.md` §7) and each comparing a **numerically integrated** result against the **analytic** formula from §3. Numeric and analytic results are shown together, never one alone.

### 8.1 `biot-savart-numerical-integration` — Where does the field of a wire come from?

- **Purpose.** Show that the field of a long straight wire is the *sum* of the contributions of its elements, that each element contributes as $1/r^2$, that the total comes out as $1/r$, and that a wire of finite length captures only part of the infinite-wire value.
- **Governing equations.**
  $$B_{\text{num}} = \frac{\mu_0}{4\pi}\sum_k \frac{I\,\Delta l\,\sin\theta_k}{r_k^2},\qquad B_{\text{analytic}} = \frac{\mu_0 I}{2\pi r}\cdot\frac{L}{\sqrt{L^2+r^2}}$$
  with $r_k^2 = x_k^2+r^2$ and $\sin\theta_k = r/\sqrt{x_k^2+r^2}$ for a wire along the $x$-axis.
- **Model assumptions.** (i) The wire is straight, thin and infinitely thin, so that no self-field is counted; (ii) the observation point lies in the perpendicular bisector plane, so every element's contribution is parallel and the magnitudes may simply be added; (iii) the medium is vacuum ($\mu_0$, no material); (iv) the wire carries a steady current (no displacement current, no retardation).
- **Adjustable parameters (with ranges).**

  | parameter | symbol | range | default |
  |---|---|---|---|
  | Current | $I$ | 0.1 … 50 A | 2.0 A |
  | Observation distance | $r$ | 1 mm … 1 m | 20 mm |
  | Half-length of wire | $L$ | $0.1r$ … $20r$ | $10r$ (effectively infinite) |
  | Number of elements | $N$ | 20 … 4000 | 800 |
  | Show field-line ring | — | on / off | on |

- **Canvas contents.** (i) The wire drawn as a horizontal segment with the observation point $P$ a distance $r$ above its centre; (ii) one **drawn ray** from each element to $P$, drawn with a thickness proportional to that element's contribution, exactly as in the note's figure 10.9; (iii) a red bracket marking the sub-segment that supplies 90 % of the field; (iv) arrows for the individual $\mathrm d\vec B$ contributions, all pointing the same way (out of the page), with the total $\vec B$ drawn thicker; (v) a compass needle glyph that rotates to align with the total field, with the deflection angle from north read out.
- **Graphs.** (i) $B$ versus $r$ on log–log axes (slope $-1$), with the analytic $1/r$ line overlaid; (ii) $B$ versus $x$ (the element's own contribution), peaking at $x=0$ and falling as $1/x^2$; (iii) the running cumulative sum of contributions along the wire against $x$, showing the fraction of the total reached at $x = 3r$.
- **Analytic comparison.** Overlaid on every graph: $B_{\text{analytic}} = \mu_0 I/(2\pi r)$ (dashed) against $B_{\text{num}}$ (solid). A read-out shows the relative error $|B_{\text{num}}-B_{\text{analytic}}|/B_{\text{analytic}}$, which must fall below $10^{-3}$ at the default $N = 800$; the read-out also reports the finite-length factor $L/\sqrt{L^2+r^2}$ and the fraction of the infinite-wire value retained.
- **Interpretation text (on-canvas).** "Each element contributes as $1/r^2$, but there are twice as many contributing elements when you double $r$, so the total falls as $1/r$. If the wire stops at $L = 3r$, 95 % of the infinite-wire field is already there — the rest of the wire barely matters."
- **Exercises illustrated.** Note 10 Example 5 (single element) and the 2026-11-11 weekly problem set Exercise 28.12; note 10's $3r \to 95\,\%$ statement; the lecture's $1/r$ scaling argument (§4.8).

### 8.2 `parallel-wires-cable-field` — Attraction, repulsion and the cable that cancels itself

- **Purpose.** Make the field of two parallel wires tangible: show the attraction of co-directed currents and the repulsion of counter-directed ones, show how the two fields superpose into a distorted pattern, and show how a *cable* (current out in one conductor, back in the other) cancels itself at large distance.
- **Governing equations.**
  $$\vec B_i(\vec r) = \frac{\mu_0 I_i}{2\pi\,|\vec r - \vec r_i|^3}\,\hat z_i \times (\vec r - \vec r_i),\qquad \vec B = \vec B_1 + \vec B_2$$
  $$B_{\text{far}} = \frac{\mu_0 I s}{2\pi r^2}\ \ (\text{net current } I \text{ out, } -I \text{ back, separation } s)$$
- **Model assumptions.** (i) Infinite straight wires, steady currents; (ii) vacuum; (iii) the compass needle is treated as a small dipole that aligns with the **local** field and can only rotate in the horizontal plane; (iv) the Earth's field (default 17 µT horizontal, 50 µT total) may be switched on or off; (v) the wires are not deformed by the magnetic force.
- **Adjustable parameters (with ranges).**

  | parameter | symbol | range | default |
  |---|---|---|---|
  | Current in wire 1 | $I_1$ | 0 … 200 A | 20 A |
  | Current in wire 2 | $I_2$ | 0 … 200 A | 20 A |
  | Wire separation | $s$ | 1 mm … 1 m | 20 mm |
  | Observation distance | $r$ | $s/10$ … $100s$ | $5s$ |
  | Earth's horizontal field | $B_\oplus$ | 0 … $100\ \mu$T | 17 µT |
  | Mode | — | co-directed / counter-directed | co-directed |

- **Canvas contents.** (i) The two wires drawn as circles in cross-section with their currents as in/out arrows; (ii) a **field-line map** computed by tracing streamlines of $\vec B$ in the plane, drawn with a colour and line density that encode $|B|$ (log scale); (iii) the resulting force arrow on each wire — attraction or repulsion — with its magnitude in N/m; (iv) a compass glyph dragged around the plane, its needle aligning with $\vec B + \vec B_\oplus$ and the deflection angle from north displayed; (v) in counter-directed mode, a small annotation showing the "pinch" that squeezes the conductors together.
- **Graphs.** (i) $|B|$ along the line joining the wires (the field is zero at the midpoint for co-directed currents and maximal for counter-directed ones — the two cases must look like mirror images); (ii) $\log|B|$ versus $\log r$ far from the pair, which is a $1/r^2$ line for the cable (net current zero) and a $1/r$ line for a single wire; (iii) the compass deflection angle versus distance, crossing $45°$ at a definite distance.
- **Analytic comparison.** Overlaid: the single-wire $\mu_0 I/(2\pi r)$ curve, the exact two-wire sum, and the far-field approximation $\mu_0 I s/(2\pi r^2)$; the read-out prints the ratio of the exact far-field value to the approximation, which must approach 1 for $r \gg s$.
- **Interpretation text.** "Two currents in the same direction attract; opposite directions repel. A lamp cable carries current out in one conductor and back in the other, so far away the two fields cancel and the cable looks like a single current of $I_2 - I_1 = 0$. Right next to the cable the fields do **not** cancel — which is why a compass moves 67° when it is 1 cm from a 2 A wire."
- **Exercises illustrated.** Note 10 Examples 4 and 6; note 10 Exercise F (cable at 1 m: 1.6 nT vs 400 nT); note 10's cable figure with $B_1 = 133\ \mu$T, $B_2 = 80\ \mu$T, $B = 107\ \mu$T; the December 2025 exam Q20 (four wires, zero field at the centre).

### 8.3 `loop-and-solenoid-axis-field` — The loop, the coil and the point dipole

- **Purpose.** Show that the field on the axis of a circular loop is not the field of a straight wire, that the field falls as $1/y^3$ far away, that stacking turns into a solenoid multiplies the field by the number of turns, and that a solenoid's field is uniform inside and negligible outside.
- **Governing equations.**
  $$B_{\text{num}} = \frac{\mu_0}{4\pi}\oint \frac{I\,\mathrm d\vec l\times\hat r}{r^2},\qquad B_{\text{loop}}(y) = \frac{\mu_0 I R^2}{2(R^2+y^2)^{3/2}}$$
  $$B_{\text{dipole}}(y) = \frac{\mu_0 I R^2}{2y^3},\qquad B_{\text{solenoid}} = \mu_0 n I$$
- **Model assumptions.** (i) Perfectly circular turns of negligible wire thickness; (ii) a **long** solenoid ($L \gg 2R$) in the solenoid mode, so end effects are ignored; (iii) vacuum; (iv) the turns are evenly spaced and carry the same current; (v) no magnetic materials in the field region.
- **Adjustable parameters (with ranges).**

  | parameter | symbol | range | default |
  |---|---|---|---|
  | Loop radius | $R$ | 1 mm … 1 m | 50 mm |
  | Current | $I$ | 0.01 … 100 A | 5 A |
  | Number of turns (coil) | $N$ | 1 … 500 | 1 |
  | Observation distance on the axis | $y$ | $0$ … $20R$ | $5R$ |
  | Solenoid length | $L$ | $R$ … $50R$ | $20R$ |
  | Turns per unit length | $n$ | 1 … 5000 m⁻¹ | 500 m⁻¹ |
  | Show dipole limit | — | on / off | on |

- **Canvas contents.** (i) A side view of the loop (or the coil/solenoid) with the axis drawn horizontally and the field arrows along the axis, scaled and labelled with their magnitude; (ii) field lines of the loop in the plane of the page, seeded on the loop, showing the bar-magnet-like pattern with a north and a south side; (iii) in solenoid mode, the turn cross-sections drawn with the current directions and the interior field arrows drawn in a uniform block; (iv) a movable probe on the axis whose local field is read out in tesla and compared with the analytic value.
- **Graphs.** (i) $B(y)$ on the axis for the numerical Biot–Savart integral, the analytic loop formula and the dipole approximation, all on log–log axes so that the $1/y^3$ slope is visible; (ii) $B$ versus $y$ for a coil of $N = 1, 10, 100$ turns, showing that the curves scale by $N$; (iii) the solenoid's on-axis field versus $y$ showing the flat interior region and the end fringes.
- **Analytic comparison.** Read-outs print $B_{\text{num}}(y)$, $B_{\text{loop}}(y)$, $B_{\text{dipole}}(y)$ and the relative deviation of the numeric integral from the analytic loop formula (must be below $10^{-3}$ at default settings); for $y \gg R$ the ratio $B_{\text{loop}}/B_{\text{dipole}}$ is displayed, converging to 1.
- **Interpretation text.** "A loop is a magnet: its field lines leave one side and enter the other, exactly as for a bar magnet, and far away it behaves like a point dipole with $1/y^3$. The field on the axis does **not** change sign when the probe passes through the loop — it points the same way on both sides. Adding turns multiplies the field; a long solenoid makes $\mu_0 n I$, which is why coils, not wires, make strong fields."
- **Exercises illustrated.** EM week 5 Exercise 1 (options A–F, official answer A and E); the 2026-11-18 weekly problem set Opg. 28.45(b) and (c); EM week 5 Exercise 5 (rotating the inner loop by 180°, $W = 1.97$ nJ); note 10's "a coil of wire is a magnet" argument.

### 8.4 Shared simulation rules

- Every simulation draws its own axes with units, carries a legend, and shows live numbers in a `.sim-readout` element.
- Numeric integration is carried out with a fixed-timestep / fixed-mesh accumulator and the number of panels (or the integration step) is displayed, so the convergence is visible and reproducible.
- Where an analytic expression exists, both curves are drawn; the analytic one is dashed and the numeric one solid, and the read-out states the relative error.
- Parameters are sliders or number inputs with the ranges listed above; changing a parameter re-draws without reloading the page.
- The three simulations correspond to the three calculable "stories" of the topic: Biot–Savart → $1/r$; superposition → attraction, repulsion and cancellation; the loop/coil → dipole behaviour.

---

## 9. Exercise index

### 9.1 Index table

| id | one-line description | concept | required equations | method | official answer | source file |
|---|---|---|---|---|---|---|
| EMW5-EX1 | Which statements about $\vec B$ on the axis of a circular loop are correct (options A–H)? | 2.5 Current loop | $B_x = \mu_0 I R^2/2(x^2+R^2)^{3/2}$ | Right-hand rule for direction; evaluate $B(0)$ and the far-field limit | **A and E** are correct (B, C, D, F, G wrong) | `Exercises_and_Solutions_Exercises_EM_week5_pdf.txt` + `..._solutions_pdf.txt` |
| EMW5-EX2 | Energy difference between two orientations of a proton dipole in a long coil | 2.6 Solenoid / 2.5 dipole | $B=\mu_0 nI$; $E=-\vec\mu\cdot\vec B$ | Compute $B$, then $E_A-E_B = 2\mu_p B$ | **A)** $E_A-E_B = 2.13\times10^{-28}$ J | same |
| EMW5-EX3 | Induced current in a circular conductor in a growing field $B(t)=B_0(1-e^{-t/t_0})$ | 2.6 (source field) + induction | $\varepsilon = \mathrm d\Phi/\mathrm dt$; $I=\varepsilon/R_0$ | Faraday + Lenz; $I(t)=\pi a^2B_0 e^{-t/t_0}/(R_0 t_0)$ | Clockwise for increasing $B$; $I(0)=0.628$ A for $a=20.0$ cm, $B_0=0.1$ T, $t_0=2.00$ ms | same |
| EMW5-EX4 | Induced emf and current in a small loop at the centre of a loop carrying $I_0\cos\omega t$ | 2.5 / 2.6 | $\varepsilon=-\mathrm d\Phi/\mathrm dt$; $B=\mu_0 I/2R$ | Two derivatives; then compare $B_i$ with $B_{\text{outer}}$ | $\varepsilon = \pi r^2\mu_0 I_0\omega\sin\omega t/(2R)$; ratio $\pi r\mu_0\omega/R_0 \approx 1.24\times10^{-4}$ | same |
| EMW5-EX5 | Work needed to rotate a small inner loop by 180° inside a big outer loop | 2.5 dipole | $W = 2\mu B$; $B=\mu_0 I_1/2b$; $\mu=\pi a^2 I_2$ | Energy difference between parallel and antiparallel | **F)** $W = 1.97$ nJ | same |
| WPS-20261111-2746 | Carrier density of free electrons from a Hall voltage | 2.7 Hall | $n = IB/(\lvert q\rvert t \lvert V_H\rvert)$ | Rearrange the Hall formula | $n = 3.7\times10^{28}$ electrons/m³ | `opgave-transcripts/20261111__Opgaver_fra_forelsningen-1.md` — **weekly problem set (statement reconstructed)** |
| WPS-20261111-2812 | Field contribution of a short wire element (and of a second, heavier wire) | 2.1 Biot–Savart | $\mathrm dB = \mu_0 I \mathrm dl\sin\theta/(4\pi r^2)$ | Single-element formula, then double the current and add | $\mathrm dB_1 = 1.02\times10^{-7}$ T; total $B = 3.06\times10^{-7}$ T | `.../20261111__Opgaver_fra_forelsningen-2.md` — **weekly problem set (statement reconstructed)** |
| WPS-20261111-2830 | Unknown current in a second wire given the force per unit length | 2.4 Parallel currents | $F/\ell = \mu_0 I_1I_2/(2\pi r)$ | Invert for $I_2$; sign gives the direction | $I_2 = 8.33$ A; the wires **repel**, so opposite directions | `.../20261111__Opgaver_fra_forelsningen-3.md` — **weekly problem set (statement reconstructed)** |
| WPS-20261118-2845 | Given $B=91.4$ T, find $I$ in (a) a long wire, (b) a 100-turn loop, (c) a solenoid | 2.2 / 2.5 / 2.6 | $B=\mu_0 I/2\pi r$; $B=\mu_0 NI/2R$; $B=\mu_0 NI/L$ | Three inversions of the same physics | (a) $9.14\times10^{6}$ A; (b) $6.11\times10^{5}$ A; (c) $582$ A | `.../20261118__Opgaver_fra_forelsningen-1.md` — **weekly problem set (statement reconstructed)** |
| NOTE10-EX1 | Where do chlorine isotopes land in a mass spectrometer? | adjacent (2.7 bridge) | $r = mE/(\lvert q\rvert BB_0)$; landing distance $2r$ | Circular motion + energy | $r_{35} = 0.1813$ m, $r_{37} = 0.1917$ m; separation $2.1$ cm; 75.8 % / 24.2 %; $\bar m = 35.45$ u | `allSlides_noter_10_magnetfeltet_fra_en_stroem_v2_html.txt` |
| NOTE10-EX2 | Cyclotron at Risø: frequency, energy, radius, number of turns | adjacent | $f = \lvert q\rvert B/(2\pi m)$; $K_{\max}=q^2B^2R^2/2m$ | Relate $r = mv/qB$ to $K$ | $f = 27.4$ MHz at 1.8 T; $K = 2.643\times10^{-12}$ J; $R = 0.326$ m; $v = 5.6\times10^{7}$ m/s; $N = 236$ turns; $T = 36.5$ ns; $NT = 8.6\ \mu$s | same |
| NOTE10-EX3 | Hall voltage of a Hall sensor in a brushless motor | 2.7 Hall | $\lvert V_H\rvert = IB/(net)$ | Direct substitution | $12.5$ mV at 40 mT; $16\ \mu$V in the Earth's 50 µT field | same |
| NOTE10-EX4 | Compass deflection next to a 2.0 A wire | 2.2 / 2.6 | $B=\mu_0 I/2\pi r$; compass as a dipole | Vector sum with the Earth's field | $B = 40\ \mu$T at 1.0 cm; needle deflects 67° | same |
| NOTE10-EX5 | Field of a 2.0 mm piece of a 2.0 A wire | 2.1 Biot–Savart | $\mathrm dB = \mu_0 I\mathrm dl\sin\theta/(4\pi r^2)$ | Single element, $\theta = 30°$ | $\mathrm dB = 2.2\times10^{-7}$ T $= 0.22\ \mu$T, into the page | same |
| NOTE10-EX6 | Force between the two conductors of a lamp cable | 2.4 | $F/\ell = \mu_0 I_1I_2/2\pi r$ | Insert values; compare with the weight of 1 m of copper | $F/\ell = 2.0\times10^{-4}$ N/m, **repulsive**; $0.088$ N/m is the weight ($g=9.82$ m/s²); $50$ N/m at 1.0 kA | same |
| NOTE10-EXA | How sharp is the velocity filter? | adjacent | $v=E/B$; transverse acceleration | Uniform transverse acceleration over the plate length | A 5.0 % excess is deflected $2.2$ mm and misses a 2.0 mm slit; ≈2 % passes | same |
| NOTE10-EXB | Deuterons in a cyclotron | adjacent | $f = qB/2\pi m$; $K=q^2B^2R^2/2m$ | As NOTE10-EX2 | $K = 8.3$ MeV; $f = 13.7$ MHz | same |
| NOTE10-EXC | Resolving CO and N₂ in the Rosetta mass spectrometer | adjacent | $2r = 2mv/(\lvert q\rvert B_0)$; $2\Delta r = 2\Delta m\, v/(\lvert q\rvert B_0)$ | Compare the two masses | $\Delta r = 3.87\times10^{-5}$ m; $2\Delta r = 77\ \mu$m; $\Delta m/m = 0.040\ \%$ | same |
| NOTE10-EXD | Doped silicon: carriers, density, drift velocity, Hall field | 2.7 Hall | $\lvert V_H\rvert = IB/(net)$; $v_d = I/(newt)$ | Direction test first, then density | Carriers are **holes** ($V_{\text{top}}-V_{\text{bottom}}=-2.5$ mV); $n = 2.5\times10^{21}$ m⁻³; $v_d = 1.0$ m/s; $E_H = 0.50$ V/m | same |
| NOTE10-EXE | Magnetic field of the auroral electrojet | 2.2 | $B=\mu_0 I/2\pi r$ | Long-wire formula at two distances | 910 nT directly below; 438 nT at $r = 228$ km (211 nT horizontal, 384 nT vertical) | same |
| NOTE10-EXF | Field of a lamp cable at 1 m | 2.3 Superposition | $\vec B = \vec B_1+\vec B_2$ | Near-cancellation of a 2 A out / 2 A back pair | 1.6 nT from the cable vs 400 nT from a single conductor | same |
| TRAIN-2025-Q19 | Net force on a square loop near a long straight wire | 2.4 + 2.2 | $F = ia\,(B_{\text{near}}-B_{\text{far}})$ | Near/far sides differ; the side legs cancel | **D)** $F = 9.45\times10^{-6}$ N, downward | `examTraining_Exam_training_Physics_PF_10062_2025_solutions_pdf.txt` |
| TRAIN-2025-Q20 | A Cl⁻ ion in a 1 T field | adjacent | circular motion | $r = mv/(\lvert q\rvert B)$ | see the paper's solution | `examTraining_Exam_training_Physics_PF_10060_2025_pdf.txt` |
| DEC2024-Q21 | Electron in circular motion (multiple answers) | adjacent | $r = mv/(\lvert q\rvert B)$ | — | **B, F** | `..._202412_Exam_pdf.txt` + `..._202412_Answers_pdf.txt` |
| DEC2024-Q22 | Field at the midpoint between two solenoids | 2.6 | $B=\mu_0 nI$ | Superpose the two solenoid fields | **E** (the direction depends on $I_1/I_2$) | same |
| DEC2024-Q23 | Proton through a velocity selector | adjacent | $v = E/B$ | — | **D** ($B = 0.577$ T) | same |
| DEC2024-Q24 | Current loop on pulleys in a field (equilibrium) | 2.4 / 2.5 | $F = BIL$ | Balance magnetic and gravitational torque | **B** ($I = 2mg/(Bl)$) | same |
| DEC2024-Q25 | Electron spiralling in a varying field | adjacent | $r = mv/(\lvert q\rvert B)$ | — | **D, G** | same |
| DEC2024-Q26 | Induced current at points A, B, C | adjacent | Lenz's law | — | **C, E, G** | same |
| JUN2025-10062-Q23 | Electron travelling parallel to a current-carrying wire | 2.2 + adjacent | $F/\ell = \mu_0 I_1I_2/2\pi r$; $F=qvB$ | — | **D** | `..._202506_Exam_Copy_pdf.txt` + `..._202506_Answers_pdf.txt` |
| JUN2025-10062-Q24 | Conductive ring in a varying field | adjacent | $I = \varepsilon/R$ | — | **B, E, H** | same |
| JUN2025-10062-Q25 | Rectangle falling in an inhomogeneous field | adjacent + 2.4 | $F = ILaB$ | — | **B, D** | same |
| DEC2025-Q20 | Four long wires in a square: find the current in wire 4 so that $\vec B = 0$ at the centre | 2.3 Superposition | $B=\mu_0 I/2\pi r$; vector sum | Two component equations | Options: 1 A / 3 A / 5 A / 8 A, to the right or left; **no answer key in the workspace** (see §12) | `..._10060_Fysik_PG_Physics_PF_20251222_pdf.txt` |
| DEC2025-Q21 | Charged particle through two field regions | adjacent | circular motion | Compare radii | see the paper; no key available | same |
| DEC2025-Q23 | Induced emf in a loop with $B(t) = (0.21\ \mathrm{T})(2+\omega t)$ | adjacent | $\varepsilon = -\mathrm d\Phi/\mathrm dt$ | — | no key available | same |

### 9.2 Worked solution guide — basic

**B1. Field of a long straight wire (WPS-20261118-2845a and NOTE10-EX4).**
Start from Biot–Savart and integrate along the wire (the derivation in §4.1), or use the finished result $B = \mu_0 I/(2\pi r)$ when the wire is long compared with $r$. The two exam-style questions in the course material run in opposite directions. In NOTE10-EX4 the current and the distance are given and the field is wanted: with $I = 2.0$ A and $r = 1.0$ cm the field is $4.0\times10^{-5}$ T, and because the Earth's horizontal field in Denmark is only 17 µT the wire's field dominates, swinging the compass to 67° away from north. In WPS-20261118-2845a the field is given (91.4 T) and the current is wanted, so the same formula is inverted: $I = 2\pi r B/\mu_0$. Write the units on every line and check the answer by substituting it back. Sanity check: the same field needs a factor of a hundred more current in a bare wire than in a 100-turn loop, and a factor of ten thousand more than in the solenoid of part (c) — if your three answers do not show that ordering, one of them is wrong.

**B2. Which statements about the field on the axis of a loop are correct (EMW5-EX1).**
This one is decided in two moves. First the direction: a counterclockwise current seen from $+x$ produces a field along $+x$ at every point of the axis, by the right-hand rule. The field does not flip when $x$ changes sign — that is what makes options B and C wrong. Second the magnitude: use the textbook's on-axis formula $B_x = \mu_0 I R^2/2(x^2+R^2)^{3/2}$. At $x = 0$ this is $\mu_0 I/2R$, which is not zero (D wrong) and falls as $1/R$ (E correct). For $|x| \gg R$ the denominator becomes $|x|^3$, so the field falls as $1/x^3$, not $1/x^2$ (F wrong). The official answer is **A and E**.

**B3. The Hall effect: holes or electrons (NOTE10-EXD).**
The only hard part is the direction, so do it carefully with a diagram. Both electrons and holes are pushed toward the **same** edge of the slab, because for electrons the charge and the drift velocity both change sign. What differs is the *sign of the charge that accumulates*: holes deposit positive charge on that edge, electrons deposit negative charge. The measured $V_{\text{top}} - V_{\text{bottom}} = -2.5$ mV says the top is at the lower potential, so the bottom edge carries positive charge — the carriers are holes. Then the density follows from $n = IB/(\lvert q\rvert t \lvert V_H\rvert) = 2.5\times10^{21}$ m⁻³, and $v_d = I/(newt) = 1.0$ m/s. Check that the Hall field is $E_H = v_d B = 0.50$ V/m and that $E_H$ times the width reproduces the 2.5 mV.

### 9.3 Worked solution guide — standard

**S1. Superposition of two cables (NOTE10, Fig. 10.7 / Exercise F).**
Never add magnitudes before deciding directions. For each conductor separately: work out the direction with the right-hand grip, then the magnitude with $\mu_0 I/2\pi r$. In the note's example the two conductors carry 2.0 A, one out of the page and one into it, 4.0 mm apart, with $P$ 3.0 mm above the first conductor and therefore 5.0 mm from the second. The first field is 133 µT and the second 80 µT; resolving the second along the 3-4-5 triangle gives 48 µT to the right and 64 µT up, so the total is $(-85, +64)\ \mu$T and $B = 107\ \mu$T. Repeat at a large distance (1.000 m) and the two almost equal and opposite fields cancel down to 1.6 nT, against 400 nT for a single conductor. The lesson is that the *cable* is a small field source, not the sum of its two parts.

**S2. Force on a loop near a wire (TRAIN-2025-Q19).**
Resolve the loop into four sides and treat each separately. The two sides parallel to the wire feel forces along the wire that cancel by symmetry. The two sides perpendicular to the wire feel forces perpendicular to the wire: the near side, in the stronger field, is pushed towards the wire; the far side, in the weaker field, is pushed away, but less strongly. So the net force is $ia(B_{\text{near}}-B_{\text{far}})$ directed towards the wire, i.e. downwards in the figure. Insert the numbers, get $9.45\times10^{-6}$ N and choose **D**. The most common wrong answer is the one you get by forgetting the length $a$ — that is option C, and it is 3.3 times too big.

**S3. Biot–Savart for one element (WPS-20261111-2812).**
This is a single-element question, not an integration. $\theta$ is measured between the current direction and the line from the element to the point of observation, so the factor is $\sin\theta$, and the note's sketch gives $\sin\theta = 2.90/8.00$. Then $\mathrm dB = (\mu_0/4\pi) I\mathrm dl\sin\theta/r^2 = 1.02\times10^{-7}$ T. The second wire carries twice the current, so it contributes twice as much; both contributions point into the page, so the total is $3.06\times10^{-7}$ T. If you instead used $\cos\theta$ you would get $1.29\times10^{-7}$ T and $3.87\times10^{-7}$ T — those are the tell-tale wrong answers.

### 9.4 Worked solution guide — hard

**H1. Work to turn a loop by 180° (EMW5-EX5).**
Two nested loops with radii $a = 1.00$ cm and $b = 2.00$ m carrying $I_1 = 2.00$ A and $I_2 = 5.00$ A. The inner loop is so small that it sees the outer loop's field as uniform, so $B = \mu_0 I_1/(2b)$ at its centre, and the inner loop's dipole moment is $\mu = \pi a^2 I_2$. The work required to turn the dipole from parallel to the field to antiparallel is the difference in potential energy, $W = \Delta(-\vec\mu\cdot\vec B) = 2\mu B = \pi a^2\mu_0 I_1I_2/b$. Put in the numbers: $\pi(0.01)^2(1.2566\times10^{-6})(2.00)(5.00)/2.00 = 1.97\times10^{-9}$ J, so **F**. The result is independent of which current belongs to which loop, since the expression is symmetric in $I_1$ and $I_2$ — a useful check that the sheet's phrasing ("$\mu = \pi a^2 I_2$ since we are considering the inner loop") cannot change the answer.

**H2. The same field from three different conductors (WPS-20261118-2845).**
One target field, $B = 91.4$ T, and three conductors. Part (a) is a bare wire at $r = 0.02$ m: $I = 2\pi r B/\mu_0 = 9.14\times10^6$ A. Part (b) is a 100-turn loop of radius 0.42 m, whose centre field is $\mu_0 NI/2R$: $I = 2RB/(N\mu_0) = 6.11\times10^5$ A. Part (c) is a solenoid with $N = 40\,000$ turns over $L = 0.32$ m, i.e. $n = 1.25\times10^{5}$ m⁻¹, whose interior field is $\mu_0 nI$: $I = BL/(\mu_0 N) = 582$ A. The three answers differ by factors of 15 and 1000 because the turns concentrate the current into a geometry that uses the field efficiently. Part (c) also shows the practical point: a real 91.4 T magnet is a superconducting solenoid, not a wire. Check each part by substituting the current back into the corresponding field formula.

**H3. Two solenoids at their common midpoint (DEC2024-Q22).**
Each solenoid contributes $\mu_0 nI$ along its own axis; at the midpoint between two coaxial solenoids the two fields are antiparallel (or parallel, depending on the winding senses and current directions shown), so the total is a *difference*: $\vec B = \mu_0(n_1\vec I_1 + n_2\vec I_2)$ along the axis. The official answer for this item is **E**, whose text is the statement that the direction of the total field depends on the ratio $I_1/I_2$ — i.e. the item tests whether the student has grasped that the field is a signed sum, not a magnitude sum. If you cannot recall the exact wording of option E, re-derive the general result and check it against the paper.

**H4. Four wires around a square (DEC2025-Q20).**
All four wires are the same distance from the centre (the square's half-diagonal), so each contributes the same magnitude factor $\mu_0/(2\pi r)$; only the currents and their directions differ. Set the sum of the four field vectors to zero, resolving into two axes. Each wire's field at the centre is perpendicular to the radius from that corner, so the four directions are along the two diagonals' perpendiculars. The two component equations then fix both the magnitude and the sign of $I_4$. The answer options are 1 A, 3 A, 5 A or 8 A, directed right or left. **The figure is not reproduced in the extracted text and the paper has no answer key in this workspace, so this brief records the method and the option set rather than asserting a letter** (see §12). Solving it for real requires the figure from the original paper.

### 9.5 How the weekly problem sets relate to the textbook

The weekly problem sets (`Opgaver fra forelæsningen`) are the handwritten solution sheets handed out after the lecture of the week; the exercise numbers refer to the course textbook (27.x = Hall effect and charge carriers, 28.x = sources of magnetic fields, 29.x = electromagnetic induction). Fourteen of the thirty-five transcribed sheets contain a solution only, with no printed statement. Every such item in the table above is labelled **weekly problem set (statement reconstructed)**: the "Given/Find" values were recovered from the working itself, not copied from a statement. That labelling is deliberate and must survive into the website and notebook.

---

## 10. Notebook plan

**Directory.** `project/notebooks/Electromagnetism/` (the block directory from `topic-sources.json`; currently empty, so the notebook is built from scratch).

**Primary notebook.** `project/notebooks/Electromagnetism/sources-magnetic-field_main.ipynb` — the file the topic website links to.

**Additional notebooks** (auto-discovered by the homepage).

| file | purpose |
|---|---|
| `sources-magnetic-field_biot-savart.ipynb` | the numerical Biot–Savart integral, the $1/r$ scaling argument, and the finite-length factor |
| `sources-magnetic-field_hall-effect.ipynb` | the Hall experiment: $V_H(B)$, carrier density, carrier type, and the link to the mass spectrometer |

### 10.1 Section structure (per `CONVENTIONS.md` §8, all nine sections in every notebook)

1. **Title + Introduction** — the topic, four learning objectives (reproduce the field of a straight wire and a loop; superpose fields; compute the force between parallel currents; use the Hall effect to measure a field), the key equations, links to Lecture 10 (A. S. Thrysøe) and Lecture 11 (L. T. Kuhn, 17-11-2026), the EM week 5 sheet and the weekly problem sets of 2026-11-11 and 2026-11-18, and a link to `../../web/topics/sources-magnetic-field/index.html`.
2. **Theory and mathematical background** — Biot–Savart and its derivation, the long wire, superposition, the parallel-current force, the loop and the dipole, Ampère's law, the Hall effect; each with its validity condition and its SI units.
3. **Imports and configuration** — `import numpy as np`, `matplotlib.use("Agg")` **before** `import matplotlib.pyplot as plt`, `from scipy.integrate import quad`, and the constants `MU0 = 4*np.pi*1e-7`, `E_CHARGE = 1.602e-19`.
4. **USER INPUTS** — a clearly delimited block of named variables with units in brackets and a comment on each line (see 10.3).
5. **Calculations and solution** — the helper functions (10.2), the worked course problems, `print` of the intermediate results, `assert`-based self-checks (10.4), and a clear message for invalid input (e.g. a non-positive radius or a zero carrier density).
6. **Visualisations** — labelled titles, axis labels **with units**, legends, grid, `plt.subplots(..., constrained_layout=True)`.
7. **Interpretation** — what the numbers mean, how they change with the parameters, the limiting cases ($r\to\infty$, $y\gg R$, $n\to\infty$).
8. **Additional experiments** — optional variations the reader can try, each with a one-line comment saying what to change.
9. **Exercise applications** — the representative course exercises from §9, each linked to the topic website section and to the relevant calculator.

### 10.2 Helper functions to define (in the notebook, not imported from elsewhere)

```python
def biot_savart_element(current, dlength, theta_rad, r):
    """Field contribution of one current element (T)."""

def wire_field_exact(current, r, L):
    """Field of a finite straight wire; L=None means an infinite wire (T)."""

def wire_field_numeric(current, r, L, n_panels=4000):
    """Biot-Savart sum over n_panels elements; returns (B, contributions)."""

def loop_field_on_axis(current, R, y, n_turns=1):
    """Field on the axis of a circular loop (T)."""

def loop_field_numeric(current, R, n_panels=2000):
    """Biot-Savart sum around a circular loop at its centre (T)."""

def two_wire_field(point, wire1, wire2):
    """Superposed field of two infinite straight wires at a 2-D point."""

def parallel_force_per_length(current1, current2, separation):
    """Force per unit length between two parallel currents (N/m)."""

def hall_voltage(current, B, density, thickness, q=E_CHARGE):
    """Hall potential across a slab (V)."""
```

Each function carries a one-line docstring with its unit and its validity condition, in the style of the existing course toolkit (`Notebooks/physics_toolkit_kinematics_forces_uncertainty.ipynb`, which defines `as_array`, `vec`, `unit`, `dot` and the kinematic solvers). The magnetic helpers are new but follow that file's conventions: pure functions, explicit arguments, no hidden state, descriptive names.

### 10.3 USER INPUTS blocks

Main notebook:

```python
# ============================================================
# USER INPUTS  — edit these values and re-run this cell
# ============================================================
current_wire = 2.0      # current in the straight wire       [A]
distance    = 0.020    # distance from wire to field point   [m]
wire_length = 1.0      # half-length of the wire (None = ∞) [m]
loop_radius = 0.050    # radius of the circular loop         [m]
loop_current= 5.0      # current in the loop                 [A]
axis_point  = 0.250    # position on the axis                [m]
sep_wires   = 0.0040   # separation of two parallel wires    [m]
B_earth     = 17e-6    # horizontal component, Denmark      [T]
n_panels    = 4000     # Biot-Savart integration panels      [-]
# ============================================================
```

Hall notebook adds `hall_current`, `hall_field`, `carrier_density`, `slab_thickness`, `hall_voltage_measured`.

### 10.4 Plots and self-checks

| figure | content | self-check assertion (expected value) |
|---|---|---|
| 1 | $B$ versus $r$ for a long wire, log–log | slope of the fitted line $= -1.00 \pm 0.01$ |
| 2 | numerical Biot–Savart sum versus $x$ along the wire | the sum at $x = 3r$ reaches $95\,\%$ of the infinite-wire value (note's figure 10.9) |
| 3 | numeric vs analytic field of a finite wire, $\lvert B_\text{num}-B_\text{an}\rvert/B_\text{an}$ | $< 10^{-3}$ at `n_panels = 4000` |
| 4 | field on the axis of a loop: numeric, analytic, dipole limit | relative error $< 10^{-3}$; ratio $B_\text{loop}/B_\text{dip} \to 1$ for $y \ge 20R$ |
| 5 | field map of two parallel wires (co- and counter-directed) | at the midpoint the co-directed case has $B = 0$, the counter-directed case has $B = 2\mu_0 I/(2\pi (s/2))$ |
| 6 | Hall voltage versus field | $V_H$ linear in $B$ through the origin; slope $= I/(net)$ |
| 7 | Hall voltage versus slab thickness | $V_H \propto 1/t$ |

Hard-coded assertions (the reference values from the official material), each with a message that names the source:

```python
assert abs(wire_field_exact(2.0, 0.010, None) - 40e-6) < 1e-8      # note 10, (10.6)
assert abs(biot_savart_element(12.0, 1.5e-3, np.arcsin(2.90/8.00), 0.08) - 1.02e-7) < 1e-9
assert abs(parallel_force_per_length(2.0, 2.0, 4.0e-3) - 2.0e-4) < 1e-7   # note 10, Example 6
assert abs(hall_voltage(1.0e-3, 0.040, 1.0e22, 2.0e-6) - 1.25e-2) < 1e-4  # note 10, Example 3
```

### 10.5 Exercise applications in the notebook

The main notebook solves, in order: NOTE10-EX5 (one element), the long-wire field, the cable superposition (NOTE10 Exercise F), the parallel-current force (NOTE10 Example 6), the loop's on-axis field and the 180° rotation work (EMW5-EX5, $W = 1.97$ nJ), and the solenoid comparison of WPS-20261118-2845(a)(b)(c). The Biot–Savart notebook adds the WPS-20261111-2812 element calculation and the $3r \to 95\,\%$ convergence study. The Hall notebook adds WPS-20261111-2746 ($n = 3.7\times10^{28}$ m⁻³) and NOTE10-EXD (holes, $n = 2.5\times10^{21}$ m⁻³).

### 10.6 Reuse of existing course material

- The **structure and helper style** of `Notebooks/physics_toolkit_kinematics_forces_uncertainty.ipynb` (pure functions, explicit units, `unit()`/`dot()` helpers) is mirrored.
- The **plotting and uncertainty conventions** of `Notebooks/physics_python_cheatsheet.ipynb` (labelled axes with units, `constrained_layout`, error propagation helpers) are reused for any figure that carries uncertainty bars.
- The **simulation loop pattern** of `Unfilled Notebooks/Simulation notebook.ipynb` is the model for the numerical-integration cells; the fixed-timestep accumulator and the convergence table are carried over.
- The **problem-solution format** of `Unfilled Notebooks/Problems in uncertainty.ipynb` + `..._Solutions.ipynb` (problem statement, then a worked solution cell, then a check) is the model for the exercise-application cells.

No existing notebook is modified; the new notebooks are added under `project/notebooks/Electromagnetism/`.

---

## 11. Examination relevance

### 11.1 The exam format (from the course's own material)

The final exam is a **multiple-choice exam over the whole course**, not a topic exam. The course overview (E26 00, A. S. Thrysøe) states it exactly: *"4 timers eksamen · Multiple choice spørgsmål i stof fra hele kurset (både forår og efterår) · Alle hjælpemidler tilladt, dog ingen internetadgang eller lokal LLM"* — a 4-hour exam, multiple choice, material from the **whole course, both the spring and the autumn term**, all aids allowed except internet access and a local LLM. The exam-prep lecture (Lecture 13, 01-12-2026) revises the whole course. The autumn 2026 final exam is on **22 December 2026, 4 hours**; the grade is weighted labs 20 %, mid-term 20 %, final exam 60 % (Lecture 11, L. T. Kuhn).

**On marking: read the papers, not the folklore.** Every paper examined here carries the same cover note — *"Wrong answers do not count negatively in the assessment … Partially correct answers may contribute positively"* (Danish: *"Forkerte svar trækker ikke ned i bedømmelsen … Nogle, ikke helt rigtige, svarmuligheder trækker op i bedømmelsen"*). So in the papers of December 2024, June 2025 (courses 10060 and 10062) and December 2025 there is **no negative marking**, and a partially correct multi-answer selection can *earn* credit. The practical consequences for this topic are:

- Because the exam covers the whole course (both halves), a topic worth a few per cent of the syllabus still contributes several questions. In the December 2024 paper, **six of the 26 questions (Q21–Q26) were electromagnetism** — 23 % of that paper.
- The scoring is *per option*, not per question. On the multi-answer items the correct answer is often a **set** (the answer key of December 2024 contains entries such as `D,H`, `C,E`, `B,F`, `D,G`, `C, E, G`), so selecting a correct option together with an incorrect one is worth less than selecting the right set. Reading the option set carefully is part of the skill.
- Because every question is multiple choice with near-identical options, the most common failure mode is not a wrong formula but a wrong **sign** or a wrong **geometry** (radius vs diameter, $1/r$ vs $1/r^2$).

### 11.2 What has actually been examined (counts derived from the extracted papers)

The counts below are derived from the extracted papers themselves: the number of questions is the highest question number in the paper, and the magnet-related content is identified by reading the electromagnetism items (the "magnet" term count is used only as a screening aid, since it misses questions that use the field without the word). The paper, its course number, its duration and its length are stated for each row.

| paper (file) | course | duration / pages | questions | magnet-related content found |
|---|---|---|---|---|
| December 2024 (`..._202412_Exam_pdf.txt`, key `..._202412_Answers_pdf.txt`) | **10063** | 4 h / 27 pages | 26 | Q21 electron in circular motion (**B, F**), Q22 two solenoids at their midpoint (**E**), Q23 proton in a velocity selector (**D**, $B = 0.577$ T), Q24 current loop on pulleys (**B**), Q25 electron spiralling in a varying field (**D, G**), Q26 induced current at A, B, C (**C, E, G**) — **6 questions** |
| June 2025 (`..._202506_Exam_Copy_pdf.txt`, key `..._202506_Answers_pdf.txt`) | **10062** | 4 h / 26 pages | 25 | Q23 electron parallel to a current-carrying wire (**D**), Q24 conductive ring in a varying field (**B, E, H**), Q25 rectangle falling in an inhomogeneous field (**B, D**) — **3 questions** |
| December 2025 (`..._10060_Fysik_PG_Physics_PF_20251222_pdf.txt`) | **10060** | 4 h / 25 pages | 24 | Q20 four long wires in a square, zero field at the centre (single answer, 8 options: 1/3/5/8 A, right or left); Q21–Q22 particle paths in two field regions; Q23–Q24 induction with $B(t) = (0.21\ \mathrm{T})(2+\omega t)$ — **4 questions**; **no answer key in the workspace** |
| June 2025 (`Exams_10060_Fysik_PG_Physics_PF_20250602_Copy_pdf.txt`) | **10060** | 2 h / 16 pages | 15 | **0** magnet questions |
| Summer 2024 (`Exams_Exam_Physics_PF_Summer_2024_pdf.txt` and the duplicate copy, with key) | 10060 | 2 h | 14 | **0** magnet questions |
| May 2017, August 2017 (English papers, with their answer files) | **10018** (Physics 1) | 4 h | 15 / 15 | **0** magnet questions |
| May 2019, May 2020 (English papers, with their answer files) | **10018** (Physics 1) | 4 h | 19 / 18 | **0** magnet questions |
| All quizzes (`Exams_all_quizzes_pdf.txt`) | — | — | — | **0** magnet questions |
| Exam-training papers 2025 (`examTraining_Exam_training_Physics_PF_10060_2025_pdf.txt`, solution `..._10062_2025_solutions_pdf.txt`) | 10060 / 10062 | — | — | Q19 square loop near a straight wire — the **official solution** gives $F = 9.45\times10^{-6}$ N, downward, **answer D**; Q20 a Cl⁻ ion in 1 T (adjacent) |

Note on the two "0 magnet" rows: they are **not** evidence that the topic is never examined. The June 2025 course-10060 paper is a 2-hour, 15-question paper and the Summer 2024 paper is a 2-hour, 14-question paper — they are simply shorter, and the electromagnetism items that year did not use the word. The December 2024 paper (course 10063) is the same format but 4 hours and 26 questions, and it contained six electromagnetism questions.

The honest reading of these counts: the topic is examined **roughly every year**, but with a **small and variable** number of questions (0 to 6 per paper), and **always as part of a whole-course paper**. It is not safe to prepare only this topic, and it is equally unsafe to skip it because "the last paper had none".

### 11.3 The recurring question types

Across the papers above, five patterns recur:

1. **Direction questions** (Q22, Q23 of Dec 2024; Q20 of Dec 2025). "What is the direction of the field / the force?" The options differ only by direction, so the right-hand rule is worth as much as the algebra.
2. **Field of a straight wire or a pair of wires** (Q20 Dec 2025; Q23 June 2025 course 10062; TRAIN-2025-Q19).
3. **Field of a coil or solenoid** (Q22 Dec 2024 — the answer depends on the *ratio* of two currents).
4. **Particle in a field** (Q21, Q25 Dec 2024; Q21 Dec 2025) — mostly adjacent to `magnetic-fields-forces`, but they use the same fields this topic produces.
5. **Induced current and emf** (Q26 Dec 2024; Q24 June 2025; Q23, Q24 Dec 2025) — belongs to `electromagnetic-induction`, but its source field is often a loop or a wire from this topic.

### 11.4 What to revise first, in order

1. **The right-hand rules** (grip for the field of a wire, rule for $\vec F = q\vec v\times\vec B$ for forces, and the loop's field direction). They are needed for every question and are the cheapest marks to lose.
2. **The four formulas**: $B=\mu_0 I/(2\pi r)$, $\mathrm dB = \mu_0 I\mathrm dl\sin\theta/(4\pi r^2)$, $F/\ell = \mu_0 I_1I_2/(2\pi r)$, $B_{\text{loop}}=\mu_0 IR^2/2(R^2+y^2)^{3/2}$ — together with their validity conditions, because an MCQ often offers the $1/r^2$ option.
3. **Superposition with signs** — the Dec 2025 four-wire square question and the Dec 2024 two-solenoid question are both about signed sums.
4. **The $1/r$ versus $1/r^2$ distinction**, and the point that a *cable* nearly cancels itself far away.
5. **The Hall effect** as the one place where this topic connects to a measurement; also the closest neighbour of the mass spectrometer and the velocity selector.
6. **The dipole** ($U = -\vec\mu\cdot\vec B$, $W = 2\mu B$) — this is where the EM week 5 sheet concentrates.

### 11.5 Traps to watch for in the papers

- Options that differ by a factor of 2, or by $r$ vs $2r$, or by $\mu_0/4\pi$ vs $\mu_0/2\pi$ — the June 2025 paper and the December 2024 paper both contain options that differ only in these factors.
- Options that differ only in the *direction* of the field or the force.
- "Which of these statements is correct?" items, where several statements can be simultaneously true and the answer is a *set* (EMW5-EX1: A and E). In the papers these appear as "SINGLE ANSWER" and "MULTIPLE ANSWER" and the marking differs.
- Statements about *material* or about the *history* of the ampere (the pre-2019 definition gives exactly $2\times10^{-7}$ N/m for $I_1=I_2=1$ A at $r = 1$ m; since 2019 $\mu_0$ is measured and differs from $4\pi\times10^{-7}$ by less than $10^{-9}$).

---

## 12. Uncertainties and open questions

1. **The Lecture 10 silver-ribbon Hall example has no printed answer.** The deck (A. S. Thrysøe, `Slides_E26_10_magnetic_fields_from_electric_currents_10060_alec_pdf.txt`) poses the problem — a silver ribbon 1.0 cm wide and 0.20 cm thick carrying 100 A, with $n = 5.9\times10^{28}$ m⁻³ — and asks for the Hall voltage, but the extracted text carries no result line. The value $V = 7.9\times10^{-6}$ V is quoted in the deck and, working backwards with $V = IBl/(neA)$, gives $B \approx 1.49$ T. **That $B$ is my own derivation, not an official answer**, and it is flagged as such wherever it appears.
2. **The formula booklet's far-field line for a loop is garbled.** `Notebooks_FormulaBooklet_pdf.txt` prints, under "y ≫ R", a fraction that extracts as `B = µ0IR/(2πy)`. Read literally this is dimensionally wrong for the axial field of a loop (it has the form of the straight-wire field). The physics is unambiguous — the on-axis field of a loop far away is $B = \mu_0 I R^2/(2y^3)$, the point-dipole result — and the EM week 5 official solution independently confirms the $1/x^3$ fall-off ("the above equation shows that B is proportional to 1/x3 for large x"). The brief uses the correct form and flags the booklet line rather than reproducing it.
3. **A factor-2 slip inside the official EM week 5 Exercise 4 solution.** The solution writes the induced field as $B_i = \mu_0 I_i/(2r)$ but then evaluates it as $\mu_0\pi r\mu_0 I_0\omega/(2RR_0)$ — the $2$ from $2r$ is missing — which produces the stated ratio $\pi r\mu_0\omega/R_0 \approx 1.24\times10^{-4}$. Substituting the sheet's own numbers ($r = 0.01$ m, $\omega = 2\pi\times50$ s⁻¹, $R_0 = 0.1$ Ω) into that expression gives $1.24\times10^{-4}$, but the algebra from $B_i = \mu_0 I_i/(2r)$ with $I_i = \pi r^2\mu_0 I_0\omega/(2RR_0)$ gives half of it, $6.20\times10^{-5}$. **The sheet's printed value is quoted as the official value; the discrepancy is recorded here and not silently corrected.** The conclusion the sheet draws (neglecting self-induction is a good approximation) is unaffected.
4. **The December 2025 Q20 answer cannot be determined from the workspace.** The paper asks for the current in wire 4 of a square of four long wires so that the field vanishes at the centre, with options 1 A / 3 A / 5 A / 8 A, to the right or to the left. The **figure is not reproduced in the extracted text** and **no answer key for that paper exists in the workspace**. The brief therefore records the method and the option set and does not assert a letter.
5. **Exercise 28.30 is a solution-only sheet with no statement.** The 2026-11-11 page 3 gives $F/\ell = 4.0\times10^{-5}$ N/m, $r = 0.025$ m, $I_1 = 0.60$ A and concludes $I_2 = 8.33$ A with repulsion. The "Given/Find" block was reconstructed from the working. The number checks out: $I_2 = (4.0\times10^{-5})(2\pi\times0.025)/((4\pi\times10^{-7})(0.60)) = 8.33$ A.
6. **The 8.2 cm/2 label in Exercise 28.12 is unused.** The sheet's sketch carries a label "8,2 cm/2" that appears nowhere in the calculation; the transcription notes flag it as unresolved (the "2" may belong to the label or be a stray marking). The calculation itself uses only $\sin\theta = 2.90/8.00$ and $r = 0.08$ m.
7. **Exercise 27.46's unit is written oddly.** The final unit appears as "electrons/3m" with the 3 in an odd position; it is rendered as electrons/m³, the only physically consistent reading, and consistent with the magnitude $3.7\times10^{28}$. The transcriber flagged it.
8. **The textbook edition behind the exercise numbers is not settled.** The weekly problem sets number the exercises 27.x (charge carriers / Hall), 28.x (sources of magnetic fields) and 29.x (electromagnetic induction), which points at one edition; the Danish note states the pensum as OpenStax §§ 11.6–11.7 and 12.1–12.3; the Lecture 11 deck lists "12.4, 12.6–7" plus "10.1, 13.1, 13.2" for a different set of sections. The brief therefore cites the **textbook's own numbering in the EM week 5 official solution** ("Eq. (12.15)", the on-axis field of a loop) and otherwise refers to formulas by name rather than by number.
9. **The date of Lecture 10 is inferred.** The deck itself carries no date; the association with week 10 of autumn 2026 comes from the weekly problem set dated 2026-11-11 that follows it, and from the autumn E26 lecture series in `CURRICULUM.md`. Lecture 11 is dated 17-11-2026 on the deck itself and is attributed to Luise Theil Kuhn (DTU Energy).
10. **Two different values of $g$ appear in the material.** The course default is $g = 9.81$ m/s²; note 10's constants table prints **$g = 9.82$ m/s²** and uses it for the copper weight in Example 6 ($0.088$ N/m). The magnetic numbers in this brief are independent of $g$; the one place $g$ appears (Example 6's weight comparison) uses **9.82 m/s², the value stated by the source**, and that is noted at the point of use.
11. **The pre-2019 versus post-2019 ampere.** Note 10 states that the ampere was defined until 2019 by exactly $2\times10^{-7}$ N/m between two wires 1 m apart, and that since 2019 $\mu_0$ is a measured quantity differing from $4\pi\times10^{-7}$ T·m/A by less than $10^{-9}$. All calculations here use $\mu_0 = 4\pi\times10^{-7}$ T·m/A, which is accurate to that bound for the significant figures involved.
12. **The scope boundary with `magnetic-fields-forces` is drawn from the lectures, not from a syllabus document.** Lecture 10 covers the Hall probe, the mass spectrometer, Biot–Savart, and the long wire with the force between wires; the Lorentz force, the velocity selector and the cyclotron are prepared here but belong to the adjacent topic. If the curriculum map is revised, §1's "not covered" list and the exercise index's "adjacent" labels must be revised with it.
13. **The EM week 5 Exercise 2 wording has an internal inconsistency** (the statement says "The coil consists of a wires" and the two orientations are labelled A and B, but the figure is not reproduced in the extracted text). The official answer (A, $2.13\times10^{-28}$ J) is reproduced here; the reasoning — that the two orientations are parallel and antiparallel, so the energy difference is the maximum, $2\mu_p B$ — is stated in the official solution and is independent of the drawing.
14. **The marking convention is described differently in two places.** `project/docs/CURRICULUM.md` summarises the papers as using "negative marking", but the cover text of every exam paper examined here (December 2024, June 2025 courses 10060 and 10062, December 2025) states in both languages that **wrong answers do not count negatively** and that partially correct multi-option answers may contribute positively. §11.1 follows the papers, because they are the primary source. Whether the December 2026 paper will use the same rule is not knowable from the workspace; the course overview slides (E26 00) state only the duration, the whole-course scope and the aid restriction, not the marking rule.
15. **Exam course numbers differ between papers, so a paper must always be named.** The December 2024 paper is course **10063** (4 h, 27 pages, 26 questions) although it sits in the `10060_...` folder; the June 2025 papers are course **10062** (4 h, 26 pages, 25 questions) and course **10060** (2 h, 16 pages, 15 questions) on the *same day*; the December 2025 paper is course **10060** (4 h, 25 pages, 24 questions); the 2017 and 2019/2020 papers are course **10018** (Physics 1). The 2-hour 10060 paper and the 4-hour 10062 paper are different examinations of the same course code family on 2 June 2025, and the counts above distinguish them.
16. **Two papers have no answer key in the workspace**: the December 2025 paper (course 10060) and the May 2024 Summer paper's key is present but covers a paper with no magnet questions. For the December 2025 Q20 (four wires in a square) the option set is recorded but no letter is asserted.
