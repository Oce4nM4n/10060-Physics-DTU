export const meta = {
  name: 'physics-hard-questions-repair',
  description: 'Repair wave: one agent per topic applies the confirmed critique findings to the hard-questions JSON, then a global agent re-checks the whole set',
  phases: [
    { title: 'Repair', detail: 'one repair agent per topic, three topics at a time' },
    { title: 'Re-check', detail: 'one global agent re-reads the repaired set and the site' },
  ],
}

const ROOT = process.env.PHYSICS_ROOT || process.cwd()
const DOCS = `${ROOT}/project/docs`
const HQ = `${DOCS}/hard-questions`
const BRIEFS = `${DOCS}/verify/hard-questions`

/* How many agents may run at the same time.  The upstream provider that
   serves this workflow has repeatedly died when more than three ran
   concurrently, so the batches are deliberately small.  The coordinator can
   lower it with args.batch when another wave is running at the same time:
   the user's cap is five subagents in parallel across EVERY mechanism, so
   a critique wave that is already using three leaves room for two. */
const BATCH_DEFAULT = 3

const REPORT_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['slug', 'briefRead', 'findingsFixed', 'findingsRejected', 'questionsChanged', 'checksRun', 'notes'],
  properties: {
    slug: { type: 'string' },
    briefRead: { type: 'boolean' },
    findingsFixed: { type: 'number' },
    findingsRejected: { type: 'number' },
    questionsChanged: { type: 'number' },
    checksRun: { type: 'array', items: { type: 'string' } },
    notes: { type: 'string' },
  },
}

const GLOBAL_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['scope', 'topicsWithFile', 'totalQuestions', 'problems', 'verdict', 'notes'],
  properties: {
    scope: { type: 'string' },
    topicsWithFile: { type: 'number' },
    totalQuestions: { type: 'number' },
    problems: { type: 'array', items: { type: 'string' } },
    verdict: { type: 'string', enum: ['PASS', 'PASS_WITH_MINOR', 'FAIL'] },
    notes: { type: 'string' },
  },
}

const REPAIR_PROMPT = `You are REPAIRING the hard-questions set for one topic of the
DTU 10060 Physics (PG) ecosystem at ${ROOT}.

THE REPAIR BRIEF (the confirmed findings, with the fix for each):
  ${BRIEFS}/\${SLUG}.md
THE FILE YOU REPAIR (and the ONLY file you may write):
  ${HQ}/\${SLUG}.json
THE CONTRACT every question must meet:
  ${DOCS}/HARD-QUESTIONS-BRIEF.md
THE PHYSICS RULES (non-negotiable):
  ${DOCS}/CONVENTIONS.md

READ THE BRIEF FIRST.  It lists only findings that survived an adversarial
verification pass - a second agent tried to refute each one and could not.
For every finding in the brief:

  1. open the question the finding names and check the defect is really
     there.  If, after reading the question carefully, the defect is NOT
     present, do not "fix" it: count it in findingsRejected and say why in
     \`notes\`.  A finding that was refuted twice is still refuted.
  2. if it is there, repair it.  Fix the PHYSICS and the ARITHMETIC first.
     Re-derive every number you touch, in Python:
         cd ${ROOT} && .venv/bin/python -I -c "..."
     (numpy, scipy and sympy are installed; do not install anything)
  3. keep the question hard.  A repair must not turn a hard question into an
     easy one.  If the fix you are given would make the question trivial,
     repair it differently and say so.
  4. keep the schema exactly as it is: the same nine keys, the same order of
     meaning, \`difficulty\` exactly "hard", the \`id\` still starting with
     "\${SLUG}/".
  5. keep the LaTeX balanced: every $...$ and $$...$$ pair matched, every
     \\left with a \\right.  A student must never see raw LaTeX source.

YOU OWN EXACTLY ONE FILE: ${HQ}/\${SLUG}.json
Do not edit the topic page, a notebook, a tool, another topic's JSON, the
repair brief or anything in ${ROOT}/project/web.  Other agents own those.

NEVER open a PDF.  Do not call Read on any .pdf file.

WHEN YOU ARE DONE, run these two checks and make sure they are clean for
YOUR file:

  .venv/bin/python -I -c "
import json
p='${HQ}/\${SLUG}.json'
d=json.load(open(p,encoding='utf-8'))
assert d['topic']=='\${SLUG}'
q=d['questions']
assert 2<=len(q)<=5, len(q)
for x in q:
    for k in ('id','title','difficulty','concepts','problem','solution','answer','commonTrap'):
        assert k in x and x[k] not in ('',[],None), (x.get('id'),k)
    assert x['difficulty']=='hard'
print('OK', len(q), 'questions')
"

  .venv/bin/python -I project/tools/build_hard_questions.py --check

The second command prints a warning if any question has an unmatched "$".
Fix any warning that names your file.  Do NOT run the full build - the
coordinator does that once every topic is repaired.

Report: how many findings you fixed, how many you rejected and why, how
many questions you changed, which checks you ran, and anything the
coordinator must know.  Return the structured payload.`

