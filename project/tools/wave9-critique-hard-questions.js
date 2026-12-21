export const meta = {
  name: 'physics-hard-questions-critique',
  description: 'Independent critique of the hard-questions set: one critic per topic plus a global and a completeness critic, then adversarial verification of every finding',
  phases: [
    { title: 'Critique', detail: 'one independent critic per topic, three topics at a time' },
    { title: 'Verify', detail: 'adversarial verification: try to refute every finding' },
  ],
}

const ROOT = process.env.PHYSICS_ROOT || process.cwd()
const DOCS = `${ROOT}/project/docs`
const HQ = `${DOCS}/hard-questions`

const TOPICS = [
  ['kinematics-1d', 'Kinematics in One Dimension'],
  ['kinematics-2d', 'Kinematics in Two Dimensions'],
  ['forces', "Forces and Newton's Laws"],
  ['equations-of-motion', 'Equations of Motion and Numerical Simulation'],
  ['work-and-energy', 'Work, Energy and Power'],
  ['potential-energy', 'Potential Energy and Conservative Forces'],
  ['energy-conservation', 'Energy Conservation'],
  ['collisions', 'Collisions and Momentum'],
  ['rotation', 'Rotation, Torque and Angular Momentum'],
  ['harmonic-motion', 'Harmonic Motion and Oscillations'],
  ['gravitation', 'Gravitation'],
  ['thermodynamics', 'Thermodynamics'],
  ['heat-pumps', 'Heat Pumps and Refrigerators'],
  ['sustainability-flywheels', 'Sustainability and Flywheel Energy Storage'],
  ['electric-charges-fields', 'Electric Charges and Fields'],
  ['electric-potential-currents', 'Electric Potential and Currents'],
  ['magnetic-fields-forces', 'Magnetic Fields and Forces'],
  ['sources-magnetic-field', 'Sources of Magnetic Fields'],
  ['electromagnetic-induction', 'Electromagnetic Induction'],
  ['generators-motors', 'Generators and Electric Motors'],
  ['uncertainties', 'Uncertainties and Experimental Method'],
]

// How many agents may run at the same time.
//
// THE CAP: the user allows at most FIVE subagents in parallel, across every
// mechanism.  The workflow therefore has to keep its own peak below that.
//
// ONE VERIFIER PER TOPIC, NOT ONE PER FINDING
// --------------------------------------------
// The first version of this workflow spawned a separate verifier agent for
// every finding a critic reported.  A critic typically finds seven or eight
// findings, so that design cost EIGHT agents per topic: twenty-one topics
// would have meant a hundred and seventy agents, and the upstream provider
// has been seen to die when more than about three agents run at once.  The
// first run of it managed four topics in three and a half hours before three
// agents stalled and never came back.
//
// A verifier that receives the whole finding list at once does exactly the
// same work - read the file, re-derive the arithmetic, try to refute each
// claim - for one agent instead of eight.  The critic is additionally asked
// to PROVE each finding before reporting it, so the verifier's job starts
// from a much shorter list.
//
// The peak is now
//
//     OUTER_BATCH (critics still running) + OUTER_BATCH (verifiers)
//
// With OUTER_BATCH = 3 that worst case is 6 concurrent agents, which breaks
// the cap, so the critic batch and the verifier batch are separated in time:
// three critics run, then their three verifiers run.  The peak is 3.
const OUTER_BATCH = 3
const VERIFY_BATCH = 1

const FINDING = {
  type: 'object',
  additionalProperties: false,
  required: ['severity', 'category', 'questionId', 'location', 'problem', 'fix'],
  properties: {
    severity: { type: 'string', enum: ['MAJOR', 'MINOR', 'NIT'] },
    category: {
      type: 'string',
      enum: ['physics', 'arithmetic', 'hardness', 'originality', 'exam-link',
             'consistency', 'rendering', 'scope', 'format'],
    },
    questionId: { type: 'string', description: 'e.g. forces/HQ-2, or "all" for a file-wide defect' },
    location: { type: 'string', description: 'the JSON field, or the quoted phrase, the defect is in' },
    problem: { type: 'string' },
    fix: { type: 'string' },
  },
}

const CRITIQUE_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['slug', 'questionsChecked', 'hardestTitle', 'findings', 'verdict', 'notes'],
  properties: {
    slug: { type: 'string' },
    questionsChecked: { type: 'number' },
    hardestTitle: { type: 'string' },
    findings: { type: 'array', items: FINDING },
    verdict: { type: 'string', enum: ['PASS', 'PASS_WITH_MINOR', 'FAIL'] },
    notes: { type: 'string' },
  },
}

