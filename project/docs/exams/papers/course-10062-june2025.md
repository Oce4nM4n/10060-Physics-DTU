# Course 10062 Physics (Polytechnical Foundation) — exam of 2 June 2025 (4 h, 25 items)

> **This paper is deliberately excluded from the exam-analysis counts.** It is a *different course*
> (10062) from the course-10060 "Summer 2025" paper sat on the same day, and its first twelve
> physics items are the same items. See `project/docs/exams/exam-analysis.md` §3.2 and §11 row 20.
> Cite its items as **"course 10062, June 2025, Q n"** so that they can never be confused with the
> course-10060 paper.

## 1. Source and provenance

| Field | Value |
|---|---|
| Original paper PDF | `10060 Physics (Polytechnical Foundation), Spring 2026 - 12102026 - 601 PM/202506 - Exam - Copy.pdf` (26 pages, per `project/docs/source-manifest.md` line 39) |
| Original answer-key PDF | `10060 Physics (Polytechnical Foundation), Spring 2026 - 12102026 - 601 PM/202506 - Answers.pdf` (2 pages, manifest line 38) |
| Text actually read | `project/extracted/text/10060_Physics_Polytechnical_Foundation_Spring_2026_12102026_601_PM_202506_Exam_Copy_pdf.txt` (773 lines) and `project/extracted/text/10060_Physics_Polytechnical_Foundation_Spring_2026_12102026_601_PM_202506_Answers_pdf.txt` (28 lines) — both `pdftotext -layout` output. No PDF was opened. |
| Language | Bilingual: every stem appears first in Danish and then in English on the same page |
| Stated exam date | Monday, 2 June 2025 ("Skriftlig prøve, mandag den 2. juni, 2025 / Written test, Monday, 2 June, 2025") |
| Course | Course name *Physics (Polytechnical Foundation)*; the cover prints course number **10062** |
| Pages claimed by the paper | 26 ("Side 1 af 26 sider"; the last footer reads "Side 26 af 26") |
| Duration | 4 hours ("Varighed: 4 timer / Duration: 4 hours") |
| Permitted aids | "Alle hjælpemidler tilladt dog ingen internetadgang / All aids allowed, except internet access" |
| Weighting | "'Vægtning': Besvarelsen bedømmes som en helhed / The exam will be assessed as a whole." **No negative marking**: "Forkerte svar trækker ikke ned i bedømmelsen." Partially correct option combinations "trækker op i bedømmelsen" (score positively). |
| Number of items | 25 multiple-choice blocks; **Q1 is a language selector** ("Svarer du på den danske eller engelske version?" / "Do you answer the Danish or the English version?", options A = Danish, B = English), so **24 physics questions** |
| Answer key | **Yes** — letters only, one line per item, Q2 to Q25, plus the line "Other answers can be partially correct." |

### Provenance notes and the one real inconsistency

The key file's header reads **"Answers to Summer Test in 10060:"** although the paper it sits next to
is course **10062**. That header is a copy-paste artefact: the *same* header appears on the
course-10060 Summer 2025 key (`project/extracted/text/Exams_Exam_Physics_PF_Summer_2025_Answers_Copy_1_pdf.txt`),
which is a different document with only 14 entries (Q2–Q15). The file analysed here has **24
entries, Q2–Q25**, which matches the 25-block structure of this paper item for item, and every
answer that can be derived independently agrees with it (§4). The file is therefore this paper's
key, and the header is wrong rather than the file being misfiled.

The relationship between the two papers sat on the same date was checked directly, item by item,
by comparing the option lists in the two extracted texts:

* The course-10060 paper (`Exams/10060 Fysik (PG) Physics (PF) 20250602 - Copy.pdf`, 16 pages,
  15 blocks) and this paper share **items Q2–Q13 verbatim** — the same stems and the same option
  lists, letter for letter and value for value. (The course-10060 extraction prints the heading of
  its item 8 as "Spørgsmål 8." without the slash, which is why a naive item parser sees a gap
  there; the body — the two-block centre-of-mass item — is identical.)
* From Q14 onwards the two papers diverge completely: the course-10060 paper ends with the
  constant-force work item (Q14) and one more, while this paper continues with six thermodynamics
  items (Q14–Q19) and six electromagnetism items (Q20–Q25).

This is why the paper contributes **nothing** to the counted totals in `exam-analysis.md`: counting
it would double-count twelve items. What it *does* contribute is twelve extra items of
electromagnetism and thermodynamics that no counted paper covers in this form, and it is the
anchor of the `course-10062 June 2025` links in the hard-question set
(`electric-charges-fields/HQ-1`).

## 2. Format