const RECHECK_PROMPT = `You are the FINAL CHECKER of the hard-questions set for the
DTU 10060 Physics (PG) ecosystem at ${ROOT}, after a repair wave.

READ:
  1. ${DOCS}/HARD-QUESTIONS-BRIEF.md        - the contract
  2. ${DOCS}/CONVENTIONS.md                - the physics rules
  3. every file in ${HQ}/*.json            - the repaired sets
  4. ${DOCS}/verify/hard-questions/*.md    - the briefs that were worked through
  5. ${ROOT}/project/extracted/text/*.txt  - the course sources, as TEXT (never a PDF)

CHECK THE WHOLE SET:
  * does every topic have a file, with 2 to 5 questions, and is every
    question's \`id\` prefixed with its own slug?
  * are the questions still HARD after the repair?  A repair that quietly
    turned a two-idea question into a one-formula substitution is a problem.
  * do the \`answer\` fields still agree with the last line of their
    \`solution\`?
  * does any question still show a defect that the repair wave left behind,
    that a repair brief named but was not actually applied?
  * run
        cd ${ROOT} && .venv/bin/python -I project/tools/build_hard_questions.py --check
    and report every warning it prints.
  * does the site still agree with the files?  Run
        cd ${ROOT} && .venv/bin/python -I project/tools/build_hard_questions.py
    ONLY if nothing else writes at the same time, and report the counts it
    prints.

You are READ-ONLY apart from that one build.  Never open a PDF.  Report only
what you can prove.  Return the structured payload.`

/* ------------------------------------------------------------------- script */

function parseArgObject(raw) {
  if (!raw) return {}
  if (typeof raw === 'object') return raw
  /* The coordinator's arguments can arrive as a JSON string, or as a JSON
     string inside a JSON string.  Unwrap until an object comes out - a wave
     that silently receives no topics runs its global check and nothing
     else, which looks like a successful run and repairs nothing. */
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

/* Flatten the slug list.  The coordinator may pass a plain array, an array
   of arrays, or one comma-separated string; all three mean the same thing
   here, and all three have to name the same topics. */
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
const WANT = collectStrings(ARGS.slugs, [])
const BATCH = Math.max(1, parseInt(String(ARGS.batch || BATCH_DEFAULT), 10) || BATCH_DEFAULT)

/* The global re-check judges the WHOLE set.  When the repairs are only
   partly done - because a critique wave is still running and more topics
   will be repaired after this one - that judgement would be about an
   intermediate state and would be misleading.  The coordinator can therefore
   switch it off and run the final check once, at the end, over everything. */
const RUN_GLOBAL = String(ARGS.skipGlobal || '') !== 'true'

/* If the coordinator named topics and none of them survived the parsing,
   that is a bug in the hand-over, not a request to skip the repairs: a wave
   that repairs nothing still looks like a successful run. */
if (ARGS.slugs != null && !WANT.length) {
  throw new Error('args.slugs was given but no topic could be read out of it: '
                  + JSON.stringify(ARGS.slugs))
}

/* A workflow script has no filesystem access, so the coordinator cannot ask
   "which topics have a brief?" from here.  The slugs are therefore passed in
   through args.slugs; with none, only the global re-check runs. */
if (!WANT.length) {
  log('no topics named in args.slugs: only the global re-check will run')
} else {
  log(`hard-questions repair: ${WANT.length} topic(s) named`)
}

phase('Repair')

async function repairTopic(slug) {
  const prompt = REPAIR_PROMPT.replace(/\$\{SLUG\}/g, slug)
  const report = await agent(prompt, {
    label: `repair:${slug}`,
    phase: 'Repair',
    schema: REPORT_SCHEMA,
  })
  return { slug, report }
}

const results = []
for (let i = 0; i < WANT.length; i += BATCH) {
  const chunk = WANT.slice(i, i + BATCH)
  const got = await parallel(chunk.map(slug => () => repairTopic(slug)))
  results.push(...got.filter(Boolean))
  log(`repair: ${Math.min(i + BATCH, WANT.length)}/${WANT.length} topics`)
}

phase('Re-check')

/* A dead re-check agent must not throw away the repairs that already ran, so
   the failure is caught and reported instead of propagated. */
let global = null
if (RUN_GLOBAL) {
  try {
    global = await agent(RECHECK_PROMPT, {
      label: 'recheck:global',
      phase: 'Re-check',
      schema: GLOBAL_SCHEMA,
    })
  } catch (err) {
    log(`the global re-check failed: ${err && err.message ? err.message : err}`)
  }
} else {
  log('the global re-check was switched off; the coordinator runs it once, '
      + 'over the whole set, when every topic has been repaired')
}

const summary = {
  topicsRepaired: results.filter(r => r.report).length,
  findingsFixed: results.reduce((n, r) => n + (r.report ? r.report.findingsFixed : 0), 0),
  findingsRejected: results.reduce((n, r) => n + (r.report ? r.report.findingsRejected : 0), 0),
  questionsChanged: results.reduce((n, r) => n + (r.report ? r.report.questionsChanged : 0), 0),
  globalVerdict: global ? global.verdict : 'SKIPPED',
  globalProblems: global ? global.problems.length : 0,
}

log(`findings fixed: ${summary.findingsFixed}, rejected: ${summary.findingsRejected}`)

return {
  summary,
  perTopic: results.map(r => ({
    slug: r.slug,
    findingsFixed: r.report ? r.report.findingsFixed : 0,
    findingsRejected: r.report ? r.report.findingsRejected : 0,
    questionsChanged: r.report ? r.report.questionsChanged : 0,
    notes: r.report ? r.report.notes : 'the repair agent did not return',
  })),
  global: global || null,
}
