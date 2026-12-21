export const meta = {
  name: 'physics-wave2-build',
  description: 'Wave 2: parallel topic-website and Python-notebook builders, one agent pair per topic',
  phases: [
    { title: 'Website', detail: 'one agent per topic, builds the topic website' },
    { title: 'Notebook', detail: 'one agent per topic, builds and executes the notebooks' },
  ],
}

const ROOT = process.env.PHYSICS_ROOT || process.cwd()
const DOCS = `${ROOT}/project/docs`
const WEB = `${ROOT}/project/web`
const NBDIR = `${ROOT}/project/notebooks`

// slug | notebook dir | title | priority
const TOPICS = [
  ['kinematics-1d', 'Kinematics', 'Kinematics in One Dimension', 'HIGH'],
  ['kinematics-2d', 'Kinematics', 'Kinematics in Two Dimensions', 'HIGH'],
  ['uncertainties', 'Uncertainties', 'Uncertainties and Experimental Method', 'HIGH'],
  ['forces', 'Forces', "Forces and Newton's Laws", 'HIGH'],
  ['equations-of-motion', 'Equations of Motion', 'Equations of Motion and Numerical Simulation', 'HIGH'],
  ['work-and-energy', 'Work and Energy', 'Work, Energy and Power', 'HIGH'],
  ['potential-energy', 'Work and Energy', 'Potential Energy and Conservative Forces', 'HIGH'],
  ['energy-conservation', 'Energy Conservation', 'Energy Conservation', 'MEDIUM'],
  ['collisions', 'Collisions', 'Collisions and Momentum', 'HIGH'],
  ['rotation', 'Rotation', 'Rotation, Torque and Angular Momentum', 'HIGH'],
  ['harmonic-motion', 'Harmonic Motion', 'Harmonic Motion and Oscillations', 'HIGH'],
  ['gravitation', 'Gravitation', 'Gravitation', 'MEDIUM'],
  ['thermodynamics', 'Thermodynamics', 'Thermodynamics', 'HIGH'],
  ['heat-pumps', 'Thermodynamics', 'Heat Pumps and Refrigerators', 'HIGH'],
  ['sustainability-flywheels', 'Sustainability', 'Sustainability and Flywheel Energy Storage', 'MEDIUM'],
  ['electric-charges-fields', 'Electromagnetism', 'Electric Charges and Fields', 'HIGH'],
  ['electric-potential-currents', 'Electromagnetism', 'Electric Potential and Currents', 'HIGH'],
  ['magnetic-fields-forces', 'Electromagnetism', 'Magnetic Fields and Forces', 'HIGH'],
  ['sources-magnetic-field', 'Electromagnetism', 'Sources of Magnetic Fields', 'HIGH'],
  ['electromagnetic-induction', 'Electromagnetism', 'Electromagnetic Induction', 'HIGH'],
  ['generators-motors', 'Electromagnetism', 'Generators and Electric Motors', 'HIGH'],
]

// args.only: optional list of slugs to restrict this run to.
// args.mode: 'both' (default) | 'sites' | 'notebooks'
// args.skip: optional list of slugs to EXCLUDE.
// args.from: optional integer - start at this index of TOPICS (for a second pass).
// args.to:   optional integer - stop before this index of TOPICS.
//
// The harness does not always deliver an array for args.only - it may arrive as a
// comma-separated string, an array flattened into an object ({item:"a"}), or the
// whole args object may arrive as a string. Collect every string leaf so all of
// the shapes resolve to the same list, and always log the selection.
function collectStrings(v, out) {
  if (v == null) return out
  if (Array.isArray(v)) { v.forEach(x => collectStrings(x, out)); return out }
  if (typeof v === 'object') {
    Object.keys(v).forEach(k => {
      if (k === 'item') { collectStrings(v[k], out); return }
      if (typeof v[k] === 'string' || typeof v[k] === 'number') out.push(String(v[k]))
      else collectStrings(v[k], out)
    })
    return out
  }
  String(v).split(',').forEach(s => { const t = s.trim(); if (t) out.push(t) })
  return out
}
function parseList(v) {
  const raw = collectStrings(v, [])
  const seen = new Set()
  return raw.filter(s => { if (seen.has(s)) return false; seen.add(s); return true })
}