| Aspect | Value |
|---|---|
| Time allowed | 4 hours |
| Number of questions | 25 blocks; Q1 is the language selector, so 24 physics questions (Q2–Q25) |
| Type | Multiple choice, no worked answers required |
| Options per question | Counts as printed: Q1 2, Q2 3, Q3 10, Q4 10, Q5 7, Q6 8 (A–H, "ikke vist, kan afklikkes i mc formular"), Q7 9, Q8 8, Q9 9, Q10 8, Q11 9, Q12 7, Q13 9, Q14 9, Q15 8, Q16 10, Q17 9, Q18 8, Q19 9, Q20 10, Q21 8 (A–H), Q22 11 (A–K), Q23 7, Q24 9, Q25 6 |
| Multiple correct answers | Yes. From the key, **7 of the 24** physics questions are multi-answer: Q13 (4 letters), Q16 (5), Q19 (2), Q21 (3), Q22 (4), Q24 (3), Q25 (2). The other 17 are single-answer. **40 letters** are keyed in total. |
| Aids / formulas | All aids allowed except internet access; no formula booklet or table sheet is named on the paper |
| Marking | Assessed as a whole; **no negative marking**; partially correct option combinations may score positively |
| Figures | 6 of the 24 physics questions depend on a figure that does not survive text extraction (Q6, Q9, Q10, Q21, Q22, Q24) — see §4.3 and §7 |
| Connected items | Q17 builds directly on the pV cycle of Q16, and Q15 is an independent heat-transfer item that shares the "boil water" framing of Q14 |

## 3. Question-by-question table

