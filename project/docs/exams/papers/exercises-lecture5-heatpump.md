# Course exercise set 5 (Lecture 5) — heat pumps, SCOP and the grid

**Course:** DTU 10060 Physics (PG) / 10062 Physics (Polytechnical Foundation)
**Fragment:** `project/docs/exams/papers/exercises-lecture5-heatpump.md`
**Source type:** one course exercise sheet with official solutions. **It is not an examination
paper.** No exam date, no session number, no multiple-choice options, no marking scheme.

---

## 1. Source and provenance

| Field | `Problems_Lecture5.pdf` (problems **with** solutions) | `Problems_Lecture5_heatpump.pdf` (problems only) |
|---|---|---|
| Original file | `/Users/ayushman/02-Resources/Physics/Exercises and Solutions/Problems_Lecture5.pdf` | `/Users/ayushman/02-Resources/Physics/Exercises and Solutions/Problems_Lecture5_heatpump.pdf` |
| Extracted text read | `project/extracted/text/Exercises_and_Solutions_Problems_Lecture5_pdf.txt` (10 531 bytes) | `project/extracted/text/Exercises_and_Solutions_Problems_Lecture5_heatpump_pdf.txt` (4 578 bytes) |
| Language | English | English |
| Pages | 9 (from `project/extracted/text/_manifest.json`, i.e. the `pdfinfo` page count) | 5 |
| Footer date | every page carries `Tuesday 01/10-2024` and the running head `DTU … Physics (PF)` | the same |
| Answer key | **Yes** — each problem is followed by a `Problem N - Solutions:` block | none |
| Context | lives in the workspace `Exercises and Solutions/` folder next to the combined exam-and-solutions volume | the same folder |

**Two copies of each file.** The `fallContent/` folder holds byte-identical copies of both
(sha1 `5613eb85a45e` and `c54feb93525a`), which the manifest records as duplicates. The
`Exercises and Solutions/` copies are canonical here.

**The two files hold the same four problems.** The 5-page file carries only the problem
statements; the 9-page file carries the same statements *plus* the official solutions, with the
statements and the solution blocks interleaved problem by problem. Everything recorded below is
taken from the 9-page file, because it is the one that carries the official answers.

**The footer date is not an exam date.** `01/10-2024` is the date the sheet was printed for the
lecture (1 October 2024 was a Tuesday). The sheet is coursework, not a sitting, and it carries no
session number, no candidate number and no options list.

**The solutions are official but they are not always arithmetically self-consistent.** Two of the
four solution blocks disagree with their own inputs when the arithmetic is redone; both are
recorded in §4.3 and §4.4 rather than being quietly adopted or quietly dropped.

**Reading conventions.** `pdftotext -layout` output. The solution pages interleave a narrow left
column (the numbered question) with a wide right column (the answer), so the extractor emits the
question and the answer on the same physical line. The numbers below were re-derived
independently in Python from the stated inputs, not copied from the solution blocks.

---

## 2. Format

| Aspect | `Problems_Lecture5.pdf` |
|---|---|
| Time allowed | none stated — not an exam paper |
| Number of items | **4 problems**, numbered 1–4, each with three sub-parts |
| Type | open-ended calculation exercises, answered in prose and formulae; **no options, no marking scheme** |
| Topics | heat pumps throughout: the Carnot heat pump, a vapour-compression machine on a refrigerant, the seasonal COP, and the heat pump against a gas stove |
| Figures | Problem 2 and Problem 3 each depend on a figure that the text layer does not carry (a refrigerant *p–h* chart and a COP-versus-temperature graph). `project/extracted/figures/` is empty, and the extraction keeps no figure caption or alt text |
| Official answers | present for all four problems (see §4) |

**Sub-part counts.** Problem 1 asks for the COP, the input power and the extracted heat. Problem 2
asks for the COP, the heat pumped per cycle and the refrigerant mass flow. Problem 3 asks for one
table to be filled in and one SCOP. Problem 4 asks for the break-even plant efficiency, the
typical plant efficiency and the reason no thermal plant approaches 100 %.

---

## 3. Question-by-question table