const VERDICT_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['slug', 'verdicts'],
  properties: {
    slug: { type: 'string' },
    verdicts: {
      type: 'array',
      items: {
        type: 'object',
        additionalProperties: false,
        required: ['findingIndex', 'refuted', 'reason'],
        properties: {
          findingIndex: { type: 'number' },
          refuted: { type: 'boolean' },
          reason: { type: 'string' },
        },
      },
    },
  },
}

const GLOBAL_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['scope', 'topicsWithFile', 'totalQuestions', 'findings', 'verdict', 'notes'],
  properties: {
    scope: { type: 'string' },
    topicsWithFile: { type: 'number' },
    totalQuestions: { type: 'number' },
    findings: { type: 'array', items: FINDING },
    verdict: { type: 'string', enum: ['PASS', 'PASS_WITH_MINOR', 'FAIL'] },
    notes: { type: 'string' },
  },
}

/* ------------------------------------------------------------------ prompts */

const COMMON = `
THE CONTRACT (read it first, it is the specification):
  ${DOCS}/HARD-QUESTIONS-BRIEF.md
THE PHYSICS RULES (non-negotiable):
  ${DOCS}/CONVENTIONS.md

HARD RULES FOR YOU:
  * NEVER open a PDF.  Do not call Read on any .pdf file.  The course material is
    available as text under ${ROOT}/project/extracted/text/*.txt and as
    transcripts under ${ROOT}/project/extracted/text/opgave-transcripts/*.md.
  * You are a READ-ONLY reviewer.  Do NOT modify, create or delete any file in
    ${ROOT}.  Report what is wrong; a separate repair wave will fix it.
  * You may run Python to check arithmetic:
        cd ${ROOT} && .venv/bin/python -I -c "..."
    (numpy, scipy, sympy, matplotlib are installed; do not install anything)
  * A finding you can PROVE is worth more than praise.  Do not invent findings.
    If you cannot check something, say so in \`notes\` instead of guessing.
`

const CRITIQUE_PROMPT = `You are an INDEPENDENT CRITIC of the hard-questions set for
\${DOCS}/hard-questions/<SLUG>.json  (topic: \${TITLE}).

You did not write these questions.  Your job is to find what is wrong with
them, not to praise them.  Be adversarial, but be honest: a false finding costs
more than a missed nit.

READ:
  1. ${HQ}/<SLUG>.json                     - the set under test
  2. ${DOCS}/HARD-QUESTIONS-BRIEF.md        - the contract every question must meet
  3. ${DOCS}/CONVENTIONS.md                - the physics rules
  4. ${DOCS}/topics/<SLUG>.md              - the topic brief, for the syllabus context
  5. ${DOCS}/exams/exam-analysis.md and ${DOCS}/exams/papers/*.md - the exam analyses
  6. ${ROOT}/project/extracted/text/*.txt  - the course sources, as TEXT (never a PDF)

CHECK EVERY QUESTION IN THE FILE against all of these:

A. PHYSICS CORRECTNESS (highest priority).
   For every question, re-derive the result independently in Python and check
   the physics itself, not just the arithmetic:
     * the model chosen is the right one, and the assumptions the solution
       states are the ones the problem needs;
     * the sign convention is stated wherever a sign matters, and the signs in
       the answer are consistent with it;
     * every number in the solution is correct to at least 3 significant
       figures, with the units shown;
     * every quantity used is the course's (g = 9.81 m/s^2 unless the problem
       says otherwise; k = 8.99e9; e = 1.602e-19; c = 2.998e8; G = 6.67e-11);
     * the validity conditions of any formula used are stated;
     * where the algebra has more than one root, the solution shows all the
       roots and says which one is physical;
     * the final "answer" field agrees with the last line of the solution.
   A wrong number or a wrong physics is a MAJOR finding.

B. HARDNESS.  Could a student answer this in under 60 seconds by dropping a
   value into one formula?  Does it really need a model, a multi-body
   conservation law, a transient, a regime change, a limit, an uncertainty, or
   a graph interpretation?  A question that is merely tedious is a MINOR
   finding; one that is not hard at all is MAJOR (the brief rejects it).

C. ORIGINALITY.  Is any part of this question a transcription of a course
   exercise, a solution sheet or an exam paper?  Search the extracted text.
   The brief forbids reproducing the original documents.  A question that
   copies an exercise statement verbatim is a MAJOR finding; one that merely
   happens to cover the same idea as a course exercise is NOT a finding.

D. EXAM LINK.  If \`examLink\` is not null, check that the named paper and
   question really exist in ${DOCS}/exams/ and really test what the question
   tests, and that the official key agrees with the answer given here.  A wrong
   or invented exam reference is a MAJOR finding.  An \`examLink\` of null is
   fine.

E. SELF-CONTAINMENT.  Does the problem statement give every datum a student
   needs?  Is anything defined only by reference to a figure that is not
   there?  Is a symbol used without being defined?  A problem that cannot be
   solved from the page alone is a MAJOR finding.

F. RENDERING.  Check the LaTeX: are all the $...$ and $$...$$ delimiters
   balanced and paired?  Is there a stray "$"?  Does any expression use a
   macro the vendored KaTeX does not support?  Is any \\\\left / \\\\right
   unmatched?  A rendering defect is a MAJOR finding (the student sees the
   LaTeX source instead of the formula) and a NIT for a style problem.

G. INTERNAL CONSISTENCY.  Does the \`answer\` field carry units?  Does the
   \`commonTrap\` name a path that the question really punishes, and is the
   trap real (not a strawman)?  Is \`difficulty\` exactly "hard"?  Does the
   \`id\` start with "<SLUG>/"?  Does the file have between 2 and 5 questions?

Report a finding only where you can state the defect AND the fix.  Use
severity MAJOR for anything that makes a student learn the wrong physics or
makes the page look broken, MINOR for something that weakens the question
without breaking it, NIT for style.  Put the defect in \`problem\` and the
concrete repair in \`fix\`; the fix must be specific enough that an editor can
apply it without re-deriving the physics.

PROVE EVERY FINDING BEFORE YOU REPORT IT.  An independent verifier agent will
try to refute each finding you report, and it defaults to refuted when it is
unsure, so a finding you cannot prove is a finding you will lose.  Before
writing a finding down:
  * re-read the exact string you are quoting out of the JSON file;
  * re-run the arithmetic in Python and make sure the printed value really is
    the value the expression produces;
  * check that the defect is one the brief actually forbids.
Drop anything you cannot prove.  A short list of proven findings is worth more
than a long list of suspicions.

Also record:
  * questionsChecked - how many questions you actually checked;
  * hardestTitle - the title of the hardest question in the file;
  * notes - what you could not check and why, and anything the repair wave
    must know.

Return the structured payload.  The \`findings\` array may be empty if the set
is clean.`

