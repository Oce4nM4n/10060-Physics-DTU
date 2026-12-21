# Central knowledge graph — DTU 10060 Physics (PG)

This file is **generated** by `project/tools/build_knowledge_graph.py`; do not edit it by hand. The machine-readable form is `project/docs/knowledge-graph.json`, and `project/docs/knowledge-graph.dot` is the Graphviz source of the topic/concept graph.

Every number below is read from disk at build time. The only authored inputs are the prerequisite list and the concept list, and both are checked: a topic is credited with a concept only when the concept's evidence patterns really occur in that topic's page, and every prerequisite endpoint must be a real topic.

## 1. Census

| node type | count |
|---|---|
| calculator | 114 |
| concept | 27 |
| courseNotebook | 36 |
| examItem | 151 |
| exercise | 525 |
| notebook | 29 |
| originalNotebook | 19 |
| source | 166 |
| topic | 21 |
| **total** | **1088** |

| edge type | count |
|---|---|
| applies | 75 |
| covers | 147 |
| derived-from | 166 |
| exercises | 525 |
| method-applies-to | 20 |
| prerequisite | 24 |
| provides | 143 |
| related | 72 |
| reuses | 36 |
| teaches | 74 |
| **total** | **1282** |

## 2. The topic graph

The 21 topics in three blocks, with the prerequisite edges of `project/docs/CURRICULUM.md` §2 and the published *related* relation of `project/web/assets/js/ecosystem-data.js`.

| topic | block | priority | prerequisites | related | exercises | exam items | formulas | calc | sim | sources |
|---|---|---|---|---|---|---|---|---|---|---|
| `kinematics-1d` | Mechanics | HIGH | — | `kinematics-2d`, `uncertainties`, `equations-of-motion`, `forces` | 25 | 16 | 41 | 6 | 3 | 7 |
| `kinematics-2d` | Mechanics | HIGH | `kinematics-1d`, `uncertainties` | `kinematics-1d`, `forces`, `equations-of-motion`, `gravitation` | 22 | 10 | 35 | 6 | 3 | 7 |
| `uncertainties` | Mechanics | HIGH | — | `equations-of-motion`, `forces`, `work-and-energy`, `collisions` | 20 | 7 | 28 | 5 | 3 | 9 |
| `forces` | Mechanics | HIGH | `kinematics-2d` | `kinematics-1d`, `kinematics-2d`, `gravitation`, `work-and-energy` | 15 | 24 | 35 | 6 | 3 | 12 |
| `equations-of-motion` | Mechanics | HIGH | `uncertainties` | `kinematics-1d`, `forces`, `harmonic-motion`, `uncertainties` | 21 | 0 | 61 | 6 | 3 | 4 |
| `work-and-energy` | Mechanics | HIGH | `forces` | `forces`, `potential-energy`, `energy-conservation`, `collisions` | 32 | 2 | 25 | 5 | 3 | 8 |
| `potential-energy` | Mechanics | HIGH | `work-and-energy` | `work-and-energy`, `energy-conservation`, `harmonic-motion`, `gravitation` | 25 | 1 | 35 | 5 | 3 | 4 |
| `energy-conservation` | Mechanics | MEDIUM | `potential-energy` | `work-and-energy`, `potential-energy`, `collisions`, `rotation` | 24 | 2 | 36 | 5 | 3 | 6 |
| `collisions` | Mechanics | HIGH | `forces` | `work-and-energy`, `rotation`, `energy-conservation` | 21 | 10 | 24 | 5 | 3 | 7 |
| `rotation` | Mechanics | HIGH | `energy-conservation`, `equations-of-motion` | `collisions`, `work-and-energy`, `harmonic-motion` | 13 | 17 | 43 | 5 | 3 | 14 |
| `harmonic-motion` | Mechanics | HIGH | `equations-of-motion` | `equations-of-motion`, `rotation`, `potential-energy` | 21 | 2 | 22 | 5 | 3 | 5 |
| `gravitation` | Mechanics | MEDIUM | `forces` | `forces`, `kinematics-2d`, `potential-energy` | 22 | 3 | 60 | 5 | 3 | 4 |
| `thermodynamics` | Thermal physics | HIGH | `work-and-energy`, `rotation`, `gravitation` | `work-and-energy`, `equations-of-motion`, `heat-pumps`, `rotation` | 51 | 29 | 64 | 6 | 3 | 22 |
| `heat-pumps` | Thermal physics | HIGH | `thermodynamics` | `thermodynamics`, `sustainability-flywheels`, `energy-conservation` | 25 | 5 | 29 | 6 | 3 | 7 |
| `sustainability-flywheels` | Thermal physics | MEDIUM | `work-and-energy`, `rotation`, `thermodynamics` | `work-and-energy`, `rotation`, `thermodynamics`, `heat-pumps` | 8 | 0 | 21 | 6 | 3 | 8 |
| `electric-charges-fields` | Electromagnetism | HIGH | — | `electric-potential-currents`, `magnetic-fields-forces` | 31 | 4 | 32 | 6 | 3 | 10 |
| `electric-potential-currents` | Electromagnetism | HIGH | `electric-charges-fields` | `electric-charges-fields`, `magnetic-fields-forces`, `sources-magnetic-field` | 21 | 2 | 35 | 6 | 3 | 8 |
| `magnetic-fields-forces` | Electromagnetism | HIGH | `electric-charges-fields` | `electric-charges-fields`, `sources-magnetic-field`, `electromagnetic-induction` | 42 | 8 | 31 | 5 | 3 | 9 |
| `sources-magnetic-field` | Electromagnetism | HIGH | `magnetic-fields-forces` | `magnetic-fields-forces`, `electric-potential-currents`, `electromagnetic-induction` | 35 | 2 | 56 | 5 | 3 | 7 |
| `electromagnetic-induction` | Electromagnetism | HIGH | `magnetic-fields-forces` | `sources-magnetic-field`, `magnetic-fields-forces`, `generators-motors` | 19 | 3 | 47 | 5 | 3 | 5 |
| `generators-motors` | Electromagnetism | HIGH | `electromagnetic-induction` | `electromagnetic-induction`, `magnetic-fields-forces`, `sustainability-flywheels` | 32 | 0 | 46 | 5 | 3 | 3 |

## 3. Cross-topic concepts

A concept is a body of physics that more than one topic teaches. The footprint is **computed**, not asserted: the builder reads the section headings of every topic page together with the `<h2>` block they sit in.  A heading under `<h2>Theory</h2>` gives a **teaches** edge (the topic explains that concept); a heading under the formula cheatsheet or the problem-solving guides gives an **applies** edge (the topic uses it, usually in a worked example).  The Overview block is navigation and is ignored.  Every pattern is anchored to wording the pages actually use, so "Amp" no longer matches "example" and "strain" no longer matches "constraints".

