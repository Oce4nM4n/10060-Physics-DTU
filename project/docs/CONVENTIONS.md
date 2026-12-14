# Shared Conventions — DTU 10060 Physics Learning Ecosystem

**Read this file completely before writing any website or notebook.**
Every parallel agent builds against it. Do not deviate without a strong reason.

---

## 0. Project root and layout

Repository root: `/Users/ayushman/02-Resources/Physics`

```
project/
  docs/                              # analysis + shared docs (owned by orchestrator)
    CONVENTIONS.md                   # this file
    CURRICULUM.md                    # topic map, source-material manifest
    topics/<slug>.md                 # per-topic curriculum briefs (analysis agents)
    exams/exam-analysis.md           # examination cross-reference
  web/                               # static websites (no build step)
    index.html                       # central homepage
    assets/css/physics.css           # shared design system — DO NOT EDIT per topic
    assets/js/physics.js             # shared JS utilities — DO NOT EDIT per topic
    assets/vendor/katex/             # vendored KaTeX (offline math rendering)
    topics/<slug>/index.html         # one website per topic
  notebooks/
    <Topic Name>/<slug>_*.ipynb      # one directory per topic
  tools/                             # scripts (orchestrator only)
  extracted/                         # generated: PDF text + notebook dumps
```

**File ownership is strict.** Topic agents write ONLY inside
`project/web/topics/<their-slug>/` and `project/notebooks/<their-topic-dir>/`.
They never edit `physics.css`, `physics.js`, `project/docs/`, or another topic's
directory. Shared files are owned by the orchestrator.

---

## 1. Source material — where everything is

All PDFs have been extracted to plain text with `pdftotext -layout`:
`project/extracted/text/<sanitised_name>.txt`
All 44 course notebooks have been dumped (code + markdown + outputs) to:
`project/extracted/notebooks/<sanitised_name>.txt`

Manifests: `project/extracted/text/_manifest.json`, `project/extracted/notebooks/_index.json`.

> ### ⚠️ RULE 0 — NEVER OPEN A PDF. NEVER USE THE `Read` TOOL ON A PDF.
>
> Every PDF in this course has **already** been converted to plain text with
> `pdftotext -layout`. Those `.txt` files are the ground truth and they contain
> **everything** the PDF contains textually.
>
> Reading a PDF with the `Read` tool makes the harness render its pages as
> **images** and send them to the model provider. The provider rejects prompts
> with more than 8 images (`At most 8 image(s) may be provided in one prompt`)
> and intermittently content-screens page renders
> (`input rejected by content safety screening`). Both failures kill the agent
> after hours of work, with nothing written.
>
> **Therefore:**
> - Do **not** call `Read` on any file ending in `.pdf`.
> - Do **not** open the original PDFs in `Slides/`, `Exercises and Solutions/`,
>   `Exams/`, `content/`, `Formula Booklets/`, `Notebooks/`.
> - Read ONLY from `project/extracted/text/*.txt` and
>   `project/extracted/notebooks/*.txt`.
> - Your exact source files for your topic are listed in
>   `project/docs/topic-sources.json` (key = your topic slug). Use that list.
> - If you believe you need something not in the extracted text, note it in
>   your report under `uncertainties` and continue — do **not** open the PDF.
>
> A figure that carries the meaning is described in words (see below); that is
> the accepted substitute for looking at the rendered page.

**Always read the extracted text of the source material for your topic** — it is
the ground truth. Do not rely on filenames alone. Filenames are frequently
misleading (e.g. `Formula Booklets/Unknown-4.pdf`).

**Your topic's source files** are listed in `project/docs/topic-sources.json`
under your slug:

```json
"your-slug": {
  "notebookDir": "...", "title": "...", "priority": "HIGH",
  "sources":   ["project/extracted/text/....txt", ...],
  "notebooks": ["project/extracted/notebooks/....txt", ...]
}
```