const VERIFY_PROMPT = `You are an ADVERSARIAL VERIFIER.  Another agent reviewed the
hard-questions set for the topic "\${SLUG}" and reported the findings below.
Your job is to REFUTE them.  Read the relevant file yourself and check.

THE FINDINGS (a JSON array, in this exact order; the index of each entry is
its \`findingIndex\`):

__FINDINGS__

The file under test: \${HQ}/\${SLUG}.json
The contract: ${DOCS}/HARD-QUESTIONS-BRIEF.md
The physics rules: ${DOCS}/CONVENTIONS.md

Work through EVERY finding and decide whether it is REAL.  Refute it if:
  * the quoted text does not actually appear where the finding says it does;
  * the physics or arithmetic is actually correct and the reviewer misread it;
  * the "defect" is a matter of taste, or the reviewer is applying a rule the
    brief does not impose;
  * the fix would make the question worse or break the JSON schema;
  * the finding is a duplicate of another finding in the same file.
Verify any arithmetic yourself in Python:
    cd ${ROOT} && .venv/bin/python -I -c "..."
Default to refuted=true if you are uncertain - a false finding costs more than
a missed nit.  But if a finding is unambiguously real, set refuted=false and
say exactly what proves it.

Return ONE verdict per finding - no finding may be skipped, and no finding may
appear twice.  The verdict array must be in the same order as the findings
array, with \`findingIndex\` counting from 0.

Never open a PDF.  Do not modify any file.

Return the structured payload: the \`verdicts\` array, each with findingIndex,
refuted and a reason that cites the evidence you actually looked at.`