| concept | taught by | applied in | blocks | exercises | exam items | cross-topic | cross-block |
|---|---|---|---|---|---|---|---|
| **Energy, the work-energy theorem and conservation** | `work-and-energy`, `potential-energy`, `energy-conservation`, `collisions`, `rotation`, `gravitation`, `sustainability-flywheels`, `electric-charges-fields` | `work-and-energy`, `collisions`, `gravitation`, `thermodynamics`, `sustainability-flywheels`, `electric-charges-fields`, `magnetic-fields-forces` | Electromagnetism, Mechanics, Thermal physics | 176 | 39 | yes | yes |
| **Work and power** | `work-and-energy`, `rotation`, `heat-pumps`, `electric-potential-currents`, `magnetic-fields-forces`, `electromagnetic-induction`, `generators-motors` | `work-and-energy`, `harmonic-motion`, `electric-potential-currents`, `electromagnetic-induction`, `generators-motors` | Electromagnetism, Mechanics, Thermal physics | 184 | 37 | yes | yes |
| **Current, resistivity and Ohm's law** | `electric-potential-currents`, `magnetic-fields-forces`, `sources-magnetic-field`, `electromagnetic-induction`, `generators-motors` | `electric-potential-currents`, `magnetic-fields-forces`, `sources-magnetic-field`, `electromagnetic-induction`, `generators-motors` | Electromagnetism | 149 | 15 | yes | no |
| **Kinematics — motion described without forces** | `kinematics-1d`, `kinematics-2d`, `equations-of-motion`, `rotation` | `kinematics-1d`, `kinematics-2d`, `potential-energy` | Mechanics | 81 | 43 | yes | no |
| **Potential energy and conservative forces** | `potential-energy`, `energy-conservation`, `gravitation`, `electric-charges-fields` | `potential-energy`, `sustainability-flywheels`, `electric-charges-fields`, `magnetic-fields-forces` | Electromagnetism, Mechanics | 102 | 10 | yes | yes |
| **Vector algebra and components in the plane** | `kinematics-2d`, `forces`, `magnetic-fields-forces` | — | Electromagnetism, Mechanics | 79 | 42 | yes | yes |
| **Newton's laws and free-body diagrams** | `forces`, `equations-of-motion`, `rotation` | `forces`, `magnetic-fields-forces` | Mechanics | 49 | 41 | yes | no |
| **Circular motion and orbits** | `kinematics-2d`, `forces`, `gravitation` | `kinematics-2d`, `forces`, `energy-conservation`, `gravitation`, `magnetic-fields-forces` | Mechanics | 59 | 37 | yes | no |
| **Rotation: moment of inertia, torque and angular momentum** | `rotation`, `sustainability-flywheels`, `generators-motors` | `rotation`, `harmonic-motion`, `gravitation`, `sustainability-flywheels`, `magnetic-fields-forces`, `electromagnetic-induction`, `generators-motors` | Electromagnetism, Mechanics, Thermal physics | 53 | 17 | yes | yes |
| **Harmonic oscillation and the spring oscillator** | `forces`, `equations-of-motion`, `harmonic-motion` | `forces`, `equations-of-motion`, `potential-energy`, `energy-conservation`, `harmonic-motion` | Mechanics | 57 | 26 | yes | no |
| **Temperature, thermal equilibrium and expansion** | `thermodynamics`, `heat-pumps`, `electric-potential-currents` | `thermodynamics`, `electric-potential-currents` | Electromagnetism, Thermal physics | 97 | 36 | yes | yes |
| **The magnetic force and charged-particle motion** | `magnetic-fields-forces`, `sources-magnetic-field`, `generators-motors` | `magnetic-fields-forces`, `sources-magnetic-field` | Electromagnetism | 109 | 10 | yes | no |
| **Generators and electric motors** | `magnetic-fields-forces`, `electromagnetic-induction`, `generators-motors` | `magnetic-fields-forces`, `electromagnetic-induction`, `generators-motors` | Electromagnetism | 93 | 11 | yes | no |
| **Inverse-square fields: gravity and electrostatics** | `gravitation`, `electric-charges-fields` | `forces` | Electromagnetism, Mechanics | 53 | 7 | yes | yes |
| **Damping, resonance and the quality factor** | `equations-of-motion`, `harmonic-motion` | `equations-of-motion`, `harmonic-motion` | Mechanics | 42 | 2 | yes | no |
| **Numerical integration and non-dimensional analysis** | `equations-of-motion`, `harmonic-motion` | `uncertainties`, `equations-of-motion`, `harmonic-motion`, `sources-magnetic-field` | Mechanics | 42 | 2 | yes | no |
| **The first law of thermodynamics** | `energy-conservation`, `thermodynamics` | `thermodynamics` | Mechanics, Thermal physics | 75 | 31 | yes | yes |
| **The second law, entropy and the Carnot limit** | `thermodynamics`, `heat-pumps` | `thermodynamics`, `heat-pumps` | Thermal physics | 76 | 34 | yes | no |
| **Heat engines, refrigerators and heat pumps** | `thermodynamics`, `heat-pumps` | `thermodynamics`, `heat-pumps` | Thermal physics | 76 | 34 | yes | no |
| **The magnetic field as a vector field** | `magnetic-fields-forces`, `sources-magnetic-field` | `magnetic-fields-forces`, `sources-magnetic-field` | Electromagnetism | 77 | 10 | yes | no |
| **Electromagnetic induction and Faraday's law** | `electromagnetic-induction`, `generators-motors` | `sources-magnetic-field`, `electromagnetic-induction`, `generators-motors` | Electromagnetism | 51 | 3 | yes | no |
| **Linear momentum, impulse and collisions** | `collisions` | `kinematics-2d`, `collisions` | Mechanics | 21 | 10 | no | no |
| **Uncertainty, significant figures and error propagation** | `uncertainties` | `uncertainties` | Mechanics | 20 | 7 | no | no |
| **Kinetic theory and the ideal gas** | `thermodynamics` | `equations-of-motion`, `thermodynamics` | Thermal physics | 51 | 29 | no | no |
| **Flywheel energy storage and sustainability** | `sustainability-flywheels` | `sustainability-flywheels` | Thermal physics | 8 | 0 | no | no |
| **Electrostatics: charge, Coulomb's law and fields** | `electric-charges-fields` | `electric-charges-fields`, `magnetic-fields-forces` | Electromagnetism | 31 | 4 | no | no |
| **Electric potential, potential difference and capacitance** | `electric-potential-currents` | — | Electromagnetism | 21 | 2 | no | no |

