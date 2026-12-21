export const meta = {
  name: 'physics-wave4-integrate',
  description: 'Build the central exercise index, the exam-training page and the notebook hub, update the homepage, then run a final independent QA sweep',
  phases: [
    { title: 'Integrate', detail: 'central index pages, homepage update' },
    { title: 'QA', detail: 'independent final QA report and completeness critique' },
  ],
}

const ROOT = process.env.PHYSICS_ROOT || process.cwd()
const DOCS = `${ROOT}/project/docs`
const WEB = `${ROOT}/project/web`

const SLUGS = [
  'kinematics-1d', 'kinematics-2d', 'uncertainties', 'forces', 'equations-of-motion',
  'work-and-energy', 'potential-energy', 'energy-conservation', 'collisions', 'rotation',
  'harmonic-motion', 'gravitation', 'thermodynamics', 'heat-pumps',
  'sustainability-flywheels', 'electric-charges-fields', 'electric-potential-currents',
  'magnetic-fields-forces', 'sources-magnetic-field', 'electromagnetic-induction',
  'generators-motors',
]

const PAGE_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['file', 'bytes', 'sections', 'items', 'linksChecked', 'issues'],
  properties: {
    file: { type: 'string' },
    bytes: { type: 'number' },
    sections: { type: 'array', items: { type: 'string' } },
    items: { type: 'number' },
    linksChecked: { type: 'boolean' },
    issues: { type: 'array', items: { type: 'string' } },
    notes: { type: 'string' },
  },
}

phase('Integrate')

// args.mode: 'all' (default) | 'exercises' | 'exam' | 'notebooks' | 'homepage' | 'qa'
// Lets the pieces be built as their inputs become available instead of waiting
// for a single all-or-nothing run.
function parseArgObject(raw) {
  if (!raw) return {}
  if (typeof raw === 'object') return raw
  const s = String(raw).trim()
  if (s.startsWith('"') && s.endsWith('"')) {
    try { const p = JSON.parse(s); if (p && typeof p === 'object') return p; } catch (e) {}
  }
  if (s.startsWith('{')) {
    try { const p = JSON.parse(s); if (p && typeof p === 'object') return p; } catch (e) {}
  }
  return {}
}
const ARGS = parseArgObject(args)
const MODE = String(ARGS.mode || 'all')
const want = (m) => MODE === 'all' || MODE === m
log(`wave4 mode=${MODE}`)