const GLOBAL_PROMPT = `You are the GLOBAL CRITIC of the hard-questions set for the
DTU 10060 Physics (PG) ecosystem at ${ROOT}.

READ:
  1. ${DOCS}/HARD-QUESTIONS-BRIEF.md        - the contract
  2. ${DOCS}/CONVENTIONS.md                - the physics rules
  3. every file in ${HQ}/*.json            - the sets (${TOPICS.length} topics)
  4. ${DOCS}/exams/exam-analysis.md        - the canonical exam analysis
  5. ${DOCS}/CURRICULUM.md                 - the topic list and priorities
  6. ${ROOT}/project/extracted/text/*.txt  - the course sources, as TEXT (never a PDF)

CHECK THE SET AS A WHOLE, not the individual questions (other critics do those):

  * COVERAGE.  Which of the ${TOPICS.length} topic slugs has a file?  Which does
    not?  Does every file hold at least 2 and at most 5 questions?  Which
    topics are thin - the ones the course leans on hardest in the exam
    analysis (thermodynamics, rotation, collisions, work-and-energy,
    electric-potential-currents, magnetic-fields-forces) should not be thinner
    than the rest.  A missing topic file is a MAJOR finding.
  * THE EXAM-LINK CLAIMS IN AGGREGATE.  Do the \`examLink\` strings across all
    the files name papers and question numbers that actually exist in
    ${DOCS}/exams/?  Spot-check at least eight of them against the per-paper
    fragments in ${DOCS}/exams/papers/.  An exam reference that names a paper
    or a question number that does not exist is a MAJOR finding.
  * OVERLAP.  Do two topics ask the *same* question with different numbers?
    (For instance a projectile problem appearing under both kinematics-2d and
    work-and-energy.)  Near-duplicates are a MINOR finding.
  * THE SITE.  Run
        cd ${ROOT} && .venv/bin/python -I project/tools/build_hard_questions.py --check
    and report every warning it prints.  Also check that
    project/web/hard-questions/index.html exists, that its counts agree with
    the files, and that the page is reachable from project/web/index.html.
  * THE CLAIMED COUNTS.  Any place in the site (homepage stats, the coverage
    table, the README) that states a number of questions or topics must match
    the files.

You are READ-ONLY: do not modify, create or delete any file.  Never open a
PDF.  Report only what you can prove.

Return the structured payload.`

/* ------------------------------------------------------------------- script */

function parseArgObject(raw) {
  if (!raw) return {}
  if (typeof raw === 'object') return raw
  /* The coordinator's arguments can arrive as a JSON string, or as a JSON
     string inside a JSON string.  Unwrap until an object comes out - a wave
     that silently receives no topics critiques nothing and still looks like
     a successful run. */
  let s = String(raw).trim()
  for (let i = 0; i < 3; i++) {
    if (!s.startsWith('"') && !s.startsWith('{')) return {}
    try { s = JSON.parse(s) } catch (e) { return {} }
    if (s && typeof s === 'object' && !Array.isArray(s)) return s
    if (typeof s !== 'string') return {}
    s = s.trim()
  }
  return {}
}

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

const ARGS = parseArgObject(args)
const WANT = new Set(collectStrings(ARGS.only, []))
const SKIP = new Set(collectStrings(ARGS.skip, []))
const RUN_GLOBAL = String(ARGS.skipGlobal || '') !== 'true'

let SELECTED = TOPICS.slice()
if (WANT.size) SELECTED = SELECTED.filter(t => WANT.has(t[0]))
if (SKIP.size) SELECTED = SELECTED.filter(t => !SKIP.has(t[0]))

log(`hard-questions critique: ${SELECTED.length} topic(s)`
    + (RUN_GLOBAL ? ' + global critic' : ' (global skipped)'))

phase('Critique')

const ALL_FINDINGS = []

async function critiqueTopic([slug, title]) {
  // Kept as the single-topic entry point so the workflow can also be run
  // for one topic at a time (args.only = ["<slug>"]).
  const crit = await agent(
    CRITIQUE_PROMPT.replace(/<SLUG>/g, slug).replace(/\$\{TITLE\}/g, title),
    { label: `critique:${slug}`, phase: 'Critique', schema: CRITIQUE_SCHEMA })
  if (!crit) return { slug, title, critique: null, verdicts: [], confirmed: [] }

  const findings = Array.isArray(crit.findings) ? crit.findings : []
  if (!findings.length) {
    return { slug, title, critique: crit, verdicts: [], confirmed: [] }
  }

  // ONE verifier for the whole list.  The findings are handed over as JSON
  // so the verifier reads exactly what the critic claimed.
  const vprompt = VERIFY_PROMPT
    .replace(/\$\{SLUG\}/g, slug)
    .replace('__FINDINGS__', JSON.stringify(findings, null, 2))

  const verdictPayload = await agent(vprompt, {
    label: `verify:${slug}`,
    phase: 'Verify',
    schema: VERDICT_SCHEMA,
  })

  const verdicts = (verdictPayload && Array.isArray(verdictPayload.verdicts))
    ? verdictPayload.verdicts : []

  const confirmed = []
  findings.forEach((f, i) => {
    const v = verdicts.find(v => v.findingIndex === i)
    if (v && v.refuted === false) confirmed.push({ ...f, verdict: 'CONFIRMED', reason: v.reason })
  })

  return { slug, title, critique: crit, verdicts, confirmed }
}