### 3.1 Concept descriptions

- **Kinematics — motion described without forces** — Position, displacement, velocity and acceleration as functions of time, including the constant-acceleration relations and free fall.
  Taught by: `kinematics-1d`, `kinematics-2d`, `equations-of-motion`, `rotation`. Applied in: `kinematics-1d`, `kinematics-2d`, `potential-energy`. Exam items reachable: 43. Exercises reachable: 81.
- **Vector algebra and components in the plane** — Components, magnitudes, dot and cross products, and the change of basis needed to add two planar vectors.
  Taught by: `kinematics-2d`, `forces`, `magnetic-fields-forces`. Applied in: —. Exam items reachable: 42. Exercises reachable: 79.
- **Newton's laws and free-body diagrams** — Force as an interaction, the three laws, and the free-body diagram as the tool that turns a situation into an equation.
  Taught by: `forces`, `equations-of-motion`, `rotation`. Applied in: `forces`, `magnetic-fields-forces`. Exam items reachable: 41. Exercises reachable: 49.
- **Inverse-square fields: gravity and electrostatics** — The same mathematical form, F = k q1 q2 / r^2, used for both the gravitational and the Coulomb force; the field as the source of force.
  Taught by: `gravitation`, `electric-charges-fields`. Applied in: `forces`. Exam items reachable: 7. Exercises reachable: 53.
- **Work and power** — The work of a constant and of a variable force, the sign convention, and power as the rate of doing work.
  Taught by: `work-and-energy`, `rotation`, `heat-pumps`, `electric-potential-currents`, `magnetic-fields-forces`, `electromagnetic-induction`, `generators-motors`. Applied in: `work-and-energy`, `harmonic-motion`, `electric-potential-currents`, `electromagnetic-induction`, `generators-motors`. Exam items reachable: 37. Exercises reachable: 184.
- **Energy, the work-energy theorem and conservation** — Kinetic and potential energy, the work-energy theorem, and the conservation of mechanical energy in an isolated system.
  Taught by: `work-and-energy`, `potential-energy`, `energy-conservation`, `collisions`, `rotation`, `gravitation`, `sustainability-flywheels`, `electric-charges-fields`. Applied in: `work-and-energy`, `collisions`, `gravitation`, `thermodynamics`, `sustainability-flywheels`, `electric-charges-fields`, `magnetic-fields-forces`. Exam items reachable: 39. Exercises reachable: 176.
- **Potential energy and conservative forces** — Path independence, U as a state function, and the shape of U for the gravitational, elastic and electric interactions.
  Taught by: `potential-energy`, `energy-conservation`, `gravitation`, `electric-charges-fields`. Applied in: `potential-energy`, `sustainability-flywheels`, `electric-charges-fields`, `magnetic-fields-forces`. Exam items reachable: 10. Exercises reachable: 102.
- **Linear momentum, impulse and collisions** — Momentum and its conservation, the impulse-momentum theorem, and elastic/inelastic outcome classification.
  Taught by: `collisions`. Applied in: `kinematics-2d`, `collisions`. Exam items reachable: 10. Exercises reachable: 21.
- **Circular motion and orbits** — Uniform circular motion, centripetal acceleration, and the relation between the linear and angular descriptions; orbits as the large-scale case.
  Taught by: `kinematics-2d`, `forces`, `gravitation`. Applied in: `kinematics-2d`, `forces`, `energy-conservation`, `gravitation`, `magnetic-fields-forces`. Exam items reachable: 37. Exercises reachable: 59.
- **Rotation: moment of inertia, torque and angular momentum** — The rotational Newton law, the parallel-axis theorem, work and energy in rotation, and angular momentum conservation.
  Taught by: `rotation`, `sustainability-flywheels`, `generators-motors`. Applied in: `rotation`, `harmonic-motion`, `gravitation`, `sustainability-flywheels`, `magnetic-fields-forces`, `electromagnetic-induction`, `generators-motors`. Exam items reachable: 17. Exercises reachable: 53.
- **Harmonic oscillation and the spring oscillator** — Hooke's law, the SHM condition, the solution of the oscillator equation, and the energy of an oscillator.
  Taught by: `forces`, `equations-of-motion`, `harmonic-motion`. Applied in: `forces`, `equations-of-motion`, `potential-energy`, `energy-conservation`, `harmonic-motion`. Exam items reachable: 26. Exercises reachable: 57.
- **Damping, resonance and the quality factor** — Damped oscillations, the resonance peak of the driven oscillator, and the bandwidth/quality-factor relation.
  Taught by: `equations-of-motion`, `harmonic-motion`. Applied in: `equations-of-motion`, `harmonic-motion`. Exam items reachable: 2. Exercises reachable: 42.
- **Numerical integration and non-dimensional analysis** — Turning Newton's law into a differential equation and integrating it with Euler or Runge-Kutta steps; scaling a model into dimensionless form.
  Taught by: `equations-of-motion`, `harmonic-motion`. Applied in: `uncertainties`, `equations-of-motion`, `harmonic-motion`, `sources-magnetic-field`. Exam items reachable: 2. Exercises reachable: 42.
- **Uncertainty, significant figures and error propagation** — Random and systematic uncertainty, repeated measurements, and propagating uncertainties through a calculation.
  Taught by: `uncertainties`. Applied in: `uncertainties`. Exam items reachable: 7. Exercises reachable: 20.
- **Temperature, thermal equilibrium and expansion** — Thermal equilibrium and the zeroth law, the ideal-gas thermometer, thermal expansion and thermal stress.
  Taught by: `thermodynamics`, `heat-pumps`, `electric-potential-currents`. Applied in: `thermodynamics`, `electric-potential-currents`. Exam items reachable: 36. Exercises reachable: 97.
- **Kinetic theory and the ideal gas** — The molecular model, pressure and temperature from molecular motion, and the Maxwell speed distribution.
  Taught by: `thermodynamics`. Applied in: `equations-of-motion`, `thermodynamics`. Exam items reachable: 29. Exercises reachable: 51.
- **The first law of thermodynamics** — Internal energy, heat and work, and the process-work bookkeeping on p-V diagrams.
  Taught by: `energy-conservation`, `thermodynamics`. Applied in: `thermodynamics`. Exam items reachable: 31. Exercises reachable: 75.
- **The second law, entropy and the Carnot limit** — Entropy as a state function, the second law, reversible and irreversible processes, and the Carnot efficiency.
  Taught by: `thermodynamics`, `heat-pumps`. Applied in: `thermodynamics`, `heat-pumps`. Exam items reachable: 34. Exercises reachable: 76.
