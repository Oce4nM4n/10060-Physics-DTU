export const meta = {
  name: 'physics-vision-transcribe-b',
  description: 'Transcribe the remaining handwritten weekly-problem-set pages (image-only scans) into readable LaTeX markdown, two pages per agent',
  phases: [
    { title: 'Transcribe', detail: 'read each scanned page as an image and write a faithful markdown transcript' },
  ],
}

const ROOT = process.env.PHYSICS_ROOT || process.cwd()
const OUT = `${ROOT}/project/extracted/text/opgave-transcripts`
const JPG = '/tmp/physdisc/jpg'

// Already transcribed by the earlier run - do not repeat.
const DONE = new Set([
  '20260902__Opgaver_fra_forelsningen-1',
  '20260902__Opgaver_fra_forelsningen-2',
  '20260916__Opgaver_fra_forelsningen-1',
  '20261021__Opgaver_fra_forelsningen-3',
  '20261021__Opgaver_fra_forelsningen-4',
  '20261104__Opgaver_fra_forelsningen-2',
])

const ALL = [
  '20260902__Opgaver_fra_forelsningen-1',
  '20260902__Opgaver_fra_forelsningen-2',
  '20260909__Opgaver_fra_forelsningen-1',
  '20260909__Opgaver_fra_forelsningen-2',
  '20260909__Opgaver_fra_forelsningen-3',
  '20260916__Opgaver_fra_forelsningen-1',
  '20260916__Opgaver_fra_forelsningen-2',
  '20260923__Opgaver_fra_forelsningen-1',
  '20260923__Opgaver_fra_forelsningen-2',
  '20260930__Opgaver_fra_forelsningen-3',
  '20261007__Opgaver_fra_forelsningen-1',
  '20261007__Opgaver_fra_forelsningen-2',
  '20261007__Opgaver_fra_forelsningen-3',
  '20261021__Opgaver_fra_forelsningen-1',
  '20261021__Opgaver_fra_forelsningen-2',
  '20261021__Opgaver_fra_forelsningen-3',
  '20261021__Opgaver_fra_forelsningen-4',
  '20261028__Opgaver_fra_forelsningen-1',
  '20261028__Opgaver_fra_forelsningen-2',
  '20261104__Opgaver_fra_forelsningen-1',
  '20261104__Opgaver_fra_forelsningen-2',
  '20261111__Opgaver_fra_forelsningen-1',
  '20261111__Opgaver_fra_forelsningen-2',
  '20261111__Opgaver_fra_forelsningen-3',
  '20261118__Opgaver_fra_forelsningen-1',
  '20261118__Opgaver_fra_forelsningen-2',
  '20261118__Opgaver_fra_forelsningen-3',
  '20261126__Opgaver_fra_forelsningen-1',
  '20261126__Opgaver_fra_forelsningen-2',
  '20261202__Opgaver_fra_forelsningen-1',
  '20261202__Opgaver_fra_forelsningen-2',
  '20261202__Opgaver_fra_forelsningen-3',
  '20261202__Opgaver_fra_forelsningen-4',
]

const PAGES = ALL.filter(p => !DONE.has(p))

// Two pages per agent. The upstream provider rejects a request that carries more
// than eight images, and images stay in the conversation context for the rest of
// the agent's session - so a small chunk is the only reliable size.
const CHUNKS = []
for (let i = 0; i < PAGES.length; i += 2) CHUNKS.push(PAGES.slice(i, i + 2))

const SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['files', 'problemsFound', 'topics', 'issues'],
  properties: {
    files: { type: 'array', items: { type: 'string' } },
    problemsFound: { type: 'number' },
    topics: { type: 'array', items: { type: 'string' } },
    issues: { type: 'array', items: { type: 'string' } },
  },
}

phase('Transcribe')

const results = await parallel(CHUNKS.map((chunk, ci) => () => agent(
`You are transcribing handwritten physics exercise sheets from the DTU 10060 Physics (PG) course.

The pages you must transcribe are IMAGE FILES (scans of handwritten lecture exercises with
worked solutions). They have NO text layer, so you must LOOK at each image.

CRITICAL OPERATING RULES (the upstream API hard-fails above eight images per request,
and every image you read stays in your context for the rest of the session):
  - Read each image EXACTLY ONCE. Never re-read an image, never crop or zoom it by
    reading it again, never read a file that is not on your list.
  - Read one image, immediately write its transcript, then move to the next image.
  - Do not use Bash, do not run pdftotext, do not open any PDF. The Read tool on the
    .jpg path is the only way to see the page.
  - Do not read any other file at all. Everything you need is on the images.

YOUR FILES (read each one with the Read tool, one at a time):
${chunk.map(f => `  ${JPG}/${f}.jpg`).join('\n')}

For EACH image:
1. Use the Read tool on the absolute path above. The Read tool renders the image
   visually - you will see the handwriting.
2. Transcribe FAITHFULLY into markdown. Do NOT solve, do NOT correct, do NOT invent.
3. Write the transcript to the matching .md path:
${chunk.map(f => `     ${OUT}/${f}.md`).join('\n')}
   The directory already exists. Use the Write tool.

TRANSCRIPT FORMAT - for each problem on the page:

### Problem <n>  (<short topic label>)
**<problem statement, transcribed>**

- Given: <values with units, as written>
- Find: <what is asked>

**Solution (as written on the sheet):**
<the handwritten working, converted to LaTeX display math>

$$<final boxed answer with units>$$

Where a figure carries the meaning (charge arrangements, field lines, circuit layouts,
sketches of geometry), you MUST describe it in words in a line starting
"*Figure:* ...". Never fabricate a diagram. If the handwriting is genuinely illegible,
write "[illegible]" rather than guessing.

Rules:
- Transcribe the DANISH or ENGLISH wording that is on the sheet; do not translate into
  your own phrasing beyond making the structure readable.
- Keep all numerical values exactly as written, including units and decimal commas
  (Danish style) - but normalise a decimal comma to a decimal point inside LaTeX numbers
  so the maths is unambiguous.
- LaTeX delimiters: use $...$ inline and $$...$$ on its own line for display.
- If a page contains several problems, give each its own "### Problem <n>" heading.
- If a page is a continuation of the previous page, say so at the top.
- If a page is blank or contains only a title, transcribe just the title.

When you have written all your files, call the StructuredOutput tool with:
files = the absolute paths you wrote, problemsFound = total number of "### Problem"
headings you wrote, topics = a list of the distinct physics topics you saw
(e.g. "electric field", "Coulomb's law", "energy conservation", "torque"), issues = any
legibility problems or anything you were unsure about.

Note: these pages are the WEEKLY tutorial problem sets of the autumn 2026 course, so the
topics will mostly be thermodynamics, gravitation and electromagnetism.`,
  { label: `vision:${ci + 1}`, phase: 'Transcribe', schema: SCHEMA, effort: 'high' }
)))

const ok = results.filter(Boolean)
log(`transcribed ${ok.length}/${CHUNKS.length} chunks; ${ok.reduce((n, r) => n + (r.problemsFound || 0), 0)} problems found`)

return {
  chunks: ok.length,
  chunksTotal: CHUNKS.length,
  problems: ok.reduce((n, r) => n + (r.problemsFound || 0), 0),
  topics: [...new Set(ok.flatMap(r => r.topics || []))],
  issues: ok.flatMap(r => r.issues || []),
  files: ok.flatMap(r => r.files || []),
}