| Q | Topic (slug) | Concept tested | Difficulty | Correct answer | The trap |
|---|---|---|---|---|---|
| 1 | `heat-pumps` | The Carnot heat pump: COP of a reversible pump, the work needed per unit of delivered heat, and the heat taken from the cold reservoir | EASY | COP = Th/(Th − Tc) = 308/45 = **6.84**; input power = 10 kW/6.84 = **1.46 kW** (the sheet rounds the COP to 6.8 first and writes 1.47 kW); Qc = Qh − W = **8.53 kW** | Writing the refrigerator COP Tc/(Th − Tc) and getting 5.84 instead of 6.84 — the machine *delivers* heat, so the numerator is the hot reservoir; or taking the extracted heat to be the 10 kW instead of the work |
| 2 | `heat-pumps` | A vapour-compression heat pump on R410a: reading a *p–h* chart, the isentropic/isothermal model, the heat pumped per kilogram of refrigerant and the mass flow needed for a given delivered power | MEDIUM | Qc = (415 − 265) = **150 kJ/kg**; W = (465 − 415) = **50 kJ/kg**; Qh = **200 kJ/kg**; COP = Qh/W = **4.0** (the sheet prints 3.9 — see §4.3); mass flow for 10 kW of heat = 10/200 = **0.050 kg/s = 50 g/s** | Quoting the *refrigerator* COP (Qc/W = 3.0) instead of the heat-pump COP, or forgetting that the machine works per unit mass of refrigerant, so part 3 is a mass-flow calculation and not a power calculation |
| 3 | `heat-pumps` | The seasonal COP: a heating season split into temperature bands, the energy each band delivers, the electricity each band consumes, and the ratio of the seasonal totals | MEDIUM | Heat per band = **6000 / 8000 / 6000 kWh** (total 20 000 kWh); COP per band read from the missing graph = **2.6 / 3.6 / 4.6**; electricity per band = 6000/2.6, 8000/3.6, 6000/4.6 = **2308 / 2222 / 1304 kWh** (total ≈ 5834 kWh); SCOP = 20 000/5834 = **3.43** (the sheet prints 3.44 — see §4.4) | **Averaging the three COPs** (a naive mean of 2.6, 3.6 and 4.6 is 3.60) instead of dividing the seasonal heat total by the seasonal electricity total; the mean is not even the right weighted average, because the electricity weighting is E_heat/K, not a plain arithmetic mean |
| 4 | `heat-pumps` | The heat pump against a gas stove: the break-even efficiency of a gas-fired power plant, the real efficiency of such a plant, and why it is capped by the Carnot limit | MEDIUM | Break-even plant efficiency η = 1/(0.9 × 3.5) = **0.32**; typical gas plant efficiency **≈ 50 %** (the sheet cites Fraunhofer ISE, 2015); Carnot limit for a plant limited to ≈ 600 °C steam and ≈ 350 K cooling is **≈ 60 %**, so the real machine sits near 50 % | Forgetting the grid loss, so that the break-even comes out as 1/3.5 = 0.29 instead of 0.32 — the plant has to produce the electricity *and* the grid has to deliver it; and the parallel mistake of treating the plant as a pure efficiency box with no Carnot ceiling on its working temperature |

---

## 4. Worked reasoning for the questions you could not decode

### 4.1 Problem 2 — the *p–h* chart is not in the text layer

Problem 2 asks for the COP of an R410a machine "based on the figure". The figure is a
refrigerant *p–h* diagram for R410a between 253 K and 313 K; it is not in the extracted text and
`project/extracted/figures/` is empty, so the state points cannot be re-read.

What the official solution block does is quote the three enthalpy *differences* it read off that
chart, which is enough to reproduce every number. Read consistently with the standard
vapour-compression cycle, those three differences fix all four states:

| state | description | $h$ |
|---|---|---|
| 1 | saturated vapour leaving the evaporator at 253 K | 415 kJ/kg |
| 2 | after the isentropic compression to 313 K | 465 kJ/kg |
| 3 | saturated liquid leaving the condenser at 313 K | 265 kJ/kg |
| 4 | after the expansion back to 253 K | 265 kJ/kg |

so the three differences the sheet prints are exactly

```
Qc = h1 − h4 = 415 − 265 = 150 kJ/kg   (evaporator, 253 K)
W  = h2 − h1 = 465 − 415 =  50 kJ/kg   (compressor)
Qh = h2 − h3 = 465 − 265 = 200 kJ/kg   (condenser, 313 K)
```

and $Q_h = Q_c + W$ closes ($200 = 150 + 50$), which is the check that this is the right
labelling of the four states.

**A note on the expansion.** The sheet's numbers require $h_4 = h_3$, that is, the expansion is
treated as a throttle. The problem statement asks for an *isentropic* expansion, in which the
enthalpy would drop below $h_3$ and the three differences would no longer close as printed. The
figure that would settle this is not in the text layer, so this fragment records the sheet's own
reading; a reader who resolves the chart differently should say so explicitly.