- **Heat engines, refrigerators and heat pumps** — The two-reservoir energy balance, the coefficients of performance, and their duality.
  Taught by: `thermodynamics`, `heat-pumps`. Applied in: `thermodynamics`, `heat-pumps`. Exam items reachable: 34. Exercises reachable: 76.
- **Flywheel energy storage and sustainability** — Volumetric and gravimetric energy density, the critical rotation speed, and the materials/energy trade-off.
  Taught by: `sustainability-flywheels`. Applied in: `sustainability-flywheels`. Exam items reachable: 0. Exercises reachable: 8.
- **Electrostatics: charge, Coulomb's law and fields** — Charge quantization and conservation, Coulomb's law, superposition, the electric field and field lines.
  Taught by: `electric-charges-fields`. Applied in: `electric-charges-fields`, `magnetic-fields-forces`. Exam items reachable: 4. Exercises reachable: 31.
- **Electric potential, potential difference and capacitance** — Potential as a field integral, the potential of point charges and continuous distributions, and the field as a gradient.
  Taught by: `electric-potential-currents`. Applied in: —. Exam items reachable: 2. Exercises reachable: 21.
- **Current, resistivity and Ohm's law** — Current density, drift, resistivity, Ohm's law, and power in a resistor.
  Taught by: `electric-potential-currents`, `magnetic-fields-forces`, `sources-magnetic-field`, `electromagnetic-induction`, `generators-motors`. Applied in: `electric-potential-currents`, `magnetic-fields-forces`, `sources-magnetic-field`, `electromagnetic-induction`, `generators-motors`. Exam items reachable: 15. Exercises reachable: 149.
- **The magnetic field as a vector field** — The field of a current element, the field of a long wire, a loop and a solenoid.
  Taught by: `magnetic-fields-forces`, `sources-magnetic-field`. Applied in: `magnetic-fields-forces`, `sources-magnetic-field`. Exam items reachable: 10. Exercises reachable: 77.
- **The magnetic force and charged-particle motion** — The Lorentz force, that it does no work, and the resulting circular and helical trajectories; the Hall effect as a carrier probe.
  Taught by: `magnetic-fields-forces`, `sources-magnetic-field`, `generators-motors`. Applied in: `magnetic-fields-forces`, `sources-magnetic-field`. Exam items reachable: 10. Exercises reachable: 109.
- **Electromagnetic induction and Faraday's law** — Magnetic flux, Faraday's law, Lenz's law, the motional emf and the eddy-current energy balance.
  Taught by: `electromagnetic-induction`, `generators-motors`. Applied in: `sources-magnetic-field`, `electromagnetic-induction`, `generators-motors`. Exam items reachable: 3. Exercises reachable: 51.
- **Generators and electric motors** — The rotating-coil generator, the reaction torque, back-emf and the energy balance of a motor.
  Taught by: `magnetic-fields-forces`, `electromagnetic-induction`, `generators-motors`. Applied in: `magnetic-fields-forces`, `electromagnetic-induction`, `generators-motors`. Exam items reachable: 11. Exercises reachable: 93.

## 4. The bridges

- 21 of 27 concepts are taught by more than one topic.
- 8 concepts cross a block boundary — these are the bridges the course itself uses to link the mechanics half to the thermal and electromagnetic halves.
  - **Energy, the work-energy theorem and conservation**: Electromagnetism, Mechanics, Thermal physics
  - **Inverse-square fields: gravity and electrostatics**: Electromagnetism, Mechanics
  - **Potential energy and conservative forces**: Electromagnetism, Mechanics
  - **Rotation: moment of inertia, torque and angular momentum**: Electromagnetism, Mechanics, Thermal physics
  - **Temperature, thermal equilibrium and expansion**: Electromagnetism, Thermal physics
  - **The first law of thermodynamics**: Mechanics, Thermal physics
  - **Vector algebra and components in the plane**: Electromagnetism, Mechanics
  - **Work and power**: Electromagnetism, Mechanics, Thermal physics

### 4.1 Concepts with no exam coverage

- **Flywheel energy storage and sustainability** — taught by `sustainability-flywheels`, but no graded item in the corpus sits on a topic that teaches it.

## 5. Exam coverage matrix

| topic | May 2017 | August 2017 | May 2019 | May 2020 | Summer 2024 | Summer 2025 | December 2024 | December 2025 | Training set (Dec 2024, two language editions) | total |
|---|---|---|---|---|---|---|---|---|---|---|
| `kinematics-1d` | 2 | 2 | 4 | 1 | 2 | · | 1 | 2 | 2 | 16 |
| `kinematics-2d` | · | 1 | 1 | 5 | 1 | · | · | 1 | 1 | 10 |
| `uncertainties` | · | · | · | · | 2 | · | 2 | 2 | 1 | 7 |
| `forces` | 2 | 2 | 2 | 6 | 4 | · | 3 | 2 | 3 | 24 |
| `equations-of-motion` | · | · | · | · | · | · | · | · | · | 0 |
| `work-and-energy` | · | · | 1 | · | · | · | · | 1 | · | 2 |
| `potential-energy` | · | · | · | · | · | · | · | · | 1 | 1 |
| `energy-conservation` | · | · | 1 | · | · | · | · | · | 1 | 2 |
| `collisions` | 2 | 2 | 3 | 1 | 1 | · | 1 | · | · | 10 |
| `rotation` | 4 | 3 | 2 | 1 | 3 | · | 1 | 1 | 2 | 17 |
| `harmonic-motion` | 1 | · | · | · | · | · | 1 | · | · | 2 |
| `gravitation` | 1 | · | · | · | · | · | 1 | · | 1 | 3 |
| `thermodynamics` | 3 | 3 | 4 | 4 | · | · | 6 | 4 | 5 | 29 |
| `heat-pumps` | · | 1 | · | · | · | · | 2 | 2 | · | 5 |
| `sustainability-flywheels` | · | · | · | · | · | · | · | · | · | 0 |
| `electric-charges-fields` | · | · | · | · | · | · | 1 | 2 | 1 | 4 |
| `electric-potential-currents` | · | · | · | · | · | · | 1 | 1 | · | 2 |
| `magnetic-fields-forces` | · | · | · | · | · | · | 4 | 2 | 2 | 8 |
| `sources-magnetic-field` | · | · | · | · | · | · | 1 | 1 | · | 2 |
| `electromagnetic-induction` | · | · | · | · | · | · | 1 | 2 | · | 3 |
| `generators-motors` | · | · | · | · | · | · | · | · | · | 0 |

## 6. Resources

