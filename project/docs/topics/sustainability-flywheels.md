# Sustainability and Flywheel Energy Storage - Topic Brief

| Field | Value |
|---|---|
| **Slug** | `sustainability-flywheels` |
| **Title** | Sustainability and Flywheel Energy Storage |
| **Notebook directory** | `project/notebooks/Sustainability/` (file must be `sustainability-flywheels_main.ipynb`) |
| **Website directory** | `project/web/topics/sustainability-flywheels/` (file `index.html`) |
| **Priority** | MEDIUM (`badge-medium` on the site; no high-value exam traffic) |
| **Lectures** | **Spring Lecture 13 — "Energitema 1" (Energy Theme 1)**, Week 13 of the spring half. Lecturer named on the title slide: **Alexander Bagger, Adjunkt, DTU Fysik**. The same lecture in the older edition is titled *"Forårs-forelæsning #13"* / *"Lecture 13 Sustainability"*. **No calendar date is printed in any deck** — do not invent one. (The course-overview slide inside the deck marks Easter at 30/3 and 6/4, which matches the Spring-2026 Danish Easter holiday, although the file is named `..._F2024_...`; treat the year as uncertain.) |
| **Textbook chapters** | No new textbook chapter — this is a **synthesis lecture**. It re-uses *University Physics* (OpenStax) Vol. 1 **Ch. 10 (Rotation 1)** and **Ch. 11 (Rotation 2)** (Week 11–12 of the spring half), plus Ch. 7 (Work and Energy) for the spring constants / elastic energy. The spring exercise sheets that belong to those weeks cite *Fundamentals of Physics* (Halliday) **Ch. 10 and Ch. 11** problems. |
| **Formula-booklet chapter** | **"Rotation"** section of `Physics_PF_Formula_Booklet.docx` — Rotational Kinematics p. 21, Energy in rotation p. 23, Work–Energy Theorem for Rotation p. 24, Relation to moment of inertia p. 25. **The booklet contains no stress, strain, Young's-modulus or flywheel entry** — every flywheel-specific equation must be taught in this topic from the lecture deck. |
| **Block** | Thermal physics (per `project/docs/CURRICULUM.md`, row 15) — administratively grouped with the autumn "Energitema / sustainability" theme; the *physics* content is mechanical (rotation + elasticity). |
| **Prerequisites** | `work-and-energy` (kinetic energy, elastic potential energy, Hooke's law), `rotation` (moment of inertia, rotational kinetic energy, centripetal force in circular motion), `thermodynamics` (energy density, power, first-law framing of storage), `gravitation` (potential energy `mgh` for the Task-3 comparison), `forces` (stress = F/A as a new use of Newton's laws). |
| **Leads to** | `generators-motors` and `electromagnetic-induction` (flywheel ↔ generator coupling is the natural continuation), `energy-conservation` (system-level storage framing), and the Week-13 revision of the whole spring half. |
| **Source files (read)** | `project/extracted/text/allSlides_10060_F2024_Lecture13_Sustainability_with_notes_pdf.txt` · `project/extracted/text/Slides_flywheels_pdf.txt` (= `content_Sustainability_flywheels_pdf.txt`, byte-identical) · `project/extracted/text/allSlides_Forel_sning_13_Energitema_1_Copy_1_pdf.txt` · `project/extracted/text/allSlides_F_r_10060_Flywheel_F13_pdf.txt` · `project/extracted/text/allSlides_Efter_10060_Flywheel_F13_pdf.txt` · `project/extracted/text/Exercises_and_Solutions_Theme_Day_1_problems_pdf.txt` · `project/extracted/notebooks/content_Sustainability_flywheels_ipynb.txt` (the official Theme Day 1 solution generator) · `project/extracted/text/opgave-transcripts/20261202__Opgaver_fra_forelsningen-4.md` · `project/extracted/text/allSlides_E26_00_kursusoversigt_10060_alec_pptx.txt` · `project/extracted/text/allSlides_E25_05b_b_redygtig_termodynamik_10060_alec_pptx.txt` (the previous autumn's *Bæredygtig Termodynamik* theme lecture, read out of its OOXML — 39 slides; see the note below) · `project/extracted/text/10060_Physics_Polytechnical_Foundation_Spring_2026_12102026_601_PM_Physics_PF_Formula_Booklet_docx.txt` · `project/docs/CURRICULUM.md` · `project/docs/opgave-transcription-notes.md` |

**The previous autumn's *Bæredygtig Termodynamik* lecture (E25, PowerPoint).** `allSlides/E25__05b__bæredygtig_termodynamik__10060__alec.pptx` is the E25 course run's week-5 theme lecture — 39 slides, 22 with speaker notes, read out of the deck's OOXML. Despite the file name it is **not** about flywheels: it is the sustainable-thermodynamics lecture, i.e. the heat-pump lecture (`heat-pumps` topic), and the cycle-efficiency argument that motivates the week's theme. It is listed here because it is the course's own naming of the *sustainable thermodynamics* framing that this topic carries into the spring half, and because the current `E26` series has no week-5 deck at all. Its content is described in `project/docs/topics/heat-pumps.md` §1; the short version is that it asks how much heat a heat pump delivers per kWh of electricity, answers with the COP and the Carnot ceiling, and closes with the course's learning objectives for the second law, the entropy balance and the Carnot machine (slide 32). The flywheel material itself is the spring-half *Energitema 1* lecture, already listed above. No number from this deck is used as a worked answer in this brief.

---

## 1. Topic identity and scope

### 1.1 What the topic is

Sustainability and Flywheel Energy Storage is the **Week-13 "Energitema 1" (Energy Theme 1) synthesis lecture** of the spring half of DTU 10060 / 10018 Physics (PG). It answers one question in two halves:

1. **Why store energy at all?** — the global energy picture (570 EJ/yr = 18 TW; 2021 mix: oil 31.2 %, coal 27.2 %, gas 24.7 %, nuclear 4.3 %, hydro 6.9 %, renewables 5.7 %), why renewables need storage, and the map of storage technologies against **five time scales** (summer–winter, weeks, day–night, minute, sub-second).
2. **How much energy can a flywheel physically hold?** — a first-principles derivation that ends in the single most important result of the lecture:

$$ \frac{E}{V} \le \frac{\sigma_{\max}}{2} ,\qquad \frac{E}{m} \le \frac{\sigma_{\max}}{2\rho} $$

where $\sigma_{\max}$ is the allowable tensile stress of the rim material, $\rho$ its density, $V$ the material volume and $m$ the mass. The lecture's punchline is that the **volumetric** energy density of a flywheel depends *only* on the material's maximum stress — not on density, not on radius, not on rotation rate.

### 1.2 Why it exists in the course

The lecture is deliberately placed at the end of the spring half so that it can pull together four earlier weeks: **Rotation 1/2** (chapters 10–11: $E = \tfrac12 I\omega^2$, moment of inertia), **Work and Energy** (chapter 7: kinetic energy, elastic energy, Hooke's law), **Forces** (chapters 5–6: Newton's laws, circular motion) and the newly introduced **stress–strain language** (`$\sigma = F/A$`, `$\epsilon = \Delta L/L$`, `$\sigma = Y\epsilon$`). The curriculum map records the edge as `sustainability-flywheels ◄── work-and-energy, rotation, thermodynamics`.

It also carries the course's **sustainability framing**: the deck's own slide "Big picture (ignoring the short term leveling)" cites *Z. W. Seh et al., Science 355, 6321 (2017)*, and the deck closes with the JET tokamak's two 775-tonne flywheels (installed 1981, 225 rpm, 3.75 GJ each, up to 400 MW each, ~60 s per experiment) and Avedøroværket (793 MW electric, 918 MJ/s thermal, 200 000 households).

### 1.3 What the course's own lecture deck says (verbatim content, not invented)

- **Flywheels are not for large-scale storage.** The deck states: *"Flywheels are not relevant for large scale energy storage... But they ARE relevant for short duration, high power energy storage and delivery. Batteries + flywheels make sense with wind and solar."*
- **Storage-technology map** (deck slide): flywheels sit in the **minute** column (solves grid-frequency instability caused by industrial loads or clouds over solar) and the **sub-second** column (solves grid shocks/spikes, electrical faults and surges). Mechanism: *"Physical, E = 1/2 mv²"*. Main disadvantages: *"Expensive"* and *"Dangerous"*.
- **Example application**: a **15 MW solar power plant in Yamanashi, Japan**, and the case of cloud fronts passing over a solar field.
- **Strategy stated on the deck** (verbatim, 5 steps): 1) simplify the geometry as much as possible; 2) assume constant circular motion; 3) use knowledge of circular motion to find the material stress $\sigma$; 4) find how the stress relates to the rotational energy; 5) find the limiting energy density for various materials.
- **Geometry chosen**: a simple **ribbon/hoop** where the mass sits at a single radius and therefore a single speed. The deck explicitly offers three routes to the kinetic energy — (1) integrate $\tfrac12 m r v_r\,dr$, (2) look up the moment of inertia and use $E = \tfrac12 I\omega^2$, (3) a simple geometry where all mass is at the same radius — **and then chooses (3)**.
- **Deck's worked numbers** (Lecture 13, "Power Banks versus flywheel" slide):
  - Structural steel: $E/V \le 125\ \mathrm{J/cm^3} = 125\ \mathrm{MJ/m^3}$, density $7.8\ \mathrm{g/cm^3}$ ⇒ **16 J/g**.
  - Carbon fibre: $E/V \le 800\ \mathrm{J/cm^3} = 800\ \mathrm{MJ/m^3}$, density $1.75\ \mathrm{g/cm^3}$ ⇒ **460 J/g**.
  - A power bank: $0.137\ \mathrm{MJ} / 220\ \mathrm{g} = 623\ \mathrm{J/g} = 173\ \mathrm{Wh/kg}$ exactly; the deck rounds this to **620 J/g** (and price 189 kr).
  - Energy prices quoted on the slide: lithium $15 000$ /kg, steel $22$ /kg, carbon fibre $30$ /kg.
- **Real flywheels**: friction in the bearings and air drag; a 2-metre-diameter carbon-fibre flywheel with superconducting bearings (Furukawa).

### 1.4 What is NOT covered (website-drift guard)

- **No thermodynamics of storage.** No Carnot efficiency, no exergy, no heat engines, no entropy. The topic treats storage as pure mechanical energy bookkeeping.
- **No electrochemistry.** Batteries appear only as *comparators* on a table (150–300 Wh/kg typical Li-ion, from the official solution note) and as a storage-technology category. No battery models, no capacity/SoC, no round-trip efficiency numbers for batteries.
- **No grid modelling.** No power-flow, no frequency dynamics equations, no market or cost optimisation. The "time scales" table is qualitative.
- **No economics.** Only the three illustrative prices per kg on the "Power Banks versus flywheel" slide, and the 189 kr power-bank price. No LCOE, no cost modelling.
- **No solid-disc stress analysis.** The lecture derives the hoop (thin ring) case only. A disc has a radial stress distribution $\sigma(r)$ that depends on Poisson's ratio and on how the hub constrains the bore; the lecture does not do this, and neither should the website. (See §4.6 and §12.)
- **No generator, motor or power-electronics design.** The connection to the EM block is one slide in a *later* lecture, not here.
- **No non-linear mechanics, no plasticity model beyond "beyond yield you get permanent deformation", no fatigue, no buckling, no rotor dynamics (critical speeds, bearing stiffness, whirl).** The deck mentions "safety factors" but does not develop them.
- **No micro-scale / nano-scale flywheels**, no MEMS, no particle energy storage.
- **Not a laboratory exercise.** There is no flywheel lab in the course; the Theme Day 1 sheet is a paper exercise set (5 points).

---

## 2. Concepts

Six concepts, ordered so that each one uses only earlier ones. Concept 1 and 2 are bridges into neighbouring topics.

### 2.1 Concept A — Energy density as the currency of storage (Bridge)

**Principle.** Storage technologies are compared by *how much energy they hold per unit of mass or per unit of volume*, not by absolute energy. A flywheel, a battery, a pumped-hydro reservoir and a pile of lifted rock are all "energy containers"; the meaningful comparison is energy density (J/kg, J/m³, or Wh/kg) and power density (W/kg) separately. The lecture's own "Power Banks versus flywheel" slide is exactly this comparison.

**Governing equations.**

$$ u \equiv \frac{E}{V} \quad\text{(volumetric energy density)} \qquad [\mathrm{J\,m^{-3}}] \tag{FUNDAMENTAL\ DEFINITION} $$

$$ w \equiv \frac{E}{m} \quad\text{(gravimetric / specific energy)} \qquad [\mathrm{J\,kg^{-1}}] $$

$$ w = \frac{u}{\rho} \qquad\text{with}\ \rho = \frac{m}{V} \qquad\text{(MATHEMATICAL\ IDENTITY)} $$

$$ 1\ \mathrm{Wh} = 3.6\ \mathrm{kJ} \qquad\text{(MATHEMATICAL\ IDENTITY)} $$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| $E$ | stored energy | J | $\mathrm{M\,L^2T^{-2}}$ |
| $V$ | material volume | m³ | $\mathrm{L^3}$ |
| $m$ | mass | kg | $\mathrm{M}$ |
| $\rho$ | material density | kg/m³ | $\mathrm{M\,L^{-3}}$ |
| $u=E/V$ | volumetric energy density | J/m³ | $\mathrm{M\,L^{-1}T^{-2}}$ |
| $w=E/m$ | gravimetric energy density | J/kg | $\mathrm{L^2T^{-2}}$ |
| $P$ | power | W = J/s | $\mathrm{M\,L^2T^{-3}}$ |

**Assumptions and validity.** $w=u/\rho$ is an identity provided $\rho$ is the density of the *whole* stored system, not of one component. For a flywheel the lecture treats the system as the rim material alone (bearings, housing, generator and vacuum vessel are ignored — a real system-level value is lower). The comparison "energy density" is meaningless without the power density: a supercapacitor has low energy density and enormous power density.

**Common misconception.** *"$E/m$ of a flywheel is enormous because it spins at 30 000 rpm."* The rotation rate cancels out of the energy-density limit; what matters is the material's stress limit, and high $\omega$ is paid for with a small radius, which buys nothing extra.

**Exam note.** Not examined directly. Its exam value is as the **organising frame** for MC options: an MC question about a storage technology will offer numbers in J/kg, Wh/kg, J/m³ and J/L, and a candidate who cannot convert and rank them cannot pick the right option. Convert everything to J/kg (or J/m³) before comparing.

---

### 2.2 Concept B — Stress, strain and Young's modulus (Bridge)

**Principle.** Stress is force per unit area; strain is fractional deformation; Young's modulus $Y$ is the material's stiffness in the *linear elastic* regime. Hooke's law for a spring is nothing but the stress–strain relation written for a body of fixed geometry, and the same $F = k\Delta L$ with $k = YA/L$ lets a solid rod be treated as a spring. This is the vocabulary the flywheel derivation is written in.

**Governing equations.**

$$ \sigma \equiv \frac{F}{A} \qquad \text{(FUNDAMENTAL\ DEFINITION)} $$

$$ \epsilon \equiv \frac{\Delta L}{L} \qquad \text{(FUNDAMENTAL\ DEFINITION)} $$

$$ \sigma = Y\,\epsilon \qquad\text{(FUNDAMENTAL\ LAW\ —\ Hooke,\ linear\ elastic\ regime)} $$

$$ F = k\,\Delta L,\qquad k = \frac{Y\,A}{L} \qquad\text{(DERIVED\ FORMULA\ UNDER\ ASSUMPTIONS)} $$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| $\sigma$ | normal (tensile) stress | Pa = N/m² | $\mathrm{M\,L^{-1}T^{-2}}$ |
| $F$ | force | N | $\mathrm{M\,LT^{-2}}$ |
| $A$ | cross-sectional area | m² | $\mathrm{L^2}$ |
| $\epsilon$ | strain (relative elongation) | — (dimensionless) | 1 |
| $\Delta L$ | elongation | m | $\mathrm{L}$ |
| $L$ | original length | m | $\mathrm{L}$ |
| $Y$ | Young's modulus | Pa | $\mathrm{M\,L^{-1}T^{-2}}$ |
| $k$ | spring constant | N/m | $\mathrm{M\,T^{-2}}$ |