so the delivered heat per kilogram of refrigerant is 200 kJ/kg and the mass flow that delivers
10 kW is 10 kJ/s ÷ 200 kJ/kg = 0.050 kg/s = 50 g/s. The two numbers that depend on the chart
itself (the enthalpies) are marked as such in §7.

### 4.2 Problem 3 — the COP-versus-temperature graph is not in the text layer

Problem 3's table has an empty COP column and an empty electricity column; the instruction is to
"use the graph below to find COP values". The graph (COP against outdoor and supply temperature)
is missing from the extraction. The official solution block nevertheless prints the three COP
values it read off it — 2.6, 3.6 and 4.6 for the three bands — and the filled table, so the
arithmetic is recoverable even though the curve is not.

The band data that *is* in the text:

| Band | Outside / °C | Th / °C | Tc / °C | P_heat / kW | Hours / year | Heat / kWh |
|---|---|---|---|---|---|---|
| T < 0 | (below 0) | 55 | −3 | 6 | 1000 | 6000 |
| 0 < T < 5 | | 45 | 2 | 4 | 2000 | 8000 |
| 5 < T < 10 | | 35 | 7 | 2 | 3000 | 6000 |
| | | | | | | **20 000** |

Note that the outdoor-temperature labels in the problem statement are printed out of order
("T< 0", "5<T<0", "10<T<5"); the intended bands are T < 0, 0 < T < 5 and 5 < T < 10, which is
what the heating-power and supply-temperature ordering in the table implies.

### 4.3 Problem 2 — the printed COP does not follow from the printed enthalpies

The official solution block gives Qc = 150 kJ/kg, W = 50 kJ/kg, Qh = 200 kJ/kg and then states
`COP = Qh/W = 3.9`. Those numbers give 200/50 = **4.00**, not 3.9. The discrepancy is small
(2.5 %) and is most likely a leftover from an earlier draft of the chart or a typo in the block.
This fragment records the value that follows from the sheet's own enthalpies, 4.0, and flags the
3.9 as inconsistent rather than adopting it.

### 4.4 Problem 3 — the printed SCOP does not follow from the printed totals

The official solution block fills the electricity column with 2300, 2200 and 1300 kWh (total
5800 kWh) and then writes `SCOP = 20000/5800 = 3.44`. The division gives **3.448**, which rounds
to 3.45, not 3.44. The deeper point is that the electricity column is itself rounded: dividing
each band exactly,

```
6000/2.6 = 2307.7 kWh,   8000/3.6 = 2222.2 kWh,   6000/4.6 = 1304.3 kWh
total = 5834.3 kWh      ->  SCOP = 20000/5834.3 = 3.428  ~  3.43
```

So the sheet's 3.44 sits between its own rounded route (3.45) and the exact route (3.43). Any
re-derivation should state which route it took. The *structure* of the answer — sum the heat,
sum the electricity, divide — is what the exercise is testing, and it is unaffected.

### 4.5 Problem 4 — the break-even chain

The official solution sets it out as an energy chain per unit of gas burned:

```
1 unit of gas  ->  η units of electricity at the plant
                ->  0.9·η units of electricity at the consumer
                ->  3.5 × 0.9·η units of heat at the house
```

The gas stove burns the same 1 unit of gas and, being 100 % efficient, delivers 1 unit of heat.
The two routes break even when 3.5 × 0.9 × η = 1, i.e. η = 1/(0.9 × 3.5) = 0.3175 ≈ **0.32**.

The Carnot argument in part 3 is that a thermal power plant is a heat engine, so it is bounded by
η_C = 1 − T_c/T_h; with the working steam limited to about 600 °C by corrosion of the steel and
the cooling side at about 350 K, η_C ≈ 60 %, and the real machine reaches about 50 %. The sheet
cites *How Energy Efficiency Cuts Costs for a 2-Degree Future*, Fraunhofer ISE (2015), for the
real figure.

---

## 5. Topic distribution

| Topic (slug) | Problems | Share |
|---|---|---|
| `heat-pumps` | 4 | 100 % |
| **Total** | **4** | |

Every item in the set belongs to `heat-pumps`; there is no `thermodynamics` item here, even
though the Carnot reasoning in Problems 1 and 4 is thermodynamic. The set is the *applied*
heat-pump sheet that follows Lecture 5, and the ecosystem's `thermodynamics` questions already
cover the cycle and the Carnot bound from the other direction.

**These four problems are course exercises, not exam items.** They carry **no weight in any exam
count**: they are not part of the 166 graded items, not part of the 164 distinct physics
questions, and not part of the 162 items mapped onto the 21 slugs. `project/docs/exams/exam-analysis.md`
§3.2 and §11 row 20 are the places where the exclusion of the *course-10062* paper is recorded;
this set is a different kind of exclusion again — it is not an examination paper at all.