function parseArgObject(raw) {
  // `args` may be an object, a JSON string, or undefined.
  if (!raw) return {}
  if (typeof raw === 'object') return raw
  const s = String(raw).trim()
  if (s.startsWith('"') && s.endswith('"')) {
    try { const p = JSON.parse(s); if (p && typeof p === 'object') return p; } catch (e) { /* fall through */ }
  }
  if (s.startsWith('{')) {
    try { const p = JSON.parse(s); if (p && typeof p === 'object') return p; } catch (e) { /* fall through */ }
  }
  return {}
}

const ARGS = parseArgObject(args)
const WANT = new Set(parseList(ARGS.only))
const SKIP = new Set(parseList(ARGS.skip))
const MODE = String(ARGS.mode || 'both')
const FROM = Number.isFinite(Number(ARGS.from)) ? Number(ARGS.from) : 0
const TO = Number.isFinite(Number(ARGS.to)) ? Number(ARGS.to) : TOPICS.length

let SELECTED = TOPICS.slice(FROM, TO)
if (WANT.size) SELECTED = SELECTED.filter(t => WANT.has(t[0]))
if (SKIP.size) SELECTED = SELECTED.filter(t => !SKIP.has(t[0]))
log(`wave2 mode=${MODE} selected=${SELECTED.length}: ${SELECTED.map(t => t[0]).join(', ')}`)

const COMMON = `
You are a senior university physics lecturer building the DTU 10060 Physics (PG)
learning ecosystem at ${ROOT}.

READ FIRST, IN THIS ORDER:
  1. ${DOCS}/CONVENTIONS.md    (the shared contract - obey it exactly)
  2. ${DOCS}/CURRICULUM.md     (curriculum map, source manifest, slugs)
  3. ${DOCS}/topic-template.html  (a WORKING reference page - study its structure
     and its working calculator + simulation code, then write your own topic's
     version; do not copy its physics)
  4. ${DOCS}/topics/<slug>.md  (YOUR TOPIC'S BRIEF - the source of truth you
     are implementing; it was written by a dedicated analysis agent)

The brief already contains: the concepts, the equations with worked examples,
the derivations, the problem categories, the calculator specifications, the
simulation specifications, the exercise index with the official answers, and
the notebook plan. Implement what it specifies.

If the brief and the raw source disagree, the brief wins only if you can
verify it against the raw source. The raw source is at
${ROOT}/project/extracted/text/*.txt (pdftotext output) and
${ROOT}/project/extracted/notebooks/*.txt. Re-open a source file whenever you
are about to publish a formula, a derivation or a number you are not certain
of. The official solutions files are the authority on numerical answers.

HARD RULES:
- Write ONLY inside your assigned paths. Never edit ${WEB}/assets/css/physics.css
  or ${WEB}/assets/js/physics.js or another topic's directory.
- Physics must be correct. Every number you publish must be computable and
  must match the official solution where one exists.
- State the assumptions and validity conditions for every equation.
- Never reproduce whole copyrighted exercise or exam documents - write original
  prose and short summaries, and cite the source file.
- g = 9.81 m/s^2 unless the source states otherwise.
- Do not invent exam statistics. Only use counts that appear in the brief or in
  ${DOCS}/exams/*.md (which were produced by reading the actual papers).

WORKING METHOD - YOU HAVE A LIMITED BUDGET OF ABOUT 45 TOOL CALLS:
You do NOT have time to read every source file from end to end before you write.
Work incrementally and get content onto disk early.

  cd ${ROOT} && ls project/extracted/text | grep -i "<keyword>" | head -20
  cd ${ROOT} && grep -n "<pattern>" project/extracted/text/<file>.txt | head -30
Use narrow greps and sed ranges. Never open a PDF.

READING YOUR BRIEF WITHOUT OVERLOADING THE CONTEXT:
the brief is about 140 KB. NEVER Read it end to end in one call - read it a
section at a time, for example:
  sed -n '/^## 1\\./,/^## 3\\./p'  project/docs/topics/<slug>.md
  sed -n '/^## 7\\./,/^## 9\\./p'  project/docs/topics/<slug>.md
  grep -n "^### "                  project/docs/topics/<slug>.md
Likewise, read the reference template in two halves, not all at once:
  sed -n '1,230p' ${DOCS}/topic-template.html
  sed -n '231,460p' ${DOCS}/topic-template.html
Small requests finish fast and reliably. Do not try to hold the whole brief,
the template and the extracted sources in one context.
`