const [exerciseIndex, examPage, notebookHub, homepage] = await parallel([
  want('exercises') ? () => agent(`You are building the CENTRAL EXERCISE INDEX for the DTU 10060 Physics (PG)
learning ecosystem at ${ROOT}.

FILE YOU OWN (create it, and ONLY it):
  ${WEB}/exercises/index.html

READ:
  1. ${DOCS}/CONVENTIONS.md  - the design system and the topic-page contract. Match it.
  2. ${DOCS}/CURRICULUM.md   - the 21 topics, their blocks and their order.
  3. ${DOCS}/exercise-data.json - THE MACHINE-READABLE EXERCISE LIST. This file was
     extracted mechanically from section 9 ("Exercise index") of all 21 topic briefs by
     project/tools/build_exercise_data.py. It has one record per exercise:
       { id, description, concept, equations, method, answer, source, topic, block }
     and a "perTopicCount" object with the number of exercises per topic. THIS IS YOUR
     DATA SOURCE - do NOT read all 21 briefs (they are ~140 KB each and you do not have
     the context budget). Read this JSON instead; it is a few hundred KB at most.
     If it is missing or a topic has zero exercises, regenerate it with
       cd ${ROOT} && .venv/bin/python -I project/tools/build_exercise_data.py
  4. Spot-check at most FOUR topic pages in ${WEB}/topics/<slug>/index.html - the
     #exercises section - to confirm the ids and answers agree with the JSON. Read them
     with sed ranges, not end to end:
       sed -n '/id="exercises"/,$p' ${WEB}/topics/kinematics-1d/index.html | head -120
  5. ${DOCS}/exams/exam-analysis.md - so you can flag which exercises are exam-relevant.

BUILD THE PAGE:
- A single searchable, filterable index of EVERY course exercise in the ecosystem,
  across all 21 topics. It is the one place a student can go to find "the exercise
  about X".
- A filter bar: by topic block (Mechanics / Thermal physics / Electromagnetism),
  by topic, by problem category, and a free-text search box that filters on the
  description.
- A table per topic block: | id | one-line description | topic (linked to its topic
  website) | concept | required equations | method | official answer | source file |
  level (basic / standard / hard) |
- Every topic name in the table links to ../topics/<slug>/index.html#exercises.
- Sort/group the rows in a pedagogical order: within a topic, basic before standard
  before hard.
- A short "how to use these exercises" panel at the top: which are from the official
  course exercise sheets, which from the weekly tutorial problem sets, which from the
  textbook chapters, and that the official answers come from the course's own
  solution documents.
- A live count: show the total number of exercises in the index and the number per
  topic, read from the JSON's "total" and "perTopicCount". Update them as the filters
  change, so the student sees how many they are looking at.
- Include a "Filter by exam relevance" toggle that marks the exercises that the exam
  analysis says are directly examined.

RULES:
- Use ORIGINAL one-line descriptions. NEVER paste a whole copyrighted exercise sheet
  or exam paper. Summarise each exercise in your own words and cite its source file.
- Every count must come from the briefs. Do not invent numbers.
- Match the visual language of the existing pages: use the CSS classes from
  ${DOCS}/CONVENTIONS.md (do NOT write a new stylesheet - link
  ../assets/css/physics.css and reuse the existing classes).
- This page sits one directory below the web root, so assets are at ../assets/...
  and topic pages at ../topics/<slug>/index.html.
- Write the filter/search logic in plain vanilla JavaScript in an inline <script>,
  ES2019, no framework, no build step. It must work from file:// too.

VERIFY BEFORE REPORTING:
  cd ${ROOT} && .venv/bin/python -I project/tools/check_links.py
  -> your new page must not introduce a single ERROR.
  Also open your own page and check the filter actually filters (read the JS carefully).

Call the StructuredOutput tool with your report. Then STOP.`,
    { label: 'integrate:exercise-index', phase: 'Integrate', schema: PAGE_SCHEMA, effort: 'max' }) : () => null,

  want('exam') ? () => agent(`You are building the EXAM-TRAINING PAGE for the DTU 10060 Physics (PG)
learning ecosystem at ${ROOT}.

FILE YOU OWN (create it, and ONLY it):
  ${WEB}/exams/index.html

READ:
  1. ${DOCS}/CONVENTIONS.md
  2. ${DOCS}/exams/exam-analysis.md      - the master cross-paper analysis
  3. ${DOCS}/exams/papers/*.md            - the per-paper question inventories
  4. ${DOCS}/exams/exams-2024-2025.md     - the earlier careful analysis of two papers
  5. ${DOCS}/CURRICULUM.md                - the 21 topics
  6. The #exercises section of each ${WEB}/topics/<slug>/index.html - link to them.

BUILD THE PAGE - this is the student's revision cockpit:
1. "Exam format" - what the papers actually are: duration, question count, multiple
   choice, option counts, multiple-correct questions, negative marking, whether the
   exam covers both semesters. Every claim must be supported by
   ${DOCS}/exams/exam-analysis.md; if the analysis says a claim is unsupported, do
   not repeat it.
2. "Past papers" - a table of every paper analysed: date, questions, answer key,
   and a link to the per-paper fragment in the documentation.
3. "Topic frequency" - the topic-by-topic counts from the analysis, as a table AND as
   a simple horizontal bar chart drawn with inline SVG or CSS (no external chart
   library). Sort by count. Mark clearly which counts are derived from a single paper
   versus several.
4. "The traps that cost marks" - the numbered trap list from the analysis, each with
   the wrong belief, the correct statement, and the paper + question where it bites.
   This is the most important section - make it excellent.
5. "Recurring question types" - how each type is phrased and how to attack it, with a
   link to the topic website that teaches it.
6. "Self-test" - an interactive multiple-choice self-test built from REAL questions
   found in the analysed papers. Build at least 12 questions across the topics. For
   each: the question paraphrased in your own words, 4 options, the correct answer,
   an explanation of WHY it is right and WHY each wrong option is wrong, and a link
   to the topic website section that covers it. Score the attempt, show which were
   wrong, and link to the relevant topic. Implement the scoring in vanilla JS.
   IMPORTANT: do not reproduce the copyrighted papers verbatim - paraphrase. Cite the
   paper and question number for each so the student can check the original.
7. "Revision order" - the recommended order to revise the 21 topics in, justified by
   the actual counts, with links.

RULES:
- Match the visual language of the existing pages: reuse the CSS classes from
  ${DOCS}/CONVENTIONS.md, link ../assets/css/physics.css, do NOT write a new stylesheet.
- This page sits one directory below the web root: assets at ../assets/..., topic
  pages at ../topics/<slug>/index.html.
- Vanilla ES2019 JavaScript only. No framework, no build step. Must work from file://.
- NEVER invent an exam statistic. Every number comes from the analysis documents, and
  you name the paper it comes from.
- NEVER reproduce a copyrighted paper verbatim - paraphrase every question.

VERIFY BEFORE REPORTING:
  cd ${ROOT} && .venv/bin/python -I project/tools/check_links.py
  -> no new ERROR. Also re-read your own JS and confirm the self-test scoring logic
  is correct (check the answer index matches the option letter you display).

Call the StructuredOutput tool with your report. Then STOP.`,
    { label: 'integrate:exam-page', phase: 'Integrate', schema: PAGE_SCHEMA, effort: 'max' }) : () => null,

  want('notebooks') ? () => agent(`You are building the NOTEBOOK HUB for the DTU 10060 Physics (PG) learning
ecosystem at ${ROOT}.

FILE YOU OWN (create it, and ONLY it):
  ${WEB}/notebooks/index.html

READ:
  1. ${DOCS}/CONVENTIONS.md  - especially section 8 (the notebook conventions).
  2. ${ROOT}/project/notebooks/**/*.ipynb - read them to get their real titles,
     their USER INPUTS variables and what each one actually does.
  3. ${DOCS}/CURRICULUM.md   - the 21 topics and their notebook directories.

BUILD THE PAGE:
- One card per notebook, grouped by topic block, in curriculum order. For each card:
  the notebook title, the topic it belongs to (linked to ../topics/<slug>/index.html),
  a one-paragraph description of WHAT IT LETS YOU DO (read the notebook to find out -
  do not guess from the filename), the list of its USER INPUTS parameters with their
  meaning, what it plots, and what its self-check asserts.
- Two links per notebook:
    - "Read in the browser"  ->  <dir>/<name>.html   (the rendered, executed notebook)
    - "Download .ipynb"      ->  <dir>/<name>.ipynb
  The .html files are generated by project/tools/build_notebook_html.py and live in
  the same relative directory. If an .html file does not exist yet for a notebook,
  still link to it (it will exist once the render step runs) - but note in your report
  which .html files were missing at the time you checked.
- A short "how to run a notebook locally" panel with the exact commands:
    .venv/bin/python -m jupyter lab project/notebooks/
  and the headless check:
    .venv/bin/python -I project/tools/run_notebooks.py
- A note that every notebook in the hub has been executed headlessly and that the
  rendered HTML shows the real outputs and figures.

RULES:
- Match the visual language of the existing pages: reuse the CSS classes from
  ${DOCS}/CONVENTIONS.md, link ../assets/css/physics.css, do NOT write a new stylesheet.
- This page sits one directory below the web root: assets at ../assets/...,
  notebooks at <dir>/<name>.ipynb, topic pages at ../topics/<slug>/index.html.
- The notebook paths are RELATIVE TO project/web/notebooks/, so a notebook at
  project/notebooks/Kinematics/kinematics-1d_main.ipynb is linked as
  "Kinematics/kinematics-1d_main.ipynb" from this page. Get this right - it is the
  single most likely mistake.
- Do not invent notebooks. Only list notebooks that exist on disk.

VERIFY BEFORE REPORTING:
  cd ${ROOT} && .venv/bin/python -I project/tools/check_links.py
  -> no new ERROR. Also verify each notebook path you wrote actually resolves to a
  file under project/notebooks/.

Call the StructuredOutput tool with your report. Then STOP.`,
    { label: 'integrate:notebook-hub', phase: 'Integrate', schema: PAGE_SCHEMA, effort: 'max' }) : () => null,

  want('homepage') ? () => agent(`You are updating the CENTRAL LANDING PAGE for the DTU 10060 Physics (PG)
learning ecosystem at ${ROOT}.

FILE YOU OWN (edit it):
  ${WEB}/index.html

READ FIRST:
  1. ${DOCS}/CONVENTIONS.md
  2. ${WEB}/index.html               - the current page, in full
  3. ${DOCS}/exams/exam-analysis.md  - the authoritative exam analysis
  4. ${DOCS}/CURRICULUM.md           - the 21 topics
  5. The three new central pages you are linking to:
       ${WEB}/exercises/index.html
       ${WEB}/exams/index.html
       ${WEB}/notebooks/index.html
     (they may be being written right now by other agents - link to them anyway, the
      paths are fixed)

MAKE THESE CHANGES, and only these:

1. EXAM SECTION. The current #exams section makes specific factual claims
   ("14-15 multiple-choice questions", "negative marking", "the 2024 paper opens with a
   multi-part uncertainty-propagation question"). CHECK EVERY CLAIM against
   ${DOCS}/exams/exam-analysis.md and ${DOCS}/exams/papers/*.md.
   - If the analysis supports a claim, keep it.
   - If the analysis contradicts or does not support it, CHANGE the wording to what the
     analysis actually shows, or remove it. Cite the paper in the text.
   - Add the per-paper inventory as a compact table (paper | date | questions | answer
     key), taken from the analysis.
   - Add a link to the new exam-training page: <a href="exams/index.html">.
2. ADD TWO LINKS to the new central pages, in the section that fits best (the
   #start or #notebooks area):
   - "Exercise index" -> exercises/index.html  (every course exercise in one searchable
     table)
   - "Notebook hub"   -> notebooks/index.html (all notebooks, readable in the browser)
   Use the existing link/button classes in physics.css - do not invent new CSS.
3. STATS. The homepage shows statistics in a #stats row. Make sure the numbers it
   shows are computed from ${WEB}/assets/js/ecosystem-data.js (which is regenerated
   from the real files) and are NOT hard-coded. If any number is hard-coded in
   index.html, replace it with a value read from window.ECOSYSTEM. If the existing JS
   already does this, leave it alone.
4. TOPICS / BLOCKS / GRAPH sections: verify they are driven by window.ECOSYSTEM and
   will render all 21 topics. If any of them hard-codes a topic list, replace it with
   the data-driven version. The three curriculum blocks are: Mechanics (12 topics),
   Thermal physics and sustainability (3), Electromagnetism (6).
   The "connections" section defines a set of flow chains. Check that EVERY one of the
   21 topics appears in at least one chain - if three or more topics are missing
   (for example potential-energy, heat-pumps, generators-motors), extend the chains so
   that each of the 21 appears, keeping the chains pedagogically sensible. Report which
   chains you changed.
5. Add a short, honest "What is here / what is not" note if the page implies more
   than exists.

RULES:
- Keep the existing visual design and the existing CSS classes. Do NOT edit
  ${WEB}/assets/css/physics.css. Do NOT add a <style> block unless a tiny inline rule
  is unavoidable - prefer existing classes.
- Keep the page honest: no claim that is not backed by a document in
  ${DOCS}/exams/ or ${DOCS}/CURRICULUM.md.
- Do not invent exam statistics.

VERIFY BEFORE REPORTING:
  cd ${ROOT} && .venv/bin/python -I project/tools/check_links.py
  -> no ERROR that your edit introduced. And confirm the page still references
  assets/js/ecosystem-data.js and that the stats are not hard-coded.

Call the StructuredOutput tool with your report. Then STOP.`,
    { label: 'integrate:homepage', phase: 'Integrate', schema: PAGE_SCHEMA, effort: 'max' }) : () => null,
])