| Q | Topic (slug) | Concept tested | Difficulty | Correct answer | The trap |
|---|---|---|---|---|---|
| 2 | `uncertainties` | Consistency of a new measurement with a series of earlier ones: the sample mean, the sample standard deviation and a z-score | MEDIUM | A | Treating "can we assume the same mass" as "is it exactly equal" (answer C), or judging the new value by the min/max range instead of by its distance from the mean in units of s |
| 3 | `harmonic-motion` | Finding the exponent of a power law from measured data: a log–log fit of the period against the parameter | MEDIUM | E | Fitting T against k by eye or by ordinary least squares (which returns an affine relation, slope ≈ −0.81 and intercept ≈ 3.0) instead of taking logs first; the exponent is the *slope* of the log–log line, not T/k |
| 4 | `kinematics-1d` | Meeting height of a ball thrown up from the ground and a second ball dropped from 100 m at the same instant | MEDIUM | I | Rounding g to 10 m/s², which gives exactly 80.0 m (option H); and forgetting that the dropped ball's own fall must be added to the thrown ball's rise |
| 5 | `kinematics-1d` | Boat in a current: the ground speed with and against the current, and the ratio of the two travel times | MEDIUM | B | Inverting the ratio and answering v = v₀/3 (option F); the return leg is *slower*, so L/(v − v₀) = 2T |
| 6 | `kinematics-1d` | Vertical acceleration of a bird that dives and then levels out: a_y must be zero before and after the dive, negative while it pitches down and positive while it pulls out | MEDIUM | C | Only one lobe of the required sign change; or reading a_y as the vertical velocity; or assuming the vertical acceleration is zero throughout because the *horizontal* speed is constant |
| 7 | `kinematics-2d` | Centripetal acceleration of a centrifuge rotor: ω from rpm, a = ω²r | EASY | C | Forgetting the factor g (using 8500 m/s² instead of 8500 g gives 7.8 mm, option B); forgetting to square ω; using the diameter instead of the radius |
| 8 | `forces` | Acceleration of the common centre of mass of two stacked blocks pulled by a force, independent of the friction coefficients | MEDIUM | D | Applying F/m to the top block alone (20 m/s², option A); the friction coefficients are irrelevant to the CM acceleration, and the blocks in fact slip (they would need 10 N of friction but only μ_s m g = 7.85 N is available) |
| 9 | `forces` | Kinetic friction coefficient from the way a curling stone slows down | MEDIUM | A | The data set (the stone's motion) is not in the text layer, so only the keyed value μ_k ≈ 0.01 is recoverable; a student who assumes ice is frictionless gets zero, and one who assumes "stone on ice is like stone on stone" gets ~0.1 |
| 10 | `kinematics-2d` | Tension in the string of a pendulum released from the vertical with a horizontal speed, at the moment the string becomes horizontal | HARD | F | Using T = m v²/R without the gravity term (the bob has dropped a height R, so v_h² = v² − 2gR); the figure's values (m = 1 kg, R = 1 m, v = 10 m/s) are needed and are not in the text layer |
| 11 | `collisions` | Two blocks pushed apart by a light spring that is not attached to them: momentum conservation fixes the speed of the other block | MEDIUM | D | Using energy conservation (the spring energy is unknown) or forgetting the sign: the speed is 3 m/s, the velocity is −3 m/s |
| 12 | `collisions` | Sharing of the fusion energy between the helium ion and the neutron: equal momenta, so the kinetic energies split inversely with the masses | MEDIUM | D | Assuming an equal split (option A) or reversing the ratio (option B); the helium ion gets 3.52 MeV of the 17.6 MeV, the neutron 14.08 MeV |
| 13 | `rotation` | A bowling ball released with horizontal speed and no rotation, sliding on a rough surface: friction is kinetic, it slows the ball and spins it up | MEDIUM | B, C, F, I | Applying the rolling condition v = ±rω to a body that is still slipping (options G, H); and reading the sign of the angular acceleration without the ω convention drawn in the figure (see §4.3) |
| 14 | `thermodynamics` | Time to heat 2.3 L of water from 15 °C to boiling on a 1.5 kW stove | EASY | G | Including the latent heat of vaporisation (the question asks to *reach* boiling); forgetting to convert to minutes; assuming a lossless stove would change the answer, and the key assumes none |
| 15 | `thermodynamics` | Conduction through the base of a steel pan: P = kAΔT/d with the pan's base area from the hob's diameter | MEDIUM | B | Using πd² instead of πd²/4 for the area (9857 W, option C); forgetting that ΔT is the hob–water difference of 125 K; forgetting that the radius is 5 cm because the *diameter* is 10 cm |
| 16 | `thermodynamics` | Work and heat along each leg of a cycle on a pV diagram, and the identification of the device from the sign of the net work | HARD | B, C, F, H, I | Reading the cycle in the opposite direction (which turns the refrigerator into a heat engine); forgetting that the two isochoric legs do no work and therefore exchange heat at constant volume; taking the enclosed area as positive |
| 17 | `thermodynamics` | Temperature of an ideal gas at the fourth corner of the same pV rectangle, from the ideal-gas law in terms of pV | MEDIUM | G | Mixing °C with K (999/45 = 22.2) or assuming T ∝ p alone or V alone; the ratio is T_D/T_B = (p_top V_right)/(p_bottom V_left) = 4 |
| 18 | `thermodynamics` | Temperature after an adiabatic compression: T V^(γ−1) = const | MEDIUM | E | Forgetting the exponent (γ − 1 = 0.4 rather than γ = 1.4) and getting 52.6 °C; forgetting that an adiabatic *compression* heats the gas |
| 19 | `thermodynamics` | Using the Carnot bound as a *test* of a device's mode of operation: an engine with e = 0.20 against a Carnot limit of 0.40, and a refrigerator COP of 4.0 against a Carnot limit of 1.5 | HARD | B, H | Reporting the actual efficiency (0.20) as the theoretical maximum (option A), or accepting the computed refrigerator COP of 4.0 (option F) without testing it against the Carnot limit, which it violates |
| 20 | `electric-charges-fields` | A charged particle released above a uniformly charged insulating floor: the infinite-sheet field, the resulting net force and the kinetic energy on arrival | HARD | A | Forgetting the factor ½ in E = σ/2ε₀, which doubles the electric force, makes it beat gravity and turns the answer into "hits the ceiling with K = 0.093 J" (option H); taking the printed "5.0 mC/m²" literally instead of 5.0 nC/m² |
| 21 | `electric-charges-fields` | The possible directions of the total force on an electron placed between a proton and an *unknown* elementary particle (proton, neutron or electron) | HARD | E, F, G | Treating the unknown particle as if it had to be charged (a neutron exerts no force at all); assuming the resultant must bisect the angle between the two forces, which is only true in one of the three cases |
| 22 | `electric-charges-fields` | Field-line density as field strength, and the direction of the potential gradient along the field | HARD | A, E, G, I | Taking the potential to increase along the field (option J instead of I); comparing field magnitudes by guessing rather than by the spacing of the field lines; reading the field direction off the picture's arrowheads alone |
| 23 | `magnetic-fields-forces` (also filed under `sources-magnetic-field` — see §5.1) | Force on an electron moving parallel to a current-carrying wire, against the current | MEDIUM | D | Forgetting the negative charge and answering "away from the wire" (option C); thinking the magnetic force can do work (options E, F, G) |
| 24 | `electromagnetic-induction` | A ring in a time-varying uniform field: the induced current from Faraday's law and Lenz's law, read off an I(t) plot | HARD | B, E, H | Confusing the current's *extremum* with "the field is momentarily constant" (options F and I): at the current's minimum the field is changing fastest, not not-at-all; applying Lenz's law to the induced field instead of to the external one |
| 25 | `electromagnetic-induction` | A falling current loop in a field that grows with y: the magnetic force on the loop and the effect of induction on the current | HARD | B, D | Assuming the induced current opposes the *motion* (as in a drag force) instead of opposing the change of flux; missing that the net magnetic force is upward because the stronger field acts on the segment whose current runs against it |

## 4. Worked reasoning for the questions you could not decode

### 4.1 The rule used

The key file gives letters only. Every derivation below was rebuilt from the stem text and then
checked against the key; where a derivation and the key disagree, the key is reported as the
answer and the disagreement is recorded in §7 rather than silently reconciled. All numbers were
re-derived in Python (`/Users/ayushman/02-Resources/Physics/.venv/bin/python -I`).

### 4.2 The items that can be decoded from the text alone

**Q2 (`uncertainties`).** Previous samples 20.1, 20.2, 20.5, 19.8 g. The sample mean is
20.150 g and the sample standard deviation (n − 1 in the denominator) is
$s = 0.28868$ g. The new value sits at $z = (20.6 - 20.15)/0.28868 = 1.56$ standard deviations,
inside the two-sigma band 20.150 ± 0.577 g = [19.573, 20.727] g, so the new sample is consistent
with the previous ones: **A (Yes)**. The alternative denominator (n) gives s = 0.2582 g and
z = 1.74 — still consistent, so the sample-size formula is not the discriminating step; the
discriminating step is that the question asks about *consistency*, not equality.

**Q3 (`harmonic-motion`).** $T \propto k^\alpha$ means $\ln T = \alpha \ln k + c$. The least-squares
slope of the five points is $\alpha = -0.5006$, and each pair satisfies $T\sqrt{k} \approx 2.8$
almost exactly: **E (α = −0.50)**. The trap is the ordinary least-squares fit of T against k,
which returns an affine law (slope ≈ −0.81, intercept ≈ 3.0) instead of a power law.

**Q4 (`kinematics-1d`).** Ball 1 from the ground at 50 m/s, ball 2 dropped from 100 m at the same
instant. They meet when 50 t − ½ g t² = 100 − ½ g t², i.e. at t = 2.000 s, at height
y = 100 − ½(9.81)(4) = 80.38 m: **I (80.4 m)**. With g = 10 m/s² the height is exactly 80.0 m,
which is option H — the trap.

**Q5 (`kinematics-1d`).** $L/(v + v_0) = T$ and $L/(v - v_0) = 2T$, so
$(v - v_0)/(v + v_0) = 1/2$ and $v = 3v_0$: **B**.

**Q7 (`kinematics-2d`).** $\omega = 2\pi (10000/60) = 1047.20$ rad/s and
$a = 8500 g = 83\,385$ m/s², so $r = a/\omega^2 = 0.07604$ m = 7.6 cm: **C**. Forgetting the
factor g gives 7.75 mm ≈ 7.8 mm, which is option B.

**Q8 (`forces`).** The only external horizontal force on the two-block system is the 20 N pull, so
$a_{CM} = F/(2m) = 10.0$ m/s² whatever the internal friction does: **D**. (For the record, the
blocks must slip: moving together would need 10 N of friction while only
$\mu_s m g = 7.85$ N is available. The answer is the same either way, which is the point of the
item.)

**Q10 (`kinematics-2d`).** The values live in the figure; they are not in the text layer. Energy
from the vertical release to the horizontal position gives $v_h^2 = v^2 - 2gR$ (the bob has
dropped R), and the radial equation at the horizontal position gives
$T = m v_h^2/R = m(v^2/R - 2g)$. With m = 1 kg, R = 1 m, v = 10 m/s this is 100 − 19.6 = 80.4 N:
**F**, and those are the only round values that reproduce the key.

**Q11 (`collisions`).** The spring is not attached, so the blocks separate with the spring's
initial momentum zero: $2.00\,v_A + 6.00(1.00) = 0$, hence $v_A = -3.00$ m/s and a **speed** of
**D (3 m/s)**. The question asks for the speed, not the velocity.

**Q12 (`collisions`).** Momentum conservation gives the helium ion and the neutron equal and
opposite momenta, so $K = p^2/2m$ splits inversely with the masses: the helium (mass 4 m_n) gets
1/5 of the energy and the neutron 4/5. Of E = 17.6 MeV that is 3.52 MeV and 14.08 MeV:
**D (20 % / 80 %)**.

**Q13 (`rotation`).** The ball moves to the right and slides, so the friction on it is kinetic and
points to the left: the acceleration is negative (**B**) and the friction is kinetic (**F**). The
friction also exerts a torque about the centre, so the ball starts to rotate; but the contact
point is still slipping, so the rolling condition v = ±rω does not hold (**I**). The keyed fourth
letter is **C** ("the angular acceleration is positive"), which is a statement about the ω
convention drawn in the figure: the torque of a leftward friction force at the bottom of a
right-moving ball is clockwise, so the keyed "positive" means the figure takes clockwise as
positive ω. The physics (friction opposes the motion, the ball spins up in the direction of the
rolling it is heading towards) is unambiguous; the *sign* of ω is a convention of the missing
picture, so it is reported here as the key does and not as a derived fact.

**Q14 (`thermodynamics`).** $Q = mc\Delta T = 2.3 \times 4190 \times 85 = 819\,205$ J and
$t = Q/P = 819205/1500 = 546.1$ s = **G (9.1 min)**. The key confirms that "boil" means "reach
100 °C", not "vaporise".

**Q15 (`thermodynamics`).** $P = kA\Delta T/d$ with
$A = \pi (0.05\ \mathrm{m})^2 = 7.8540\times 10^{-3}$ m², $\Delta T = 150 - 25 = 125$ K,
d = 0.0200 m:
$P = (50.2)(7.8540\times 10^{-3})(125)/0.0200 = 2464$ W: **B**. Using $\pi d^2$ for the area gives
9857 W (option C). The printed values reproduce the key exactly; there is no inconsistency here.

**Q16 (`thermodynamics`).** The rectangle is labelled A (top-left), B (bottom-left), C
(bottom-right), D (top-right), traversed A → B → C → D → A.
A → B is isochoric with the pressure falling, so Q_AB < 0 (**H**); B → C is isobaric expansion,
so W_BC > 0 (**C**); C → D is isochoric with the pressure rising, so Q_CD > 0 (**I**); D → A is
isobaric compression, so W_DA < 0 (**F**). The net work done *by* the gas is
$p_{low}\Delta V - p_{high}\Delta V < 0$, i.e. work is done *on* the gas and net heat is rejected:
the machine is a **refrigerator (B)**. Key: **B, C, F, H, I**.

**Q17 (`thermodynamics`).** T_B = 45.0 °C = 318.15 K and the keyed T_D = 999 °C = 1272.15 K, so
T_D/T_B = 3.9986 ≈ 4. This is consistent with a rectangle whose top pressure and right-hand volume
are each twice their counterparts, since T ∝ pV: **G**.

**Q18 (`thermodynamics`).** $T_2 = T_1 (V_1/V_2)^{\gamma-1} = 293.15 \times (1/0.9)^{0.4} =
305.77$ K = 32.62 °C: **E**. Using the exponent γ = 1.4 instead of γ − 1 = 0.4 gives 52.6 °C.

**Q19 (`thermodynamics`).** From the data, $e = W/Q_h = 20/100 = 0.20$ and
$|Q_c| = Q_h - W = 80$ kJ (**H**). The Carnot efficiency between the two reservoirs is
$e_C = 1 - 300/500 = 0.40$, so the device *can* be a heat engine whose theoretical maximum
efficiency is 0.40 (**B**); the actual 0.20 is simply how much worse this engine is, so option A
is wrong (it states the actual efficiency as the theoretical maximum). As a refrigerator the device
would have $K_R = Q_c/W = 80/20 = 4.0$, but the Carnot limit is
$K_{R,C} = T_c/(T_h - T_c) = 300/200 = 1.5$; since 4.0 > 1.5 the device *cannot* be a refrigerator,
which excludes D, E and F. Key: **B, H**.

**Q20 (`electric-charges-fields`).** The floor carries a uniform surface charge density, so its
field is that of an infinite sheet, $E = \sigma/(2\varepsilon_0)$. With
$\sigma = 5.0\ \mathrm{nC/m^2}$ (the extraction prints "5.0 mC/m2"; see §7.3),
$E = 282.35$ V/m, and with $q = 1.0$ mC the electric force is 0.2824 N upwards, against
$mg = 0.050 \times 9.8 = 0.490$ N downwards. The net force is 0.2077 N downwards, so the particle
falls the remaining 1.25 m and arrives with $K = 0.2077 \times 1.25 = 0.2596$ J ≈ **A (0.26 J)**.
Without the ½ the electric force is 0.5647 N, it beats gravity, and the particle rises to the
ceiling with K = (0.5647 − 0.490)(1.25) = 0.0934 J — option H, the trap.

**Q23 (`magnetic-fields-forces`).** Let the current run along +x and the electron sit above the
wire, moving along −x (against the current). The wire's field there is +z (out of the page), so
$F = q(\vec v \times \vec B) = (-e)[(-v\hat x) \times (B\hat z)] = -e v B \hat y$, i.e. towards the
wire: **D**. The result holds on either side of the wire. (The item straddles two slugs — the
*field* is that of a straight wire and the *tested quantity* is a Lorentz force — so the existing
briefs file it under both; see §5.1.)

**Q25 (`electromagnetic-induction`).** The field points out of the page and grows with y. The
current runs counterclockwise, so along the top edge it runs in −x and along the bottom edge in
+x. The force on a segment is $I\vec L \times \vec B$: the bottom edge (current +x, field +z) is
pushed down with $ILB_{bottom}$, the top edge (current −x) is pushed up with $ILB_{top}$, and
because $B_{top} > B_{bottom}$ the **net magnetic force is upward**, so the loop falls with
$a < g$: **B**. As the loop falls into a weaker field the outward flux decreases, so the induced
current is counterclockwise — the same sense as the existing current — and the current **increases**:
**D**. Key: **B, D**.

### 4.3 The figure-dependent items

Six items cannot be read from the text layer. For each, the physics that the answer depends on is
recorded, and the amount of checking that was possible is stated honestly. The keyed letters are
authoritative throughout.

* **Q6 (`kinematics-1d`)** — the eight candidate graphs of a_y(t) are not in the text. The
  horizontal speed is constant throughout, so the only requirement is on the vertical component:
  $a_y = 0$ while the bird flies level, $a_y < 0$ while it pitches down and $a_y > 0$ while it
  pulls out to level flight, with $a_y$ continuous. The correct graph therefore has two lobes of
  opposite sign between two flat zero segments. The key is **C**; the picture itself could not be
  matched against this requirement.
* **Q9 (`forces`)** — the motion data of the curling stone are not in the text at all. The key is
  **A (μ_k ≈ 0.01)**. The physics it rests on is that the deceleration is the kinetic-friction
  force per unit mass, so μ_k = |Δv|/(g Δt) read off the slowing-down record; nothing more can be
  reconstructed without the data.
* **Q21 (`electric-charges-fields`)** — the eight direction sketches are not in the text. The
  geometry can still be worked out: with the proton and the unknown particle at distance d and the
  electron on the perpendicular bisector at 45° to both, the angle at the electron is 90°. The
  three cases give three distinct resultant directions, separated by 45°: the unknown as a proton
  gives the bisector towards the pair, as a neutron gives the direction towards the proton alone,
  and as an electron gives the direction that bisects attraction and repulsion. The key is
  **E, F, G** — three entries, consistent with three admissible directions — but which sketches
  those are cannot be identified without the figure.
* **Q22 (`electric-charges-fields`)** — the field-line figure is not in the text. The keyed answers
  are **A** (the field lines point to the right), **E** (E(A) = E(B)), **G** (E(C) < E(D)) and
  **I** (V(C) > V(D)). The first is read from the line direction, the second and third from the
  line spacing (density is field strength), and the fourth from the fact that the potential
  decreases along the field. The reasoning is fully determined; only the picture is missing.
* **Q24 (`electromagnetic-induction`)** — the I(t) plot is not in the text. The key is
  **B, E, H**, and the physics that produces it is: the current is positive (counterclockwise) in
  the final situation, so the external field is into the plane (**B**); at the current's minimum the
  current is most negative, which means $\dot B$ is at its most positive, i.e. the field is still
  into the plane (**E**) but shrinking (**H**). The classic mistake is to read the current's
  extremum as "the field is momentarily constant" (options F and I): the current is proportional to
  $\dot B$, so an extremum of the current is an extremum of $\dot B$, not of B.

## 5. Topic distribution

| Topic slug | Number of questions | Which questions |
|---|---|---|
| `thermodynamics` | 6 | 14, 15, 16, 17, 18, 19 |
| `electric-charges-fields` | 3 | 20, 21, 22 |
| `kinematics-1d` | 3 | 4, 5, 6 |
| `kinematics-2d` | 2 | 7, 10 |
| `collisions` | 2 | 11, 12 |
| `forces` | 2 | 8, 9 |
| `electromagnetic-induction` | 2 | 24, 25 |
| `uncertainties` | 1 | 2 |
| `harmonic-motion` | 1 | 3 |
| `rotation` | 1 | 13 |
| `magnetic-fields-forces` | 1 | 23 |
| **Total** | **24** | 2–25, every physics question classified |

**Summary.** Eleven of the twenty-one course topics are examined. The paper is built in three
blocks: a mechanics-and-methods block (Q2–Q13, twelve items), a thermodynamics block (Q14–Q19,
six items) and an electromagnetism block (Q20–Q25, six items). The thermal block and the
electromagnetism block are of equal size, and together they are half the paper — the same
weighting the counted papers show, with the electromagnetism part being the part this paper
covers that the course-10060 June-2025 paper does not.

### 5.1 The one item that two slugs both claim

**Q23** is the only item in this paper that does not have a single obvious home. The topic briefs
disagree about it: `project/docs/topics/magnetic-fields-forces.md` counts it as its own
("Q23 — Q24 and Q25 are induction → `electromagnetic-induction`; Q22 is adjacent"), while
`project/docs/topics/sources-magnetic-field.md` counts it under
`sources-magnetic-field` ("Field of a straight wire or a pair of wires"), and
`project/docs/topics/electromagnetic-induction.md` correctly excludes it ("the remaining June 2025
Q23, about an electron travelling parallel to a current-carrying wire, is a magnetic-fields
question"). The item tests the **force** on a moving charge in the field of a straight wire, so
this fragment records it under `magnetic-fields-forces` as the primary slug and under
`sources-magnetic-field` as the secondary one. The two slugs are not counted separately anywhere —
this paper is outside the counted corpus — so the dual filing changes no total; it only records
that the corpus's two briefs are describing the same item from two sides.

The same pattern holds for **Q24 and Q25**, which every brief agrees belong to
`electromagnetic-induction`; `sources-magnetic-field` mentions them only to point out that their
source field comes from a loop or a wire.

Ten topics are not examined here: `equations-of-motion`, `work-and-energy`, `potential-energy`,
`energy-conservation`, `gravitation`, `sustainability-flywheels`, `heat-pumps`,
`electric-potential-currents`, `sources-magnetic-field` and `generators-motors`. Note that
`work-and-energy` is used implicitly in Q14 (the energy balance of the heating), `potential-energy`
in Q12 (the kinetic-energy split) and `electric-potential-currents` in Q22 (the potential
difference), so the absence is of a dedicated item, not of the ideas. No question was left in the
"other" bucket.

## 6. Recurring traps and question types

**Concepts that are repeatedly tested**

* *Consistency of a measurement with a series* — Q2 asks for a statistical statement where the
  tempting answer is an exact one.
* *A power law hidden in a data table* — Q3 punishes a linear fit, and the same "take logs"
  instinct is needed for the pendulum period in `harmonic-motion`.
* *Whole-system Newton* — Q8 is the cleanest item on the paper: the centre-of-mass acceleration is
  fixed by the external force, and the friction coefficients are decoration.
* *Signs along a cycle* — Q16 asks four separate sign statements about one cycle and then the
  identity of the device.
* *A bound used as a test* — Q19 is the only item on the paper that uses a Carnot bound to decide
  whether a device can be what it is claimed to be, rather than to compute its performance.
* *Direction reasoning* — Q21, Q23, Q24 and Q25 are all about a direction or a sign, and three of
  them carry multiple keyed letters.
* *A field's direction, a field's magnitude and a potential* — Q22 asks all three at once.

**Recurring distractor types**

| Distractor type | Where it appears | How it is built |
|---|---|---|
| Sign error | Q4, Q13, Q16, Q22, Q23, Q25 | The same quantity with the opposite sign: 80.0 m vs 80.4 m, work on the gas vs by the gas, the potential rising along the field, the force away from the wire |
| Missing factor | Q7 (g), Q15 (πd²/4), Q20 (½ in σ/2ε₀), Q18 (γ − 1), Q12 (equal momenta) | Each option list contains the answer computed with the factor left out |
| Wrong object carries the load | Q8 (one block instead of the pair), Q20 (the field of a sheet vs of a point charge), Q25 (the segment in the weaker field) | The same physics with the system misidentified |
| A bound ignored | Q19, Q16 | A COP of 4.0 offered as an answer although the Carnot limit is 1.5 |
| Rounding the constant | Q4 (g = 10), Q14, Q17 | The option list contains the answer for a rounded g or a Celsius/kelvin slip |
| Lenz's law applied to the wrong object | Q24, Q25 | The induced current made to oppose the motion, or the induced field confused with the external one |
| Curve or graph misread | Q6, Q9, Q22, Q24 | Options that are plausible graphs of the wrong quantity, or values read off the wrong scale |

**Question-type mix**

* Single-answer numeric with a unit or factor trap: Q2, Q3, Q4, Q5, Q7, Q10, Q11, Q12, Q14, Q15,
  Q17, Q18, Q20 (13 questions).
* "Select all correct statements" (multi-answer): Q13, Q16, Q19, Q21, Q22, Q24, Q25 (7 questions).
* Figure interpretation: 6 questions (Q6, Q9, Q10, Q21, Q22, Q24), of which 3 are multi-answer.
* Connected items: Q17 depends on Q16's rectangle; Q15 and Q14 share the boiling-water framing.

As with the counted papers, the multi-answer items are never plain arithmetic: every one of them
asks for a direction, a sign or a comparison. A student who is quick with numbers and slow with
geometry loses exactly the seven items that carry the most partial credit.

## 7. Issues and limitations

1. **Six of the 24 physics questions depend on figures that the text extraction drops**
   (Q6, Q9, Q10, Q21, Q22, Q24). The keyed letters are authoritative and are reported as such
   throughout this document, but the figures themselves could not be inspected. For each of them
   §4.3 records what the answer physically depends on and how far it could be checked.
2. **The answer key's header contradicts the paper's course number.** The key reads "Answers to
   Summer Test in 10060:" while the paper it accompanies is course 10062. The identical header
   appears on the course-10060 June-2025 key, which is a different document with 14 entries
   (Q2–Q15) instead of 24. The file analysed here has exactly one entry per physics item of this
   paper (Q2–Q25) and every independently derivable answer agrees with it, so the header is a
   copy-paste artefact and the key is this paper's.
3. **Q20's surface charge density is printed with the wrong unit.** The stem reads
   "s = 5.0 mC/m2"; the keyed answer K = 0.26 J is reproducible only with σ = 5.0 nC/m². Taken
   literally as 5.0 mC/m² the electric force would be five orders of magnitude larger than
   gravity and no listed option would be reachable. The printed value is therefore read as
   nC/m², and the reading is flagged here rather than corrected silently.
4. **Q15's printed values are self-consistent.** The hob's 10 cm diameter, the 2.00 cm base
   thickness, k = 50.2 W/(m K) and the 125 K temperature difference reproduce the keyed 2464 W
   exactly. (An earlier reading of this item suggested a diameter inconsistency; re-derivation
   shows the printed values are correct and the error was in the arithmetic, not in the paper.)
5. **Q9's data set is missing entirely.** Not only the figure but the record of the curling
   stone's motion is absent from the text layer, so μ_k ≈ 0.01 is known only from the key.
6. **Q13's angular-acceleration sign depends on a convention drawn in the missing figure.** The
   torque of the friction force is clockwise for a right-moving ball; the keyed letter "positive
   angular acceleration" therefore implies a clockwise-positive ω in the figure, which could not be
   verified. The physics is unambiguous, the sign convention is not.
7. **This paper must never be mixed into the counted exam statistics.** It is a different course
   from the course-10060 "Summer 2025" paper sat on the same day, and its first twelve physics
   items are the same items. `exam-analysis.md` §3.2 and §11 row 20 record the exclusion; the
   totals of 146 graded items, 144 physics questions, 162 mapped onto the slugs and 164 distinct
   physics questions are unchanged by this paper.
8. **There are no worked solutions for this paper.** The key file is letters only, and the
   "Partially correct answers may contribute positively" promise cannot be turned into a marking
   scheme. Every derivation in §4 is reconstructed from physics and cross-checked against the key.
9. **The extraction is otherwise complete.** The manifest records 26 pages for the paper and 2 for
   the key; all 25 blocks and all 24 key lines are present in the extracted text, so nothing was
   lost to the text layer apart from the vector figures and the Q9 data table.

## 8. Notes for the ecosystem

**Topic websites that need an extra calculator or tool**

| Topic | Question | Tool to add |
|---|---|---|
| `uncertainties` | Q2 | A consistency tool: sample mean, sample standard deviation with the n − 1 switch, z-score and a 2σ band, with a plain-language verdict ("consistent at 2σ") |
| `harmonic-motion` | Q3 | A log–log power-law fitter that reports the slope, its uncertainty and the resulting constant T k^(−α) |
| `kinematics-1d` | Q4, Q5 | A two-body meeting solver (launch speed, release height, meeting time and height) and a river-frame solver that reports both ground speeds and both travel times |
| `kinematics-1d` | Q6 | An a_y(t) sketching tool that draws the required shape — zero, negative lobe, positive lobe, zero — and rejects the one-lobe candidates |
| `kinematics-2d` | Q7, Q10 | A centripetal calculator that takes rpm and a multiple of g, and a pendulum-string-force solver with the energy step and the ±2gR gravity term exposed |
| `forces` | Q8, Q9 | A centre-of-mass acceleration tool (external force only) and a friction-identifier that reads μ_k off a slowing-down record |
| `collisions` | Q11, Q12 | A spring-separation momentum tool and a fusion energy-split tool (equal momenta, inverse masses, MeV output) |
| `rotation` | Q13 | A sliding-versus-rolling simulator that shows the contact-point velocity, the slip and the ω sign convention explicitly |
| `thermodynamics` | Q14–Q19 | A boiling-time calculator; a conduction-through-a-base calculator with the area from a diameter; a pV-cycle tool that reports work and heat per leg with signs; an adiabatic temperature calculator; and a device checker that tests a claimed engine or refrigerator against the Carnot bound |
| `electric-charges-fields` | Q20–Q22 | An infinite-sheet field tool (E = σ/2ε₀) with the energy balance; a three-charge force-direction explorer covering the proton, neutron and electron cases; a field-line density and potential tool that draws E decreasing along V |
| `magnetic-fields-forces` | Q23 | A wire-and-charge force calculator that takes the sign of the charge and shows the cross product |
| `electromagnetic-induction` | Q24, Q25 | A B(t) → I(t) plot tool (Faraday plus Lenz, with the induced current drawn) and a falling-loop tool that shows the magnetic force on each segment and the change of flux |

**Concepts that look under-taught**

* Statistical consistency versus equality (Q2).
* Power laws found by taking logs (Q3).
* The centre-of-mass acceleration as the external force over the total mass (Q8).
* A Carnot bound used to *decide what a device can be* (Q19) rather than to compute a limit.
* The factor ½ in the field of a charged sheet, and the sign of the surface charge (Q20).
* A force direction that depends on whether an unknown particle is charged at all (Q21).
* Field-line density as field strength, and the potential falling along the field (Q22).
* The induced current's extremum meaning an extremum of dB/dt, not of B (Q24).
* The net magnetic force on a loop in a field that grows across the loop (Q25).

**Ecosystem-level consequences**

* The paper is a 4-hour whole-course multiple-choice sitting for a *different course* from the
  course-10060 June-2025 paper, and it must be presented as such: the practice material should
  label it "course 10062, 2 June 2025 (not counted in the course-10060 statistics)" and link to
  this fragment.
* Twelve of its items are the course-10060 June-2025 items, so a student who has drilled the
  counted paper has already met half of this one; the genuinely new material is the six
  thermodynamics and six electromagnetism items.
* Seven of the 24 items are "select all correct" and every one of them is conceptual, so any
  self-test tool must support multi-select and partial credit; a single-answer engine cannot
  represent this paper.
* The option lists run from 3 to 11 entries, and the factor-of-½, factor-of-g and
  rounding-the-constant distractors sit next to the correct answers. The value of drilling this
  paper lies as much in eliminating distractors as in computing the right answer.
