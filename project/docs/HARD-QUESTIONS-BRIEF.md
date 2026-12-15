# HARD-QUESTIONS BRIEF — the shared contract for every question-generation agent

**Read this file first, in full, before writing anything.** It is the same
brief for all 21 topics; only the topic changes.

---

## 1. What you are producing

For **one** topic, you write **2 to 5 genuinely hard self-test questions** with
complete worked solutions. The questions are meant to test a student who has
worked through the whole topic page and wants to find out whether they really
have it.

You write **exactly one file**:

```
project/docs/hard-questions/<slug>.json
```

where `<slug>` is the topic slug you were given. **You own that file and no
other file in the repository.** Do not edit topic pages, notebooks, briefs,
tools, or any other JSON in that directory. Another agent owns each of the
other topics' files, and the coordinator owns everything else.

If the directory does not exist yet, create it.

---

## 2. Ground rules that are not negotiable

These come from `project/docs/CONVENTIONS.md`. Read that file as well — it is
short and it is the authority.

1. **Never open a PDF.** Do not call `Read` on any file ending in `.pdf`, and do
   not run `pdftotext`. The course material has already been extracted to
   plain text in `project/extracted/text/*.txt`. That directory is your only
   window onto the slides, the notes, the past papers, the exercise sheets and
   the official solutions.
2. **Write original prose.** Do not reproduce a past exam paper, an exercise
   sheet or a solution sheet. The problems you write must be your own. You may
   *cite* a course source by file name and you may *reference* that a similar
   idea appears in a named past paper, but you must not transcribe their text.
3. **No invented exam statistics.** If you say a paper contains three induction
   questions, that number must be traceable to
   `project/docs/exams/papers/*.md`. If you cannot check it, leave the field
   `null`.
4. **Physics accuracy.** State the sign convention whenever a sign matters.
   Use `g = 9.81 m/s²` (the course-slide value) unless the problem itself
   forces another value, and say which value you used. State the validity
   conditions of every formula you use. If a formula has more than one
   algebraic root, show all of them and then say which one is physical and why.
   Keep units on every number.
5. **Every number in a solution must be checkable.** Recompute it. If you
   quote an answer from an official solution, say which file it came from.
6. **No dependencies.** Do not install anything. Do not create a notebook. Do
   not run the build.

---

## 3. How to find the material for your topic

```bash
# the topic's own analysis: every formula, worked example and exercise
project/docs/topics/<slug>.md          # the brief (large - read it in parts)
project/web/topics/<slug>/index.html   # the published page (same content)

# the course source text
ls project/extracted/text/ | head -50
grep -rl "<a distinctive phrase from the topic>" project/extracted/text/

# the past-paper analyses: format, topics, counts, traps
project/docs/exams/papers/*.md
project/docs/exams/exam-analysis.md

# the official solution transcripts for the exercise sheets
ls project/extracted/text/ | grep -i "opgave\|losning\|solution"
```

Read the topic brief in parts — it is 100–240 KB, so use `offset`/`limit` on
`Read`, and grep for the parts you need rather than reading it end to end.

You do **not** have to read everything. You need enough to write hard problems
that are *in the course's style*: the same symbols, the same constants, the
same conventions.

---

## 4. What makes a question HARD (the bar)

A good question for this set:

* needs **at least two** ideas from the topic, or one idea plus a non-obvious
  modelling step;
* cannot be answered by dropping a number into a single formula — the student
  has to choose the model, set the sign convention, or decide what to neglect
  and justify it;
* has a **numerical or symbolic answer that can be checked**;
* has a **trap** — a plausible wrong path that a student will actually fall
  into (wrong sign, wrong frame, wrong reference potential, treating a
  dimensioned quantity as a number, confusing rms and peak, forgetting the
  third dimension, and so on).

Reject any question you could answer in under 60 seconds by substitution.

If a problem needs a two-body collision, a transient, a resonance, a coupled
system or a numerical estimate, that is a good sign — but you must be able to
solve it exactly or with an honest approximation whose error you state.

---

## 5. The exact JSON schema

Write **valid JSON** (UTF-8, no comments, no trailing commas). Top level:

```json
{
  "topic": "<slug>",
  "title": "<the topic's human title>",
  "questions": [
    {
      "id": "<slug>/HQ-<n>",
      "title": "<a short, descriptive title>",
      "difficulty": "hard",
      "concepts": ["<concept>", "<concept>"],
      "examLink": "<Paper year, question — what it tests> or null",
      "problem": "<the problem statement, as a Markdown string>",
      "solution": "<the worked solution, as a Markdown string>",
      "answer": "<the final answer on its own, with units>",
      "commonTrap": "<the plausible wrong path, and why it is wrong>"
    }
  ]
}
```

Rules for the strings:

* `problem` — the statement the student reads. Give all the data they need.
  Include the diagram description in words if a diagram would help. Use
  Markdown and LaTeX (`$...$` for inline maths, `$$...$$` for display maths).
* `solution` — the worked solution. Show the **route** (which model, which
  equations, in what order), the algebra, and the numbers. Do not jump
  straight to the answer. It is normal for this to be 150–400 words.
* `answer` — one line, the final result with units. If the answer is a
  relation rather than a number, give the relation.
* `commonTrap` — one or two sentences: the wrong path and why it fails.
* `examLink` — `null` unless you actually checked the paper analysis for the
  item and are confident. Format: `"Summer 2024 Q7 — a two-stage collision"`
  or `"May 2019 Q11 — work against a changing force"`.
* `difficulty` — the string `"hard"` for all of them. This set is explicitly
  the challenging subset; a question that is not hard does not belong here.

Escape correctly: inside a JSON string a newline is `\n`, a double quote is
`\"`, and a backslash is `\\`. LaTeX backslashes therefore appear doubled in
the raw file — that is normal and correct.

**Do not use the characters `\` followed by an unknown letter as a raw escape.**
`\;` `\,` `\ ` `\mathrm` `\frac` `\times` `\cdot` `\approx` `\sqrt` `\Delta`
`\mu` `\Omega` `\omega` `\varepsilon` `\Phi` `\theta` `\alpha` `\beta` `\gamma`
`\pm` `\cdot` `\left` `\right` `\begin` `\end` `\text` `\mathrm` `\mathbf` are
all fine, but a JSON parser will reject `\;` unless it is written `\\;`.

---

## 6. How to verify before you finish

Run these yourself. Do not skip them.

```bash
# 1. the JSON parses and has the right shape
.venv/bin/python -I -c "
import json,sys
p='project/docs/hard-questions/<slug>.json'
d=json.load(open(p,encoding='utf-8'))
assert d['topic']=='<slug>'
q=d['questions']
assert 2<=len(q)<=5, len(q)
for x in q:
    for k in ('id','title','difficulty','concepts','problem','solution','answer','commonTrap'):
        assert k in x and x[k] not in ('',[],None), (x.get('id'),k)
    assert x['difficulty']=='hard'
print('OK', len(q), 'questions')
"

# 2. no other file in the repository was modified
git status --short project/docs/hard-questions/
```

Then re-read your own solution and check every arithmetic step again. If a
number is wrong, fix it before you finish.

---

## 7. When you are done

Reply with **one line** of plain text:

```
<slug>: <n> questions written, hardest = <the title of your hardest question>
```

Do not paste the questions into your reply. The coordinator reads the file.

---

## 8. One last thing

The point of this exercise is that the student will work through these alone,
with no solution in front of them. A question whose solution you had to
*guess* at is a bad question. If you cannot solve one, replace it with one you
can.