Read the `sources` list (and the `notebooks` list, which contains the actual
code and stored outputs of the course's existing notebooks for your topic).
The official-solutions file is the authority on numerical answers.

Notation caveat: `pdftotext` mangles subscripts, superscripts and diagrams
(`𝛿𝛿𝛿𝛿(ℎ)`, `x 𝑡`, `∑`, Greek). Reconstruct the intended mathematics from
context and from the official solutions. Where a figure carries the meaning
(geometry, field lines, circuit layout), say so in the topic brief and describe
the figure in words — do not fabricate a diagram that differs from the source.

---

## 2. Technology stack (already decided — do not introduce alternatives)

**Websites**
- Plain static HTML5 + CSS + vanilla ES2019 JavaScript. **No frameworks, no build
  step, no npm runtime dependency.**
- Math rendering: **vendored KaTeX** at `../assets/vendor/katex/` (relative path
  from a topic page). Fully offline. Do not use a CDN.
- Interactive elements: canvas 2D for simulations, plain DOM for calculators.
- Shared CSS class names only (see §4). No inline `<style>` blocks except where a
  genuinely one-off tweak is needed — prefer a `<style>` in the topic page head
  scoped by a topic-specific body class.

**Notebooks**
- Python 3.12 in `.venv` (already has numpy, scipy, matplotlib, sympy, pandas,
  uncertainties, nbformat, nbconvert, ipywidgets).
- Executed with `.venv/bin/python -m jupyter nbconvert --to notebook --execute`.
- Matplotlib with the **Agg** backend for headless execution.
- Do NOT add dependencies that are not already installed.

---

## 3. Course context — read this before writing physics content

- Course: **DTU 10060 Physics (PG) / 10018 Physics 1**, polytechnical foundation.
- Level: first-year university physics, calculus-based.
- **Exam format (all available papers):** multiple-choice questions, answered
  in an online task module and judged as a whole — CampusNet in the two 2017
  papers, the DTU Inside task module in 2019 and 2020; the 2024 and 2025 papers
  do not state a submission mechanism in their extracted text. The **item count
  varies from 14 to 26** across the eight graded sittings: 15 (May 2017), 15
  (August 2017), 19 (May 2019), 18 (May 2020), 14 (Summer 2024), 15 (Summer
  2025), 26 (December 2024), 24 (December 2025). Exam duration 2–4 hours (the
  two summer sittings were 2 h, every other graded sitting 4 h), all aids
  allowed except internet.
  - **The marking rule changed regime in Summer 2025.** The papers up to and
    including Summer 2024 penalise wrong answers and put a neutral "Do not
    know" option on every item. Summer 2025, December 2024 and December 2025
    do **not** penalise wrong answers and carry **no** "Do not know" option —
    but a partially correct combination of options can score positively, and
    several of their items are marked MULTIPLE ANSWER.
  - Some questions have several correct options; several papers reuse a
    **shared stem** across two or more consecutive questions.
  - Authority for every one of these counts is `project/docs/exams/exam-analysis.md`
    §4 (and the per-paper fragments in `project/docs/exams/papers/`). Do not
    restate a single "14–15 questions, negative marking" rule for the whole
    course — that description was true only of the earlier papers, and the
    December-2025 paper explicitly says 24 multiple-choice questions with no
    penalty for wrong answers.
- This is the single most important design constraint. It means:
  - Students need **rapid recall** of formulas → cheatsheets matter.
  - Students need **conceptual discrimination** between similar-looking
    options → "common traps" sections matter more than more formula rows.
  - Several exam questions are **multi-part with a shared stem** (e.g. 2024 Q1
    and Q2 share the "stone thrown upward" stem). Teach the *stem* as a
    reusable model.
  - Options frequently differ only in **uncertainty format, sign, or rounding**.
    Always show uncertainty handling explicitly.
  - On the older papers options often include "Do not know" and "cannot be
    determined" — teach how to recognise when an answer is genuinely
    indeterminate. On the 2024–2025 papers there is no escape option, so the
    student must decide whether a "cannot be determined" reading is genuinely
    the intended one.
- The exam covers the **whole course in one paper** (mechanics + thermodynamics +
  electromagnetism), so cross-topic links are genuinely useful.

### Physical conventions used in this course
- `g = 9.81 m/s²` (course slides use 9.81; some problems state 9.82). Always
  state which value you use and make it an input where a problem gives it.
- Sign conventions: 1D motion with up or the direction of motion positive;
  2D with x right, y up; angles measured counter-clockwise from +x.
- Magnetic field: right-hand rules; a field "into the plane" is denoted by crosses.
- Textbooks referenced by the course: *Fundamentals of Physics* (Halliday,
  Resnick, Walker) and *University Physics* (Young & Freedman). Exercise sets
  say things like "Problem 50 in the textbook volume 2 chapter 1" — treat these
  as pointers to the methods, not as text to reproduce.

---

## 4. Design system — use these class names

The complete stylesheet is `project/web/assets/css/physics.css`. **Do not invent
new global CSS.** Available classes (see the file for exact rules):

### Page frame (copy verbatim from the template in §5)
`.layout` `.sidebar` `.sidebar-brand` `.sidebar h5` `.sidebar ul` `.sidebar-foot`
`.topbar` `.menu-btn` `.scrim` `.content` `.wrap` `.page-head` `.eyebrow`
`.lede` `.breadcrumb` `.page-foot` `.theme-toggle`

### Content
`.section-index` (in-page TOC) · `.card-grid` `.card` `.card-link` `.card-foot`
`.callout` + modifiers `.assumption` `.exam` `.warning` `.derivation` `.note`
`.formula` with `.f-eq` `.f-meta` `dl/dt/dd` · `.table-wrap` `.kv`
`.ex-list` with `.ex-head` `.ex-id` `.ex-title` `.ex-body`
`.badge` + `.badge-high` `.badge-medium` `.badge-low` `.badge-info`
`.flex` `.pill-row` `.muted` `.faint` `.small` `.center` `.nowrap`
`.mt-2` `.mb-2` · `figure`/`figcaption` · `.sim` `.sim-head` `.sim-canvas-wrap`
`.sim-controls` `.sim-readout` `.sim-legend` · `.calc` `.calc-head` `.calc-grid`
`.field` `.calc-actions` `.btn` `.btn-primary` `.btn-sm` `.calc-out`
`.calc-result` `.calc-steps` `details.calc-method`
`.hero` `.stat-row` `.stat` `.topic-card` `.tc-top` `.tc-meta`

### Callout semantics (use consistently)
| Class | Use for |
|---|---|
| `.callout.assumption` | "Under these assumptions the derivation is valid" |
| `.callout.derivation` | A worked algebraic/calculus derivation |
| `.callout.exam` | Exam-relevant strategy, trap, or frequently-tested point |
| `.callout.warning` | Common mistake, or a physical-plausibility failure |
| `.callout.note` | Side remark, convention, connection to another topic |

---

## 5. Topic website template

Every topic page follows this exact structure. Only the *content* differs.

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>TOPIC NAME — DTU 10060 Physics</title>
<!-- The central homepage auto-discovers topics and notebooks by scanning
     these meta tags. Keep them accurate and on one line each. -->
<meta name="topic-title" content="TOPIC NAME">
<meta name="topic-slug" content="TOPIC-SLUG">
<meta name="topic-priority" content="HIGH|MEDIUM|LOW">
<meta name="topic-summary" content="One sentence, <= 180 characters, describing the topic.">
<meta name="topic-lectures" content="Lecture 5, Lecture 6">
<meta name="topic-chapters" content="Textbook chapters 5-6">
<link rel="stylesheet" href="../../assets/vendor/katex/katex.min.css">
<link rel="stylesheet" href="../../assets/css/physics.css">
<style>
/* topic-scoped tweaks only; prefix every selector with body.topic-<slug> */
</style>
</head>
<body class="topic-<slug>">

<div class="topbar">
  <button class="menu-btn" type="button" aria-label="Open navigation">☰</button>
  <span class="tb-title">TOPIC NAME</span>
  <span class="spacer"></span>
  <button class="btn btn-sm theme-toggle" type="button">Theme</button>
</div>

<div class="scrim"></div>

<div class="layout">
  <nav class="sidebar" aria-label="Topic navigation">
    <a class="sidebar-brand" href="../../index.html">
      <span class="sb-title">DTU 10060 Physics</span>
      <span class="sb-sub">Learning ecosystem</span>
    </a>
    <h5>On this page</h5>
    <ul>
      <li><a href="#overview">Overview</a></li>
      <li><a href="#theory">Theory</a></li>
      <!-- one <li> per major section -->
    </ul>
    <h5>Related</h5>
    <ul>
      <li><a href="../../index.html">All topics</a></li>
      <li><a href="../../index.html#notebooks">Notebooks</a></li>
    </ul>
    <div class="sidebar-foot">
      <p>Priority: <span class="badge badge-high">HIGH</span></p>
    </div>
  </nav>

  <main class="content">
    <div class="wrap">
      <div class="page-head">
        <div class="breadcrumb"><a href="../../index.html">Home</a> / TOPIC NAME</div>
        <div class="eyebrow">TOPIC NAME · Lecture N</div>
        <h1>TOPIC NAME</h1>
        <p class="lede">Two or three sentences: what this topic covers and why it matters.</p>
        <div class="pill-row">
          <span class="badge badge-high">HIGH PRIORITY</span>
          <span class="badge badge-info">Exams: N questions</span>
        </div>
      </div>

      <!-- ============ SECTION INDEX ============ -->
      <div class="section-index">
        <h4>On this page</h4>
        <ol>
          <li><a href="#overview">Overview and exam relevance</a></li>
          <li><a href="#theory">Theory and derivations</a></li>
          <li><a href="#formulas">Formula cheatsheet</a></li>
          <li><a href="#problems">Problem-solving guides</a></li>
          <li><a href="#calculators">Calculators</a></li>
          <li><a href="#simulations">Simulations</a></li>
          <li><a href="#exercises">Exercises and exam links</a></li>
        </ol>
      </div>

      <!-- ============ SECTIONS ============ -->
      <section id="overview"> ... </section>
      <section id="theory"> ... </section>
      <section id="formulas"> ... </section>
      <section id="problems"> ... </section>
      <section id="calculators"> ... </section>
      <section id="simulations"> ... </section>
      <section id="exercises"> ... </section>

      <footer class="page-foot">
        <p>DTU 10060 Physics (PG) learning ecosystem ·
           <a href="../../index.html">back to all topics</a></p>
      </footer>
    </div>
  </main>
</div>

<script src="../../assets/vendor/katex/katex.min.js"></script>
<script src="../../assets/vendor/katex/auto-render.min.js"></script>
<script src="../../assets/js/physics.js"></script>
<script>
// topic page script: calculators, simulations, page wiring
</script>
</body>
</html>
```

A topic page lives in `project/web/topics/<slug>/` — **two** levels below the web
root — so its shared-asset and homepage references are `../../assets/...` and
`../../index.html`:

| Target | From a topic page | From `project/web/index.html` |
|---|---|---|
| stylesheet / scripts / KaTeX | `../../assets/css/physics.css`, `../../assets/js/physics.js`, `../../assets/vendor/katex/...` | `assets/css/physics.css`, … |
| homepage | `../../index.html` | — |
| sibling topic | `../<other-slug>/index.html` | `topics/<slug>/index.html` |
| notebook | `../../notebooks/<dir>/<slug>_main.ipynb` | `../notebooks/<dir>/<slug>_main.ipynb` |

Getting this depth wrong breaks the page silently (no CSS, no KaTeX, no
`physics.js` → no calculator and no simulation works), so
`project/tools/check_links.py` treats a wrong-depth reference as an error and
`project/tools/fix_asset_paths.py` repairs it if one slips through.

### Required sections (every topic must have all seven)

**`#overview`** — topic breakdown, key principles, mathematical methods used,
examination relevance (with the actual question counts you derived from the
exam papers — do not invent numbers), prerequisites, related topics (linking to
`../<other-slug>/index.html`).

**`#theory`** — from first principles. For each concept:
1. What the phenomenon is.
2. The underlying principle.
3. Definitions of every quantity, with SI units.
4. The mathematics, with proper notation.
5. Step-by-step derivations (starting law → assumptions → intermediate algebra
   → result → interpretation). Put the algebra in a `.callout.derivation`.
6. Physical meaning of each equation.
7. Assumptions and limitations (`.callout.assumption`).
8. Common misconceptions (`.callout.warning`).
9. Connections to other topics.
10. Exam-relevant emphasis (`.callout.exam`).

Clearly distinguish:
- a **fundamental law** (e.g. Newton's second law, Coulomb's law),
- a **derived formula** under stated assumptions (e.g. `v² = v₀² + 2aΔx`
  for *constant* acceleration),
- an **approximation valid only in a regime** (e.g. `sin θ ≈ θ` for small θ,
  point-charge field for `r ≫ R`),
- a **mathematical identity used in a derivation** (e.g. `∫a dv = ∫v dv`).

**`#formulas`** — one `.formula` block per important equation containing:
- the equation in LaTeX/KaTeX,
- a `dl` of every variable with symbol, meaning, SI unit, SI dimension,
- dimensional consistency note,
- physical interpretation,
- assumptions and limitations,
- when to use it / how to recognise an applicable problem,
- rearrangements for other unknowns,
- a worked numerical example,
- common mistakes,
- links to related calculators and notebooks.

Then a **quick-reference table** (`.table-wrap`) summarising the topic's
equations side by side.

**`#problems`** — one guide per **problem category** found in the actual
exercise sheets and exams. Each guide has these labelled parts:
- **Problem recognition** — how to spot this type; what's given; what's asked.
- **Method selection** — which equations, why, what assumptions, analytic vs numeric.
- **Solution** — numbered steps with the algebra, substitutions, units, final
  result, physical interpretation.
- **Verification** — dimensional analysis, limiting cases, plausibility, independent check.
- **Exam advice** — common mistakes, alternative methods, typical variations,
  the actual exam questions that use this category.

Include worked examples at three levels: **basic / standard / hard**.

**`#calculators`** — functional calculators built with `Phys.calculator(spec)`.
See §6 for the API. At minimum 2 calculators per topic; 3–4 for topics with
rich formula sets. Every calculator must:
- show units next to each variable,
- validate input (numeric, in range, physically sensible),
- show the intermediate steps,
- show the final numerical result,
- explain the method used,
- state when the input is insufficient (return `{error: "..."}`),
- handle multiple mathematical roots and say which is physically meaningful.

**`#simulations`** — interactive canvas simulations. Each must have:
1. A paragraph explaining the physical system.
2. The governing equations written out.
3. The model assumptions.
4. Adjustable parameters (sliders/inputs).
5. Real-time visual feedback (canvas animation).
6. Graphs of relevant physical quantities (either a second canvas or drawn
   into the same one).
7. Interpretation of the observed behaviour (written text).
8. Links to the exercises/exam questions it illustrates.

Where useful compare: different initial conditions, different parameters,
analytical vs numerical, idealised vs realistic.

**`#exercises`** — the course exercises for this topic, as original
explanations. For each: an ID, a one-line description, the concept tested, the
required equations, the solution method, a link to the calculator, a link to
the notebook, and — for representative problems — a worked solution guide.
**Do not reproduce whole copyrighted exercise or exam documents.** Write
original prose, use the official solutions to check your methodology and
numerical answers, and cite the source file.

### Escaping text in HTML (this breaks pages silently)

Physics prose and LaTeX are full of the less-than sign: `v_2 &lt; v_3`,
`f_s &lt; mu_s n`, `0 &lt; e &lt; 1`. In HTML **text content** a `<`
followed by a letter starts a *tag*, not a comparison:

```html
<td>$v_2&lt;v_3&lt;v_1$</td>     <!-- the browser reads &lt;v_3&lt;v_1$</td>
                                         as one unknown element and swallows
                                         the rest of the line, including the
                                         closing '$' of the formula -->
<td>$v_2 &lt; v_3 &lt; v_1$</td>  <!-- SAFE: a '<' followed by a space is
                                         ordinary text, so this one renders -->
```

So the rule is: **every `<` in text content must be written as the HTML
entity `&lt;`** (or the numeric reference `&#60;`). Writing a space after
the `<` happens to work today, but it is not something to rely on — a stray
space is easy to lose when an equation is re-flowed.

`project/tools/check_links.py` treats a stray `<` in text content as an
**error**, and `project/tools/fix_lt_entities.py` repairs every occurrence
deterministically. Run the repair tool after you finish editing a page.

---

## 6. `Phys.calculator(spec)` API

```js
const calc = Phys.calculator({
  id: "kinematics1d-projectile-time",
  title: "Vertical throw — time to ground",
  equation: "y(t) = y_0 + v_0 t - \\tfrac{1}{2} g t^2 = 0",
  description: "Solve for the time a body reaches the ground.",
  fields: [
    { key: "y0", label: "Release height", unit: "m", value: 1.6, step: "0.1" },
    { key: "v0", label: "Initial speed", unit: "m/s", value: 4.2, step: "0.1" },
    { key: "g",  label: "Gravity",        unit: "m/s²", value: 9.81, step: "0.01" }
  ],
  solve: (v) => {
    if (v.y0 < 0) return { error: "Release height must be ≥ 0." };
    const disc = v.v0 * v.v0 + 2 * v.g * v.y0;
    const t = (v.v0 + Math.sqrt(disc)) / v.g;   // physical root
    const tNeg = (v.v0 - Math.sqrt(disc)) / v.g;
    return {
      result: Phys.num(t, "s", 5),
      steps: [
        `Discriminant: $v_0^2 + 2gy_0 = ${Phys.fmt(disc)}$`,
        `Positive root $t = (v_0 + \\sqrt{D})/g = ${Phys.fmt(t)}$ s`
      ],
      warning: `The other root $t = ${Phys.fmt(tNeg)}$ s lies before release and is discarded.`,
      method: "Solve the constant-acceleration position equation for $t$..."
    };
  }
});
document.getElementById("calc-slot").appendChild(calc.node);
```

Return contract:
- `{ result, steps: [..], method, warning }` — success
- `{ error: "message", steps: [..] }` — insufficient/invalid input

`steps` entries are HTML fragments and may contain inline `$...$` math.
`result` is plain text (use `Phys.num(x, "unit")`).

**Calculator rules**
- Never return a hard-coded or pre-baked answer. Every number must come from
  the entered inputs.
- Always recompute on Solve (also bind Enter in the inputs).
- Prefer solving the actual equation over inverting a formula blindly, so that
  branch selection (e.g. which quadratic root) is explicit and explainable.
- State units in the result.
- Include a **verification** step in `steps` where natural (dimensional check,
  limiting case, or independent formula).

**Validation lives in `solve()`, not in the field metadata.**
The headless harness (`project/tools/calc_harness.js`) calls `spec.solve(values)`
*directly* with a deliberately invalid value — it sets the **first numeric field**
to `-123456789` and checks that `solve()` returns `{ error: "..." }`. The `min`/`max`
attributes on a field are only enforced by the browser UI; they do **not** protect
`solve()`. So every calculator must do its own physical validation as the first
thing `solve()` does:

```js
solve: (v) => {
  // validate FIRST - the harness calls solve() directly, bypassing the UI
  if (!isFinite(v.m) || v.m <= 0) return { error: "Mass must be a positive number." };
  if (v.t < 0)             return { error: "Time cannot be negative." };
  ...
}
```

Put the physically-significant quantity **first** in the `fields` array (mass,
length, time, energy, temperature), so that the harness probe lands on a
quantity whose negative value is genuinely impossible. Declare `min`/`max` on the
fields as well, so the UI gives immediate feedback, but never rely on them alone.

Quantities that may legitimately be negative (a force component, a velocity, an
acceleration, a height relative to a datum) must never be the first numeric field.

---

## 7. `Phys.canvasStage(canvas, opts)` API

```js
const stage = Phys.canvasStage(canvasEl, {
  padding: 36, xMin: -1, xMax: 5, yMin: -2, yMax: 4,
  xLabel: "x (m)", yLabel: "y (m)", equalScale: false, grid: true
});
stage.X(worldX); stage.Y(worldY);   // world -> screen pixels
stage.drawGrid();                    // themed grid + axes
stage.theme();                       // {text, soft, faint, accent, panel, border}
stage.arrow(x1,y1,x2,y2,color,width); // pixel-space arrow
stage.label(text, x, y, color, align);
```

Canvas sizing: set `width:100%; height:auto;` via CSS (already in
`.sim-canvas-wrap canvas`). Give the canvas an explicit `height` attribute
(e.g. `height="360"`) so the aspect ratio is sane before JS runs. The stage
handles device-pixel-ratio scaling and re-layout on resize.

Animation: `Phys.animate((dt, t) => { /* integrate */ }, () => { /* draw */ })`
returns `{stop()}`. Use a fixed-timestep accumulator for stable numerical
integration rather than a raw variable `dt`.

**Simulation correctness rules**
- Integrate with a proper method (velocity Verlet / RK4 / RK45) and compare
  against the analytic solution where one exists — show both.
- Keep the integration step small enough that results are converged; if you
  adaptively step, show the step size.
- Draw vectors with correct scale and label their magnitude.
- Label axes with units. Draw a legend.
- Make the read-out show live numbers (`.sim-readout`).

---

## 8. Notebook conventions

Directory: `project/notebooks/<Topic Name>/`
File name: `<slug>_<short_description>.ipynb` (snake_case, no spaces).

**Your PRIMARY notebook MUST be named exactly `<slug>_main.ipynb`.** Additional
notebooks are `<slug>_<specific_topic>.ipynb`. Topic websites link to
`<slug>_main.ipynb`; the homepage auto-discovers every `.ipynb` on disk, so
extra notebooks are picked up automatically. Do not create two notebooks with
the same name.

**Every notebook must have these sections, in this order:**

1. **Title + Introduction** (markdown) — topic, learning objectives, physical
   concepts, key equations, related lectures/exercises, and a link to the
   corresponding topic website (`../../web/topics/<slug>/index.html`).
2. **Theory and mathematical background** (markdown) — principles, equations,
   assumptions, derivations, and the numerical/analytical method used.
3. **Imports and configuration** (code) — imports, `matplotlib.use("Agg")`
   before `pyplot`, constants, helper functions.
4. **USER INPUTS** (code) — a clearly delimited block. Use this exact style:

   ```python
   # ============================================================
   # USER INPUTS  — edit these values and re-run this cell
   # ============================================================
   y0 = 1.60     # release height [m]
   v0 = 4.20     # initial speed  [m/s]
   g  = 9.81     # gravity        [m/s^2]
   t_max = 5.0   # simulation end [s]
   dt = 0.01     # time step      [s]
   # ============================================================
   ```

   Each variable gets a name, a unit in brackets, and a comment. This block
   must be **near the beginning** and clearly marked.
5. **Calculations and solution** (code + markdown) — implement the equations,
   display intermediate results with `print` or `display`, explain them,
   include numerical checks, handle invalid input (e.g. `assert` or a clear
   message).
6. **Visualisations** (code) — labelled titles, axis labels **with units**,
   legends, sensible scales, grid. Use `plt.subplots` with constrained layout.
7. **Interpretation** (markdown) — what the numbers mean, how parameters
   change the outcome, limiting cases.
8. **Additional experiments** (markdown + code) — optional variations the
   reader can try, each with a short comment saying what to change.
9. **Exercise applications** (markdown + code) — representative course
   exercises/exam questions, each linked to the topic website section and the
   relevant calculator.

**Additional hard rules**
- No cell may exceed ~60 lines of code. Break things up.
- Use descriptive variable names, not `a`, `b`, `c` everywhere.
- `matplotlib.use("Agg")` before importing `pyplot` so headless execution works.
- No hidden execution-order dependencies beyond the normal top-to-bottom order.
- Every plot must be produced with default inputs that work.
- Provide a **self-check** section that asserts physically expected results
  (e.g. the numerical projectile lands within 1 % of the analytic value, energy
  is conserved to 1e-10 with an energy-conserving integrator). Print a clear
  PASS/FAIL summary.
- Prefer `numpy` for vector maths, `scipy.integrate.solve_ivp` for ODEs,
  `sympy` for symbolic derivations (use it at least once per notebook where
  the topic has derivable formulas).
- Optional `ipywidgets` are welcome **only if** the notebook also works without
  them: wrap widget code in `try: import ipywidgets ... except ImportError:
  pass` and always provide a plain-input path.
- Do not leave any cell executing a long or infinite loop.

---

## 9. Physics-accuracy rules (non-negotiable)

1. **Every number you publish must be computable.** If you give a numerical
   answer, be able to show the working.
2. **Use the official solutions** (`..._solutions_*.pdf`, `* Solutions.ipynb`)
   to check your answers to course exercises. If your value differs, find out
   why before publishing.
3. **Distinguish `9.81` from `9.82`** — different problems state different `g`.
   Make `g` an input wherever the problem supplies it.
4. **Uncertainties**: the course uses independent (uncorrelated) input
   uncertainties, combined in quadrature for the output. Show the propagation
   explicitly. Some exam questions ask you to *compare* which input dominates
   — teach that method.
5. **Sign conventions** must be stated whenever a sign matters.
6. **Never present a formula without its validity conditions.**
7. **Multiple roots**: show all algebraic roots, then say which is physical.
8. **Idealisations**: e.g. `f = ma` assumes a rigid body with a well-defined
   centre of mass and negligible rotational dynamics unless stated; Coulomb's
   law assumes point charges or spherical symmetry, or `r ≫ R`.
9. If you are unsure of a value, **mark it as uncertain in the text** rather
   than asserting it.
10. No invented exam statistics. If you count questions, say how many papers you
    counted and which. If a topic was not found in the exams, say "not directly
    examined" rather than inventing a frequency.

---

## 10. Verification you must perform before reporting completion

**Website**
- Open the page and confirm: no console errors; every KaTeX expression renders
  (no raw `$$` or `\frac` visible); every calculator solves; every simulation
  animates; all internal links resolve; all sidebar anchors exist.
- Test each calculator with (a) the textbook example from the course material
  (expect the official answer), (b) a deliberately invalid input (expect a
  clear error, not a NaN or a crash), (c) a limiting case (e.g. `g = 0`).
- Check the page renders acceptably in a narrow (mobile) viewport.

**Notebook**
- Execute the whole notebook headlessly and confirm it completes without error:
  `.venv/bin/python -m jupyter nbconvert --to notebook --execute --stdout \
   --ExecutePreprocessor.timeout=300 <notebook>`
- Confirm every cell's output looks right and every self-check prints PASS.
- Confirm the USER INPUTS block is present, near the top, and labelled.

**Report**
Your final message must state: files written, calculators implemented,
simulations implemented, notebooks written and whether they executed cleanly,
the verification you performed, and anything you could not verify or that
remains uncertain.

---

## 11. Definition of "done" for a topic agent

- [ ] Topic website at `project/web/topics/<slug>/index.html` with all 7 sections.
- [ ] Theory with step-by-step derivations, assumptions, misconceptions.
- [ ] Formula cheatsheet with variables/units/dimensions/examples + quick-reference table.
- [ ] Problem-solving guides for every problem category found in the material, ×3 difficulty levels.
- [ ] ≥ 2 functional calculators (3–4 for rich topics) that solve for unknowns, validate, show steps.
- [ ] ≥ 1 interactive simulation (≥2 for rich topics) that is scientifically correct.
- [ ] Exercise index with original explanations, method, and links.
- [ ] ≥ 1 notebook in `project/notebooks/<Topic Name>/` that executes cleanly.
- [ ] Verification performed and reported.
