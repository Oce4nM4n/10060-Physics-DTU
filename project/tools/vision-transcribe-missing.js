export const meta = {
  name: 'physics-vision-transcribe-gap',
  description: 'Transcribe the two weekly-problem-set pages that were left out of the main transcription run',
  phases: [{ title: 'Transcribe', detail: 'two pages, one agent' }],
}

const ROOT = process.env.PHYSICS_ROOT || process.cwd()
const OUT = `${ROOT}/project/extracted/text/opgave-transcripts`
const JPG = '/tmp/physdisc/jpg'
const PAGES = [
  '20260930__Opgaver_fra_forelsningen-1',
  '20260930__Opgaver_fra_forelsningen-2',
]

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

const r = await agent(`You are transcribing handwritten physics exercise sheets from the
DTU 10060 Physics (PG) course.

The pages you must transcribe are IMAGE FILES (scans of handwritten lecture exercises with
worked solutions). They have NO text layer, so you must LOOK at each image.

CRITICAL OPERATING RULES (the upstream API hard-fails above eight images per request, and
every image you read stays in your context for the rest of the session):
  - Read each image EXACTLY ONCE. Never re-read an image, never crop or zoom it by
    reading it again, never read a file that is not on your list.
  - Read one image, immediately write its transcript, then move to the next image.
  - Do not use Bash, do not run pdftotext, do not open any PDF. The Read tool on the
    .jpg path is the only way to see the page.
  - Do not read any other file at all. Everything you need is on the images.

YOUR FILES (read each one with the Read tool, one at a time):
${PAGES.map(f => `  ${JPG}/${f}.jpg`).join('\n')}

For EACH image:
1. Use the Read tool on the absolute path above.
2. Transcribe FAITHFULLY into markdown. Do NOT solve, do NOT correct, do NOT invent.
3. Write the transcript to the matching .md path:
${PAGES.map(f => `     ${OUT}/${f}.md`).join('\n')}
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
  (Danish style) - but normalise a decimal comma to a decimal point inside LaTeX numbers.
- LaTeX delimiters: use $...$ inline and $$...$$ on its own line for display.
- If a page contains several problems, give each its own "### Problem <n>" heading.
- If a page is a continuation of the previous page, say so at the top.
- If a page is blank or contains only a title, transcribe just the title.

When you have written all your files, call the StructuredOutput tool with:
files = the absolute paths you wrote, problemsFound = total number of "### Problem"
headings you wrote, topics = a list of the distinct physics topics you saw, issues = any
legibility problems or anything you were unsure about.

Note: these pages are from the weekly tutorial problem sets of the autumn 2026 course
(2026-09-30, a thermodynamics lecture week), so the topics will mostly be thermodynamics
and the kinetic theory of gases.`,
  { label: 'vision:gap', phase: 'Transcribe', schema: SCHEMA, effort: 'high' })

return r || { error: 'agent returned nothing' }