| topic | source files | course notebooks (reused) | built notebooks | calculators | simulations | formula blocks |
|---|---|---|---|---|---|---|
| `kinematics-1d` | 7 | 3 | 3 | 6 | 3 | 41 |
| `kinematics-2d` | 7 | 2 | 1 | 6 | 3 | 35 |
| `uncertainties` | 9 | 15 | 1 | 5 | 3 | 28 |
| `forces` | 12 | 3 | 1 | 6 | 3 | 35 |
| `equations-of-motion` | 4 | 5 | 1 | 6 | 3 | 61 |
| `work-and-energy` | 8 | 2 | 1 | 5 | 3 | 25 |
| `potential-energy` | 4 | 1 | 1 | 5 | 3 | 35 |
| `energy-conservation` | 6 | 0 | 1 | 5 | 3 | 36 |
| `collisions` | 7 | 0 | 1 | 5 | 3 | 24 |
| `rotation` | 14 | 0 | 1 | 5 | 3 | 43 |
| `harmonic-motion` | 5 | 1 | 2 | 5 | 3 | 22 |
| `gravitation` | 4 | 3 | 2 | 5 | 3 | 60 |
| `thermodynamics` | 22 | 0 | 1 | 6 | 3 | 64 |
| `heat-pumps` | 7 | 0 | 1 | 6 | 3 | 29 |
| `sustainability-flywheels` | 8 | 1 | 1 | 6 | 3 | 21 |
| `electric-charges-fields` | 10 | 0 | 2 | 6 | 3 | 32 |
| `electric-potential-currents` | 8 | 0 | 1 | 6 | 3 | 35 |
| `magnetic-fields-forces` | 9 | 0 | 1 | 5 | 3 | 31 |
| `sources-magnetic-field` | 7 | 0 | 3 | 5 | 3 | 56 |
| `electromagnetic-induction` | 5 | 0 | 1 | 5 | 3 | 47 |
| `generators-motors` | 3 | 0 | 2 | 5 | 3 | 46 |

## 7. Evidence table

Every (concept, topic) pair the builder found, with the headings that justify it.  `teaches` means the heading is a theory section of that page; `applies` means it is a cheatsheet row or a problem-solving guide.  The matching headings are listed, so every claim in the tables above can be checked against the page it came from.