---

## 6. Recurring traps and question types

**The COP duality.** Every problem in the set turns on the same pair of definitions:
COP_HP = Qh/W and COP_ref = Qc/W, with Qh = Qc + W and therefore COP_HP = COP_ref + 1. The trap
is to quote the refrigerator number for a machine that delivers heat, or to quote the heat-pump
number for the extracted cold heat. Problems 1 and 2 each test it directly; Problems 3 and 4 use
the heat-pump COP without naming it.

**A ratio of totals, not an average of ratios.** Problem 3's SCOP is a ratio of seasonal sums.
Averaging the per-band COPs is the single most natural wrong move, and the exercise is built
around it: the table asks for the heat column, the COP column *and* the electricity column
precisely so that the student sums the last two and divides once.

**Losses in series.** Problem 4 chains the plant efficiency and the grid loss and the COP.
Dropping any one link in the chain changes the break-even point; the exercise asks for the
efficiency of the *whole* chain at which the two routes tie.

**A heat engine, not a black box.** Part 3 of Problem 4 is the conceptual anchor of the sheet:
a thermal plant cannot approach 100 % because it is a heat engine with a finite working
temperature, and the corrosion limit on the steam temperature is what caps it.

**Question types.** Two of the four items (1 and 3) are pure arithmetic on stated numbers. One
(2) is a chart-reading exercise with a thermodynamic model attached. One (4) is half arithmetic
and half a conceptual argument.

---

## 7. Issues and limitations

* **Two figures are missing.** The R410a *p–h* chart (Problem 2) and the COP-versus-temperature
  graph (Problem 3) are not in the text layer, and `project/extracted/figures/` is empty. The
  numerical answers to both are recoverable from the official solution blocks, but a reader
  cannot re-derive the *chart readings* themselves.
* **The printed COP in Problem 2 is inconsistent with its own enthalpies** (§4.3): 200/50 = 4.0,
  not 3.9.
* **The printed SCOP in Problem 3 is inconsistent with its own totals** (§4.4): 20 000/5800 =
  3.448, printed as 3.44; and the rounded band totals give 3.45 while the exact ones give 3.43.
* **The band labels in Problem 3 are printed out of order** ("T< 0", "5<T<0", "10<T<5"); the
  intended ranges are T < 0, 0 < T < 5 and 5 < T < 10 (§4.2).
* **Part 2 of Problem 4 asks the student to look up a real-world number.** The typical gas-plant
  efficiency is not derivable from the course material; the sheet cites Fraunhofer ISE (2015) and
  says roughly 50 %. That is a literature value, not a course result, and it should not be
  presented as one.
* **No marking scheme and no options.** The sheet is marked by hand; there is no distractor to
  reverse-engineer, so the "trap" column above is a statement about the natural mistake in each
  problem, not a transcription of a printed wrong option.
* **Nothing here is an exam item.** See §5.

---

## 8. Notes for the ecosystem

* **Where the hard questions cite this set.** Two questions in
  `project/docs/hard-questions/heat-pumps.json` are built on Problems 3 and 4:
  `heat-pumps/HQ-3` (seasonal SCOP — why COPs must not be averaged) and `heat-pumps/HQ-4` (the
  heat pump against a gas boiler — break-even plant efficiency). Both re-cut the exercise with
  different numbers and add a part the exercise does not have: HQ-3 adds the Carnot bound as a
  sanity check on the quoted COP, and HQ-4 adds the plant's own Carnot limit and a
  less-than-perfect boiler. The link text of both questions says *Course exercise* so that no
  reader mistakes them for exam references.
* **The official answer quoted in the HQ-4 link text is the exercise's own.** The break-even
  efficiency η = 1/(0.9 × 3.5) = 0.32 is the value printed in the official solution block
  (§4.5), and it was re-derived independently here.
* **Do not add these four problems to any exam count.** They are coursework. The analysis in
  `project/docs/exams/exam-analysis.md` counts examination items only, and this fragment changes
  no number in it.
* **The traceability chain.** `project/extracted/text/Exercises_and_Solutions_Problems_Lecture5_pdf.txt`
  → this fragment → `project/docs/hard-questions/heat-pumps.json` → the built page at
  `project/web/hard-questions/index.html`. The checker `project/tools/check_exam_links.py`
  resolves the *Course exercise 5 (Lecture 5), Problem N* form of the citation against the
  extracted text and confirms that the problem number exists.