const SITE_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['slug', 'file', 'sections', 'calculators', 'simulations', 'formulaBlocks', 'exerciseCount', 'harnessResult', 'issues'],
  properties: {
    slug: { type: 'string' },
    file: { type: 'string' },
    bytes: { type: 'number' },
    sections: { type: 'array', items: { type: 'string' } },
    formulas: { type: 'number' },
    formulaBlocks: { type: 'number' },
    calculators: {
      type: 'array',
      items: {
        type: 'object', additionalProperties: false,
        required: ['id', 'title', 'solvesFor', 'verifiedAgainst'],
        properties: {
          id: { type: 'string' },
          title: { type: 'string' },
          solvesFor: { type: 'string' },
          verifiedAgainst: { type: 'string', description: 'the official answer or analytic result it was checked against' },
          steps: { type: 'number' },
        },
      },
    },
    simulations: {
      type: 'array',
      items: {
        type: 'object', additionalProperties: false,
        required: ['id', 'title', 'governingEquations', 'analyticComparison'],
        properties: {
          id: { type: 'string' },
          title: { type: 'string' },
          governingEquations: { type: 'array', items: { type: 'string' } },
          analyticComparison: { type: 'string' },
          correctnessChecks: { type: 'array', items: { type: 'string' } },
        },
      },
    },
    exerciseCount: { type: 'number' },
    exerciseIds: { type: 'array', items: { type: 'string' } },
    harnessResult: { type: 'string', description: 'exact output summary of calc_harness.js' },
    linksChecked: { type: 'boolean' },
    issues: { type: 'array', items: { type: 'string' } },
    uncertainties: { type: 'array', items: { type: 'string' } },
  },
}

const NB_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['slug', 'notebooks', 'executionResult', 'userInputsPresent', 'selfChecks', 'issues'],
  properties: {
    slug: { type: 'string' },
    notebooks: {
      type: 'array',
      items: {
        type: 'object', additionalProperties: false,
        required: ['path', 'cells', 'executedCleanly', 'figures'],
        properties: {
          path: { type: 'string' },
          cells: { type: 'number' },
          executedCleanly: { type: 'boolean' },
          executionSeconds: { type: 'number' },
          figures: { type: 'number' },
          selfCheckOutput: { type: 'string', description: 'the PASS/FAIL lines printed by the self-check cell' },
          userInputVariables: { type: 'array', items: { type: 'string' } },
          reusedFrom: { type: 'string', description: 'existing course notebook this was based on, if any' },
          notes: { type: 'string' },
        },
      },
    },
    executionResult: { type: 'string' },
    userInputsPresent: { type: 'boolean' },
    selfChecks: { type: 'array', items: { type: 'string' } },
    issues: { type: 'array', items: { type: 'string' } },
    uncertainties: { type: 'array', items: { type: 'string' } },
  },
}

// ============================================================================
// PHASE 1 - websites and notebooks, in parallel (36 agents)
// ============================================================================

phase('Website')