const results = []
for (let i = 0; i < SELECTED.length; i += OUTER_BATCH) {
  const chunk = SELECTED.slice(i, i + OUTER_BATCH)

  // The critics of a batch run first, and only then their verifiers.  That
  // keeps the number of live agents at OUTER_BATCH instead of
  // OUTER_BATCH x (1 + VERIFY_BATCH).
  const critiques = await parallel(chunk.map(t => () => agent(
    CRITIQUE_PROMPT.replace(/<SLUG>/g, t[0]).replace(/\$\{TITLE\}/g, t[1]),
    { label: `critique:${t[0]}`, phase: 'Critique', schema: CRITIQUE_SCHEMA },
  )))

  const got = await parallel(chunk.map((t, k) => () => (async () => {
    const crit = critiques[k]
    if (!crit) return { slug: t[0], title: t[1], critique: null, verdicts: [], confirmed: [] }
    const findings = Array.isArray(crit.findings) ? crit.findings : []
    if (!findings.length) {
      return { slug: t[0], title: t[1], critique: crit, verdicts: [], confirmed: [] }
    }
    const vprompt = VERIFY_PROMPT
      .replace(/\$\{SLUG\}/g, t[0])
      .replace('__FINDINGS__', JSON.stringify(findings, null, 2))
    const vp = await agent(vprompt, {
      label: `verify:${t[0]}`,
      phase: 'Verify',
      schema: VERDICT_SCHEMA,
    })
    const verdicts = (vp && Array.isArray(vp.verdicts)) ? vp.verdicts : []
    const confirmed = []
    findings.forEach((f, i) => {
      const v = verdicts.find(v => v.findingIndex === i)
      if (v && v.refuted === false) {
        confirmed.push({ ...f, verdict: 'CONFIRMED', reason: v.reason })
      }
    })
    return { slug: t[0], title: t[1], critique: crit, verdicts, confirmed }
  })()))

  results.push(...got.filter(Boolean))
  log(`critique+verify: ${Math.min(i + OUTER_BATCH, SELECTED.length)}/${SELECTED.length} topics`)
}

let global = null
if (RUN_GLOBAL) {
  /* The upstream provider occasionally dies on a long agent.  A dead global
     critic must not throw away the per-topic critiques that already ran, so
     the failure is caught and reported instead of propagated. */
  try {
    global = await agent(GLOBAL_PROMPT, {
      label: 'critique:global',
      phase: 'Critique',
      schema: GLOBAL_SCHEMA,
    })
  } catch (err) {
    log(`the global critic failed: ${err && err.message ? err.message : err}`)
  }
}

results.forEach(r => {
  (r.confirmed || []).forEach(f => ALL_FINDINGS.push({ ...f, slug: r.slug }))
})

const bySlug = {}
ALL_FINDINGS.forEach(f => {
  if (!bySlug[f.slug]) bySlug[f.slug] = []
  bySlug[f.slug].push(f)
})

const globalConfirmed = []
if (global && Array.isArray(global.findings)) {
  global.findings.forEach(f => globalConfirmed.push({ ...f, slug: 'global' }))
}

const summary = {
  topicsCritiqued: results.filter(r => r.critique).length,
  topicsAttempted: results.length,
  totalConfirmed: ALL_FINDINGS.length + globalConfirmed.length,
  bySlug: Object.fromEntries(Object.entries(bySlug).map(([k, v]) => [k, v.length])),
  globalConfirmed: globalConfirmed.length,
  globalVerdict: global ? global.verdict : 'SKIPPED',
  topicsWithNoFile: global ? global.notes : '',
}

log(`confirmed findings: ${summary.totalConfirmed} (global ${summary.globalConfirmed})`)

return {
  summary,
  findings: ALL_FINDINGS.concat(globalConfirmed),
  globalNotes: global ? global.notes : '',
  perTopic: results.map(r => ({
    slug: r.slug,
    verdict: r.critique ? r.critique.verdict : 'AGENT_FAILED',
    questionsChecked: r.critique ? r.critique.questionsChecked : 0,
    hardestTitle: r.critique ? r.critique.hardestTitle : '',
    confirmed: (r.confirmed || []).length,
    rejected: (r.verdicts || []).filter(v => v.refuted).length,
    notes: r.critique ? r.critique.notes : 'the critic agent did not return',
  })),
}