| concept | topic | relation | matching sections |
|---|---|---|---|
| kinematics | `kinematics-1d` | teaches | 2.1 — Position, displacement and distance; 2.2 — Average velocity; 2.3 — Instantaneous velocity and the derivative view; 2.4 — Instantaneous acceleration ... |
| kinematics | `kinematics-1d` | applies | 5.3 — Head-on approach and closing gap (relative motion in 1D); 5.4 — Vertical throw, free fall and time to ground |
| kinematics | `kinematics-2d` | teaches | 2.2 Ideal projectile motion: the decoupling of $x$ and $y$; 2.3 The projectile trajectory equation and $R$, $H$, $T$; 2.7 Relative motion and the Galilean transformation |
| kinematics | `kinematics-2d` | applies | 5.5 Two-body problems: relative motion and collision conditions |
| kinematics | `equations-of-motion` | teaches | 2.2 Kinematics as differentiation, and the two directions of integration |
| kinematics | `potential-energy` | applies | 5.1 Height change ⇄ speed exchange (vertical throw, free fall) |
| kinematics | `rotation` | teaches | 1. Angular kinematics and the radian |
| vectors | `kinematics-2d` | teaches | 2.1 Vectors, components and the coordinate frame in the plane |
| vectors | `forces` | teaches | 2.1 Force as an interaction; vectors and the net force |
| vectors | `magnetic-fields-forces` | teaches | 2.1 The magnetic field as a vector field |
| newton-laws | `forces` | teaches | 2.1 Force as an interaction; vectors and the net force; 2.2 Free-body diagrams (FBD); 2.8 Newton's first law, inertia and inertial frames; 2.9 Newton's second law ... |
| newton-laws | `forces` | applies | 1. Newton's second law and the net force; 3. Newton's third law; 22. Fictitious force and the net force from a $v$–$t$ graph; 5.1 Free-body diagrams: how many forces, and which ones ... |
| newton-laws | `equations-of-motion` | teaches | 2.1 Newton's second law as a differential equation |
| newton-laws | `rotation` | teaches | 3. Torque and the rotational Newton's second law |
| newton-laws | `magnetic-fields-forces` | applies | 5.5 Curved conductor and net force on a closed loop |
| inverse-square | `forces` | applies | 4. Weight and the gravitational field |
| inverse-square | `gravitation` | teaches | 2.1 Newton's law of universal gravitation; 2.2 The gravitational field |
| inverse-square | `electric-charges-fields` | teaches | 2.2 Coulomb's law and superposition; 2.7 Electrostatics versus gravitation |
| work-power | `work-and-energy` | teaches | 2.1 Work of a constant force; 2.2 Work of a varying force and along a curved path; 2.8 Power |
| work-power | `work-and-energy` | applies | Category 4 — Power of a constant force and the $P(t)$ graph; Category 5 — Friction, stopping and the average power of a decelerating body |
| work-power | `rotation` | teaches | 4. Rotational kinetic energy and rotational work |
| work-power | `harmonic-motion` | applies | 5.1 Period and frequency of a mass–spring system (and power-law scaling) |
| work-power | `heat-pumps` | teaches | 1. The two-reservoir energy balance of a cyclic machine; 7. The energy chain: gas → power plant → grid → heat pump versus gas boiler |
| work-power | `electric-potential-currents` | teaches | C6 · Electrical power, Joule heating and energy |
| work-power | `electric-potential-currents` | applies | Category F · Power, energy and design (Joule heating, battery life, power transmission) |
| work-power | `magnetic-fields-forces` | teaches | 2.2 The magnetic force on a moving charge, and why it does no work |
| work-power | `electromagnetic-induction` | teaches | 2.6 Eddy currents, Lenz braking and the energy balance |
| work-power | `electromagnetic-induction` | applies | 5.6 Generator emf, torque and power |
| work-power | `generators-motors` | teaches | C4 — Current, reaction force and the energy/heat balance |
| work-power | `generators-motors` | applies | P2 — Bar on rails: current, braking force and the energy balance |
| energy | `work-and-energy` | teaches | 2.3 Kinetic energy; 2.4 The work–energy theorem; 2.9 The energy ledger as a method |
| energy | `work-and-energy` | applies | Category 2 — Motion over hilly terrain with a spring (multi-part energy ledger) |
| energy | `potential-energy` | teaches | 2.2 Potential energy as a state function; 2.3 Gravitational potential energy near Earth's surface; 2.4 Elastic (spring) potential energy; 2.5 Mechanical energy conservation and the work of non-conservative forces ... |
| energy | `energy-conservation` | teaches | 2.2 Potential energy and its relation to force; 2.3 Gravitational potential energy; 2.4 Elastic potential energy; 2.5 Conservation of mechanical energy ... |
| energy | `collisions` | teaches | 8. Two-body energy split (fusion / decay) |
| energy | `collisions` | applies | PC-10 — Two-body decay: how the kinetic energy splits |
| energy | `rotation` | teaches | 4. Rotational kinetic energy and rotational work |
| energy | `gravitation` | teaches | 2.4 Gravitational potential energy; 2.5 Energy, escape velocity, bound and unbound orbits |
| energy | `gravitation` | applies | PC5 — Energy conservation between two points in a field; PC6 — Escape velocity; PC12 — Launched at half the escape velocity: altitude and impact speed |
| energy | `thermodynamics` | applies | 5.5 Kinetic theory: speeds, kinetic energy and heat capacity |
| energy | `sustainability-flywheels` | teaches | Concept A — Energy density as the currency of storage; Concept C — Rotational kinetic energy of a flywheel; Concept F — The energy-density limit of a flywheel, and how it compares |
| energy | `sustainability-flywheels` | applies | PC-C — Kinetic versus potential energy, mass-to-mass Theme Day 1, Task 3 |
| energy | `electric-charges-fields` | teaches | 2.6 Electric potential energy, conservative interaction and energy conservation |
| energy | `electric-charges-fields` | applies | PC-E — Potential energy, work and energy conservation |
| energy | `magnetic-fields-forces` | applies | 5.7 Work and potential energy of a loop |
| potential-energy | `potential-energy` | teaches | 2.1 Conservative forces and path independence; 2.2 Potential energy as a state function; 2.3 Gravitational potential energy near Earth's surface; 2.4 Elastic (spring) potential energy ... |
| potential-energy | `potential-energy` | applies | 5.2 Multi-stage motion: a conservative phase followed by a dissipative phase; 5.7 Reading an energy landscape (graph → force, equilibrium, turning points) |
| potential-energy | `energy-conservation` | teaches | 2.1 Conservative and non-conservative forces; 2.2 Potential energy and its relation to force; 2.3 Gravitational potential energy; 2.4 Elastic potential energy ... |
| potential-energy | `gravitation` | teaches | 2.4 Gravitational potential energy |
| potential-energy | `sustainability-flywheels` | applies | PC-C — Kinetic versus potential energy, mass-to-mass Theme Day 1, Task 3 |
| potential-energy | `electric-charges-fields` | teaches | 2.6 Electric potential energy, conservative interaction and energy conservation |
| potential-energy | `electric-charges-fields` | applies | PC-E — Potential energy, work and energy conservation |
| potential-energy | `magnetic-fields-forces` | applies | 5.7 Work and potential energy of a loop |
| momentum | `kinematics-2d` | applies | 5.5 Two-body problems: relative motion and collision conditions |
| momentum | `collisions` | teaches | 1. Linear momentum; 2. Impulse and the impulse–momentum theorem; 3. Conservation of linear momentum (isolated systems); 4. Centre of mass (bridge concept) ... |
| momentum | `collisions` | applies | PC-1 — Elastic head-on (1D) collision, unequal masses; PC-2 — Perfectly inelastic (sticking) collision; PC-6 — Impulse from a force–time graph; PC-8 — Multi-stage collisions (three or more bodies) |
| circular-motion | `kinematics-2d` | teaches | 2.5 Uniform circular motion; 2.6 Non-uniform circular motion |
| circular-motion | `kinematics-2d` | applies | 5.6 Uniform circular motion: centripetal acceleration, weightlessness, rotors; 5.7 Non-uniform circular motion and the tangential/radial decomposition |
| circular-motion | `forces` | teaches | 2.15 (Bridge) Centripetal force is a net force, not a new force; 2.16 The banked curve with friction — the full two-branch analysis |
| circular-motion | `forces` | applies | 17. Circular motion; 18. Conical pendulum and banked curve; 5.9 Circular motion: centripetal force, conical pendulum, banked curve; 5.11 Three fresh worked examples: stacked blocks, the wall-pressed book, the banked curve |
| circular-motion | `energy-conservation` | applies | 5.4 Circular motion on a smooth track: speed vs angle and loss of contact |
| circular-motion | `gravitation` | teaches | 2.5 Energy, escape velocity, bound and unbound orbits; 2.6 Circular orbits and satellite motion; 2.7 Kepler's laws, elliptical orbits, tides and the limits of Newtonian gravity |
| circular-motion | `gravitation` | applies | PC2 — Orbital speed and period of a circular orbit; PC4 — Satellite motion at a given altitude (the ISS problem); PC9 — Central mass from an orbital period (Kepler III inverted); PC10 — Elliptical orbit: geometry, apsis speeds, where is the Earth? ... |
| circular-motion | `magnetic-fields-forces` | applies | 5.2 Circular motion: radius and period of a charged particle; 5.10 Charged particle around a charged distribution (Newton's law for circular motion) |
| rotation | `rotation` | teaches | 1. Angular kinematics and the radian; 2. Moment of inertia - the mass-distribution scalar; 3. Torque and the rotational Newton's second law; 4. Rotational kinetic energy and rotational work ... |
| rotation | `rotation` | applies | Category 1 — Computing the moment of inertia of a body; Category 6 — Torque and angular acceleration of a rigid body about a fixed axis; Category 7 — Friction torque bringing a spinning wheel to rest; Category 9 — Angular momentum conservation in an inelastic impact ... |
| rotation | `harmonic-motion` | applies | 5.6 Physical pendulum: moment of inertia, period and the finite-amplitude correction |
| rotation | `gravitation` | applies | PC8 — Flyby: energy and angular momentum |
| rotation | `sustainability-flywheels` | teaches | Concept C — Rotational kinetic energy of a flywheel; Concept D — The stress in a rotating hoop |
| rotation | `sustainability-flywheels` | applies | PC-G — Bridge: solid-disc rotational dynamics with a friction torque weekly problem set |
| rotation | `magnetic-fields-forces` | applies | 5.6 Torque on a current loop; 5.11 Analogue meter and DC motor (torque as a measuring principle) |
| rotation | `electromagnetic-induction` | applies | 5.6 Generator emf, torque and power |
| rotation | `generators-motors` | teaches | C6 — The rotating coil: generator emf, phase and reaction torque |
| rotation | `generators-motors` | applies | P6 — Reaction torque and torque ripple of a generator; P7 — DC motor: back emf, current, torque and efficiency |
| oscillations | `forces` | teaches | 2.14 (Bridge) Restoring force — Hooke's law |
| oscillations | `forces` | applies | 18. Conical pendulum and banked curve; 19. Hooke's law and the rotating spring; 5.9 Circular motion: centripetal force, conical pendulum, banked curve |
| oscillations | `equations-of-motion` | teaches | 2.5 Force models: damping, drag, and the driven oscillator |
| oscillations | `equations-of-motion` | applies | Guide 5 — Forced oscillations: steady state, phase lag and resonance; Guide 7 — Nonlinear oscillators: the period depends on the amplitude |
| oscillations | `potential-energy` | applies | 5.6 Pendulum: speed at the bottom and string tension |
| oscillations | `energy-conservation` | applies | 5.7 Pendulum released from rest: speed and tension at the bottom; 5.8 Pendulum that catches a nail: minimum nail distance |
| oscillations | `harmonic-motion` | teaches | 2.1 · Hooke's law, the restoring force, and the SHM condition; 2.2 · The simple harmonic oscillator solution; 2.3 · Energy in simple harmonic motion; 2.4 · Pendulums: simple, physical and torsional ... |
| oscillations | `harmonic-motion` | applies | 5.2 Velocity of an SHM body from its displacement (energy method); 5.4 Simple pendulum: speed and string tension at the bottom of a swing; 5.5 Pendulum striking a nail: the minimum nail depth for a full rotation; 5.6 Physical pendulum: moment of inertia, period and the finite-amplitude correction ... |
| damping-resonance | `equations-of-motion` | teaches | 2.5 Force models: damping, drag, and the driven oscillator |
| damping-resonance | `equations-of-motion` | applies | Guide 5 — Forced oscillations: steady state, phase lag and resonance |
| damping-resonance | `harmonic-motion` | teaches | 2.5 · Damped oscillations; 2.6 · Forced oscillations and resonance |
| damping-resonance | `harmonic-motion` | applies | 5.9 Damped and driven oscillators: amplitude, decay and resonance |
| numerical | `uncertainties` | applies | C9 · Model discovery by dimensional analysis (natural scales) and dimensionless regression |
| numerical | `equations-of-motion` | teaches | 2.2 Kinematics as differentiation, and the two directions of integration; 2.3 The state, the dynamics function, and the first-order reformulation; 2.4 Numerical integration: Euler, Euler–Cromer, modified Euler, adaptive stepping; 2.7 Nonlinearity, dimensionless scaling, and numerical search |
| numerical | `equations-of-motion` | applies | Guide 1 — Choosing and validating a numerical integrator; Guide 6 — Dimensionless scaling and molecular potentials (Lennard-Jones); Guide 7 — Nonlinear oscillators: the period depends on the amplitude; Guide 8 — Design by trial and error, and root-finding |
| numerical | `harmonic-motion` | teaches | 2.7 · Bridge — numerically integrating the oscillator |
| numerical | `harmonic-motion` | applies | 5.10 Numerically simulating an oscillator (integrator choice and convergence) |
| numerical | `sources-magnetic-field` | applies | Worked numerical examples at three difficulty levels — quick index |
| uncertainty | `uncertainties` | teaches | 2.1 What a measurement claims: uncertainty, significant figures, reporting; 2.2 Random and systematic uncertainty; accuracy vs precision; 2.3 Repeated measurements: mean, standard deviation, SDOM; 2.4 The normal distribution and the standard score ... |
| uncertainty | `uncertainties` | applies | C6 · Mean, standard deviation and the standard deviation of the mean; C7 · Standard score / compatibility test; C8 · Regression, model choice and parameter uncertainties; C9 · Model discovery by dimensional analysis (natural scales) and dimensionless regression |
| temperature | `thermodynamics` | teaches | 2.1 Thermal equilibrium and temperature; 2.2 Heat, heat capacity and phase changes; 2.3 Thermal expansion and thermal stress; 2.4 Heat transport |
| temperature | `thermodynamics` | applies | 5.1 Thermal expansion and thermal stress; 5.2 Calorimetry, phase changes and mixing; 5.3 Heat transport, insulation and radiation; 5.5 Kinetic theory: speeds, kinetic energy and heat capacity |
| temperature | `heat-pumps` | teaches | 3. The Carnot limit and the temperature lift |
| temperature | `electric-potential-currents` | teaches | C5 · Resistivity, resistance, Ohm's law and temperature |
| temperature | `electric-potential-currents` | applies | Category E · Resistance, geometry and temperature |
| kinetic-gas | `equations-of-motion` | applies | Guide 6 — Dimensionless scaling and molecular potentials (Lennard-Jones) |
| kinetic-gas | `thermodynamics` | teaches | 2.5 Kinetic theory of gases and the ideal gas law Bridge |
| kinetic-gas | `thermodynamics` | applies | 5.4 Ideal-gas state changes (the combined gas law); 5.5 Kinetic theory: speeds, kinetic energy and heat capacity |
| first-law | `energy-conservation` | teaches | 2.6 The extended energy theorem: non-conservative forces and internal energy |
| first-law | `thermodynamics` | teaches | 2.6 First law of thermodynamics and thermodynamic processes |
| first-law | `thermodynamics` | applies | 5.6 First law on p–V diagrams: work, heat, internal energy; 5.7 Classifying processes and using the four-process table |
| second-law | `thermodynamics` | teaches | 2.7 Second law, engines, Carnot and entropy |
| second-law | `thermodynamics` | applies | 5.8 Engines, Carnot efficiency and the second law; 5.10 Entropy and the second law |
| second-law | `heat-pumps` | teaches | 3. The Carnot limit and the temperature lift |
| second-law | `heat-pumps` | applies | 5.1 — Carnot heat pump between two temperatures; 5.5 — Efficiency of a real machine versus the Carnot limit |
| heat-pump | `thermodynamics` | teaches | 2.7 Second law, engines, Carnot and entropy |
| heat-pump | `thermodynamics` | applies | 5.8 Engines, Carnot efficiency and the second law; 5.9 Refrigerators and heat pumps |
| heat-pump | `heat-pumps` | teaches | 1. The two-reservoir energy balance of a cyclic machine; 2. Coefficient of performance and the duality; 4. Inside the machine: the vapour–compression cycle; 5. Enthalpy and the pressure–enthalpy diagram ... |
| heat-pump | `heat-pumps` | applies | 5.1 — Carnot heat pump between two temperatures; 5.3 — SCOP from a table of heating periods and a COP curve; 5.4 — Heat pump versus gas boiler: break-even efficiency; 5.6 — COP duality ... |
| flywheel | `sustainability-flywheels` | teaches | Concept A — Energy density as the currency of storage; Concept B — Stress, strain and Young's modulus; Concept C — Rotational kinetic energy of a flywheel; Concept E — Which strength limit governs (yield vs ultimate) ... |
| flywheel | `sustainability-flywheels` | applies | PC-A — Volumetric energy density of a flywheel Theme Day 1, Task 1; PC-B — Gravimetric energy density and the battery comparison Theme Day 1, Task 2; PC-D — Critical peripheral speed Theme Day 1, Task 4 |
| electrostatics | `electric-charges-fields` | teaches | 2.1 Electric charge, quantization and conservation; 2.2 Coulomb's law and superposition; 2.3 The electric field; 2.4 Field lines and fields of continuous charge distributions ... |
| electrostatics | `electric-charges-fields` | applies | PC-A — Coulomb force and equilibrium of a test charge; PC-C — Field of continuous charge distributions and infinite surfaces; PC-D — Charged particle in a uniform field (projectile analogy) |
| electrostatics | `magnetic-fields-forces` | applies | 5.2 Circular motion: radius and period of a charged particle; 5.10 Charged particle around a charged distribution (Newton's law for circular motion) |
| potential | `electric-potential-currents` | teaches | C1 · Electric potential and potential difference; C2 · Potential of point charges and continuous distributions; C3 (bridge) · The field as the negative gradient of the potential |
| current | `electric-potential-currents` | teaches | C4 (bridge) · Current, current density and drift velocity; C5 · Resistivity, resistance, Ohm's law and temperature; C6 · Electrical power, Joule heating and energy |
| current | `electric-potential-currents` | applies | Category D · Current, carrier density and drift velocity; Category F · Power, energy and design (Joule heating, battery life, power transmission) |
| current | `magnetic-fields-forces` | teaches | 2.5 The magnetic force on a current-carrying conductor; 2.6 The current loop as a magnetic dipole |
| current | `magnetic-fields-forces` | applies | 5.4 Force on a straight current-carrying conductor; 5.6 Torque on a current loop |
| current | `sources-magnetic-field` | teaches | 2.1 The Biot–Savart law: a current element produces a field; 2.5 The field of a current loop and the magnetic dipole moment (Bridge) |
| current | `sources-magnetic-field` | applies | Category 2 — Contribution of a single current element (Biot–Savart); Category 5 — Field of a current loop, and inverting for the current; Category 8 (adjacent) — Induced current in a loop driven by a known source field |
| current | `electromagnetic-induction` | teaches | 2.3 Lenz's law and the direction of the induced current |
| current | `electromagnetic-induction` | applies | 5.1 Direction of an induced current (Lenz's law); 5.3 Time-dependent field → instantaneous emf and current; 5.7 Periodic or exponentially changing field: shape of the current |
| current | `generators-motors` | teaches | C4 — Current, reaction force and the energy/heat balance |
| current | `generators-motors` | applies | P2 — Bar on rails: current, braking force and the energy balance; P5 — Rotating-coil generator: emf, frequency, phase and load current; P7 — DC motor: back emf, current, torque and efficiency |
| magnetic-field | `magnetic-fields-forces` | teaches | 2.1 The magnetic field as a vector field; 2.3 Particle trajectories in a uniform magnetic field; 2.4 Crossed electric and magnetic fields: the velocity selector Bridge; 2.6 The current loop as a magnetic dipole |
| magnetic-field | `magnetic-fields-forces` | applies | 5.6 Torque on a current loop |
| magnetic-field | `sources-magnetic-field` | teaches | 2.1 The Biot–Savart law: a current element produces a field; 2.2 The field of a long straight wire; 2.5 The field of a current loop and the magnetic dipole moment (Bridge); 2.6 Solenoids, toroids and Ampère's law (Bridge) ... |
| magnetic-field | `sources-magnetic-field` | applies | Category 1 — Field of a long straight wire; Category 2 — Contribution of a single current element (Biot–Savart); Category 5 — Field of a current loop, and inverting for the current; Category 6 — Solenoids, toroids and Ampère's law |
| magnetic-force | `magnetic-fields-forces` | teaches | 2.2 The magnetic force on a moving charge, and why it does no work; 2.3 Particle trajectories in a uniform magnetic field; 2.4 Crossed electric and magnetic fields: the velocity selector Bridge; 2.5 The magnetic force on a current-carrying conductor ... |
| magnetic-force | `magnetic-fields-forces` | applies | 5.1 Direction of the magnetic force on a single charge; 5.3 Helical path in a field; 5.8 Velocity selector and crossed fields; 5.9 Hall effect: measuring the field or the carriers |
| magnetic-force | `sources-magnetic-field` | teaches | 2.4 Force between two parallel currents; 2.7 The Hall effect and Hall probes (Bridge) |
| magnetic-force | `sources-magnetic-field` | applies | Category 4 — Force between two parallel currents; Category 7 — The Hall effect: measuring a field, a density or a carrier sign |
| magnetic-force | `generators-motors` | teaches | C4 — Current, reaction force and the energy/heat balance |
| induction | `sources-magnetic-field` | applies | Category 8 (adjacent) — Induced current in a loop driven by a known source field |
| induction | `electromagnetic-induction` | teaches | 2.1 Magnetic flux; 2.2 Faraday's law and the induced emf; 2.3 Lenz's law and the direction of the induced current; 2.4 Motional emf ... |
| induction | `electromagnetic-induction` | applies | 5.1 Direction of an induced current (Lenz's law); 5.4 Motional emf on a moving rod or loop; 5.5 Eddy currents, induced electric field and braking |
| induction | `generators-motors` | teaches | C1 — Magnetic flux through a loop Bridge; C2 — Faraday's law and Lenz's law Bridge; C3 — Motional emf and the charge-separation equilibrium; C5 — The induced electric field and eddy currents ... |
| induction | `generators-motors` | applies | P1 — Motional emf of a conductor moving in a uniform field; P3 — Changing flux: Faraday's law and Lenz's law; P4 — The induced electric field and the emf around a circle |
| em-machines | `magnetic-fields-forces` | teaches | 2.8 Two applications: the analogue meter and the DC motor |
| em-machines | `magnetic-fields-forces` | applies | 5.11 Analogue meter and DC motor (torque as a measuring principle) |
| em-machines | `electromagnetic-induction` | teaches | 2.7 The rotating-coil generator |
| em-machines | `electromagnetic-induction` | applies | 5.6 Generator emf, torque and power |
| em-machines | `generators-motors` | teaches | C6 — The rotating coil: generator emf, phase and reaction torque; C7 — The DC motor, the commutator and the induction motor |
| em-machines | `generators-motors` | applies | P5 — Rotating-coil generator: emf, frequency, phase and load current; P6 — Reaction torque and torque ripple of a generator; P7 — DC motor: back emf, current, torque and efficiency |