const siteJobs = MODE === 'notebooks' ? [] : SELECTED.map(([slug, dir, title, priority]) => () =>
  agent(`${COMMON}

YOUR TASK: build the complete topic website for **${title}** (slug \`${slug}\`).

FILE YOU OWN (create it):
  ${WEB}/topics/${slug}/index.html

PRIORITY: ${priority}   NOTEBOOK DIR: ${NBDIR}/${dir}/

BUILD THE FILE INCREMENTALLY - THIS IS REQUIRED, NOT OPTIONAL:
1. Your FIRST Write call creates the complete HTML SKELETON: doctype, <head> with
   every required <meta> tag, the KaTeX and physics.js <script> tags, the header, the
   navigation, and all seven sections, each containing a single marker comment:
       <section id="overview"><!--OVERVIEW--></section>
       <section id="theory"><!--THEORY--></section>
       <section id="formulas"><!--FORMULAS--></section>
       <section id="problems"><!--PROBLEMS--></section>
       <section id="calculators"><!--CALCULATORS--></section>
       <section id="simulations"><!--SIMULATIONS--></section>
       <section id="exercises"><!--EXERCISES--></section>
   A skeleton on disk is worth far more than a finished page you never write down.
2. Then replace ONE marker at a time with the finished HTML using the Edit tool:
       old_str: <!--THEORY-->
       new_str: <section id="theory"> ...the full content... </section>
   Seven Edits, one per section. If an Edit fails, re-read the file and retry.
3. Do NOT try to emit the whole page in one Write. You will run out of room.
4. Fill the calculators and simulations sections LAST but make sure every calculator
   and simulation the brief specifies actually exists in the file before you stop.

CONTENT REQUIREMENTS - every section must be substantial, not a stub:

1. \`#overview\` - topic breakdown, key principles, mathematical methods,
   examination relevance using ONLY the counts in your brief (or in
   ${DOCS}/exams/*.md), prerequisites and related topics with working links to
   ../<other-slug>/index.html.
2. \`#theory\` - first-principles explanation of every concept in the brief.
   Include step-by-step derivations in .callout.derivation blocks, assumptions
   in .callout.assumption, misconceptions in .callout.warning, exam emphasis in
   .callout.exam. Explicitly label each relation as a FUNDAMENTAL LAW, a
   DERIVED FORMULA UNDER ASSUMPTIONS, an APPROXIMATION, or a MATHEMATICAL
   IDENTITY.
3. \`#formulas\` - one .formula block per equation in the brief, each with
   LaTeX, a dl of variables with unit AND dimension, physical interpretation,
   assumptions, when-to-use, rearrangements, a fully worked numerical example
   with the final number, and common mistakes. Then a quick-reference
   .table-wrap table.
4. \`#problems\` - one guide per problem category from the brief, each with
   labelled Problem recognition / Method selection / Solution (numbered steps) /
   Verification / Exam advice parts, and worked examples at basic, standard and
   hard level.
5. \`#calculators\` - implement EVERY calculator specified in the brief using
   Phys.calculator(spec) (see ${DOCS}/CONVENTIONS.md section 6). Minimum 2, and
   3-4 for topics with rich formula sets. Each must solve for the selected
   unknown, validate inputs, show intermediate steps, show the result with
   units, and explain the method. Never return a hard-coded answer.
   VALIDATION IS MANDATORY, AND IT MUST LIVE INSIDE solve():
   the test harness calls spec.solve(values) DIRECTLY with the FIRST numeric
   field set to -123456789 - it does NOT go through the browser form, so the
   min/max attributes on a field do NOT protect you. Your solve() must check
   the physical validity of its own inputs as the very first thing it does and
   return {error: "..."} with a human-readable message, not a number.
   A physically invalid input (a negative mass, a negative time, a negative
   length, a negative energy, a speed above c, a negative temperature in kelvin)
   must be rejected. Declare min/max on the fields as well for the UI, but do
   not rely on them. Put the physically-significant quantity FIRST in the fields
   array (mass, length, time, energy, temperature), because that is the one the
   harness probes; a force component or an acceleration may legitimately be
   negative and must never come first. Report the harness probe line in your
   structured output - it must read "rejected".

   FIELD PROPERTY MAPPING - the brief's field tables are Markdown; the JS spec
   uses different property names. Translate them exactly:
     brief column "key"        -> { key: "..." }
     brief column "label"      -> { label: "..." }
     brief column "unit"       -> { unit: "..." }        (omit if the brief says "-")
     brief column "default"    -> { value: <number> }    (the property is "value", NOT "default")
     brief column "step"       -> { step: "0.1" }        (string; omit for select fields)
     brief column "allowed range" -> { min: <lo>, max: <hi> }
     a brief row whose options are listed as "one of a | b | c" or a single
     code word is a CHOICE, so it becomes
       { type: "select", options: ["a", "b", "c"], value: "a" }
     (options may be plain strings; use {value, label} objects if you want the
     label to differ from the value).
   The reference template ${DOCS}/topic-template.html shows a working example of
   a select field. The result string should be produced with Phys.num(x, "unit"),
   and each entry of the steps array is an HTML fragment that may contain inline
   $...$ math.
6. \`#simulations\` - implement EVERY simulation specified in the brief using
   Phys.canvasStage + Phys.animate (see ${DOCS}/CONVENTIONS.md section 7 and
   the reference template). Minimum 1, 2 for rich topics. Show the governing
   equations, the assumptions, adjustable parameters, live read-out, a legend,
   and where possible an analytic-vs-numeric comparison. Fix the timestep with
   an accumulator; do not use raw variable dt for integration.
7. \`#exercises\` - the exercise index from the brief: id, original one-line
   description, concept, required equations, method, official answer where
   known, source file, and a worked solution guide for the representative ones.
   Link to the calculator and to the notebook
   \`../../notebooks/${dir}/${slug}_main.ipynb\`.

HEAD REQUIREMENTS (the homepage reads these):
  <meta name="topic-title" content="${title}">
  <meta name="topic-slug" content="${slug}">
  <meta name="topic-priority" content="${priority}">
  <meta name="topic-summary" content="ONE sentence, max 180 characters.">
  <meta name="topic-lectures" content="...">
  <meta name="topic-chapters" content="...">
Also include the body class \`topic-${slug}\`.

ABOUT LINKS TO FILES OTHER AGENTS ARE CREATING RIGHT NOW:
  Every other topic's website, and every notebook, is being written concurrently
  by other agents. A link target that does not exist yet is NOT your error and
  is NOT a reason to drop the link. What IS your responsibility is that the
  PATH PATTERN is exactly right:
    - sibling topic page:  ../<other-slug>/index.html
    - notebook:            ../../notebooks/${dir}/${slug}_main.ipynb
    - shared assets:       ../../assets/css/physics.css
                             ../../assets/js/physics.js
                             ../../assets/vendor/katex/katex.min.css
    - homepage:            ../../index.html
  Only the shared-asset paths must already exist - verify those.

  DEPTH WARNING - this is the single easiest way to break the page. Your file is
  project/web/topics/${slug}/index.html, which is TWO levels below project/web/.
  The assets live in project/web/assets/ and the homepage in project/web/index.html.
  So a topic page must reference ../../assets/css/physics.css and ../../index.html.
  The one-level form ../assets/... resolves to project/web/topics/assets/... which
  DOES NOT EXIST, so the page renders with no stylesheet, no KaTeX and no
  physics.js - no calculator and no simulation will work. Never use ../assets/
  or ../index.html in a topic page.

  LESS-THAN WARNING - the other way to break a page silently. In HTML text
  content a "<" followed by a letter starts a TAG, not a comparison, so
  "$v_2<v_3<v_1$" makes the browser read "<v_3<v_1$</td>" as one unknown
  element and swallow the rest of the line, including the closing "$" of the
  formula. EVERY less-than sign in text content must be written as the HTML
  entity "&" + "lt;" (ampersand, l-t, semicolon) - never a bare "<".
  This applies to every inline and display formula, every table cell and
  every sentence. The link checker reports a bare "<" in text content as an
  ERROR, and project/tools/fix_lt_entities.py repairs every occurrence.

VERIFY BEFORE REPORTING:
  a) Run the calculator harness and make sure every calculator returns a result:
       cd ${ROOT} && node project/tools/calc_harness.js project/web/topics/${slug}/index.html
     Every calculator must report status ok. Fix any that fail.
     Paste the harness summary line into your structured output.
  b) Confirm the shared-asset paths (physics.css, physics.js, katex) exist:
       cd ${ROOT} && ls project/web/assets/css/physics.css project/web/assets/js/physics.js
  c) Re-read your own HTML looking for unrendered LaTeX (\\frac left literal),
     placeholder text, or empty sections. $$...$$ display math and $...$ inline
     math are CORRECT here - physics.js renders both - so do not "fix" them.
  d) Confirm the KaTeX script tags and the physics.js script tag are present
     with the CORRELATIVE paths (../../assets/...), and that your page contains
     no occurrence of "../assets/" or "../index.html".
  e) Run the link checker on your page - it must report no error for it:
       cd ${ROOT} && .venv/bin/python -I project/tools/check_links.py | grep -i "${slug}" || true
  f) Run the less-than repair tool and re-run the link checker until clean:
       cd ${ROOT} && .venv/bin/python -I project/tools/fix_lt_entities.py --apply

Call the StructuredOutput tool with your report when done.
`, { label: `site:${slug}`, phase: 'Website', schema: SITE_SCHEMA, effort: 'max' })
)