phase('QA')

// The QA auditor and the completeness critic are run SEQUENTIALLY, not in
// parallel: the critic's instructions require it to read the qa-report.md that
// the auditor writes. Running them concurrently meant the critic could not
// find the file and would report a false gap.
const qa = want('qa')
  ? await agent(`You are the FINAL INDEPENDENT QA AUDITOR for the DTU 10060 Physics
(PG) learning ecosystem at ${ROOT}. You did NOT build any of this. Your job is to find
what is broken or missing and write an honest audit.

FILE YOU OWN (create it, and ONLY it):
  ${DOCS}/qa-report.md

RUN EVERY CHECK AND RECORD THE ACTUAL OUTPUT:

1. Deterministic structure check:
     cd ${ROOT} && .venv/bin/python -I project/tools/check_links.py
2. Calculator check, for EVERY topic:
     cd ${ROOT} && for s in ${SLUGS.join(' ')}; do node project/tools/calc_harness.js project/web/topics/$s/index.html; done
   Record: calculators per topic, failures, and any calculator whose invalid-input
   probe was "accepted (no error)" - that is a validation weakness and must be listed.
3. Notebook execution, for every notebook:
     cd ${ROOT} && .venv/bin/python -I project/tools/run_notebooks.py
   Record: pass/fail per notebook and the exact error text for any failure.
4. Notebook HTML render:
     cd ${ROOT} && .venv/bin/python -I project/tools/build_notebook_html.py
   Record how many rendered.
5. Data integrity:
     cd ${ROOT} && .venv/bin/python -I project/tools/build_index.py
     -> it must report the expected topic and notebook counts, and it must not warn
     about a missing topic-summary.
6. Inventory reality check: count the actual files - topics, notebooks, transcripts,
   extracted sources, briefs - and compare against
   ${DOCS}/CURRICULUM.md and ${DOCS}/source-manifest.md. Report any discrepancy.
7. Content completeness: for each of the 21 topics, confirm the website has all seven
   sections and that the notebook exists. List anything missing.
8. Physics spot-check: pick FIVE topics you did not see built. For each, take two
   worked numerical examples from the website and recompute them independently in
   Python. Report any that do not reproduce.
9. Honest scope check: read ${DOCS}/CURRICULUM.md section 7 (gaps) and confirm every
   listed gap is either resolved or still accurately described as open.

WRITE ${DOCS}/qa-report.md WITH:
# QA Report — DTU 10060 Physics (PG) Learning Ecosystem
## 1. Summary verdict
One paragraph: is the ecosystem complete and correct, with what caveats.
## 2. Checks performed
A table: check | command | result | evidence.
## 3. Results per topic
A table: topic | site bytes | calculators (pass/total) | simulations | exercises |
notebook | notebook executed | issues.
## 4. Failures and defects
Every failure, with the exact error output and the file it belongs to. Empty section
if there are none - do not invent failures.
## 5. Warnings and limitations
The validation weaknesses, the things that could not be inspected, the open
curriculum gaps.
## 6. Reproduction
The exact commands a reader can run to repeat every check.

RULES:
- Never open a PDF.
- Report only what you actually observed. Paste the real command output. If a check
  was skipped, say so - never claim a pass you did not observe.
- Do NOT edit any project file other than this report. If you find a defect, report
  it with the exact fix needed.

Call the StructuredOutput tool with a summary of the verdict and the counts. Then STOP.`,
  { label: 'qa:final', phase: 'QA', effort: 'max' })
  : null

