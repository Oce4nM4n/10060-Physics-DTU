export const meta = {
  name: 'physics-exam-synthesis',
  description: 'Synthesise the per-paper exam analyses into one cross-paper examination reference document',
  phases: [{ title: 'Synthesis', detail: 'one analyst merges the 13 per-paper fragments' }],
}

const ROOT = process.env.PHYSICS_ROOT || process.cwd()
const EXDIR = `${ROOT}/project/docs/exams`
const PAPERS = `${EXDIR}/papers`
const OUTFILE = `${EXDIR}/exam-analysis.md`

phase('Synthesis')

const SYNTH_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['file', 'bytes', 'sections', 'papersCovered', 'questionTotal', 'topicCoverage',
             'topTraps', 'gaps', 'issues'],
  properties: {
    file: { type: 'string' },
    bytes: { type: 'number' },
    sections: { type: 'array', items: { type: 'string' } },
    papersCovered: { type: 'array', items: { type: 'string' } },
    questionTotal: { type: 'number' },
    topicCoverage: { type: 'array', items: { type: 'string' } },
    topTraps: { type: 'array', items: { type: 'string' } },
    gaps: { type: 'array', items: { type: 'string' } },
    issues: { type: 'array', items: { type: 'string' } },
  },
}

const synthesis = await agent(
`You are the lead exam analyst for the DTU 10060 Physics (PG) learning ecosystem at ${ROOT}.

YOUR TASK: synthesise every per-paper analysis into ONE examination reference document.

FILE YOU OWN (create it, and ONLY it):
  ${OUTFILE}

READ FIRST, IN THIS ORDER:
  1. ${EXDIR}/exams-2024-2025.md  - an existing careful analysis of the Summer 2024 and
     Summer 2025 papers. It establishes the fraction-decoding rule and a house style.
     Reuse the style, keep its content, and make sure the numbers in your synthesis
     agree with it (if they disagree, resolve it and note the resolution).
  2. ${ROOT}/project/docs/CURRICULUM.md  - the 21 topics, their slugs, priorities and blocks.
  3. ALL the per-paper fragments in ${PAPERS}/ (one .md per source, 13 of them).
     These contain the question-by-question tables you must draw on. Each is 25-40 KB,
     so READ ONE AT A TIME - never cat the whole directory at once:
         cd ${ROOT} && ls project/docs/exams/papers
         cd ${ROOT} && grep -n '^#' project/docs/exams/papers/<file>.md
         cd ${ROOT} && sed -n '/^## /,/^## /p' project/docs/exams/papers/<file>.md | head -80
  4. ${ROOT}/project/docs/CONVENTIONS.md - the shared contract (obey the physics-accuracy and
     no-invented-statistics rules).

THE DOCUMENT MUST HAVE THESE SECTIONS:

# Examination Analysis — DTU 10060 Physics (PG)

## 1. Scope and method
Which sources were analysed, how the questions were read and decoded, the decoding rule,
what could not be inspected, and the explicit statement that every count below is derived
from text actually read (no statistics were invented).

## 2. Exam format
What the papers and the exam-prep lecture say about: duration, question count, multiple-choice
structure, option counts, multiple-correct questions, permitted aids, and whether the exam
covers BOTH semesters. Quote the course overview where it states the format. If sources
disagree, say so - do not pick one silently.

## 3. Master paper inventory
| Source | Date | Language | Questions | Physics questions | Answer key | Coverage |
One row per analysed source, including the training sets, the combined handout and the quiz
index. Mark clearly which are past papers and which are training material.

## 4. Topic coverage across all papers
| Topic slug | Title | Priority | Papers appearing in | Total questions | Representative questions |
Counts must be sums of the per-paper tables - show the arithmetic. Use "not found in the
examined papers" for topics with no count, never 0-as-a-statistic without the note.

## 5. Recurring question types
For each recurring type: how it is phrased, the physics it tests, the standard trap, and
which papers show it. This is the section students revise from.

## 6. The traps that cost marks
A numbered list, each with: the wrong belief, why it is wrong, the correct reasoning, and
the specific exam question where it is caught (paper + question number).

## 7. Answers and solution keys - where to find them
Which papers have an official key, which do not, and what a student should do when no key
exists (derive it, then verify by dimensional analysis and a limiting case).

## 8. Cross-reference to the topic websites
For each of the 21 topics: which exam questions it should be revised against, and a
recommendation (revise-first / standard / light) justified by the actual counts.

## 9. The course quizzes
The nine quizzes in order, what each covers, which topic website and notebook each belongs
with, and how the quiz list maps onto the curriculum blocks.

## 10. Glossary and exam vocabulary
The terms from ordliste_fysik that a student must be able to define, with English terms and
the topic each belongs to.

## 11. Gaps, limitations and open questions
Everything that could not be inspected or could not be decoded, every place where a paper
lacks a key, and any disagreement between sources. Be specific and honest.

LENGTH: 400-900 lines of dense, specific, correct content. Every count traceable to the
per-paper fragments. Write ORIGINAL prose - never reproduce a copyrighted paper or solution
document verbatim; summarise questions in your own words and cite the paper by name and
question number. NEVER invent an exam statistic.

Write the file INCREMENTALLY: create it with sections 1-3 first, then append 4-6, then 7-9,
then 10-11, so that a partial file is always usable. Use the Write tool for the first chunk
and Edit/append for the rest.

When done, call the StructuredOutput tool with a report describing what you wrote.

Then STOP.`,
  { label: 'exam:synthesis', phase: 'Synthesis', schema: SYNTH_SCHEMA, effort: 'max' })

return {
  file: OUTFILE,
  synthesis,
}