phase('Notebook')

const nbJobs = MODE === 'sites' ? [] : SELECTED.map(([slug, dir, title, priority]) => () =>
  agent(`${COMMON}

YOUR TASK: build the Python notebook(s) for **${title}** (slug \`${slug}\`).

FILES YOU OWN (create them):
  ${NBDIR}/${dir}/${slug}_main.ipynb      <- REQUIRED, exact filename
  ${NBDIR}/${dir}/${slug}_<specific>.ipynb <- optional extra notebooks
Note: ${dir} may be shared with other topics; only write files whose name starts
with \`${slug}_\` so you never collide with another agent.

Follow ${DOCS}/CONVENTIONS.md section 8 exactly (the nine sections, the
USER INPUTS block style, the self-check requirement, the 60-line cell limit).
Implement the notebook plan from ${DOCS}/topics/${slug}.md.

If the brief names an existing course notebook to reuse, READ IT FIRST from
${ROOT}/project/extracted/notebooks/ and preserve its useful functionality,
naming, and course expectations - improve it rather than throwing it away.

HOW TO WRITE A .ipynb FILE (use this; do not hand-write JSON):
  cd ${ROOT} && .venv/bin/python -I - <<'PYEOF'
  import nbformat as nbf
  nb = nbf.v4.new_notebook()
  cells = []
  cells.append(nbf.v4.new_markdown_cell("# Title\\n\\nText"))
  cells.append(nbf.v4.new_code_cell("import numpy as np\\nprint('hi')"))
  nb.cells = cells
  nbf.write(nb, "project/notebooks/<DIR>/<SLUG>_main.ipynb")
  PYEOF

BUILD THE NOTEBOOK INCREMENTALLY - THIS IS REQUIRED:
1. Your FIRST Python run creates the notebook with the title cell and the USER INPUTS
   cell, so the .ipynb exists on disk early.
2. Then APPEND cells one section at a time, reading the existing notebook first so you
   never lose what is already there:
       cd ${ROOT} && .venv/bin/python -I - <<'PYEOF'
       import nbformat as nbf
       p = "project/notebooks/<DIR>/<SLUG>_main.ipynb"
       nb = nbf.read(p, as_version=4)
       nb.cells.append(nbf.v4.new_markdown_cell("## 3. ..."))
       nb.cells.append(nbf.v4.new_code_cell("..."))
       nbf.write(nb, p)
       PYEOF
   A few cells per run, never the whole notebook in one go.
3. Budget about 45 tool calls in total.

REQUIREMENTS:
- \`matplotlib.use("Agg")\` BEFORE importing pyplot, so headless execution works.
- The USER INPUTS block must be near the top, clearly delimited, with every
  variable carrying a name, a unit in brackets and a comment.
- At least one self-check section that ASSERTS physically expected results
  (analytic vs numeric agreement, conservation laws, limiting cases) and
  prints clear PASS/FAIL lines.
- Every plot: descriptive title, axis labels WITH UNITS, legend, grid.
- Use scipy.integrate.solve_ivp for ODEs, numpy for vector maths, sympy for at
  least one symbolic derivation where the topic has derivable formulas.
- No cell over ~60 lines. Descriptive variable names. Proper error handling.
- The notebook must run top to bottom in a clean kernel.

VERIFY BEFORE REPORTING (this is required - do not skip):
  cd ${ROOT} && .venv/bin/python -I project/tools/run_notebooks.py --slug ${slug}
This executes the notebook headlessly and reports PASS/FAIL per notebook, plus
the exact error text if it fails. Fix every error and re-run until it passes.
Also confirm the printed self-check lines all say PASS.

Call the StructuredOutput tool with your report when done.
`, { label: `nb:${slug}`, phase: 'Notebook', schema: NB_SCHEMA, effort: 'max' })
)

const results = await parallel([...siteJobs, ...nbJobs])

const nSite = siteJobs.length
const sites = results.slice(0, nSite).filter(Boolean)
const nbs = results.slice(nSite).filter(Boolean)

log(`sites built: ${sites.length}/${nSite}; notebooks built: ${nbs.length}/${nbJobs.length}`)

return {
  mode: MODE,
  selected: SELECTED.map(t => t[0]),
  sites: sites.map(s => ({
    slug: s.slug, bytes: s.bytes, formulas: s.formulaBlocks,
    calculators: s.calculators.length, simulations: s.simulations.length,
    exercises: s.exerciseCount, issues: s.issues.length,
  })),
  notebooks: nbs.map(n => ({
    slug: n.slug, files: n.notebooks.length,
    clean: n.notebooks.every(x => x.executedCleanly),
    issues: n.issues.length,
  })),
  failed: [...sites.filter(s => s.issues.length), ...nbs.filter(n => n.issues.length)]
    .map(x => x.slug),
}