const completeness = want('qa')
  ? await agent(`You are the COMPLETENESS CRITIC for the DTU 10060 Physics
(PG) learning ecosystem at ${ROOT}. The build is finished. Your job is to decide what
is STILL missing relative to the original specification, and to report it honestly
rather than to compliment the work.

The specification required:
- one website per major topic plus a central homepage;
- every website with: an overview, a theory section with derivations, a formula
  cheatsheet, a problem-solving guide, interactive calculators that solve for
  unknowns with validation and steps, and interactive simulations with governing
  equations, adjustable parameters, real-time feedback, graphs and interpretation;
- a comprehensive Python notebook ecosystem with a consistent nine-section structure,
  a clearly labelled USER INPUTS block, visualisations and self-checks;
- exercise and solution integration with a central exercise index;
- a central landing website;
- a central knowledge graph;
- independent verification: scientific accuracy, computational correctness, notebook
  execution, curriculum traceability;
- a project manifest;
- no invented exam statistics; every original file inspected or its problem documented.

WHAT TO DO:
1. Read ${DOCS}/CURRICULUM.md (all sections), ${DOCS}/CONVENTIONS.md,
   ${DOCS}/qa-report.md, ${DOCS}/source-manifest.md, ${DOCS}/exams/exam-analysis.md,
   ${WEB}/index.html, ${WEB}/exercises/index.html, ${WEB}/exams/index.html,
   ${WEB}/notebooks/index.html, and sample at least six topic pages across all three
   blocks.
2. Walk the specification point by point and mark each item DONE / PARTIAL / MISSING,
   with the evidence (file path) that supports your judgement.
3. List, in priority order, the concrete things that would most improve the ecosystem
   if they were fixed. For each: what it is, why it matters to a student, the exact
   file and location, and the exact change needed.
4. Check for SPECIFIC gaps that are easy to miss: are there topics whose notebooks are
   thinner than others? Is any topic's exercise index empty? Is the knowledge graph
   present on the homepage and does it show the real prerequisite structure from
   CURRICULUM.md? Are there any original source files that were never inspected and
   are not documented as un-inspectable? Does any website lack the self-check or
   validation behaviour the specification required?
5. Be honest and specific. A "MISSING" verdict with a file path is worth more than a
   page of praise.

FILE YOU OWN (create it, and ONLY it):
  ${DOCS}/completeness-review.md

Call the StructuredOutput tool with a summary. Then STOP.`,
  { label: 'qa:completeness', phase: 'QA', effort: 'max' })
  : null

return {
  exerciseIndex, examPage, notebookHub, homepage, qa, completeness,
}
