export const meta = {
  name: 'physics-hard-questions-adjudication',
  description: 'Adjudicate the findings whose verifier verdict contradicts its own reason: one agent per topic decides them on the evidence',
  phases: [
    { title: 'Adjudicate', detail: 'one agent per topic, one verdict per contested finding' },
  ],
}

const ROOT = process.env.PHYSICS_ROOT || process.cwd()
const DOCS = `${ROOT}/project/docs`
const HQ = `${DOCS}/hard-questions`

/* A verifier once wrote a reason that refuted a finding while its structured
   verdict said the finding survives.  The collector cannot decide which of
   the two is right, so it quarantines the finding and this wave settles it:
   a FRESH agent reads the file, reads both the original finding and the
   contested reason, and returns one unambiguous verdict per finding.

   The agent is told to believe neither side.  It is asked what the file
   actually says. */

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

const ADJUDICATE_PROMPT = `You are an ADJUDICATOR for the hard-questions set of the
DTU 10060 Physics (PG) ecosystem at ${ROOT}.

One topic has findings that NOBODY HAS DECIDED yet.  A critic reported them,
and then one of two things happened:

  * CONTESTED - an adversarial verifier reported a verdict whose own reason
    contradicts its own boolean (the reason refutes the finding while the
    boolean says it survives, or the other way round).  The two cannot both
    be right, so the finding is neither confirmed nor refuted.
  * UNVERIFIED - the verifier never reported a verdict for that finding at
    all (the agent died, or the wave never spawned one).  A finding with no
    verdict is NOT a confirmed finding and it is NOT a refuted one.

Either way the finding is undecided, and it must not be repaired until
somebody decides it.  That somebody is you.

YOUR JOB: decide each finding on the evidence, by reading the file
yourself.  Do not assume the critic is right.  Do not assume the verifier is
right.  Go and look.

THE FILE UNDER TEST:
  ${HQ}/\${SLUG}.json
THE CONTRACT every question must meet:
  ${DOCS}/HARD-QUESTIONS-BRIEF.md
THE PHYSICS RULES (non-negotiable):
  ${DOCS}/CONVENTIONS.md

THE UNDECIDED FINDINGS (JSON; the index of each entry is its findingIndex):
__FINDINGS__

For each finding, answer ONE question: **is the defect real?**

  * If the quoted text does not appear where the finding says, the finding is
    REFUTED.
  * If the physics or arithmetic is actually correct and the reviewer
    misread it, the finding is REFUTED.
  * If the "defect" is a matter of taste, or a rule the brief does not
    impose, the finding is REFUTED.
  * If the finding is real - a wrong number, a wrong physics claim, a
    contradiction inside the question, a missing datum the student NEEDS,
    a contract breach - the finding is CONFIRMED.

Check every number yourself in Python:
    cd ${ROOT} && .venv/bin/python -I -c "..."
(numpy, scipy and sympy are installed; install nothing.)

"Missing datum the student NEEDS" is the test for a data-completeness
finding: if no part of the question needs the datum, and nothing the
question states is contradicted by its absence, the finding is REFUTED.

Return ONE verdict per finding - no finding may be skipped, and no finding
may appear twice.  The verdicts array must be in the same order as the
findings array, with findingIndex counting from 0.

THE REASON MUST CITE THE FINDING'S OWN WORDS.  The collector that reads
your verdicts does NOT trust the findingIndex - a later critique of the
same topic can insert a finding in front of this one, and the index you were
handed then points at a different finding.  It matches your verdict to the
finding by TEXT.  So every reason must quote the finding's own quoted
snippet verbatim (the text in its \`location\` field), and then say what the
file actually says about it.  A verdict whose reason matches no finding
clearly enough settles nothing, and the finding stays undecided.

WRITE NO FILE.  Never open a PDF.  Do not modify anything.

Return the structured payload: the \`verdicts\` array, each with findingIndex,
refuted and a reason that cites what you actually read in the file.`

/* ------------------------------------------------------------------- script */

function parseArgObject(raw) {
  if (!raw) return {}
  if (typeof raw === 'object') return raw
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

/* The coordinator passes the contested findings grouped by topic:
     args.topics = [ { slug: "...", findings: [ {findingIndex, severity,
                   category, questionId, location, problem, fix,
                   contestedReason} ] } ]
   A flat list of {slug, ...} entries is accepted too and grouped here.

   The harness may deliver the arguments wrapped: a JSON array arrives as
   {"item": [...]}, and a one-element array arrives as {"item": {...}}.  A
   script that only accepts a plain array therefore sees nothing and throws
   - which is the safe failure, but it wastes a run.  The unwrapping below
   accepts every shape the argument can arrive in. */
function unwrap(v) {
  if (v == null) return []
  if (Array.isArray(v)) return v.flatMap(unwrap)
  if (typeof v === 'object') {
    if (Object.prototype.hasOwnProperty.call(v, 'item')) return unwrap(v.item)
    return [v]
  }
  return []
}

function groupTopics(raw) {
  const obj = parseArgObject(raw)
  const list = unwrap(obj.topics)
  const bySlug = new Map()
  for (const item of list) {
    if (!item || typeof item !== 'object') continue
    const slug = String(item.slug || '').trim()
    if (!slug) continue
    let findings = unwrap(item.findings)
    if (!findings.length) findings = [item]
    findings = findings
      .filter(f => f && typeof f === 'object')
      .map(f => ({ ...f, findingIndex: parseInt(String(f.findingIndex), 10) }))
      .filter(f => Number.isFinite(f.findingIndex))
    if (!findings.length) continue
    if (!bySlug.has(slug)) bySlug.set(slug, [])
    bySlug.get(slug).push(...findings)
  }
  return [...bySlug.entries()].map(([slug, findings]) => ({ slug, findings }))
}

const TOPICS = groupTopics(args)

if (!TOPICS.length) {
  throw new Error('args.topics named no topic: nothing to adjudicate. '
                  + 'The coordinator must pass the contested findings.')
}

log(`hard-questions adjudication: ${TOPICS.length} topic(s), `
    + `${TOPICS.reduce((n, t) => n + t.findings.length, 0)} contested finding(s)`)

phase('Adjudicate')

const results = []
for (const { slug, findings } of TOPICS) {
  const prompt = ADJUDICATE_PROMPT
    .replace(/\$\{SLUG\}/g, slug)
    .replace('__FINDINGS__', JSON.stringify(findings, null, 2))
  const report = await agent(prompt, {
    label: `adjudicate:${slug}`,
    phase: 'Adjudicate',
    schema: VERDICT_SCHEMA,
  })
  results.push({ slug, findings, report })
}

const summary = {
  topicsAdjudicated: results.filter(r => r.report).length,
  contested: results.reduce((n, r) => n + r.findings.length, 0),
  confirmed: results.reduce(
    (n, r) => n + ((r.report && Array.isArray(r.report.verdicts))
      ? r.report.verdicts.filter(v => v.refuted === false).length : 0), 0),
  refuted: results.reduce(
    (n, r) => n + ((r.report && Array.isArray(r.report.verdicts))
      ? r.report.verdicts.filter(v => v.refuted === true).length : 0), 0),
}

log(`contested: ${summary.contested}, confirmed: ${summary.confirmed}, `
    + `refuted: ${summary.refuted}`)

return {
  summary,
  perTopic: results.map(r => ({
    slug: r.slug,
    verdict: r.report || null,
  })),
}