**Assumptions and validity.** $\sigma = Y\epsilon$ is a **linear approximation valid only below the proportional limit**; it fails at yield (ductile materials) and at fracture (brittle materials). The lecture is explicit: *"Hookes lov gælder kun i starten"* (Hooke's law holds only at the beginning). $k = YA/L$ additionally assumes a uniform cross-section and uniform strain.

**Common misconception.** *"Young's modulus is the maximum stress a material can withstand."* It is not. $Y$ measures **stiffness** (how much stress per unit strain); the maximum stress is a separate strength parameter. A very stiff material can still be weak.

**Exam note.** The course's table gives the four materials with $Y$, yield strength, ultimate strength and density. The exam-relevant discrimination is **which strength limit applies to which class of material** — see §2.5.

---

### 2.3 Concept C — Rotational kinetic energy of a flywheel

**Principle.** A flywheel stores energy as the rotational kinetic energy of its rim. Because the rim's elements are at different radii they have different linear speeds, so the kinetic energy is obtained either by integrating $v = r\omega$ over the mass distribution, or — far more efficiently — from the moment of inertia: $E = \tfrac12 I\omega^2$.

**Governing equations.**

$$ v = r\omega \qquad\text{(FUNDAMENTAL\ RELATION\ —\ rigid\ rotation)} $$

$$ E = \tfrac12 I\omega^2 \qquad\text{(FUNDAMENTAL\ LAW\ —\ rotational\ kinetic\ energy)} $$

$$ E = \int \tfrac12\, dm\,(r\omega)^2 = \tfrac12 \omega^2 \int r^2\,dm = \tfrac12 I\omega^2 \qquad\text{(DERIVED\ FORMULA\ UNDER\ ASSUMPTIONS)} $$

$$ I = \int r^2\,dm \qquad\text{(FUNDAMENTAL\ DEFINITION)} $$

For the hoop geometry chosen by the lecture (all mass at one radius $R$):

$$ I = mR^2 \qquad\text{(DERIVED\ FORMULA\ UNDER\ ASSUMPTIONS\ —\ thin\ hoop)} $$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| $I$ | moment of inertia about the spin axis | kg·m² | $\mathrm{M\,L^2}$ |
| $\omega$ | angular velocity | rad/s | $\mathrm{T^{-1}}$ |
| $r$ | radial distance from the axis | m | $\mathrm{L}$ |
| $v$ | tangential (peripheral) speed | m/s | $\mathrm{LT^{-1}}$ |
| $R$ | flywheel radius | m | $\mathrm{L}$ |

**Assumptions and validity.** Rigid-body rotation about a fixed axis; the hoop result $I = mR^2$ requires the mass to be concentrated in a thin ring at $R$ (real rims are thick, which is exactly why the disc comparison in §4.6 matters). $E = \tfrac12 I\omega^2$ needs no further assumption.

**Common misconception.** *"$E = \tfrac12 mv^2$ with $v = \omega R$."* For a flywheel this is **wrong by a factor of two** unless all the mass really is at $R$: $\tfrac12 mv^2 = \tfrac12 mR^2\omega^2$, whereas $E = \tfrac12 I\omega^2 = \tfrac12 mR^2\omega^2$ only for a hoop, and $E = \tfrac14 mR^2\omega^2$ for a solid disc. For the disc, $v$ of the *rim* overstates the kinetic energy of the *body*.

**Exam note.** The **solid-disc** moment of inertia $I = \tfrac12 mR^2$ and the hoop $I = mR^2$ are standard exam items in the rotation block (see §11 for the exact papers and question numbers). Getting the moment of inertia right is the single most common rotation mistake, and the flywheel lecture is where it bites.

---

### 2.4 Concept D — The stress in a rotating hoop

**Principle.** When a hoop rotates, each mass element must be pulled inward by its neighbours. The two "arms" of material on either side of a cut must therefore carry a **tension** that supplies the centripetal force. That tension is a tensile stress in the material, and it grows as $\omega^2$ — which is why a flywheel has a hard rotation-rate limit.

**Governing equations.**

$$ \sigma = \rho R^2\omega^2 = \rho v^2 \qquad\text{(DERIVED\ FORMULA\ UNDER\ ASSUMPTIONS\ —\ thin\ hoop)} $$

$$ F_{\text{net}} = \frac{mv^2}{R} = mR\omega^2 \qquad\text{(FUNDAMENTAL\ LAW\ —\ centripetal\ force)} $$

$$ \sigma_{\max,\text{applied}} = \frac{T}{A} \qquad\text{(FUNDAMENTAL\ DEFINITION)} $$

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| $\sigma$ | hoop (circumferential) tensile stress in the rim | Pa | $\mathrm{M\,L^{-1}T^{-2}}$ |
| $T$ | tensile force carried by the rim ("tension") | N | $\mathrm{M\,LT^{-2}}$ |
| $\rho$ | material density | kg/m³ | $\mathrm{M\,L^{-3}}$ |
| $\omega$ | angular velocity | rad/s | $\mathrm{T^{-1}}$ |
| $R$ | flywheel radius | m | $\mathrm{L}$ |
| $v=R\omega$ | peripheral speed | m/s | $\mathrm{LT^{-1}}$ |

**Assumptions and validity.** Valid for a **thin hoop** (ring) of uniform density, uniform cross-section, rotating steadily, with no hub constraint, neglecting gravity and neglect of the radial stress. A real flywheel has a bore and a hub, a finite rim thickness, and Poisson-ratio effects, so the true stress distribution differs; the lecture's result is an **idealised upper bound on the achievable energy density**.

**Common misconception.** *"The stress grows linearly with $\omega$, so doubling the speed doubles the stress."* It grows as $\omega^2$: doubling the speed quadruples the stress and quadruples the stored energy. This is the single most consequential error in the whole topic, because the design limit is a stress limit.

**Exam note.** The deck's own Task 4 is exactly this: *"Considering the expression $\sigma = \rho R^2\omega^2$, calculate the critical speed at which the material in the flywheel is actually moving when $\sigma = \sigma_{\max}$."* See §5.4.

---

### 2.5 Concept E — Which strength limit governs (yield vs ultimate)

**Principle.** A material has **two** strength numbers. The **yield strength** $\sigma_d$ is where permanent (plastic) deformation begins. The **ultimate tensile strength** $\sigma_m$ is the maximum stress the material can carry before it fractures. A ductile material (steel, aluminium) is limited in service by yielding; a brittle material (glass, ceramics, cast iron, fibre composites) has no yield point and is limited by its ultimate strength. The lecture's design rule is $\sigma < \sigma_{\text{allow}}$, with safety factors on top of the tabulated maximum.

**Governing equations.**

$$ \sigma_d = \text{yield strength},\qquad \sigma_m = \text{ultimate tensile strength} \qquad\text{(FUNDAMENTAL\ DEFINITIONS)} $$

$$ \sigma_{\text{allow}} = \frac{\sigma_{\text{tabulated}}}{n_{\text{safety}}},\qquad n_{\text{safety}} > 1 \qquad\text{(DERIVED\ FORMULA\ UNDER\ ASSUMPTIONS\ —\ engineering\ rule)} $$

$$ \omega_{\max} = \sqrt{\frac{\sigma_{\text{allow}}}{\rho R^2}} \qquad\text{(DERIVED\ FORMULA\ UNDER\ ASSUMPTIONS)} $$

**Course material table** (from `allSlides_Efter_10060_Flywheel_F13_pdf.txt`; `$Y$` in units of $10^{10}\ \mathrm{N/m^2}$, $\rho$ in units of $10^{3}\ \mathrm{kg/m^3}$):

| Material | $Y$ $[10^{10}\,\mathrm{N/m^2}]$ | $\sigma_d$ (yield) [MPa] | $\sigma_m$ (ultimate) [MPa] | $\rho$ $[10^{3}\,\mathrm{kg/m^3}]$ | $\Delta L$ [mm] (= $FL/(YA)$, a consistency check on the $Y$ column — see §12) |
|---|---|---|---|---|---|
| Steel | 20 | 250 | 400 | 7.8 | 0.3 |
| Aluminium (alloy 2014-T6) | 7.0 | 414 | 483 | 2.8 | 0.9 |
| Carbon fibre (laminate) | ca. 7–15 | – | 1600 | 1.75 | 0.6 |
| Nylon 6/6 | 0.2–0.4 | 45 | 75 | 1.15 | 21 |

**Definitions.**

| Symbol | Meaning | SI unit | SI dimension |
|---|---|---|---|
| $\sigma_d$ | yield strength | Pa | $\mathrm{M\,L^{-1}T^{-2}}$ |
| $\sigma_m$ | ultimate tensile strength | Pa | $\mathrm{M\,L^{-1}T^{-2}}$ |
| $\sigma_{\text{allow}}$ | design allowable stress | Pa | $\mathrm{M\,L^{-1}T^{-2}}$ |
| $n_{\text{safety}}$ | safety factor (dimensionless) | — | 1 |

**Assumptions and validity.** The table values are typical room-temperature values for the named grades; the course's exercise sheet explicitly asks the student to *look up* their own values, so the table is illustrative, not a database. The deck's example numbers (steel 250 MPa, carbon fibre 1600 MPa) are taken from the **yield** column for steel and the **ultimate** column for carbon fibre — a deliberate choice that encodes the "which limit governs" rule.

**Common misconception.** *"The maximum stress a material can take is its ultimate tensile strength, so use that for the flywheel."* For **ductile** materials that is wrong: once the rim yields it deforms permanently, the wheel goes out of balance (the deck: *"Hvis et duktilt svinghjul fejler, kan det først deformere og blive ubalanceret"*), and a spinning out-of-balance wheel is far more dangerous than a static one. The deck's rule: ductile ⇒ design to **yield strength**; brittle ⇒ design to **ultimate strength**.

**Exam note.** The deck also carries the "$\sigma$ vs $\epsilon$" curve with the reversible-strain region shaded below $\sigma_{\max}$, and the note that near fracture there is *"ujævn deformation (necking)"* — an MC option may test that beyond yield the deformation is permanent, i.e. $\epsilon$ does not return to zero on unloading.

---

### 2.6 Concept F — The energy-density limit of a flywheel, and how it compares

**Principle.** Combining the stress limit with the kinetic energy of the same body gives a limit that is **independent of radius and rotation rate**:

$$ \boxed{\;\frac{E}{V} \le \frac{\sigma_{\max}}{2}\;,\qquad \frac{E}{m} \le \frac{\sigma_{\max}}{2\rho}\;} $$

The course's own framing of why this matters: *"Remarkable result: The energy per volume depends only on the stress in the material! I.e. it does not depend on material density, flywheel radius or rotational speed."*

**Governing equations.**

$$ \frac{E}{V} = \frac{\sigma_{\max}}{2} \qquad\text{(DERIVED\ FORMULA\ UNDER\ ASSUMPTIONS\ —\ thin\ hoop,\ ideal)} $$

$$ \frac{E}{m} = \frac{\sigma_{\max}}{2\rho} \qquad\text{(DERIVED\ FORMULA\ UNDER\ ASSUMPTIONS\ —\ thin\ hoop,\ ideal)} $$

$$ \frac{E}{m} = \frac{E}{V}\cdot\frac{1}{\rho} \qquad\text{(MATHEMATICAL\ IDENTITY)} $$

**Definitions.** As in §2.1 and §2.4; the only new symbol is $\sigma_{\max}$, the allowable stress of the rim material (Pa).

**Assumptions and validity.** The upper bound is attained only in the idealisation: thin hoop, uniform density, perfectly elastic/strong material, no safety factor, no bearings, no generator, no containment. Real flywheels achieve a fraction of it, and the *system* energy density (including the vacuum vessel and bearings) is lower still.

**Common misconception.** *"A flywheel is a battery replacement."* The gravimetric energy density of the best flywheels (composite, ~460 J/g = 460 kJ/kg = 128 Wh/kg) is at the **low** end of modern Li-ion (150–300 Wh/kg per the official solution note), while flywheels win decisively on **power density, cycle life and response time** (sub-second). The deck's own map puts flywheels in the minute and sub-second columns, not the day-night column.

**Exam note.** The lecture's final slide is a **3-minute quiz** ("Power Banks/flywheel versus mars bar — What is the energy/mass in a mars bar?"), i.e. the course itself treats the numerical comparison as the assessed outcome of the lecture. Expect a ranking question.

---
## 3. Equation catalogue

Every equation the topic needs, including the rearrangements the exercise sheets ask for. "Derived in" refers to §4.

| # | Symbol | Equation | Physical meaning | SI unit | SI dimension | Validity condition | Derived in |
|---|---|---|---|---|---|---|---|
| 1 | $u$ | $u = E/V$ | volumetric energy density | J/m³ | $\mathrm{M\,L^{-1}T^{-2}}$ | any system; $\rho$ must be the *system* density | §2.1 |
| 2 | $w$ | $w = E/m$ | gravimetric (specific) energy density | J/kg | $\mathrm{L^2T^{-2}}$ | any system | §2.1 |
| 3 | — | $w = u/\rho$ | convert volumetric to gravimetric | J/kg | $\mathrm{L^2T^{-2}}$ | identity if $\rho$ is the system density | §2.1 |
| 4 | — | $1\ \mathrm{Wh} = 3.6\ \mathrm{kJ}$ | unit conversion used by the lecture | — | — | identity | §2.1 |
| 5 | $\sigma$ | $\sigma = F/A$ | normal tensile stress | Pa | $\mathrm{M\,L^{-1}T^{-2}}$ | definition; uniform stress over the area | §2.2 |
| 6 | $\epsilon$ | $\epsilon = \Delta L/L$ | longitudinal strain | — | 1 | definition; small-strain | §2.2 |
| 7 | $Y$ | $\sigma = Y\epsilon$ | Hooke's law in material form | Pa | $\mathrm{M\,L^{-1}T^{-2}}$ | **linear elastic regime only** (below yield / below fracture) | §2.2 |
| 8 | $k$ | $k = YA/L$ | spring constant of a uniform rod of area $A$, length $L$ | N/m | $\mathrm{M\,T^{-2}}$ | uniform section, uniform strain, linear elastic | §2.2, §4.1 |
| 9 | — | $F = k\,\Delta L$ | Hooke's law | N | $\mathrm{M\,LT^{-2}}$ | linear elastic only | §2.2 |
| 10 | $I$ | $I = \int r^2\,dm$ | moment of inertia about the spin axis | kg·m² | $\mathrm{M\,L^2}$ | rigid body, fixed axis | §2.3 |
| 11 | — | $v = r\omega$ | peripheral speed | m/s | $\mathrm{LT^{-1}}$ | rigid rotation about a fixed axis | §2.3 |
| 12 | $E$ | $E = \tfrac12 I\omega^2$ | rotational kinetic energy | J | $\mathrm{M\,L^2T^{-2}}$ | rigid body, fixed axis | §2.3, §4.2 |
| 13 | $I$ | $I = mR^2$ | moment of inertia of a **thin hoop** | kg·m² | $\mathrm{M\,L^2}$ | thin hoop, all mass at radius $R$ | §2.3 |
| 14 | $I$ | $I = \tfrac12 mR^2$ | moment of inertia of a **uniform solid disc** | kg·m² | $\mathrm{M\,L^2}$ | uniform solid disc about its symmetry axis | §4.6 |
| 15 | $F_c$ | $F_c = mv^2/R = mR\omega^2$ | centripetal force | N | $\mathrm{M\,LT^{-2}}$ | uniform circular motion | §4.1 |
| 16 | $\sigma$ | $\sigma = \rho R^2\omega^2$ | hoop tensile stress in a rotating thin ring | Pa | $\mathrm{M\,L^{-1}T^{-2}}$ | thin hoop, uniform $\rho$, steady rotation, no hub constraint | §4.1 |
| 17 | $\sigma$ | $\sigma = \rho v^2$ | same, written with the peripheral speed | Pa | $\mathrm{M\,L^{-1}T^{-2}}$ | as #16 | §4.1, §4.4 |
| 18 | $T$ | $T = \sigma A$ | tensile force carried by the rim | N | $\mathrm{M\,LT^{-2}}$ | uniform stress in the cross-section | §4.1 |
| 19 | $\omega_{\max}$ | $\omega_{\max} = \sqrt{\sigma_{\max}/(\rho R^2)}$ | maximum admissible angular velocity | rad/s | $\mathrm{T^{-1}}$ | as #16, with $\sigma_{\max}$ the *allowable* stress | §4.4 |
| 20 | $v_{\max}$ | $v_{\max} = \sqrt{\sigma_{\max}/\rho}$ | maximum admissible peripheral speed | m/s | $\mathrm{LT^{-1}}$ | as #16 | §4.4 |
| 21 | $u_{\max}$ | $E/V = \sigma_{\max}/2$ | maximum volumetric energy density | J/m³ | $\mathrm{M\,L^{-1}T^{-2}}$ | ideal thin hoop at its stress limit | §4.3 |
| 22 | $w_{\max}$ | $E/m = \sigma_{\max}/(2\rho)$ | maximum gravimetric energy density | J/kg | $\mathrm{L^2T^{-2}}$ | ideal thin hoop at its stress limit | §4.3 |
| 23 | $E_{\max}$ | $E_{\max} = \tfrac12 mR^2\omega_{\max}^2 = m\,\sigma_{\max}/(2\rho)$ | total energy of a flywheel of mass $m$ at its stress limit | J | $\mathrm{M\,L^2T^{-2}}$ | as #21 | §4.3 |
| 24 | $\Delta r$ | $\Delta r = \rho R^3\omega^2/Y$ | radial expansion of the rotating ring | m | $\mathrm{L}$ | linear elastic regime of the ring | §4.5 |
| 25 | $E_p$ | $E_p = mgh$ | gravitational potential energy (Task-3 comparator) | J | $\mathrm{M\,L^2T^{-2}}$ | uniform $g$, constant $g$ over the height | §4.7 |
| 26 | — | $\sigma_{\text{allow}} = \sigma_{\text{tabulated}}/n$ | design stress with a safety factor | Pa | $\mathrm{M\,L^{-1}T^{-2}}$ | engineering rule, $n>1$ | §2.5 |
| 27 | — | $\tau = rF\sin\theta$ | torque (used for the bearing/brake losses) | N·m | $\mathrm{M\,L^2T^{-2}}$ | definition | §2.3 (formula booklet) |
| 28 | — | $\tau = I\alpha$ | Newton's 2nd law for rotation | N·m | $\mathrm{M\,L^2T^{-2}}$ | rigid body, fixed axis | §2.3 (formula booklet) |
| 29 | — | $W = \Delta K = \tfrac12 I(\omega_2^2-\omega_1^2)$ | work–energy theorem for rotation | J | $\mathrm{M\,L^2T^{-2}}$ | rigid body, fixed axis | §2.3 (formula booklet) |

**Rearrangements the exercise sheets actually ask for**

| Asked for | Rearrangement of | Result |
|---|---|---|
| volumetric energy density from a material | #21 | $E/V = \sigma/2$ — e.g. steel $250\ \mathrm{MPa} \Rightarrow 125\ \mathrm{MJ/m^3}$ |
| gravimetric energy density from a material | #22 | $E/m = \sigma/(2\rho)$ — e.g. steel $250\ \mathrm{MPa},\,7800\ \mathrm{kg/m^3} \Rightarrow 1.60\times10^4\ \mathrm{J/kg}$ |
| energy in Wh/kg | #22 + #4 | $E/m\ [\mathrm{Wh/kg}] = \sigma/(2\rho)/3600$ |
| critical peripheral speed (Theme Day 1 Task 4) | #17 | $v = \sqrt{\sigma/\rho}$ |
| critical angular velocity | #16 | $\omega = \sqrt{\sigma/(\rho R^2)}$ |
| stored energy of a given flywheel | #12 + #19 | $E = \tfrac12 mR^2\omega_{\max}^2$ |
| required radius for a given $\omega$ | #16 | $R = \sqrt{\sigma/(\rho\omega^2)}$ |
| required mass for a given energy | #23 | $m = 2\rho E/\sigma_{\max}$ |
| comparison with lifting | #25 | $E_p = mgh$ |

---

## 4. Derivations

### 4.1 D1 — Tensile stress in a rotating hoop: $\sigma = \rho R^2\omega^2$

**Starting point.** Newton's 2nd law for a mass element in uniform circular motion ($F_c = mv^2/R$), Hooke's law for the material ($F = k\Delta L$, $k = YA/L$), and the definition of stress ($\sigma = F/A$).

**Mathematical assumptions.**
1. The flywheel is a **thin ring (hoop/ribbon)** of radius $R$, uniform density $\rho$, uniform cross-sectional area $A$.
2. Rotation is **steady** (constant $\omega$), so the acceleration of every element is purely centripetal.
3. The ring is modelled as a chain of small masses joined by elastic segments ("springs") of length $L$, area $A$ and spring constant $k = YA/L$ — this is the lecture's own model.
4. The angle $\theta$ subtended by one segment is **small**, so $\sin(\theta/2)\approx\theta/2$ (the deck tabulates the error of the related approximation $\sin\theta \approx \theta$: 0.51 % at $\theta = 1^\circ$, 4.5 % at $30^\circ$, 36 % at $90^\circ$; the half-angle actually used here has an error four times smaller, e.g. 0.0013 % at a 1\degree segment).
5. Linear elasticity: $\sigma = Y\epsilon$.

**Step-by-step algebra.**

*Step 1 — force balance on one mass.* A mass $m$ sits between two neighbours. Each neighbour pulls along a chord of half-angle $\theta/2$, so the inward (centripetal) component is $2k\Delta L\sin(\theta/2)$:

$$ mR\omega^2 = 2k\,\Delta L\,\sin\!\left(\frac{\theta}{2}\right) \tag{1} $$

(the mass is at radius $R$; its speed is $R\omega$).

*Step 2 — small-angle approximation.* With $\sin(\theta/2)\approx\theta/2$:

$$ mR\omega^2 \approx 2k\,\Delta L\cdot\frac{\theta}{2} = k\,\Delta L\,\theta \tag{2} $$

*Step 3 — pass to the continuum.* Replace $m\to\mathrm{d}m$ and $\theta\to\mathrm{d}\theta$:

$$ \mathrm{d}m\,R\omega^2 = k\,\Delta L\,\mathrm{d}\theta \tag{3} $$

*Step 4 — mass element.* A ribbon of area $A$ and radius $R$ subtending $\mathrm{d}\theta$ has volume $A\,R\,\mathrm{d}\theta$, so

$$ \mathrm{d}m = \rho\,A\,R\,\mathrm{d}\theta \tag{4} $$

*Step 5 — substitute and cancel $\mathrm{d}\theta$.* Inserting (4) into (3):

$$ \rho\,A\,R\,\mathrm{d}\theta\cdot R\omega^2 = k\,\Delta L\,\mathrm{d}\theta
\;\Longrightarrow\;
\rho\,A\,R^2\omega^2 = k\,\Delta L \tag{5} $$

*Step 6 — use the spring constant of the segment.* $k = YA/L$:

$$ \rho\,A\,R^2\omega^2 = \frac{YA}{L}\,\Delta L = YA\cdot\frac{\Delta L}{L} = YA\,\epsilon \tag{6} $$

*Step 7 — divide by $A$ and identify the stress.* Since $\sigma = Y\epsilon$:

$$ \rho\,R^2\omega^2 = \sigma \qquad\Longrightarrow\qquad \boxed{\sigma = \rho R^2\omega^2} \tag{7} $$

*Step 8 — write it with the peripheral speed.* Using $v = R\omega$:

$$ \sigma = \rho(R\omega)^2 = \rho v^2 \tag{8} $$

**Final expression.** $\sigma = \rho R^2\omega^2 = \rho v^2$.

**Physical interpretation.** The rim is in tension because it has to hold the material inward. The tension per unit area equals the mass density times the square of the peripheral speed — i.e. the rim is being "flung" at the material's own inertial pressure. Doubling the speed quadruples the stress.

**Where the derivation breaks down.** (i) The $\sin(\theta/2)\approx\theta/2$ step is exact only in the continuum limit; for a real wheel with a finite number of segments it is an approximation whose error is set by the segment angular size. (ii) A real rim has finite thickness and a hub; the stress is not uniform and includes a radial component. (iii) Poisson's ratio and the stress state at the bore are ignored. (iv) The model assumes the material stays in the linear-elastic regime; past yield, $\sigma = Y\epsilon$ no longer holds and the wheel deforms permanently. (v) It ignores the wheel's own weight and any gyroscopic effects.

### 4.2 D2 — Rotational kinetic energy of a hoop: $E = \tfrac12 mR^2\omega^2$

**Starting point.** $E = \int \tfrac12\,v^2\,\mathrm{d}m$ with $v = r\omega$; the moment of inertia $I = \int r^2\mathrm{d}m$.

**Mathematical assumptions.** Rigid rotation about a fixed axis; all mass of the hoop at radius $R$.

**Step-by-step algebra.**

$$ E = \int \tfrac12 (r\omega)^2\,\mathrm{d}m = \tfrac12\omega^2 \int r^2\,\mathrm{d}m = \tfrac12 \omega^2 I \tag{1} $$

For a hoop, $r = R$ for every element:

$$ I = \int R^2\,\mathrm{d}m = R^2\int \mathrm{d}m = mR^2 \tag{2} $$

$$ E = \tfrac12 mR^2\omega^2 \tag{3} $$

and, using $v = R\omega$:

$$ E = \tfrac12 m v^2 \tag{4} $$

**Final expression.** $E = \tfrac12 I\omega^2 = \tfrac12 mR^2\omega^2 = \tfrac12 m v^2$ for a hoop.

**Physical interpretation.** For a hoop the *rim* speed is the speed of every element, so the familiar $E = \tfrac12 mv^2$ happens to be correct with $v$ = peripheral speed. For a disc it is not (see §4.6).

**Where the derivation breaks down.** $E = \tfrac12 mv^2$ with $v$ = rim speed overstates the energy of any body whose mass is not all at the rim — the disc gives $E = \tfrac14 mv_{\text{rim}}^2$.

### 4.3 D3 — The energy-density limit: $E/V = \sigma_{\max}/2$ and $E/m = \sigma_{\max}/(2\rho)$

**Starting point.** D1 ($\sigma = \rho R^2\omega^2$) and D2 ($E = \tfrac12 mR^2\omega^2$).

**Mathematical assumptions.** The wheel is at its stress limit $\sigma = \sigma_{\max}$; the same material occupies the whole rim; ideal thin hoop.

**Step-by-step algebra.**

*Step 1 — eliminate $\omega$ between the two relations.*

From D1: $\rho R^2\omega^2 = \sigma_{\max}$, so $R^2\omega^2 = \sigma_{\max}/\rho$.

*Step 2 — substitute into the energy.*

$$ E = \tfrac12 mR^2\omega^2 = \tfrac12 m\cdot\frac{\sigma_{\max}}{\rho} \tag{1} $$

*Step 3 — replace $m/\rho$ by the volume.*

Since $m = \rho V$:

$$ \frac{m}{\rho} = \frac{\rho V}{\rho} = V \qquad\Longrightarrow\qquad E = \tfrac12 \sigma_{\max} V \tag{2} $$

**Final expression.**

$$ \boxed{\frac{E}{V} = \frac{\sigma_{\max}}{2}} \qquad\boxed{\frac{E}{m} = \frac{\sigma_{\max}}{2\rho}} $$

**Physical interpretation.** The *volumetric* energy density is fixed by the material's strength alone: doubling the material strength doubles the energy per litre. Nothing about the wheel's radius or speed changes this ceiling — a bigger wheel at a lower speed stores the same energy per litre. This is the lecture's "remarkable result" and it is what makes flywheels a *materials* problem rather than a *mechanics* problem.

**Where the derivation breaks down.** The result is an **upper bound** reached only if (i) the rim is a thin hoop, (ii) the whole rim is at exactly $\sigma_{\max}$ simultaneously (a real rim has a non-uniform stress and a safety factor $n>1$), and (iii) no other mass (bearings, generator, vacuum vessel) is counted. Real system-level values are several times lower.

### 4.4 D4 — Critical rotation speed: $\omega_{\max}$ and $v_{\max}$

**Starting point.** D1 ($\sigma = \rho R^2\omega^2$), set equal to the allowable stress.

**Mathematical assumptions.** Steady rotation; the allowable stress $\sigma_{\max}$ is the yield strength for ductile materials and the ultimate strength for brittle ones, divided by a safety factor $n$.

**Step-by-step algebra.**

$$ \sigma_{\max} = \rho R^2\omega_{\max}^2 $$

$$ \omega_{\max}^2 = \frac{\sigma_{\max}}{\rho R^2} \qquad\Longrightarrow\qquad \boxed{\omega_{\max} = \sqrt{\frac{\sigma_{\max}}{\rho R^2}}} \tag{1} $$

With the peripheral speed $v = R\omega$:

$$ v_{\max}^2 = R^2\omega_{\max}^2 = \frac{\sigma_{\max}}{\rho} \qquad\Longrightarrow\qquad \boxed{v_{\max} = \sqrt{\frac{\sigma_{\max}}{\rho}}} \tag{2} $$

Both roots of the square are possible in principle; only the positive one is physical ($\omega \ge 0$, $v \ge 0$).

**Final expression.** $\omega_{\max} = \sqrt{\sigma_{\max}/(\rho R^2)}$ rad/s; $v_{\max} = \sqrt{\sigma_{\max}/\rho}$ m/s.

**Physical interpretation.** The peripheral-speed limit depends **only on the material**; the radius and the rotation rate trade against each other as $R\omega = v$. A small wheel must spin faster to reach the same rim speed. Note that $v_{\max}$ for steel with $\sigma_{\max}=250$ MPa and $\rho = 7800$ kg/m³ is $\sqrt{250\times10^6/7800} = 179$ m/s; with the high-strength steel used in the official solution ($\sigma = 1.5$ GPa, $\rho = 7850$ kg/m³) it is 437 m/s.

**Where the derivation breaks down.** It gives a *necessary* condition (the rim must not burst). It does not check other limits: bearing and windage drag (which set the *usable* energy), the containment structure, or rotor-dynamic critical speeds.

### 4.5 D5 — How much does a rotating ring expand? $\Delta r = \rho R^3\omega^2/Y$

**Starting point.** The lecture's question *"how much can it expand before it breaks?"*, answered with the same chain as D1.

**Mathematical assumptions.** Linear elasticity; the ring is a thin hoop that expands uniformly (circumference and radius grow by the same relative amount, $\Delta L/L = \Delta r/r$); small strain.

**Step-by-step algebra.**

*Step 1 — relative elongation equals relative radial growth.*

$$ \epsilon = \frac{\Delta L}{L} = \frac{\Delta r}{r} \qquad\Longrightarrow\qquad \Delta r = r\,\epsilon \tag{1} $$

*Step 2 — use Hooke.* $\epsilon = \sigma/Y$:

$$ \Delta r = r\cdot\frac{\sigma}{Y} \tag{2} $$

*Step 3 — insert the rotation-induced stress from D1.* With $\sigma = \rho r^2\omega^2$:

$$ \Delta r = r\cdot\frac{\rho r^2\omega^2}{Y} = \boxed{\frac{\rho r^3\omega^2}{Y}} \tag{3} $$

*Step 4 — the breaking limit.* Setting $\sigma = \sigma_{\max}$:

$$ \Delta r_{\max} = \frac{\sigma_{\max}\,r}{Y} \tag{4} $$

**Final expression.** $\Delta r = \rho r^3\omega^2/Y$; the ring may not expand elastically by more than $\Delta r_{\max} = \sigma_{\max} r/Y$.

**Physical interpretation.** Because $Y$ is enormous compared with $\sigma_{\max}$, the allowable expansion is a small fraction of a percent: for steel, $Y = 2.0\times10^{11}$ Pa and $\sigma_{\max}=250$ MPa give $\epsilon_{\max} = 1.25\times10^{-3}$, i.e. 1.25 mm on a 1 m radius. The elastic range is tiny; the strength of the material, not its stiffness, is what limits the flywheel.

**Where the derivation breaks down.** Past the proportional limit the relation $\sigma = Y\epsilon$ fails; for a ductile material the ring keeps stretching plastically (and goes out of balance), for a brittle one it fractures. The uniform-expansion assumption also ignores that a real rim is constrained by its hub.

### 4.6 D6 — Hoop versus solid disc: why the hoop wins

**Starting point.** D2 and the standard moments of inertia.

**Mathematical assumptions.** Same mass $m$, same outer radius $R$, same $\omega$; the disc is a uniform solid cylinder of thickness $t$ with $m = \rho\pi R^2 t$.

**Step-by-step algebra.**

*Step 1 — hoop.* $I_{\text{hoop}} = mR^2$, so

$$ E_{\text{hoop}} = \tfrac12 mR^2\omega^2 \tag{1} $$

*Step 2 — solid disc.* $I_{\text{disc}} = \tfrac12 mR^2$, so

$$ E_{\text{disc}} = \tfrac12\cdot\tfrac12 mR^2\omega^2 = \tfrac14 mR^2\omega^2 \tag{2} $$

*Step 3 — ratio.*

$$ \frac{E_{\text{disc}}}{E_{\text{hoop}}} = \frac{\tfrac14}{\tfrac12} = \frac12 \tag{3} $$

*Step 4 — physical reason.* A disc's mass is distributed as $\mathrm{d}m \propto r\,\mathrm{d}r$, so the *mean* of $r^2$ is $\langle r^2\rangle = R^2/2$ instead of $R^2$. A hoop puts essentially all its mass at the largest radius and therefore at the largest speed.

**Final expression.** At equal mass, radius and $\omega$, a solid disc stores **half** the energy of a hoop.

**Course answer.** The official Theme Day 1 solution states: *"A solid disk has lower energy density than an ideal thin hoop because much of its mass is located closer to the axis where the speed is lower. A hoop places nearly all mass at the largest radius and therefore stores more energy per kilogram."*

**Where this derivation breaks down / what it does not settle.** The comparison above holds at equal $\omega$. A complete comparison at equal *stress limit* needs the radial stress distribution in a solid disc, $\sigma_\theta(r) \propto \rho\omega^2 r^2$ with a Poisson-ratio prefactor and a hub constraint at the bore, which the lecture does not treat. The safe course-level statement is the one above (equal mass, equal radius, equal speed ⇒ hoop stores 2× the energy) plus the qualitative course conclusion. **Do not** present a "disc vs hoop" gravimetric energy density ratio as if it were derived from the lecture.

### 4.7 D7 — Kinetic energy versus gravitational potential energy (Theme Day 1 Task 3)

**Starting point.** $E_p = mgh$ (gravitation topic) and the flywheel result $E = m\,\sigma_{\max}/(2\rho)$.

**Mathematical assumptions.** Constant $g = 9.81\ \mathrm{m/s^2}$ over the height; the flywheel is at its stress limit; the *same mass* of material is compared in both cases (this is the key: the comparison is mass-to-mass, not volume-to-volume).

**Step-by-step algebra.**

*Step 1 — the lifted mass.*

$$ E_p = mgh = 1000\ \mathrm{kg}\times 9.81\ \mathrm{m/s^2}\times 1000\ \mathrm{m} = 9.81\times10^6\ \mathrm{J} = 2.72\ \mathrm{kWh} \tag{1} $$

*Step 2 — the flywheel of the same mass.* Using the official high-strength steel ($\sigma = 1.5\times10^9$ Pa, $\rho = 7850$ kg/m³):

$$ w = \frac{\sigma}{2\rho} = \frac{1.5\times10^9}{2\times7850} = 9.554\times10^4\ \mathrm{J/kg} \tag{2} $$

$$ E_{\text{flywheel}} = w\,m = 9.554\times10^4\times 1000 = 9.554\times10^7\ \mathrm{J} = 26.5\ \mathrm{kWh} \tag{3} $$

*Step 3 — the ratio.*

$$ \frac{E_{\text{flywheel}}}{E_p} = \frac{9.554\times10^7}{9.81\times10^6} = 9.74 \approx 10 \tag{4} $$

**Final expression.** The steel flywheel stores about **ten times** more energy than lifting the same mass by 1 km — matching the official solution's wording *"roughly ten times more energy"*.

**Physical interpretation.** Gravity storage is *terrible*: it needs a mountain, and the energy per kilogram is just $gh = 9.81\ \mathrm{kJ/kg}$ for a 1 km lift. A flywheel reaches $9.6\times10^4\ \mathrm{J/kg}$ — a factor $\approx 9.7$ larger — because the material's *strength*, not the material's *mass*, does the work.

**Where the derivation breaks down.** It compares **mass-to-mass**. Volumetrically the comparison is even more lopsided (concrete dam ≈ 3 kJ/m³ vs steel flywheel 125 MJ/m³), but the mass-to-mass comparison is the one the exercise sheet asks for, and it is the fair one for a "same 1 tonne of material" question.

### 4.8 D8 — From a given wheel to its stored energy (design inversion)

**Starting point.** D4 ($\omega_{\max}$) and D2 ($E = \tfrac12 I\omega^2$).

**Mathematical assumptions.** Ideal thin hoop; the wheel is run at exactly its stress-limited speed; no losses.

**Step-by-step algebra.**

$$ \omega_{\max} = \sqrt{\frac{\sigma_{\max}}{\rho R^2}} \tag{1} $$

$$ E_{\max} = \tfrac12 mR^2\omega_{\max}^2 = \tfrac12 mR^2\cdot\frac{\sigma_{\max}}{\rho R^2} = \frac{m\,\sigma_{\max}}{2\rho} \tag{2} $$

**Final expression.** $E_{\max} = m\,\sigma_{\max}/(2\rho)$ — **independent of $R$**, as it must be, since $R$ only sets the *speed* needed, not the energy.

**Physical interpretation.** This is why flywheel designers talk about *specific energy* and *peripheral speed* rather than about size: given a material, the mass fixes the energy and the radius fixes the rpm.

**Where the derivation breaks down.** Losses (bearing friction, windage, vacuum, generator efficiency) mean only a fraction of $E_{\max}$ is deliverable. The deck's "Real world flywheels?" slide names the two friction sources: bearing friction and air drag.

---
## 5. Problem categories

Six distinct problem types, five of them from the *Theme Day 1* sheet (`project/extracted/text/Exercises_and_Solutions_Theme_Day_1_problems_pdf.txt`, 5 points) and one bridge category from the autumn weekly problem sets. Official answers are taken from the course's own solution generator, `project/extracted/notebooks/content_Sustainability_flywheels_ipynb.txt` (the notebook that renders `Theme_Day_1_Solutions.pdf`).

The official solution uses these three material data sets (the sheet asks the student to *look them up*; the solution fixes them):

| Material | $\sigma$ used [Pa] | $\rho$ used [kg/m³] |
|---|---|---|
| High-strength steel | $1.5\times10^{9}$ | 7850 |
| Aluminium alloy | $5.0\times10^{8}$ | 2700 |
| Fibreglass composite | $1.0\times10^{9}$ | 1900 |

### 5.1 PC-A — Volumetric energy density of a flywheel (Theme Day 1, Task 1)

**Recognition.** The question mentions a material, asks for "energy density" **per volume** (J/m³ or J/cm³ or MJ/m³), and the flywheel context. Given: an allowable tensile stress (or a material to look up). Asked: the maximum energy per unit volume of the flywheel.

**Method.** Use $E/V = \sigma/2$ (D3). Purely algebraic; no radius, no speed, no mass needed. This is the *headline* result of the lecture, so the recognisable giveaway is that **no other data is needed**.

**Solution steps (worked example — steel, official data).**
1. Take the allowable tensile stress $\sigma = 1.5\times10^{9}$ Pa.
2. Apply $E/V = \sigma/2$: $E/V = 1.5\times10^{9}/2 = 7.5\times10^{8}$ J/m³.
3. Convert if the answer is wanted in J/cm³: $7.5\times10^{8}\ \mathrm{J/m^3} = 750\ \mathrm{J/cm^3}$ (divide by $10^{6}$).
4. State the assumption: thin hoop, ideal, at the stress limit.

**Official answer:** steel $7.50\times10^{8}$ J/m³; aluminium alloy $2.50\times10^{8}$ J/m³; fibreglass composite $5.00\times10^{8}$ J/m³.

**Verification.** Dimensionally $[\mathrm{Pa}] = \mathrm{J/m^3}$ ✓. Limiting case: if the material had zero strength, $E/V \to 0$ ✓. Sanity: $7.5\times10^8$ J/m³ = 750 J/cm³, the same order as the deck's quoted 125 MJ/m³ (steel at 250 MPa) — the official set simply uses a stronger steel.

**Common mistakes.** (i) Forgetting the ½ (using $E/V = \sigma$). (ii) Including $\rho$ in the volumetric answer — $\rho$ does not appear. (iii) Using the *yield* stress for a brittle material or the *ultimate* stress for a ductile one (see PC-E). (iv) Reporting MJ/m³ and J/cm³ as different numbers by a factor $10^6$.

**Exam link.** Not directly examined in any paper (see §11). This is the calculation behind the lecture's own 3-minute quiz.

### 5.2 PC-B — Gravimetric energy density and the battery comparison (Theme Day 1, Task 2)

**Recognition.** "Energy density per **mass**", J/kg or Wh/kg, plus a request to compare with batteries. Given: $\sigma$ and $\rho$ for each material. Asked: $E/m$, often in Wh/kg.

**Method.** Use $E/m = \sigma/(2\rho)$ (D3). Convert to Wh/kg by dividing by 3600 J/Wh. Then compare with the battery figure (150–300 Wh/kg typical Li-ion, per the official solution note).

**Solution steps (worked example — all three materials, official data).**
1. Steel: $E/m = 1.5\times10^{9}/(2\times7850) = 9.554\times10^{4}$ J/kg; in Wh/kg: $9.554\times10^{4}/3600 = 26.5$ Wh/kg.
2. Aluminium: $E/m = 5.0\times10^{8}/(2\times2700) = 9.259\times10^{4}$ J/kg $= 25.7$ Wh/kg.
3. Fibreglass: $E/m = 1.0\times10^{9}/(2\times1900) = 2.632\times10^{5}$ J/kg $= 73.1$ Wh/kg.
4. Compare: all three are **below** the 150–300 Wh/kg of typical Li-ion, in the same range as the deck's own numbers (steel 16 J/g = 16 kJ/kg = 4.4 Wh/kg at 250 MPa; carbon fibre 460 J/g = 460 kJ/kg = 128 Wh/kg at 1600 MPa).

**Official answer:** steel 95,541 J/kg (26.5 Wh/kg); aluminium 92,593 J/kg (25.7 Wh/kg); fibreglass 263,158 J/kg (73.1 Wh/kg). The official solution's summary: *"typical Li-ion batteries store roughly 150–300 Wh/kg, so advanced composite flywheels can approach battery-level gravimetric energy density."*

**Verification.** Dimensionally $[\mathrm{Pa}]/[\mathrm{kg/m^3}] = \mathrm{J/kg}$ ✓. Consistency check: $E/m = (E/V)/\rho$ — e.g. steel $7.5\times10^8/7850 = 9.554\times10^4$ ✓ (same number by both routes). Physical check: steel and aluminium come out almost equal in $E/m$ because steel's higher strength is cancelled by its higher density; carbon fibre wins because it is both strong **and** light. That is the pedagogical point of the exercise.

**Common mistakes.** (i) Confusing $E/m$ with $E/V$ and forgetting to divide by $\rho$. (ii) Reporting J/kg but the question asked Wh/kg (factor 3600). (iii) Reading "the energy density of a flywheel" as $E/m$ when the deck's $\le 125\ \mathrm{J/cm^3}$ figure is *volumetric*. (iv) Claiming flywheels beat batteries on energy density — for these data they do not.

**Exam link.** Not directly examined. The transferable skill is **unit conversion and ranking** (J/kg vs Wh/kg vs J/m³), which is what an MC "which technology stores the most energy per kilogram" question tests.

### 5.3 PC-C — Kinetic versus potential energy, mass-to-mass (Theme Day 1, Task 3)

**Recognition.** The question asks to compare the flywheel's energy with the energy of **lifting the same mass** (e.g. "1 ton of steel vs 1 ton lifted 1 km"). Given: material data, $m$, $h$. Asked: which is bigger, and by how much.

**Method.** Compute $E_{\text{flywheel}} = m\,\sigma/(2\rho)$ (D7) and $E_p = mgh$ (D7), with the **same** $m$, then take the ratio. Use $g = 9.81\ \mathrm{m/s^2}$.

**Solution steps (worked example — 1 t of steel vs 1 t lifted 1 km, official data).**
1. $E_p = mgh = 1000\times9.81\times1000 = 9.81\times10^{6}$ J $= 2.725$ kWh.
2. $w_{\text{steel}} = 1.5\times10^9/(2\times7850) = 9.554\times10^{4}$ J/kg.
3. $E_{\text{flywheel}} = 9.554\times10^4\times1000 = 9.554\times10^{7}$ J $= 26.54$ kWh.
4. Ratio $= 9.554\times10^7/9.81\times10^6 = 9.74 \approx 10$.

**Official answer:** *"A 1-ton mass lifted 1 km stores E = mgh = 9,810,000 J = 2.72 kWh. A 1-ton high-strength steel flywheel stores approximately 95,541,400 J = 26.54 kWh. Therefore the steel flywheel stores roughly ten times more energy than lifting the same mass by 1 km."*

**Verification.** Dimensionally $mgh$ is J ✓. Limiting case: $h\to0$ gives zero potential energy, so the flywheel wins by an unbounded factor — consistent. Plausibility: $gh = 9.81$ kJ/kg for a 1 km lift is a famously small number; a flywheel at 95.5 kJ/kg is two orders of magnitude above it.

**Common mistakes.** (i) Comparing **volumetric** densities instead of the same mass (the comparison is mass-to-mass). (ii) Using $g = 10$ and then quoting 9.81 elsewhere. (iii) Claiming the flywheel is "10 000× better" by mixing J/kg with kJ/kg. (iv) Forgetting that the lifted object needs a *structure* to stand on it (massive practical disadvantage of gravity storage) — the deck's table lists *"Requires mountains"* as gravity storage's main disadvantage.

**Exam link.** Not directly examined; $E_p = mgh$ itself is examined constantly in the gravitation block.

### 5.4 PC-D — Critical peripheral speed (Theme Day 1, Task 4)

**Recognition.** The sheet gives the expression $\sigma = \rho R^2\omega^2$ and asks for "the critical speed at which the material in the flywheel is actually moving when $\sigma = \sigma_{\max}$". Given: $\sigma_{\max}$, $\rho$ (and possibly $R$).

**Method.** Either (i) combine $\sigma = \rho R^2\omega^2$ with $v = R\omega$ to get $\sigma = \rho v^2$ and solve for $v$ (D4), or (ii) solve $\omega_{\max} = \sqrt{\sigma_{\max}/(\rho R^2)}$ and multiply by $R$. The official solution takes route (i).

**Solution steps (worked example — official data).**
1. From $\sigma = \rho R^2\omega^2$ and $v = R\omega$: $\sigma = \rho(R\omega)^2 = \rho v^2$.
2. Solve: $v = \sqrt{\sigma/\rho}$ (positive root only; $v\ge0$).
3. Steel: $v = \sqrt{1.5\times10^9/7850} = 437$ m/s.
4. Aluminium: $v = \sqrt{5.0\times10^8/2700} = 430$ m/s.
5. Fibreglass: $v = \sqrt{1.0\times10^9/1900} = 725$ m/s.

**Official answer:** steel 437 m/s; aluminium 430 m/s; fibreglass 725 m/s.

**Verification.** Dimensionally $[\mathrm{Pa}]/[\mathrm{kg/m^3}] = \mathrm{m^2/s^2}$ ✓, so the square root is m/s ✓. Sanity: these are sub-sonic but very fast speeds — real carbon-fibre flywheels run at 30 000–60 000 rpm with rim speeds of 400–800 m/s, which brackets these numbers. Limiting case: $\sigma\to0$ gives $v\to0$ ✓.

**Common mistakes.** (i) Forgetting the square root and reporting $v = \sigma/\rho$. (ii) Using $\omega$ where $v$ is asked (or vice versa) and mixing rad/s with m/s. (iii) Confusing $v = R\omega$ with $v = 2\pi R\omega$ (that is the *distance per second* of travel, not the speed). (iv) Reporting the negative root.

**Exam link.** Not directly examined, but the underlying manipulation "solve $\sigma = \rho v^2$ for $v$" is exactly the kind of two-line MC question the exam uses. The JET numbers (225 rpm, 3.75 GJ, 775 t) are the real-world anchor.

### 5.5 PC-E — Failure mode and which strength limit governs (Theme Day 1, Task 5a + bonus)

**Recognition.** A discussion question: *"What actually happens if a flywheel is spun up to an excessive $\omega$ so that $\sigma_{\max}$ is exceeded?"* and the bonus: *"What is the difference between yield stress and ultimate tensile stress? Which is relevant for flywheels?"*

**Method.** Qualitative, but must be answered with the course's two-branch model:
- **Ductile** (most metals: steel, aluminium): elastic → plastic deformation → fracture. The rim yields first and **deforms permanently**, the wheel becomes **unbalanced**, and it can then burst or shed material. The deck: *"Hvis et duktilt svinghjul fejler, kan det først deformere og blive ubalanceret."*
- **Brittle** (glass, ceramics, concrete, cast iron, fibre composites): elastic → fracture, violently. The deck: *"Hvis et sprødt eller fiberbaseret svinghjul fejler, kan det splintre voldsomt"* (it shatters violently).
- Consequently the **design limit** is the **yield strength** $\sigma_d$ for ductile materials and the **ultimate strength** $\sigma_m$ for brittle ones — and always with a safety factor: *"Vi skal holde os under materialets tilladte stress: $\sigma < \sigma_{\text{allow}}$"*, *"Man designer ikke op til tabellens maksimum."*

**Solution steps.**
1. Compute the stress at the intended speed: $\sigma = \rho R^2\omega^2$.
2. Compare with the relevant limit: $\sigma_d$ for ductile, $\sigma_m$ for brittle.
3. If $\sigma > \sigma_{\text{allow}}$, the wheel is not operable at that speed: reduce $\omega$, increase $R$ (no — increase $R$ increases the stress at fixed $\omega$; instead reduce $\omega$ or reduce the peripheral speed $v$), or change material.

**Official answer (bonus).** *"Yield stress is where permanent deformation begins. Ultimate tensile stress (UTS) is the maximum stress before fracture. For flywheel design, yield stress is usually the safer design limit for metals, while composite flywheels are often limited by failure strength."* Official answer (Task 5a): *"If σ exceeds the allowable stress, the flywheel begins to deform, crack, or catastrophically burst. Because stored energy scales with rotational speed squared, failure can be extremely violent."*

**Verification.** Consistency with the deck's own table: steel is quoted with $\sigma_{\max} = 250$ MPa (its **yield** value) while carbon fibre is quoted with 1600 MPa (its **ultimate** value) — the deck applies exactly this rule.

**Common mistakes.** (i) Treating "breaks" as the only failure mode for metals. (ii) Using the ultimate strength for steel and getting a design that is 60 % over-stressed (400 vs 250 MPa). (iii) Believing the wheel "survives" if it only just exceeds the limit. (iv) Forgetting that exceeding the limit *at speed* is far more dangerous than the same static overload, because the stored energy is released in a fraction of a second.

**Exam link.** Not directly examined. Related rotation-safety reasoning appears in the EM week-6 exercise set, whose solution mentions a wind turbine *"connect to a flywheel or simply increase the moment of inertia of the wind turbine"* (`fallContent_Exercises_EM_week6_w_solutions_pdf.txt`).

### 5.6 PC-F — Geometry: hoop versus disc (Theme Day 1, Task 5b)

**Recognition.** *"Consider if we were to use a massive disc (or circular cylinder) instead, which is often the case in practice. What changes? Does the gravimetric energy density go up or down?"*

**Method.** Compare the moments of inertia at equal mass, radius and $\omega$ (D6): $I_{\text{hoop}} = mR^2$ vs $I_{\text{disc}} = \tfrac12 mR^2$, hence $E_{\text{disc}} = \tfrac12 E_{\text{hoop}}$.

**Solution steps.**
1. Hoop: $E_{\text{hoop}} = \tfrac12 mR^2\omega^2$.
2. Disc: $E_{\text{disc}} = \tfrac12 (\tfrac12 mR^2)\omega^2 = \tfrac14 mR^2\omega^2$.
3. Ratio $E_{\text{disc}}/E_{\text{hoop}} = 1/2$ ⇒ the gravimetric energy density **goes down**.
4. Reason: a disc's mass is distributed as $\mathrm{d}m \propto r\,\mathrm{d}r$, so $\langle r^2\rangle = R^2/2$ instead of $R^2$; the mass nearer the axis never gets up to speed.

**Official answer.** *"A solid disk has lower energy density than an ideal thin hoop because much of its mass is located closer to the axis where the speed is lower. A hoop places nearly all mass at the largest radius and therefore stores more energy per kilogram."*

**Verification.** Consistency with the weekly problem set, which uses $I = \tfrac12 MR^2$ for a solid wheel (see PC-G). Dimensional ✓. Limiting case: for a massless hub with all mass at $R$ the disc model reduces to the hoop ✓.

**Common mistakes.** (i) Saying the disc is *better* because it is easier to manufacture — the question asks about energy density, not cost. (ii) Using $\tfrac12 mv^2$ with $v$ = rim speed for the disc (overstates the energy by 2×). (iii) Claiming a specific numerical ratio of gravimetric densities for disc vs hoop — the lecture does not derive one at equal stress limit (see §4.6 caveat).

**Exam link.** The distinction $I = mR^2$ (hoop/ring) vs $I = \tfrac12 mR^2$ (solid disc/cylinder) is a **standard rotation MC item** and appears directly in *201905 English Exam*, Q13 (*"A homogeneous cylindrical disc with the mass M and radius R rotates at the angular velocity $\omega$ … At what angular velocity does the coin slide out from the disc?"*) and in *Summer 2024 Exam*, Q13 (two discs, find $I_2$). See §11.

### 5.7 PC-G — Bridge: solid-disc rotational dynamics with a friction torque (weekly problem set)

**Recognition.** A weekly problem set (autumn course, 2026-12-02) asks for the **time a wheel takes to stop** under a friction torque. It is not a flywheel problem, but it uses exactly the $I = \tfrac12 MR^2$ disc model that PC-F compares against, and it is the only rotation exercise in the weekly sets.

**Source.** `project/extracted/text/opgave-transcripts/20261202__Opgaver_fra_forelsningen-4.md` — "Problem 15 (rotation, vinkelacceleration, friktionsmoment)", headed *"Opgave 15, Maj 2019"*. Given: $M = 40.0$ kg (the wheel), $R = 0.5$ m (in $I = \tfrac12 MR^2$), $N = 120$ N, $\mu = 0.6$, lever arm $R_{\text{arm}} = 0.15$ m, $\omega = 180$ deg/min (= 3 rev/min). Find: $\Delta t$.

**Method.** Newton's second law for rotation, $\tau = I\alpha$, with $\tau = \mu N R_{\text{arm}}$ and $\alpha = \Delta\omega/\Delta t$; so $\Delta t = I\,\Delta\omega/(\mu N R_{\text{arm}})$.

**Solution steps (as written on the sheet).**
1. $T = F\cdot R$, where $R$ is the arm from the wheel centre to the axe blade; $F = \mu N$.
2. $I\alpha = T = \mu N R$.
3. $\alpha = \Delta\omega/\Delta t$ ⇒ $\Delta t = I\,\Delta\omega/(\mu N R)$.
4. $I = \tfrac12 \cdot 40{,}0 \cdot 0{,}5^2$.
5. $\Delta t = \frac{\tfrac12\cdot40{,}0\cdot0{,}5^2\cdot\left(180\,\tfrac{\mathrm{deg}}{\mathrm{min}}\cdot\frac{2\pi\ \mathrm{rad}}{1\ \mathrm{omg}}\cdot\frac{1\ \mathrm{min}}{60\ \mathrm{s}}\right)}{0{,}6\cdot120\cdot0{,}15} = 2{,}6\ \mathrm{s}$.

**Official/sheet answer.** $\Delta t = 2.6$ s (as written on the sheet).

**Verification and flags.** The sheet's own arithmetic is **inconsistent**: the transcription notes record that the written expression evaluates to ≈ 8.7 s, and that 2.6 s is reproduced only if the lever arm were 0.5 m instead of 0.15 m. In addition, the sheet's angle conversion multiplies *degrees* by $2\pi$ rad per revolution (giving 18.85 rad/s instead of the correct $180\times(\pi/180)/60 = \pi/60 \approx 0.0524$ rad/s). **Quote the sheet's value 2.6 s and flag the discrepancy** — do not silently "correct" it. Doing the arithmetic consistently — $\omega = \pi/60$ rad/s, $I = 5.0$ kg·m², $\tau = 10.8$ N·m — gives $\Delta t = 5.0\times(\pi/60)/10.8 = 0.0242$ s, consistent with $\Delta K = \tfrac12\times5\times(\pi/60)^2 = 6.85\times10^{-3}$ J and $W = \tau\,\Delta\theta$ with $\Delta\theta = \tfrac12\times(\pi/60)\times0.0242 = 6.35\times10^{-4}$ rad ✓. (Details in §12.)

**Common mistakes.** (i) Using $I = MR^2$ (hoop) instead of $\tfrac12 MR^2$ (disc) — a factor 2 in the answer. (ii) Mixing the wheel radius with the lever arm. (iii) Forgetting to convert deg/min to rad/s. (iv) Sign: friction removes energy, so $\alpha$ opposes $\omega$.

**Exam link.** Rotational dynamics with friction torques and moments of inertia appears in *201705 English Exam* Q8 and Q10, *201708 English Exam* Q9, *201905 English Exam* Q13 and *Summer 2024 Exam* Q12–Q13 (see §11).

---

## 6. Common misconceptions and traps

1. **"$E/m$ of a flywheel scales with the rotation speed, so spin it faster."** Wrong: the energy density limit $E/m = \sigma_{\max}/(2\rho)$ contains **no** $\omega$ and **no** $R$. Faster spin is exactly what raises the stress; the material's strength, not the speed, sets the ceiling.
2. **"The stress in the rim grows linearly with $\omega$, so doubling the speed doubles the stress."** Wrong: $\sigma = \rho R^2\omega^2$ — the stress scales as $\omega^2$ (and the stored energy likewise). Doubling the speed quadruples both. The deck's Task 4 is built on this.
3. **"You can use the ultimate tensile strength of steel (400 MPa) because that is what steel can take."** Wrong for ductile materials: steel yields at 250 MPa and then deforms permanently, so the wheel goes out of balance. The deck quotes steel with $\sigma_{\max} = 250$ MPa (yield), and only uses the ultimate value for the brittle carbon-fibre composite (1600 MPa).
4. **"$E = \tfrac12 mv^2$ with $v$ = rim speed is the flywheel's energy."** Wrong for anything but a thin hoop. For a uniform solid disc, $I = \tfrac12 mR^2$ so $E = \tfrac14 mR^2\omega^2 = \tfrac14 m v_{\rm rim}^2 = \tfrac12 m(v_{\rm rim}/\sqrt2)^2$. Using $v_{\rm rim}$ overstates a disc's energy by a factor of two.
5. **"The volumetric energy density depends on the material density, so light materials store more per litre."** Wrong: $E/V = \sigma_{\max}/2$ contains **no** $\rho$. Density only enters the *gravimetric* density, $E/m = \sigma_{\max}/(2\rho)$.
6. **"A big flywheel stores more energy than a small one."** Wrong per unit mass and per unit volume: $E_{\max} = m\,\sigma_{\max}/(2\rho)$ depends only on mass and material. A bigger wheel at a lower speed stores the same energy per kilogram (and the deck says so: the result "does not depend on … flywheel radius or rotational speed"). A bigger wheel is chosen for *power* and for *low peripheral speed*, not for more energy.
7. **"Flywheels are a green substitute for batteries."** Wrong at the level of energy density: the best composite flywheels reach ≈ 460 J/g ≈ 128 Wh/kg, at the **low** end of modern Li-ion (150–300 Wh/kg per the official solution note). Flywheels win on **power density, response time (sub-second) and cycle life** — which is why the deck places them in the minute and sub-second columns, not the day-night column.
8. **"$\sigma = Y\epsilon$ holds until the material breaks."** Wrong: Hooke's law holds only in the linear-elastic region (the deck: *"Hookes lov gælder kun i starten"*). $Y$ is a **stiffness**, not a strength. A very stiff material can still be weak.
9. **"Gravitational storage is comparable to flywheels because both are 'mechanical'."** Wrong: lifting 1 tonne by 1 km stores only 9.81 MJ (2.72 kWh); a 1-tonne steel flywheel stores ≈ 95.5 MJ (26.5 kWh) — about **ten times** more, and gravity storage additionally needs a mountain.
10. **"Flywheel failure is just 'it breaks'."** Wrong, and dangerous: a ductile rim deforms permanently and becomes unbalanced first; a brittle or composite rim shatters violently; and because the stored energy scales as $\omega^2$, the release is extremely fast. This is why the deck lists "Dangerous" as a main disadvantage of flywheels.
11. **"The deck's own numbers for steel are self-consistent."** Careful: the older `Forelæsning 13 – Energitema` deck prints **35 J/g** for structural steel, while the newer `Lecture 13 Sustainability` deck prints **16 J/g**. $125\ \mathrm{J/cm^3}/7.8\ \mathrm{g/cm^3} = 16.0\ \mathrm{J/g}$, so **16 J/g is the correct value**; the 35 J/g figure in the older deck is a slide error. Use 16 J/g. (See §12.)
12. **Trap: confusing $\sigma_{\max}$ (strength) with $Y$ (Young's modulus) when reading the material table.** The table has three stress-like columns; only $\sigma_d$ and $\sigma_m$ are strengths. $Y$ never appears in an energy-density formula.

---
## 7. Calculator specifications

Five calculators. All numbers below are computed from the entered inputs — no pre-baked answers. Every field carries a unit; every field has a stated allowed range and an explicit error message for out-of-range input; every result states its unit; every calculator shows intermediate steps and a verification step.

**Global conventions for all five:** `Phys.calculator(spec)` returns `{result, steps, method, warning}` on success and `{error, steps}` on failure. `steps` entries are HTML fragments and may contain inline `$...$` math. `result` is plain text via `Phys.num(x, "unit", digits)`. "Range" below is the accepted domain; a value outside it must return the stated error string, never `NaN`.

---

### 7.1 `flywheel-energy-density` — Volumetric and gravimetric energy density of a flywheel

- **Governing equation.**
  $$\frac{E}{V}=\frac{\sigma_{\max}}{2},\qquad \frac{E}{m}=\frac{\sigma_{\max}}{2\rho},\qquad E=m\frac{\sigma_{\max}}{2\rho}$$

- **Input fields.**

  | key | label | unit | default | step | allowed range |
  |---|---|---|---|---|---|
  | `sigmaMax` | Allowable tensile stress $\sigma_{\max}$ | Pa | `2.5e8` | `1e6` | $10^{4}\ \mathrm{Pa} \le \sigma \le 5\times10^{9}\ \mathrm{Pa}$ |
  | `rho` | Material density $\rho$ | kg/m³ | `7800` | `10` | $100 \le \rho \le 30000\ \mathrm{kg/m^3}$ |
  | `mass` | Flywheel mass $m$ | kg | `1000` | `10` | $0.001 \le m \le 10^{7}\ \mathrm{kg}$ |

- **Solved for:** the volumetric energy density $E/V$ (J/m³), the gravimetric energy density $E/m$ (J/kg and Wh/kg), and the total stored energy $E$ (J) in a flywheel of the given mass.

- **Solve algorithm (plain steps).**
  1. Validate `sigmaMax` against its range → error `"σ_max must be between 1e4 and 5e9 Pa."`.
  2. Validate `rho` → error `"ρ must be between 100 and 30000 kg/m³."`.
  3. Validate `mass` (> 0) → error `"Mass must be positive."`.
  4. `u = sigmaMax / 2`.
  5. `w = sigmaMax / (2 * rho)`; `whPerKg = w / 3600`.
  6. `E = mass * w`.
  7. Build `steps` and `result`.

- **Intermediate steps displayed.**
  1. `$E/V = \sigma_{\max}/2 = {sigmaMax}/2 = {u}\ \mathrm{J/m^3}$`
  2. `$E/m = \sigma_{\max}/(2\rho) = {sigmaMax}/(2\times{rho}) = {w}\ \mathrm{J/kg}$`
  3. `$E/m = {w}/3600 = {whPerKg}\ \mathrm{Wh/kg}$`
  4. `$E = m\times(E/m) = {mass}\times{w} = {E}\ \mathrm{J}$`
  5. **Verification:** `$\left[\sigma/\rho\right] = \mathrm{Pa}/(\mathrm{kg/m^3}) = \mathrm{J/kg}$ ✓` and *limiting case* `$ \sigma_{\max}\to0 \Rightarrow E/V\to0$ ✓`.
  6. **Consistency:** `$(E/V)/\rho = {u}/{rho} = {w}\ \mathrm{J/kg}$` — same as step 2 (two independent routes).

- **Method text (shown in `details.calc-method`).** *"A flywheel is limited by the tensile strength of its rim material, not by its size. Setting the rim stress equal to the allowable stress $\sigma_{\max}$ and eliminating $\omega$ between $\sigma=\rho R^2\omega^2$ and $E=\tfrac12 mR^2\omega^2$ gives $E/m=\sigma_{\max}/(2\rho)$; dividing by $\rho$ converts this to the volumetric density $E/V=\sigma_{\max}/2$. Note that $E/V$ contains no density: the volumetric limit is a pure strength limit. Use $1\ \mathrm{Wh}=3600\ \mathrm{J}$ for the Wh/kg figure."*

- **Worked test case (expected answer).** `sigmaMax = 2.5e8` Pa, `rho = 7800` kg/m³, `mass = 1000` kg ⇒
  $E/V = 1.25\times10^{8}\ \mathrm{J/m^3}$; $E/m = 1.6026\times10^{4}\ \mathrm{J/kg} = 4.45\ \mathrm{Wh/kg}$; $E = 1.6026\times10^{7}\ \mathrm{J}$ (16.0 MJ = 4.45 kWh).
  Cross-check against the deck: "Structural Steel, $\sigma_{\max}=250$ MPa ⇒ $E/V \le 125$ MJ/m³" ✓; and $125\ \mathrm{J/cm^3}/7.8\ \mathrm{g/cm^3} = 16.0$ J/g ✓.

---

### 7.2 `flywheel-critical-speed` — Critical rotation speed and peripheral speed

- **Governing equation.**
  $$\sigma_{\text{allow}}=\frac{\sigma_{\max}}{n},\qquad \omega_{\max}=\sqrt{\frac{\sigma_{\text{allow}}}{\rho R^2}},\qquad v_{\max}=\sqrt{\frac{\sigma_{\text{allow}}}{\rho}}$$

- **Input fields.**

  | key | label | unit | default | step | allowed range |
  |---|---|---|---|---|---|
  | `sigmaMax` | Material tensile strength $\sigma_{\max}$ (yield for ductile, ultimate for brittle) | Pa | `1.5e9` | `1e6` | $10^{4} \le \sigma \le 5\times10^{9}\ \mathrm{Pa}$ |
  | `rho` | Material density $\rho$ | kg/m³ | `7850` | `10` | $100 \le \rho \le 30000\ \mathrm{kg/m^3}$ |
  | `radius` | Flywheel radius $R$ | m | `0.5` | `0.01` | $0.01 \le R \le 20\ \mathrm{m}$ |
  | `safety` | Safety factor $n$ | — | `1.5` | `0.1` | $1.0 \le n \le 10$ |

- **Solved for:** $\omega_{\max}$ (rad/s), the corresponding rotational speed in rpm, $v_{\max}=R\omega_{\max}$ (m/s), and the resulting specific energy $E/m = \sigma_{\text{allow}}/(2\rho)$.

- **Solve algorithm.**
  1. Validate `sigmaMax` → error `"σ_max must be between 1e4 and 5e9 Pa."`.
  2. Validate `rho` → error `"ρ must be between 100 and 30000 kg/m³."`.
  3. Validate `radius` → error `"Radius must be between 0.01 and 20 m."`.
  4. Validate `safety` (≥ 1) → error `"Safety factor must be at least 1.0."`.
  5. `sigmaAllow = sigmaMax / safety`.
  6. `omegaMax = Math.sqrt(sigmaAllow / (rho * radius * radius))` (positive root only; state that the negative root is discarded).
  7. `rpm = omegaMax * 60 / (2 * Math.PI)`; `vMax = radius * omegaMax` (also cross-check against `Math.sqrt(sigmaAllow / rho)`).
  8. `w = sigmaAllow / (2 * rho)`.

- **Intermediate steps displayed.**
  1. `$\sigma_{\text{allow}} = \sigma_{\max}/n = {sigmaMax}/{safety} = {sigmaAllow}\ \mathrm{Pa}$`
  2. `$\omega_{\max} = \sqrt{\sigma_{\text{allow}}/(\rho R^2)} = \sqrt{ {sigmaAllow}/({rho}\times{radius}^2) } = {omegaMax}\ \mathrm{rad/s}$`
  3. `$n_{\text{rpm}} = \omega_{\max}\cdot60/(2\pi) = {rpm}\ \mathrm{rpm}$`
  4. `$v_{\max} = R\omega_{\max} = {radius}\times{omegaMax} = {vMax}\ \mathrm{m/s}$` — *cross-check:* `$v_{\max}=\sqrt{\sigma_{\text{allow}}/\rho} = {vAlt}\ \mathrm{m/s}$` (the two must agree to 1e-9 relative).
  5. **Verification:** *dimensional* `$[\mathrm{Pa}/(\mathrm{kg/m^3}\cdot\mathrm{m^2})] = \mathrm{s^{-2}}$ so the root is rad/s ✓; *limiting case* `$R\to\infty \Rightarrow \omega_{\max}\to0$ while $v_{\max}$ stays constant ✓ (the radius and the speed trade off); *physical* $v_{\max}<c$ ✓.
  6. **Warning:** *"The other root $\omega=-\omega_{\max}$ is discarded: the wheel must spin in the positive sense."*

- **Method text.** *"The rim of a spinning hoop carries a tensile stress $\sigma=\rho R^2\omega^2$. The wheel can only run at the speed where that stress equals the allowable stress, so $\omega_{\max}=\sqrt{\sigma_{\text{allow}}/(\rho R^2)}$. Because $\sigma=\rho v^2$ as well, the peripheral-speed limit $v_{\max}=\sqrt{\sigma_{\text{allow}}/\rho}$ depends on the material alone — a small wheel must simply spin faster. Design to the yield strength for ductile materials and to the ultimate strength for brittle ones, and divide by a safety factor."*

- **Worked test case (expected answer).** `sigmaMax = 1.5e9` Pa, `rho = 7850` kg/m³, `radius = 0.5` m, `safety = 1.0` ⇒ $\sigma_{\text{allow}}=1.5\times10^{9}$ Pa, $\omega_{\max}=874.3$ rad/s, $n_{\text{rpm}}=8349$ rpm, $v_{\max}=437.1$ m/s, $E/m = 95541$ J/kg. (With `safety = 1.5`: $\omega_{\max}=713.8$ rad/s, 6817 rpm, $v_{\max}=356.9$ m/s, $E/m=63694$ J/kg.) The $v_{\max}$ value matches the official Theme Day 1 Task 4 answer, 437 m/s ✓.

---

### 7.3 `flywheel-stored-energy` — Energy of a specified wheel, and what it would take

- **Governing equation.**
  $$E=\tfrac12 I\omega^2,\quad I=mR^2,\quad \sigma=\rho R^2\omega^2,\quad E_{\max}=\frac{m\,\sigma_{\max}}{2\rho}$$

- **Input fields.**

  | key | label | unit | default | step | allowed range |
  |---|---|---|---|---|---|
  | `mass` | Flywheel mass $m$ | kg | `1000` | `10` | $0.001 \le m \le 10^{7}\ \mathrm{kg}$ |
  | `radius` | Flywheel radius $R$ | m | `0.5` | `0.01` | $0.01 \le R \le 20\ \mathrm{m}$ |
  | `rho` | Material density $\rho$ | kg/m³ | `7850` | `10` | $100 \le \rho \le 30000\ \mathrm{kg/m^3}$ |
  | `sigmaMax` | Allowable tensile stress $\sigma_{\max}$ | Pa | `1.5e9` | `1e6` | $10^{4} \le \sigma \le 5\times10^{9}\ \mathrm{Pa}$ |
  | `omega` | Intended operating speed $\omega$ | rad/s | `874.26` | `1` | $0 \le \omega \le 20000\ \mathrm{rad/s}$ |
  | `targetEnergy` | Target energy $E_{\text{target}}$ | J | `5.0e7` | `1e5` | $0 < E_{\text{target}} \le 10^{13}\ \mathrm{J}$ |

- **Solved for:** the energy actually stored at the chosen $\omega$, the rim stress at that $\omega$, the **utilisation fraction** $\sigma/\sigma_{\max}$, the maximum energy the same wheel could hold, and the **mass of material required** to reach $E_{\text{target}}$.

- **Solve algorithm.**
  1. Validate all five physical fields; `omega` must be ≥ 0; `targetEnergy` must be > 0.
  2. `Eop = 0.5 * mass * radius**2 * omega**2`.
  3. `sigmaOp = rho * radius**2 * omega**2`.
  4. `utilisation = sigmaOp / sigmaMax`.
  5. `omegaMax = sqrt(sigmaMax/(rho*radius**2))`; `Emax = 0.5*mass*radius**2*omegaMax**2` (equivalently `mass*sigmaMax/(2*rho)` — compute both and show they agree).
  6. `massRequired = 2 * rho * targetEnergy / sigmaMax`.
  7. If `utilisation > 1` return a `warning`: *"The chosen speed exceeds the stress limit — reduce ω to at most {omegaMax} rad/s."* Do **not** return an error; the calculator reports the over-stress case as a warning.

- **Intermediate steps displayed.**
  1. `$I = mR^2 = {mass}\times{radius}^2 = {I}\ \mathrm{kg\,m^2}$`
  2. `$E = \tfrac12 I\omega^2 = \tfrac12\times{I}\times{omega}^2 = {Eop}\ \mathrm{J}$`
  3. `$\sigma = \rho R^2\omega^2 = {rho}\times{radius}^2\times{omega}^2 = {sigmaOp}\ \mathrm{Pa}$`
  4. `$\sigma/\sigma_{\max} = {utilisation}$` (must be ≤ 1)
  5. `$\omega_{\max} = \sqrt{\sigma_{\max}/(\rho R^2)} = {omegaMax}\ \mathrm{rad/s}$`
  6. `$E_{\max} = \tfrac12 mR^2\omega_{\max}^2 = {EmaxA}\ \mathrm{J}$; cross-check $E_{\max} = m\sigma_{\max}/(2\rho) = {EmaxB}\ \mathrm{J}$ (identical) ✓
  7. `$m_{\text{required}} = 2\rho E_{\text{target}}/\sigma_{\max} = {massRequired}\ \mathrm{kg}$`
  8. **Verification:** *dimensional* `$\left[\tfrac12 mR^2\omega^2\right] = \mathrm{kg\,m^2\,s^{-2}} = \mathrm{J}$` ✓; *limiting case* `$\omega\to0 \Rightarrow E\to0$ and $\sigma\to0$` ✓; *consistency* `$\sigma$ and $E$ both scale as $\omega^2$` ✓.

- **Method text.** *"For a thin hoop, $I=mR^2$, so the stored energy is $\tfrac12 mR^2\omega^2$. The same rim carries the tensile stress $\sigma=\rho R^2\omega^2$. Run the wheel at the speed where $\sigma$ reaches the allowable value and you get $E_{\max}=m\sigma_{\max}/(2\rho)$ — independent of the radius. A larger wheel therefore does not store more energy per kilogram; it only lets you reach that energy at a lower peripheral speed. The same relation inverted gives the mass of material needed for a target energy."*

- **Worked test case (expected answer).** `mass = 1000` kg, `radius = 0.5` m, `rho = 7850` kg/m³, `sigmaMax = 1.5e9` Pa, `omega = 874.26` rad/s ⇒ $I = 250$ kg·m², $E = 9.554\times10^{7}$ J, $\sigma = 1.5\times10^{9}$ Pa (utilisation = 1.000), $\omega_{\max}=874.26$ rad/s, $E_{\max}=9.554\times10^{7}$ J (both routes agree), $m_{\text{required}} = 2\times7850\times5\times10^{7}/1.5\times10^{9} = 523.3$ kg for the 50 MJ target. Matches the official Task 3 steel value 95,541,400 J ✓.

---

### 7.4 `flywheel-vs-gravity` — Kinetic energy of a flywheel versus lifting the same mass

- **Governing equation.**
  $$E_{\text{fw}}=m\frac{\sigma_{\max}}{2\rho},\qquad E_p=mgh,\qquad \frac{E_{\text{fw}}}{E_p}=\frac{\sigma_{\max}}{2\rho g h}$$

- **Input fields.**

  | key | label | unit | default | step | allowed range |
  |---|---|---|---|---|---|
  | `mass` | Mass of material $m$ | kg | `1000` | `10` | $0.001 \le m \le 10^{9}\ \mathrm{kg}$ |
  | `rho` | Material density $\rho$ | kg/m³ | `7850` | `10` | $100 \le \rho \le 30000\ \mathrm{kg/m^3}$ |
  | `sigmaMax` | Allowable tensile stress $\sigma_{\max}$ | Pa | `1.5e9` | `1e6` | $10^{4} \le \sigma \le 5\times10^{9}\ \mathrm{Pa}$ |
  | `height` | Lift height $h$ | m | `1000` | `10` | $0 < h \le 10^{6}\ \mathrm{m}$ |
  | `g` | Gravitational acceleration $g$ | m/s² | `9.81` | `0.01` | $0.1 \le g \le 30\ \mathrm{m/s^2}$ |

- **Solved for:** $E_{\text{fw}}$, $E_p$, their ratio, and the **equivalent lift height** $h_{\text{eq}} = \sigma_{\max}/(2\rho g)$ that the flywheel's energy would match.

- **Solve algorithm.**
  1. Validate `rho`, `sigmaMax`, `g` against their ranges → the corresponding error strings.
  2. Validate `height > 0` → error `"Lift height must be greater than zero."`.
  3. Validate `mass > 0` → error `"Mass must be positive."`.
  4. `Efw = mass * sigmaMax / (2 * rho)`; `Ep = mass * g * height`.
  5. `ratio = Efw / Ep`; `hEq = sigmaMax / (2 * rho * g)`.
  6. Convert both to kWh: `Efw/3.6e6`, `Ep/3.6e6`.

- **Intermediate steps displayed.**
  1. `$E_{\text{fw}} = m\,\sigma_{\max}/(2\rho) = {mass}\times{sigmaMax}/(2\times{rho}) = {Efw}\ \mathrm{J} = {Efwkwh}\ \mathrm{kWh}$`
  2. `$E_p = mgh = {mass}\times{g}\times{height} = {Ep}\ \mathrm{J} = {Epkwh}\ \mathrm{kWh}$`
  3. `$E_{\text{fw}}/E_p = {ratio}$`
  4. `$h_{\text{eq}} = \sigma_{\max}/(2\rho g) = {hEq}\ \mathrm{m}$`
  5. **Verification:** *dimensional* `$[mgh]=\mathrm{kg\,m^2\,s^{-2}}=\mathrm{J}$` ✓; *limiting case* `$h\to0 \Rightarrow E_p\to0$ and the ratio $\to\infty$ ✓; *consistency* `$E_p/m = gh = {gh}\ \mathrm{J/kg}$` is the same for every material, so the comparison is entirely determined by $\sigma_{\max}/(2\rho)$ ✓.

- **Method text.** *"Gravity storage and flywheel storage are compared mass-to-mass, which is the fair comparison for 'the same tonne of material'. Lifting 1 tonne by 1 km stores only $mgh$; a flywheel of the same mass stores $m\sigma_{\max}/(2\rho)$. The flywheel wins by roughly a factor of ten for high-strength steel and by more for composites, because the flywheel limit is set by material *strength* while the gravity limit is set by $gh$ alone. Gravity storage additionally needs a mountain and a supporting structure."*

- **Worked test case (expected answer).** `mass = 1000`, `rho = 7850`, `sigmaMax = 1.5e9`, `height = 1000`, `g = 9.81` ⇒ $E_{\text{fw}} = 9.554\times10^{7}$ J = 26.54 kWh; $E_p = 9.81\times10^{6}$ J = 2.725 kWh; ratio = 9.74 (≈ "roughly ten times"); $h_{\text{eq}} = 9739$ m ≈ 9.74 km. Matches the official Task 3 answers exactly ✓.

---

### 7.5 `flywheel-rim-expansion` — How much does the rim stretch, and how much may it?

- **Governing equation.**
  $$\epsilon=\frac{\Delta L}{L}=\frac{\Delta r}{r}=\frac{\sigma}{Y},\qquad \Delta r=\frac{\rho r^3\omega^2}{Y}=\frac{\sigma\,r}{Y}$$

- **Input fields.**

  | key | label | unit | default | step | allowed range |
  |---|---|---|---|---|---|
  | `rho` | Material density $\rho$ | kg/m³ | `7850` | `10` | $100 \le \rho \le 30000\ \mathrm{kg/m^3}$ |
  | `radius` | Flywheel radius $r$ | m | `0.5` | `0.01` | $0.01 \le r \le 20\ \mathrm{m}$ |
  | `omega` | Rotation speed $\omega$ | rad/s | `874.26` | `1` | $0 \le \omega \le 20000\ \mathrm{rad/s}$ |
  | `youngs` | Young's modulus $Y$ | Pa | `2.0e11` | `1e9` | $1\times10^{9} \le Y \le 5\times10^{11}\ \mathrm{Pa}$ |
  | `sigmaMax` | Allowable tensile stress $\sigma_{\max}$ | Pa | `1.5e9` | `1e6` | $10^{4} \le \sigma \le 5\times10^{9}\ \mathrm{Pa}$ |

- **Solved for:** the rim stress $\sigma$, the strain $\epsilon$, the radial expansion $\Delta r$ (in m and in mm), and the **maximum permissible expansion** $\Delta r_{\max} = \sigma_{\max} r/Y$ at the allowable stress.

- **Solve algorithm.**
  1. Validate `rho`, `radius`, `omega`, `youngs`, `sigmaMax`; `omega ≥ 0`.
  2. `sigma = rho * radius**2 * omega**2`.
  3. `epsilon = sigma / youngs`.
  4. `deltaR = radius * epsilon` (also computed as `rho*radius**3*omega**2/youngs` — show both agree).
  5. `deltaRMax = sigmaMax * radius / youngs`.
  6. If `sigma > sigmaMax` return a `warning`: *"The rim is over-stressed: it would exceed the allowable stress (and would yield). Reduce ω to at most {omegaMax} rad/s."* where `omegaMax = sqrt(sigmaMax/(rho*radius**2))`.
  7. If `epsilon > 0.01` add a warning: *"Strain above 1 % is outside the range where Hooke's law is reliable for most engineering materials."*

- **Intermediate steps displayed.**
  1. `$\sigma = \rho r^2\omega^2 = {rho}\times{radius}^2\times{omega}^2 = {sigma}\ \mathrm{Pa}$`
  2. `$\epsilon = \sigma/Y = {sigma}/{youngs} = {epsilon}$` (dimensionless)
  3. `$\Delta r = r\,\epsilon = {radius}\times{epsilon} = {deltaR}\ \mathrm{m} = {deltaRmm}\ \mathrm{mm}$`
  4. *Cross-check:* `$\Delta r = \rho r^3\omega^2/Y = {deltaR2}\ \mathrm{m}$` (identical) ✓
  5. `$\Delta r_{\max} = \sigma_{\max}r/Y = {sigmaMax}\times{radius}/{youngs} = {deltaRMax}\ \mathrm{m}$`
  6. **Verification:** *dimensional* `$[\mathrm{Pa}/(\mathrm{N/m^2})]=1$ ✓ and `$[r\,\epsilon]=\mathrm{m}$` ✓; *limiting case* `$\omega\to0\Rightarrow\Delta r\to0$` ✓; *physical* $\Delta r < r$ by a huge margin for real materials ✓.

- **Method text.** *"A rotating ring is stretched by the centripetal acceleration it imposes on its own material. Because the circumference and the radius grow by the same relative amount, $\Delta L/L=\Delta r/r$, and Hooke's law gives $\Delta r=r\,\sigma/Y=r\,\rho r^2\omega^2/Y$. The elastic range is tiny — for steel $Y=2\times10^{11}$ Pa and $\sigma_{\max}=250$ MPa give $\epsilon_{\max}\approx1.25\times10^{-3}$, i.e. 1.25 mm on a 1 m radius. That is why the flywheel limit is a *strength* limit, not a *stiffness* limit."*

- **Worked test case (expected answer).** `rho = 7850`, `radius = 0.5`, `omega = 874.26`, `youngs = 2.0e11`, `sigmaMax = 1.5e9` ⇒ $\sigma = 1.5\times10^{9}$ Pa, $\epsilon = 7.5\times10^{-3}$, $\Delta r = 3.75\times10^{-3}$ m = 3.75 mm, $\Delta r_{\max} = 3.75$ mm (the operating point is exactly at the stress limit). With the course-table steel ($\sigma_{\max}=250$ MPa, $\omega$ correspondingly 381.0 rad/s) the same wheel expands only 0.625 mm.

---

## 8. Simulation specifications

Three canvas simulations, implemented with `Phys.canvasStage(canvas, opts)` and `Phys.animate((dt, t) => {...}, () => {...})` (fixed-timestep accumulator, `dt` clamped to 1/120 s). All three are headless-safe: they draw to a 2D canvas with no external assets. Each has a `.sim-readout` live numeric panel and a `.sim-legend`.

### 8.1 `flywheel-spinup-stress` — Spinning a hoop up to its stress limit

- **Purpose.** Show *why* a flywheel has a maximum speed: as $\omega$ rises, the rim tension rises as $\omega^2$ and the stored energy rises as $\omega^2$, until the stress limit is reached. The animation makes the $\omega^2$ dependence visceral.

- **Governing equations.**
  $$v=r\omega,\qquad \sigma=\rho R^2\omega^2,\qquad E=\tfrac12 mR^2\omega^2,\qquad E=\tfrac12 mv^2$$

- **Model assumptions.** (i) Thin hoop, uniform density $\rho$, uniform rim cross-section; (ii) rigid-body rotation about a fixed axis; (iii) $\omega$ is *prescribed* (a slider), so the animation is a kinematic sweep, not a torque-driven spin-up — no inertia of the drive motor is modelled; (iv) the rim stress is uniform around the circumference (true for a perfect hoop); (v) no losses, no bearing friction, no windage; (vi) small strain so Hooke's law is not needed for the stress–speed relation.

- **Adjustable parameters (ranges).**

  | parameter | range | default |
  |---|---|---|
  | radius $R$ | 0.10 – 5.00 m, step 0.05 | 1.00 m |
  | $\omega$ (slider) | 0 – 2000 rad/s, step 5 | 600 rad/s |
  | material preset | steel / aluminium 2014-T6 / carbon-fibre laminate / nylon 6/6 | steel |
  | $\sigma_{\max}$ (editable, overrides the preset) | $10^{4}$ – $5\times10^{9}$ Pa | from preset |
  | $\rho$ (editable) | 100 – 30000 kg/m³ | from preset |
  | mass $m$ | 1 – 100000 kg, step 10 | 1000 kg |
  | show stress curve | toggle | on |

- **What is drawn on the canvas (main canvas, top view).**
  - The hub circle at the centre (radius 30 px) and the rim as an annulus whose drawn thickness is `clamp(6 + 2*log10(m), 6, 26)` px, so heavier wheels look chunkier.
  - The rim is coloured by a stress ramp: green (σ < 0.5 σ_max) → amber (0.5–0.9) → red (> 0.9), with the numeric σ in MPa printed at the top-right of the canvas in a `.sim-readout` style.
  - One **spoke marker**: a filled dot on the rim with a **tangent velocity arrow** whose length is `30 + 40*log10(1+v)` px and whose label reads "$v = R\omega = $ {v} m/s" — drawn in pixels via `stage.arrow()`.
  - A **radius arrow** from the hub to the marker, labelled "$R = $ {R} m", plus a dashed circle at the outer radius.
  - A second, smaller concentric circle at radius $R\cdot\sigma/\sigma_{\max}$ showing the "stress radius" — it reaches the rim exactly when $\sigma=\sigma_{\max}$. Label: "stress limit reached".
  - Legend in the top-left: rim / velocity vector / stress ramp swatches.
  - A ring of **danger hatching** (red diagonal strokes) appears around the rim when $\sigma > \sigma_{\max}$.

- **What is graphed (second canvas).** x-axis $\omega$ (rad/s, 0–2000), y-axis left $\sigma$ (MPa, 0–$1.2\sigma_{\max}$). Drawn: the analytic parabola $\sigma(\omega)=\rho R^2\omega^2$ (solid accent line) and the horizontal dashed red line at $\sigma_{\max}$; a marker at the current $\omega$; and a second y-axis (right) with $E(\omega)=\tfrac12 mR^2\omega^2$ in MJ, drawn as a second solid line with its own legend entry. Axes are labelled **with units**; grid on.

- **Analytic comparison that must be shown.** The simulation must compute the rim speed *from the animated marker position* (i.e. numerically: the marker's pixel arc displacement per frame converted back to m/s) and compare it with the closed form $v=R\omega$, displaying the relative error in the readout — it must stay below **0.5 %** at the default step. The stress drawn on the rim must equal the closed-form $\rho R^2\omega^2$ to within the same tolerance. (Use the fixed-timestep accumulator, not the raw frame `dt`.)

- **Interpretation text (shown under the canvas).** *"Doubling the rotation speed doubles the rim speed but **quadruples** both the tensile stress and the stored energy. That is why the operating speed of a flywheel is set by the material's strength, not by the motor. The stress curve is a parabola in $\omega$; the vertical red line is where the material reaches its allowable stress, and everything to the right of it is forbidden. Notice that shrinking the wheel does not help: a smaller wheel must spin faster to reach the same peripheral speed, and the stress limit is on the peripheral speed $v_{\max}=\sqrt{\sigma_{\max}/\rho}$ alone."*

- **Exercises / exam questions illustrated.** Theme Day 1 Task 1 (volumetric energy density), Task 4 (critical peripheral speed) — PC-A and PC-D in §5; deck slide "Limiting energy in a flywheel"; misconceptions 1, 2 and 6 of §6.

### 8.2 `flywheel-geometry-comparison` — Hoop versus disc: where the mass must sit

- **Purpose.** Show *why* the hoop geometry beats the disc, by displaying the mass distribution and the $r^2$ weighting that defines the moment of inertia.

- **Governing equations.**
  $$I=\int r^2\,\mathrm{d}m,\qquad I_{\text{hoop}}=mR^2,\qquad I_{\text{annulus}}=\tfrac12 m(R^2+r_i^2),\qquad I_{\text{disc}}=\tfrac12 mR^2,\qquad E=\tfrac12 I\omega^2$$

- **Model assumptions.** (i) Planar cross-section, uniform density; (ii) the axis passes through the geometric centre; (iii) thin (axial) dimension ignored — this is a 2-D picture of a 3-D body; (iv) no stress model is applied to the disc (the lecture does not derive one) — the simulation shows *energy*, not stress, for the disc; (v) the material is the same in all geometries so the mass is held fixed.

- **Adjustable parameters (ranges).**

  | parameter | range | default |
  |---|---|---|
  | geometry | hoop / annulus / solid disc | hoop |
  | inner radius ratio $r_i/R$ (annulus only) | 0 – 0.99, step 0.01 | 0.60 |
  | outer radius $R$ | 0.10 – 3.00 m, step 0.05 | 1.00 m |
  | $\omega$ | 0 – 1500 rad/s, step 5 | 500 rad/s |
  | $m$ | 1 – 100000 kg, step 10 | 1000 kg |
  | $\rho$ | 100 – 30000 kg/m³ | 7800 kg/m³ |

- **What is drawn on the canvas.**
  - **Left panel — cross-section.** The wheel drawn as a filled region from $r=0$ to $r=R$ (disc) or $r_i$ to $R$ (annulus) or a thin shell at $R$ (hoop), in the accent colour; the **mass distribution** overlaid as a polar bar chart: for each radial bin $\Delta r$, a bar of height proportional to $\mathrm{d}m \propto r\,\mathrm{d}r$ (annulus/disc) or a single spike at $R$ (hoop).
  - **Second overlay on the same panel:** the **$r^2$ weighting** $\mathrm{d}m \cdot r^2$ as a second, outlined bar set — this is the integrand of $I$. The caption on the panel: "the moment of inertia integrates $r^2\,dm$ — mass near the axis counts for almost nothing".
  - A radius arrow with label "$R$", a dashed circle at $r_i$ when the annulus is selected, and a scale bar in metres.
  - **Right panel — bar chart** of $I$ (kg·m²) for hoop, annulus and disc at the same $m$, $R$, with the numeric value on each bar; and a second bar chart of $E = \tfrac12 I\omega^2$ (MJ) with the same three bars.
  - Legend for both panels.

- **What is graphed.** Optionally (toggle) $E(\omega)$ for the three geometries on one axis: hoop $\tfrac12 mR^2\omega^2$ (top), annulus $\tfrac14 m(R^2+r_i^2)\omega^2$, disc $\tfrac14 mR^2\omega^2$ (bottom). All three share the same slope order $\propto\omega^2$; the offsets differ.

- **Analytic comparison that must be shown.** The panel must numerically integrate $I=\int r^2\,\mathrm{d}m$ over the *drawn* radial profile (using the same bins that are drawn, e.g. 200 bins) and print the numeric integral next to the closed-form value, with the **relative error below 0.5 %**. It must also show the identity check $I_{\text{annulus}} = \tfrac12 m(R^2+r_i^2)$, recovered from the same integral.

- **Interpretation text.** *"At equal mass, equal outer radius and equal speed, the solid disc stores only **half** the energy of the hoop ($I=\tfrac12 mR^2$ against $I=mR^2$), because much of a disc's mass sits close to the axis where it never reaches the rim speed. A real flywheel is a compromise: a hoop is ideal for energy density but hard to build, while a thick disc is easy to manufacture but stores less per kilogram. As the inner radius ratio $r_i/R$ approaches 1, the annulus approaches the hoop and the energy recovers."*

- **Exercises / exam questions illustrated.** Theme Day 1 Task 5b — PC-F in §5; misconception 4 of §6; *201905 English Exam* Q13 and *Summer 2024 Exam* Q13 (solid-disc moment of inertia).

### 8.3 `flywheel-material-comparison` — Which material wins, and against what

- **Purpose.** Turn the course's own material table and the lecture's headline slide into a live, quantitative comparison of storage technologies on energy density — the numerical core of the lecture's closing quiz.

- **Governing equations.**
  $$\frac{E}{V}=\frac{\sigma_{\max}}{2},\qquad \frac{E}{m}=\frac{\sigma_{\max}}{2\rho},\qquad 1\ \mathrm{Wh}=3.6\ \mathrm{kJ}$$

- **Model assumptions.** (i) Ideal thin hoop at its stress limit; (ii) the tabulated strengths are used **as the allowable stress** with no safety factor (the deck's own examples do this); (iii) the comparison is between *materials*, and the battery reference is a typical modern Li-ion cell, not a pack; (iv) no power, cost, cycle-life or efficiency data are implied by the bars.

- **Adjustable parameters (ranges).**

  | parameter | range | default |
  |---|---|---|
  | material set | course table (4 materials) / official Theme Day 1 set (3 materials) | course table |
  | allowable stress of the selected material | $10^{4}$ – $5\times10^{9}$ Pa (editable per material) | from the table |
  | density of the selected material | 100 – 30000 kg/m³ (editable per material) | from the table |
  | reference battery band | 0 – 500 Wh/kg, step 10 | 150 – 300 Wh/kg |
  | power-bank reference point | 0 – 2000 J/g, step 10 | 620 J/g |
  | show volumetric view | toggle | off (gravimetric shown) |

- **What is drawn on the canvas.**
  - **Bar chart, y-axis in Wh/kg** (0 – 500), one bar per material, each labelled with the material name, the value in Wh/kg *and* in J/g, and the $\sigma$ and $\rho$ used underneath.
  - A **shaded horizontal band** across the chart marking the Li-ion battery range (150–300 Wh/kg), labelled "Li-ion cells (typical)".
  - A **horizontal dashed line** at the power-bank value (620 J/g = 172 Wh/kg), labelled "Power bank (0.137 MJ / 220 g)".
  - A **second chart (toggle)** with y-axis in J/cm³ (= MJ/m³), the same four materials, with the deck's own quoted values annotated ("Structural steel ≤ 125 MJ/m³", "Carbon fibre ≤ 800 MJ/m³").
  - Legend for the band, the line and the bars.

- **What is graphed.** The bars are computed live from each material's $\sigma$ and $\rho$ through $E/m=\sigma/(2\rho)$ (and $E/V=\sigma/2$ in the volumetric view). The material presets are exactly the course's own table:

  | material | $\sigma$ used (MPa) | which column of the course table | $\rho$ (kg/m³) | $E/V$ (MJ/m³) | $E/m$ (J/kg) | $E/m$ (Wh/kg) |
  |---|---|---|---|---|---|---|
  | Steel | 250 (yield) | $\sigma_d$ | 7800 | 125 | 16026 | 4.45 |
  | Aluminium 2014-T6 | 414 (yield) | $\sigma_d$ | 2800 | 207 | 73929 | 20.54 |
  | Carbon-fibre laminate | 1600 (ultimate) | $\sigma_m$ | 1750 | 800 | 457143 | 126.98 |
  | Nylon 6/6 | 45 (yield) | $\sigma_d$ | 1150 | 22.5 | 19565 | 5.43 |

  (The steel and carbon-fibre entries reproduce the deck's own "125 MJ/m³" and "800 MJ/m³" ✓; the deck's 16 J/g for steel ✓ and 460 J/g for carbon fibre ✓.)

- **Analytic comparison that must be shown.** For the official Theme Day 1 set the calculator must reproduce the official numbers exactly when the bar is hovered/selected: steel $E/V = 7.50\times10^{8}$ J/m³, $E/m = 95\,541$ J/kg (26.5 Wh/kg); aluminium $2.50\times10^{8}$ J/m³, $92\,593$ J/kg (25.7 Wh/kg); fibreglass $5.00\times10^{8}$ J/m³, $263\,158$ J/kg (73.1 Wh/kg). The simulation must print the recomputed value next to the official value and the difference must be zero to machine precision.

- **Interpretation text.** *"Two different winners. Per **volume**, carbon fibre is far ahead because $E/V=\sigma/2$ contains no density at all. Per **mass**, in the official Theme Day 1 set steel and aluminium come out almost equal (26.5 versus 25.7 Wh/kg) because steel's higher strength is cancelled by its higher density; in the course table aluminium's yield strength is actually higher (414 versus 250 MPa), so its lower density makes it clearly better per mass (20.5 versus 4.5 Wh/kg). Only carbon fibre (strong *and* light) wins clearly in both sets. Even so, the best flywheel sits at the **low** end of modern Li-ion on energy density. Flywheels are not battery replacements: they win on power density, on response time (sub-second) and on cycle life, which is exactly why the lecture places them in the minute and sub-second columns of the storage table."*

- **Exercises / exam questions illustrated.** Theme Day 1 Tasks 1 and 2 — PC-A and PC-B in §5; the lecture's closing 3-minute quiz ("Power Banks/flywheel versus mars bar"); the deck slides "Limiting energy in a flywheel" and "Power Banks versus flywheel"; misconceptions 5 and 7 of §6.

---
## 9. Exercise index

Every course exercise that belongs to this topic: the five tasks of the **Theme Day 1** sheet (5 points) plus one bridge exercise from the autumn weekly problem sets. One clearly-labelled instructor drill is appended for extra practice — it is **not** a course exercise and is marked as such.

### 9.1 Index table

| id | one-line description | concept | required equations | method | official answer | source file |
|---|---|---|---|---|---|---|
| **E1** | Theme Day 1 Task 1 — maximum **volumetric** energy density of a flywheel for three materials, plus the bonus question on yield stress vs ultimate tensile stress | A, E | $E/V = \sigma/2$; $\sigma_d$ vs $\sigma_m$ | algebraic; look up material data | steel $7.50\times10^{8}$ J/m³; aluminium $2.50\times10^{8}$ J/m³; fibreglass $5.00\times10^{8}$ J/m³ | `project/extracted/text/Exercises_and_Solutions_Theme_Day_1_problems_pdf.txt` + `project/extracted/notebooks/content_Sustainability_flywheels_ipynb.txt` |
| **E2** | Theme Day 1 Task 2 — maximum **gravimetric** energy density for the same three materials, expressed in J/kg and Wh/kg, and compared with battery chemical storage | A, F | $E/m = \sigma/(2\rho)$; $1\ \mathrm{Wh}=3.6\ \mathrm{kJ}$ | algebraic + unit conversion | steel 95 541 J/kg (26.5 Wh/kg); aluminium 92 593 J/kg (25.7 Wh/kg); fibreglass 263 158 J/kg (73.1 Wh/kg) | same as E1 |
| **E3** | Theme Day 1 Task 3 — energy of a 1-tonne steel flywheel compared with the energy of lifting 1 tonne by 1 km | F, C | $E = m\sigma_{\max}/(2\rho)$; $E_p = mgh$ | algebraic + ratio | flywheel 95 541 400 J = 26.54 kWh; lifted mass 9 810 000 J = 2.72 kWh; flywheel wins by ≈ 10× | same as E1 |
| **E4** | Theme Day 1 Task 4 — critical **peripheral speed** at which the rim stress reaches $\sigma_{\max}$ | D | $\sigma = \rho R^2\omega^2 = \rho v^2$; $v = \sqrt{\sigma/\rho}$ | algebraic | steel 437 m/s; aluminium 430 m/s; fibreglass 725 m/s | same as E1 |
| **E5** | Theme Day 1 Task 5a — what actually happens when $\sigma_{\max}$ is exceeded; which strength limit governs a flywheel | E | $\sigma_{\text{allow}}=\sigma_{\text{tabulated}}/n$; ductile vs brittle failure | qualitative, with a stress check | "the flywheel begins to deform, crack, or catastrophically burst… failure can be extremely violent"; yield strength is the design limit for metals, failure strength for composites | same as E1 |
| **E6** | Theme Day 1 Task 5b — hoop ("ribbon") versus massive disc: does the gravimetric energy density go up or down? | C, F | $I_{\text{hoop}}=mR^2$; $I_{\text{disc}}=\tfrac12 mR^2$; $E=\tfrac12 I\omega^2$ | algebraic (moment of inertia) | a solid disc stores **half** the energy of an ideal thin hoop at equal mass, radius and speed | same as E1 |
| **E7** | *weekly problem set* — a solid wheel (40 kg, $R=0.5$ m) is stopped by a friction torque; find the stopping time | C (bridge) | $\tau=I\alpha$; $\tau=\mu N R_{\text{arm}}$; $I=\tfrac12 MR^2$ | algebraic | **$\Delta t = 2.6$ s as written on the sheet** (the sheet's own arithmetic is inconsistent — see §12 and §5.7) | `project/extracted/text/opgave-transcripts/20261202__Opgaver_fra_forelsningen-4.md` ("Opgave 15, Maj 2019", weekly set of 2026-12-02) |
| **E8** | *instructor drill — NOT a course exercise* — a 500 kg flywheel must store 20 MJ; find the radius needed at 400 rad/s and check the stress against the course-table steel | F, E | $E=\tfrac12 mR^2\omega^2$; $\sigma=\rho R^2\omega^2$ | algebraic, then a feasibility check | $R = 0.707$ m; $\sigma = 624$ MPa > 250 MPa yield ⇒ **not buildable in structural steel**; $\omega \le 253$ rad/s, or use carbon fibre | derived here (see §9.2.4) |

### 9.2 Worked solution guides (original prose — the sheets are summarised and re-derived, not reproduced)

#### 9.2.1 Basic — E1: volumetric energy density

**Concept tested.** That the volumetric ceiling of a flywheel is a *strength* limit, $E/V = \sigma_{\max}/2$, and that no size or speed data are needed.

**Method.** One substitution. The point of the exercise is that the student recognises the result does not need $R$, $\omega$ or $m$.

**Steps.**
1. Take the allowable tensile stress for each material. The official solution fixes: steel $1.5\times10^{9}$ Pa, aluminium $5.0\times10^{8}$ Pa, fibreglass $1.0\times10^{9}$ Pa.
2. Apply $E/V = \sigma/2$:
   - steel: $1.5\times10^{9}/2 = 7.5\times10^{8}$ J/m³;
   - aluminium: $5.0\times10^{8}/2 = 2.5\times10^{8}$ J/m³;
   - fibreglass: $1.0\times10^{9}/2 = 5.0\times10^{8}$ J/m³.
3. In J/cm³, divide by $10^{6}$: 750, 250, 500 J/cm³ respectively.
4. **Bonus answer.** *Yield stress* is the stress at which permanent (plastic) deformation begins; *ultimate tensile stress* is the maximum stress the material carries before it fractures. A ductile material such as steel must be limited by its **yield** stress — beyond it the rim deforms permanently and the wheel goes out of balance; a brittle or composite rim has no yield point and is limited by its **ultimate** strength.

**Verification.** $\mathrm{J/m^3} = \mathrm{Pa}$ ✓. If the strength were zero the energy density would be zero ✓. The steel value $7.5\times10^{8}$ J/m³ is the same order as the deck's quoted 125 MJ/m³ for a 250 MPa steel ✓.

**Common mistakes.** Using $E/V = \sigma$ (forgetting the ½); inserting $\rho$; quoting the ultimate strength for steel.

**Exam link.** Not directly examined; this is the calculation behind the lecture's closing quiz (see §11).

#### 9.2.2 Standard — E2: gravimetric energy density and the battery comparison

**Concept tested.** Converting the strength limit into the *mass*-specific number the slide actually shows, and ranking materials against a battery.

**Method.** $E/m = \sigma/(2\rho)$; divide by 3600 for Wh/kg; then compare.

**Steps.**
1. steel: $1.5\times10^{9}/(2\times7850) = 9.554\times10^{4}$ J/kg → $26.5$ Wh/kg.
2. aluminium: $5.0\times10^{8}/(2\times2700) = 9.259\times10^{4}$ J/kg → $25.7$ Wh/kg.
3. fibreglass: $1.0\times10^{9}/(2\times1900) = 2.632\times10^{5}$ J/kg → $73.1$ Wh/kg.
4. Battery reference: typical Li-ion cells store 150–300 Wh/kg, i.e. 5.4×10⁵ – 1.08×10⁶ J/kg.
5. Conclusion: with these numbers **none** of the three flywheels beats a modern Li-ion cell on energy per kilogram; the composite is the closest (73 Wh/kg). What a flywheel offers instead is very high *power* and sub-second response.

**Verification.** $E/m = (E/V)/\rho$ gives the same numbers ✓. Steel vs aluminium: nearly equal, because aluminium's lower density cancels most of its lower strength — this is the physically meaningful check, since the two materials differ in $\sigma$ by a factor 3 and in $\rho$ by a factor 2.8.

**Common mistakes.** Reporting J/kg where Wh/kg was asked (factor 3600); mixing the deck's volumetric number (125 J/cm³) with the gravimetric one (16 J/g); claiming flywheels beat batteries on energy density.

**Exam link.** Not directly examined. The transferable skill is ranking numbers across unit systems.

#### 9.2.3 Standard — E3: kinetic versus potential energy

**Concept tested.** Mass-to-mass comparison of mechanical storage; the magnitude of gravity storage's weakness.

**Method.** Compute both energies for the same 1 000 kg, then divide.

**Steps.**
1. Lifted mass: $E_p = mgh = 1000\times9.81\times1000 = 9.81\times10^{6}$ J $= 2.725$ kWh ($g = 9.81\ \mathrm{m/s^2}$, the course value).
2. Flywheel of the same mass: $E = m\,\sigma_{\max}/(2\rho) = 1000\times9.554\times10^{4} = 9.554\times10^{7}$ J $= 26.54$ kWh.
3. Ratio $= 9.74$, i.e. **about ten times more**.
4. In per-kilogram terms: $gh = 9.81$ kJ/kg versus $95.5$ kJ/kg.

**Verification.** $mgh$ is in joules ✓. $h\to0$ makes $E_p\to0$, so the flywheel's advantage must grow ✓. Plausibility: per kilogram the flywheel stores 95 541 J/kg against $gh = 9.81\ \mathrm{kJ/kg}$ for a 1 km lift, i.e. the same factor of 9.74; equivalently $\sigma_{\max}/(2\rho g h) = 1.5\times10^{9}/(2\times7850\times9.81\times1000) = 9.74$.

**Common mistakes.** Comparing volumetric densities instead of equal mass; using $g=9.82$ and then quoting 9.81 elsewhere; forgetting that the lifted mass also needs a structure to stand on.

**Exam link.** Not directly examined; $E_p = mgh$ is examined in the gravitation block.

#### 9.2.4 Hard — E8 (instructor drill): sizing a flywheel and checking the stress

**Concept tested.** The full chain — pick a size from the energy requirement, then verify the stress limit. This is exactly the design sequence the lecture describes in its 5-step strategy.

**Given (drill).** $m = 500$ kg, target energy $E = 20$ MJ $=2.0\times10^{7}$ J, chosen speed $\omega = 400$ rad/s, structural steel with $\rho = 7800$ kg/m³ and $\sigma_{\max} = 250$ MPa (yield).

**Steps.**
1. Energy requirement: $E = \tfrac12 mR^2\omega^2 \Rightarrow R = \sqrt{2E/(m\omega^2)} = \sqrt{2\times2.0\times10^{7}/(500\times400^2)} = \sqrt{4.0\times10^{7}/8.0\times10^{7}} = \sqrt{0.5} = 0.707$ m.
2. Stress check: $\sigma = \rho R^2\omega^2 = 7800\times0.5\times160000 = 6.24\times10^{8}$ Pa $= 624$ MPa.
3. Compare: 624 MPa > 250 MPa yield ⇒ **the design is not buildable in structural steel** at 400 rad/s. (It is also above the 400 MPa ultimate strength, so the rim would fracture rather than merely yield.)
4. Two fixes: (a) lower the speed to $\omega \le \sqrt{2.5\times10^{8}/(7800\times0.5)} = 253$ rad/s; (b) use carbon fibre ($\sigma_{\max}=1600$ MPa, $\rho=1750$), where the same wheel gives $\sigma = 1750\times0.5\times160000 = 1.4\times10^{8}$ Pa ✓.

**Verification.** $R$ in m ✓; $\sigma$ in Pa ✓; the "no free lunch" check — the energy requirement fixed $R$, and the stress check then rejected the material/speed combination, exactly as the lecture's strategy implies.

**Common mistakes.** Stopping after step 1 and never checking the stress (the single most important habit this drill teaches); forgetting that $E$ at a *given* $\omega$ fixes $R$ only up to the material.

**Exam link.** Not a course exercise. It is the drill that mirrors the lecture's own 5-step strategy and is the natural "hard" companion to E4.

#### 9.2.5 Hard — E6: hoop versus disc

**Concept tested.** The moment of inertia as the geometric lever on energy density.

**Steps.**
1. Hoop: $I = mR^2 \Rightarrow E_{\text{hoop}} = \tfrac12 mR^2\omega^2$.
2. Solid disc: $I = \tfrac12 mR^2 \Rightarrow E_{\text{disc}} = \tfrac14 mR^2\omega^2$.
3. Ratio $= 1/2$ ⇒ the gravimetric energy density **goes down** for a disc.
4. Reason: a disc's mass distribution is $\mathrm{d}m \propto r\,\mathrm{d}r$, so $\langle r^2\rangle = R^2/2$ rather than $R^2$; mass near the axis never reaches the rim speed.

**Verification.** The weekly problem set E7 independently uses $I=\tfrac12 MR^2$ for a solid wheel, confirming the course treats the disc model as the standard one ✓. Limiting case: an annulus with $r_i/R \to 1$ recovers the hoop ✓.

**Common mistakes.** Using $\tfrac12 mv^2$ with $v$ = rim speed for the disc (overstates the energy 2×); claiming the disc is better because it is easier to build (that is a cost argument, not an energy-density argument).

**Exam link.** *201905 English Exam* Q13 and *Summer 2024 Exam* Q13 both turn on the solid-disc moment of inertia.

---

## 10. Notebook plan

**Target notebook.** `project/notebooks/Sustainability/sustainability-flywheels_main.ipynb` (the PRIMARY notebook; no second file is needed — one topic, one notebook).

**Existing course notebook to reuse — and how.** The course's `content/Sustainability/flywheels.ipynb` **must not be reused as a notebook**: `project/extracted/notebooks/content_Sustainability_flywheels_ipynb.txt` shows it is a *single cell* containing a `reportlab` script that **generates** the PDF `Theme_Day_1_Solutions.pdf` — i.e. it is the *solution generator*, not an analysis notebook, and `project/docs/CURRICULUM.md` already flags it as "stub — rewrite from scratch" / "a single empty cell". Use it in exactly two ways:
1. as the **authority for the official numbers** (the three material data sets and every answer quoted in §9);
2. as a reference for the *structure* of an official-solution document (problem → assumption → per-material result → concluding sentence).
For Python idiom, reuse the patterns in `Notebooks/physics_python_cheatsheet.ipynb` and `Notebooks/physics_toolkit_kinematics_forces_uncertainty.ipynb` (both listed in `CURRICULUM.md` as "reuse — general Python/numpy/physics idiom reference").

**Required sections, in the order fixed by `CONVENTIONS.md` §8.**

1. **Title + Introduction** (markdown) — what a flywheel is and why the lecture exists; learning objectives (derive $\sigma=\rho R^2\omega^2$; derive $E/V=\sigma_{\max}/2$; convert between J/kg, Wh/kg and J/m³; decide which strength limit governs; compare with gravity storage and with batteries); key equations; a link to `../../web/topics/sustainability-flywheels/index.html`; the note that this notebook reproduces the Theme Day 1 official numbers.
2. **Theory and mathematical background** (markdown) — stress/strain/Hooke; $E=\tfrac12 I\omega^2$; the hoop model; the derivation chain summarised in prose with the seven steps of §4.1; the assumptions (thin hoop, uniform $\rho$, steady rotation, linear elasticity) and the failure modes (ductile yielding, brittle fracture).
3. **Imports and configuration** (code) — `import numpy as np`, `import matplotlib; matplotlib.use("Agg")`, `import matplotlib.pyplot as plt`, `from scipy import integrate`, `import sympy as sp`; constants: `G = 9.81` (m/s², the course value) and the four material presets from the course table plus the three official Theme Day 1 materials.
4. **USER INPUTS** (code) — a clearly delimited block in the exact style required by `CONVENTIONS.md` §8, e.g. `sigma_steel`, `rho_steel`, `flywheel_mass`, `flywheel_radius`, `omega_target`, `lift_height`, `g = 9.81`, `dt`, `n_frames`. Each variable with a name, a unit in brackets and a comment.
5. **Calculations and solution** (code + markdown) — implement the derivations; print the intermediate quantities (rim stress, stored energy, specific energy, equivalent lift height); handle invalid input with `assert` and a clear message; **use `sympy` once** to re-derive $\sigma = \rho R^2\omega^2$ and $E/V = \sigma/2$ symbolically from the spring-model chain (§4.1 steps 1–7), and compare the symbolic result with the numerical one.
6. **Visualisations** (code) — at least five plots, all with axis labels **with units**, legends, grid and `plt.subplots(..., constrained_layout=True)`:
   - **P1** stress vs $\omega$ for the four course materials, $\sigma(\omega)=\rho R^2\omega^2$, with the allowable-stress line marked and the operating point highlighted;
   - **P2** stored energy vs $\omega$, $E(\omega)=\tfrac12 mR^2\omega^2$, for the same materials;
   - **P3** volumetric energy density $E/V=\sigma/2$ and gravimetric $E/m=\sigma/(2\rho)$ for the four materials as a grouped bar chart, with the Li-ion reference band (150–300 Wh/kg);
   - **P4** hoop vs solid disc: $E(\omega)$ for $I=mR^2$ and $I=\tfrac12 mR^2$, plus the ratio curve;
   - **P5** kinetic vs potential energy as a function of lift height, $E_p(h) = mgh$, with the horizontal line at the flywheel's energy — the crossing point is the equivalent lift height.
7. **Interpretation** (markdown) — what the numbers mean; how the ranking changes when you switch from volumetric to gravimetric (steel vs aluminium nearly tie; carbon fibre wins on both; nylon is hopeless); the limits of the idealisation (safety factor, non-uniform stress, system mass, losses); why the 2022 3 MW grid flywheel and the JET 775 t flywheels are the right applications.
8. **Additional experiments** (markdown + code) — each with a one-line "what to change" comment: (a) add a safety factor $n$ and watch the operating speed fall as $1/\sqrt n$; (b) replace the hoop by an annulus with inner radius $r_i$ and confirm $I=\tfrac12 m(R^2+r_i^2)$; (c) add a 15 % system-mass overhead (bearings, generator, vacuum vessel) and see the *system* energy density fall; (d) simulate a realistic spin-up with a bearing-friction torque and compare the delivered energy with $E_{\max}$.
9. **Exercise applications** (markdown + code) — E1–E6 from §9, each linked to the topic website section (`#exercises`), with the recomputed official answer printed next to the official value from `content/Sustainability/flywheels.ipynb`, and a link to the relevant calculator (`flywheel-energy-density`, `flywheel-critical-speed`, `flywheel-stored-energy`, `flywheel-vs-gravity`, `flywheel-rim-expansion`).

**Reusable helper functions (module-level, defined once in cell 3 and reused everywhere).**

```python
def volumetric_energy_density(sigma_max):        # Pa -> J/m^3
    return sigma_max / 2.0

def gravimetric_energy_density(sigma_max, rho):  # Pa, kg/m^3 -> J/kg
    return sigma_max / (2.0 * rho)

def wh_per_kg(j_per_kg):
    return j_per_kg / 3600.0

def rim_stress(rho, radius, omega):              # Pa
    return rho * radius**2 * omega**2

def critical_omega(sigma_max, rho, radius):      # rad/s
    return np.sqrt(sigma_max / (rho * radius**2))

def critical_peripheral_speed(sigma_max, rho):   # m/s
    return np.sqrt(sigma_max / rho)

def stored_energy_hoop(mass, radius, omega):     # J
    return 0.5 * mass * radius**2 * omega**2

def stored_energy_disc(mass, radius, omega):     # J
    return 0.25 * mass * radius**2 * omega**2

def annulus_moment_of_inertia(mass, r_outer, r_inner):
    return 0.5 * mass * (r_outer**2 + r_inner**2)

def radial_expansion(rho, radius, omega, youngs): # m
    return rho * radius**3 * omega**2 / youngs

def equivalent_lift_height(sigma_max, rho, g):    # m
    return sigma_max / (2.0 * rho * g)
```

**Self-check section (final cell) — assertions with their expected values.**

| # | Assertion | Expected value / tolerance |
|---|---|---|
| 1 | `volumetric_energy_density(250e6)` | exactly `1.25e8` J/m³ (the deck's "125 MJ/m³") |
| 2 | `gravimetric_energy_density(250e6, 7800)` | `16025.64` J/kg ± 1 J/kg, and equals `125e6/7800` to 1e-12 relative (the deck's "16 J/g") |
| 3 | `gravimetric_energy_density(1600e6, 1750)` | `457142.86` J/kg ± 1 J/kg (the deck's "460 J/g") |
| 4 | `gravimetric_energy_density(1.5e9, 7850)` | `95541.40` J/kg ± 0.01 (official Task 2 steel value) |
| 5 | `volumetric_energy_density(1.5e9)` | `7.5e8` J/m³ (official Task 1 steel value) |
| 6 | `critical_peripheral_speed(1.5e9, 7850)` | `437.13` m/s ± 0.01 (official Task 4 steel value) |
| 7 | `critical_peripheral_speed(1.0e9, 1900)` | `725.47` m/s ± 0.01 (official Task 4 fibreglass value) |
| 8 | `stored_energy_hoop(1000, 0.5, critical_omega(1.5e9, 7850, 0.5))` | `9.5541e7` J, within **0.1 %** of `1000 * 1.5e9/(2*7850)` (official Task 3 value 95 541 400 J) |
| 9 | `stored_energy_disc(m, R, w) / stored_energy_hoop(m, R, w)` | exactly `0.5` |
| 10 | `stored_energy_hoop(m, R, w)` vs `0.5*m*v**2` with `v = R*w` | agree to 1e-12 relative (hoop identity) |
| 11 | `stored_energy_disc(m, R, w)` vs `0.5*m*(v/2)**2` | agree to 1e-12 relative (disc identity) |
| 12 | `m*9.81*1000` | `9.81e6` J, and `1e3 * 9.5541e4 / 9.81e6` | `9.739`, which is **within 3 % of `10`** (the official "roughly ten times" claim) — do not assert 1 %, the official wording is deliberately loose |
| 13 | Numerical integration of the rim-stress chain (Euler–Cromer on the discrete-spring model of §4.1, 2000 masses, 200 steps) vs `rho*R**2*omega**2` | within **1 %** for $\theta_{\text{seg}} \le 1^\circ$; the error must fall when the segment count is doubled — this is the numerical check on the small-angle approximation |
| 14 | `critical_omega` scales as `R**-1` | `critical_omega(s, rho, R)/critical_omega(s, rho, 2*R)` = `2.0` within 1e-9 |
| 15 | `radial_expansion(7850, 0.5, critical_omega(1.5e9, 7850, 0.5), 2.0e11)` | `3.75e-3` m ± 1e-6 (3.75 mm), and `≤ radius` by a factor of 100+ |

The self-check cell prints a **PASS/FAIL summary** for all 15 assertions and must exit without error on the default USER INPUTS.

---

## 11. Examination relevance

### 11.1 Direct examination: **none found**

I searched **every** exam paper and the combined exam+solutions file in `project/extracted/text/` for the strings `flywheel`, `tensile stress`, `ultimate stress`, `Young's modulus`, `energy storage`, `gravimetric` and `volumetric energy`. The result is **zero hits in every paper**, including `Exercises_and_Solutions_Combined_exams_and_solutions_pdf.txt` (0 hits). The single occurrence of the word "flywheel" anywhere in the exam material is in `fallContent_Exercises_EM_week6_w_solutions_pdf.txt`, in a **solution** to an EM week-6 exercise: *"connect to a flywheel or simply increase the moment of inertia of the wind turbine"* — a wind-turbine smoothness remark, not a question about this topic.

**Therefore: this topic is not directly examined. There is no frequency to quote.** Do not tell students that flywheels "come up every year" — that would be invented.

### 11.2 Adjacent examination: the rotation content that the topic builds on

The exam does test the **prerequisite** physics. Counting the papers I actually read in `project/extracted/text/` and mapping each hit to its question number:

| Paper (file in `project/extracted/text/`) | Question | What it tests |
|---|---|---|
| `Exams_201705_English_Exam_pdf.txt` | **Q8** | moment of inertia of a physical pendulum about a displaced point (parallel-axis theorem) |
| `Exams_201705_English_Exam_pdf.txt` | **Q10** | angular velocity of a cylinder+bullet system after a collision (conservation of angular momentum) |
| `Exams_201708_English_Exam_pdf.txt` | **Q9** | moment of inertia of a rod (child) |
| `Exams_201905_English_Exam_pdf.txt` | **Q13** | a homogeneous cylindrical disc rotating; at what $\omega$ does a coin slide out (tests $I=\tfrac12 mR^2$ and the friction condition $m\omega^2 r = \mu mg$) |
| `Exams_Exam_Physics_PF_Summer_2024_pdf.txt` | **Q12** | angular velocity of a pulley as a function of the displacement $y$ |
| `Exams_Exam_Physics_PF_Summer_2024_pdf.txt` | **Q13** | two discs sharing a common angular velocity; find $I_2$ |
| `examTraining_Exam_training_Physics_PF_10060_2025_pdf.txt` | **Q12** | two colliding discs, find $I_2$ (a *training* paper, not a graded exam) |

**Count: 6 rotation questions across 4 graded exam papers** (201705 ×2, 201708 ×1, 201905 ×1, Summer 2024 ×2), plus 1 in a training paper. Papers with **no** rotation hits: `Exams_202005_English_Exam_pdf.txt`, `Exams_Exam_Physics_PF_Summer_2025_Answers_Copy_1_pdf.txt`, `Exams_all_quizzes_pdf.txt`, and the 22 December 2025 paper.

### 11.3 Recurring question types and traps

- **Type A — "which moment of inertia?"** (201705 Q8, 201708 Q9, 201905 Q13, Summer 2024 Q13). Options differ by $\tfrac12$, by the parallel-axis shift $md^2$, and by the hoop-vs-cylinder confusion. **This is the single most frequent trap and it is exactly the trap of this topic's §2.3 and PC-F.**
- **Type B — "angular momentum conservation"** (201705 Q10). Needs $I\omega$ with the *same* $I$ you used in Type A.
- **Type C — "friction on a rotating body"** (201905 Q13, and the weekly problem set E7). Needs the correct $I$ *and* the correct conversion of deg/min to rad/s — the very conversion the E7 sheet got wrong.
- **Type D — units and ranking**: converting J/kg ↔ Wh/kg ↔ J/m³ and deciding which technology stores more per kilogram. The topic's own closing quiz trains exactly this, so although the topic is not on the exam, its **numerical habits** are transferable and worth an hour of revision.

### 11.4 What to revise first

1. **Moments of inertia**: hoop $mR^2$, solid disc/cylinder $\tfrac12 mR^2$, rod $mL^2/12$, plus the parallel-axis theorem. Two of the six counted questions turn on this.
2. **$E = \tfrac12 I\omega^2$ and $v = R\omega$** — and the discipline of *never* writing $\tfrac12 mv^2$ with $v$ = rim speed unless the body is a hoop.
3. **The $\omega^2$ dependence** of stress and energy: MC options frequently offer $\omega$ instead of $\omega^2$ or $2\omega$.
4. **Unit discipline**: rad/s vs rpm, deg → rad, J/kg vs Wh/kg, Pa vs MPa, m³ vs cm³.
5. **Lowest priority** — the flywheel material table and the sustainability framing. They are lecture content, not exam content; know the *shape* of the results ($E/V=\sigma/2$, carbon fibre wins on both metrics, batteries win on mass-specific energy) and move on.

### 11.5 What the course overview says about the exam format

From the course overview deck `allSlides_E26_00_kursusoversigt_10060_alec_pdf.txt` (Alexander Simon Thrysøe, 10060 Fysik (PG), autumn 2026), verbatim:

- *"4 timers eksamen"*
- *"Multiple choice spørgsmål i stof fra hele kurset (både forår og efterår)"* — MC questions on material from the **whole course, both halves**.
- *"Alle hjælpemidler tilladt, dog ingen internetadgang eller lokal LLM"* — all aids allowed except internet and local LLMs.

From the Spring-2026 course overview / exam front sheet (`10060_Physics_Polytechnical_Foundation_Spring_2026_12102026_601_PM_10060_Fysik_PG_Physics_PF_20251222_pdf.txt`), verbatim:

- *"Skriftlig eksamen, mandag den 22. december, 2025"*; *"Varighed: 4 timer"*; *"Tilladte hjælpemidler: Alle hjælpemidler tilladt dog ingen internetadgang"*; *"Vægtning: Besvarelsen bedømmes som en helhed."*
- *"Sættet består af 24 multiple choice spørgsmål. Forkerte svar trækker ikke ned i bedømmelsen. Nogle spørgsmål har ét korrekt svar, i andre er det rigtige svar en kombination af flere svarmuligheder. Nogle, ikke helt rigtige, svarmuligheder trækker op i bedømmelsen."*

> **Note (resolved).** The December-2025 paper explicitly says **24** MC questions, **no penalty** for wrong answers, and that some questions are **multiple-answer** with partially correct answers scoring positively. `project/docs/CONVENTIONS.md` §3 has since been corrected to the same rule (item count 14–26 across the eight graded sittings; negative marking and the neutral "Do not know" option only up to and including Summer 2024; Summer 2025, December 2024 and December 2025 unpenalised, with partial credit possible), so the site-wide description and the paper now agree. The overview deck (4 h, MC, whole course) is common to both. **The website must follow the December-2025 paper's wording** and must not claim negative marking for that paper.

---

## 12. Uncertainties and open questions

1. **Which strength limit the official solution uses.** The official solution generator states the assumptions as *"For a thin hoop flywheel, the maximum specific (gravimetric) energy density is approximately: $E/m = \sigma/(2\rho)$; the volumetric energy density is $E/V = \sigma/2$ where $\sigma$ is the allowable tensile stress"* but it does **not** say, for each of its three materials, whether $\sigma$ is the yield or the ultimate value. It calls steel "high-strength steel" with $\sigma = 1.5$ GPa and fibreglass a "composite" with $\sigma = 1.0$ GPa. I have therefore quoted the official numbers **as given** and applied the course's own yield-vs-ultimate rule only where the course's table makes it explicit (steel at 250 MPa = yield; carbon fibre at 1600 MPa = ultimate). The 1.5 GPa value for "high-strength steel" is plausible for a high-strength alloy wire (above the yield of most bulk steels) but is **not** traceable to the course's own table.
2. **The slide error in the older deck.** `allSlides_Forel_sning_13_Energitema_1_Copy_1_pdf.txt` prints **35 J/g** for structural steel on the "Power Banks versus flywheel" slide; the newer `allSlides_10060_F2024_Lecture13_Sustainability_with_notes_pdf.txt` prints **16 J/g**. $125\ \mathrm{J/cm^3}/7.8\ \mathrm{g/cm^3} = 16.0$ J/g, so **16 J/g is correct** and 35 J/g is a slide error. I use 16 J/g throughout and flag it in §6 (misconception 11). The same slide pair also quotes the carbon-fibre value as 460 J/g, which matches $800/1.75 = 457$ J/g ✓.
3. **The last column of the course material table — resolved.** The `Efter_10060_Flywheel_F13` table has a sixth column, headed "[mm]", with the values 0.3 (steel), 0.9 (aluminium), 0.6 (carbon fibre), 21 (nylon 6/6). It is the elongation of the test rod of the slide's own Young's-modulus example ($F = 5000$ N, $A = 8\times10^{-5}$ m², $L = 1$ m): $\Delta L = FL/(YA)$. Read with $Y$ in units of $10^{10}$ N/m² this reproduces every one of the four printed values (steel 0.31 mm, aluminium 0.89 mm, carbon fibre 0.57 mm at the midpoint $Y = 1.1\times10^{11}$ Pa, nylon 6/6 20.8 mm), so **the $Y$ column is $10^{10}$ N/m², not $10^{11}$** — and the density column is $10^{3}$ kg/m³ (steel 7.8 → 7800 kg/m³, confirmed by the official Theme Day data at 7850 kg/m³). The column is used only as this consistency check; no website number depends on it.
4. **Week-7 weekly problem set (2026-09-02, page 1) contains a steel bar thermal-expansion example** (length expansion of a steel bridge) that is *thematically* adjacent (a material responding to a load) but is **not** a flywheel problem and is not included in the exercise index. Flagging it only so the next agent does not mistake it for an omission.
5. **The weekly problem set E7 sheet is arithmetically inconsistent.** The transcription notes record that the expression written on the sheet evaluates to ≈ 8.7 s, and that the sheet's 2.6 s is reproduced only if the lever arm were 0.5 m instead of the written 0.15 m; independently, the sheet's angle conversion multiplies *degrees* by $2\pi$ rad per revolution (giving 18.85 rad/s) instead of the correct $180\times(\pi/180)/60 = \pi/60 \approx 0.0524$ rad/s. A self-consistent solution with the written data gives $\Delta t = 5.0\times(\pi/60)/10.8 = 0.0242$ s. **I quote the sheet's 2.6 s** and flag the discrepancy in §5.7 and here, as instructed — the sheet is not corrected.
6. **E7 is not a solution-only sheet** in the sense flagged for 14 other transcripts: the transcript contains the statement header ("Opgave 15, Maj 2019"), the givens and the working, so it is marked simply *weekly problem set*. The sheet is headed *"Opgave 15, Maj 2019"* — the weekly set is dated 2026-12-02 in the filename, but this exercise is from Maj 2019, i.e. a re-used course problem from an earlier year. (The *"10/1 · 2018"* side-header note belongs to other sheets of the weekly set — `20260930__Opgaver_fra_forelsningen-1.md` and `-2.md` — and to "Opgave 13, Maj 2018" in `20261202__Opgaver_fra_forelsningen-2.md`, not to this one.)
7. **Hoop-versus-disc at equal stress limit is not settled by the lecture.** My §4.6 derivation compares the two geometries at equal mass, radius and $\omega$, which is what the official solution argues and what the exercise asks. A complete comparison at equal *allowable stress* needs the radial hoop-stress distribution in a solid disc (Poisson-ratio prefactor plus a hub constraint at the bore), which the lecture never develops. I have therefore deliberately **not** published a numerical "disc vs hoop gravimetric energy density" ratio beyond the factor 2 at equal speed. The website must not fabricate one.
8. **The lecture year.** The deck file is named `..._F2024_...` but its own course-overview slide marks Easter at 30/3 and 6/4, which matches the **Spring 2026** Danish Easter holiday, and the file lives in the Spring-2026 course folder. I have written the header table with the lecture number, the lecturer (**Alexander Bagger, Adjunkt, DTU Fysik**, taken from the deck's title slide) and **no date**, because no date appears in any source. If the orchestrator can establish the actual Spring-2026 date for Lecture 13, it should be added to the website's `topic-lectures` meta tag.
9. **The energy price figures on the "Power Banks versus flywheel" slide** (lithium $15 000 /kg, steel $22 /kg, carbon fibre $30 /kg, power bank 189 kr) are quoted verbatim from the deck; the currency symbol is ambiguous in the extraction (it renders as "$" but the 189 kr price indicates Danish kroner). I have not used these numbers in any calculation and the website should label them as "prices quoted on the lecture slide" with the currency marked uncertain.
10. **The "last column" of the deck's comparison slide** ("Structural Steel ≤ 125 [J/cm³], density = 7.8 [g/cm³] ⇒ 16 J/g") uses **J/cm³**, not MJ/m³; the two are numerically equal ($1\ \mathrm{J/cm^3} = 1\ \mathrm{MJ/m^3}$), so no conversion issue, but the website should present the units as the deck does to avoid confusion.
11. **Losses are not quantified anywhere in the course.** The deck names bearing friction and air drag as the two loss sources and shows a superconducting-bearing flywheel, but gives **no** loss coefficient, efficiency or usable-energy figure. Every "energy" number in this brief is therefore an **ideal upper bound**. Do not publish a round-trip efficiency for flywheels without a source.
12. **The exam-format discrepancy is now resolved, in favour of the papers.** The old shared statement in `CONVENTIONS.md` §3 ("14–15 MCQ with negative marking") described only the **earlier** papers. `CONVENTIONS.md` §3 and `CURRICULUM.md` §4 have been corrected against `project/docs/exams/exam-analysis.md` §4: the item count **varies from 14 to 26** across the eight graded sittings (15, 15, 19, 18, 14, 15, 26, 24), and **negative marking with a neutral "Do not know" option applies only up to and including Summer 2024** — Summer 2025, December 2024 and December 2025 do not penalise wrong answers and have no escape option, while partially correct option combinations can score positively. The December-2025 paper (24 MCQ, "MULTIPLE ANSWER", no penalty) is therefore the governing description of the **current** arrangement, and the website quotes it as this brief does. The per-paper history is in `project/docs/exams/papers/`. A student must not be told that wrong answers always cost points.
13. **The Spring 2026 course overview's grade weighting** ("eksamenskarakter") shows percentages on the preceding slide, but the extraction of that slide is too fragmentary to quote reliably; it has therefore been left out rather than guessed.

---

*End of brief. Companion files: website `project/web/topics/sustainability-flywheels/index.html`, notebook `project/notebooks/Sustainability/sustainability-flywheels_main.ipynb`.*
