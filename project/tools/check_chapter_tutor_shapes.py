#!/usr/bin/env python3
"""Regression tests for the chapter-tutor answer-shape checkers.

Two checkers decide whether a chapter thread is complete:

  * ``missing_sections`` in chapter_tutor_driver.py - used to decide whether a
    thread that stopped early needs a repair turn;
  * ``check`` in qa_chapter_threads.py - the full sweep over finished threads.

Both work on the raw markdown an agent produced, so they have to cope with
every layout the agents actually use.  The bug this file guards against is
real: the driver once required section headings at level 2-4, while the
agents write sections 5-7 at level 1, so complete chapters were reported as
truncated and the driver appended a duplicate repair to them.

The synthetic cases below pin down the layouts seen in the rollout, so a
future change to either checker cannot silently reintroduce that class of
false positive.

    .venv/bin/python -I project/tools/check_chapter_tutor_shapes.py [--verbose]

Exit code 0 when every case behaves, 1 otherwise.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TOOLS = os.path.join(ROOT, "project", "tools")
DOCS = os.path.join(ROOT, "project", "docs")


def load(name):
    """Import a sibling tool by path."""
    path = os.path.join(TOOLS, name + ".py")
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


driv = load("chapter_tutor_driver")
qa = load("qa_chapter_threads")

# A complete chapter answer in the layout that broke the driver: sections 1-4
# at "##", sections 5-7 at "#".  It has to be long enough (8 k characters) to
# clear the checker's own minimum-length test, carry three worked examples,
# and show real SI units in the formula table - otherwise the checker is
# right to complain about it and the test would be testing the fixture.
_BODY = ("A vector is a quantity with both magnitude and direction. "
         "Components are the projections of a vector onto the chosen axes, "
         "and the magnitude follows from the Pythagorean theorem once the "
         "components are known. " * 40)

FULL_H2_THEN_H1 = """# Chapter 3 - Vectors

## 1. What this chapter is about
Some orientation text.

## 2. Core ideas, in order
### 3.1 Components
""" + _BODY + """

## 3. Key formulas

| Quantity | Expression | Valid when | SI units |
|---|---|---|---|
| Magnitude | $\\sqrt{a_x^2+a_y^2}$ | Any vector | m |
| Component | $a_x = a\\cos\\theta$ | $\\theta$ measured from $+x$ | m/s |
| Sum | $\\vec a + \\vec b$ | Vectors of the same kind | m/s |

## 4. Worked examples
### Worked Example 1 - A vector sum
Setup, algebra, answer, sanity check.

### Worked Example 2 - A direction angle
Setup, algebra, answer, sanity check.

### Worked Example 3 - A displacement
Setup, algebra, answer, sanity check.

# 5. Traps and common mistakes
Some traps, with why they are tempting.

# 6. Self-check
1. A question about vectors?
   *The answer, on the line below.*
2. A second question?
   *The second answer.*
3. A third question?
   *The third answer.*
4. A fourth question?
   *The fourth answer.*
5. A fifth question?
   *The fifth answer.*

# 7. Uncertainties
The extracted text did not make the sign convention of the angle clear, so it
was reconstructed from the worked examples and flagged here.
"""

FULL_ALL_H2 = FULL_H2_THEN_H1.replace("\n# 5.", "\n## 5.") \
                           .replace("\n# 6.", "\n## 6.") \
                           .replace("\n# 7.", "\n## 7.")

# The same answer, truncated after the worked examples: exactly the failure the
# driver is supposed to catch and repair.
TRUNCATED = FULL_H2_THEN_H1.split("# 5. Traps and common mistakes")[0]

# The same answer, with one worked example removed.  Every heading is still
# there, so a section-only check calls it complete - but the answer shape asks
# for 3-5 worked examples, and FOP Chapter 22 shipped with only two.
TWO_EXAMPLES = FULL_H2_THEN_H1.replace(
    "### Worked Example 3 - A displacement\nSetup, algebra, answer, sanity check.\n\n", "")

# The shape that made FOP Chapter 22 look thin when it is not.  The answer is
# split over two assistant messages, and the second message opens with a
# level-2 heading that continues an example.  A section reader that stops at
# the next heading of any kind sees two examples and calls the chapter
# incomplete; a reader that stops at the next *required section* sees all three.
SPLIT_MID_EXAMPLE = FULL_H2_THEN_H1.replace(
    "### Worked Example 2 - A direction angle\n"
    "Setup, algebra, answer, sanity check.\n",
    "### Worked Example 2 - A direction angle\n"
    "Setup, algebra,\n"
    "## Example 2 (continued)\n"
    "answer, sanity check.\n")

# A later message that replaces the thread's worked-examples section: the
# replacement is the thread's current version, so it is the one that counts.
REPLACED_EXAMPLES = FULL_H2_THEN_H1 + """
## 4. Worked examples
### Example A - A replacement
Setup, algebra, answer, sanity check.

### Example B - Another replacement
Setup, algebra, answer, sanity check.

### Example C - A third replacement
Setup, algebra, answer, sanity check.
"""

# The shape FOP Chapter 22 really has: the first examples are level 3, the
# second message continues one of them under a level-2 heading and then
# carries the rest at level 2.  A reader that only accepts level 3-6 counts
# two examples and calls the chapter thin; one that counts the continuation
# as a new example counts four.
MIXED_LEVEL_EXAMPLES = FULL_H2_THEN_H1.replace(
    "### Worked Example 1 - A vector sum\n"
    "Setup, algebra, answer, sanity check.\n"
    "\n"
    "### Worked Example 2 - A direction angle\n"
    "Setup, algebra, answer, sanity check.\n"
    "\n"
    "### Worked Example 3 - A displacement\n"
    "Setup, algebra, answer, sanity check.\n",
    "### Worked Example 1 - A vector sum\n"
    "Setup, algebra, answer, sanity check.\n"
    "\n"
    "### Worked Example 2 - A direction angle\n"
    "Setup, algebra,\n"
    "## Example 2 (continued)\n"
    "answer, sanity check.\n"
    "\n"
    "## Example 3 - A displacement\n"
    "Setup, algebra, answer, sanity check.\n")

CASES = []


def case(name, fn):
    CASES.append((name, fn))


def _missing_is_empty(text):
    miss = driv.missing_sections(text)
    return miss == [], f"expected no missing sections, got {miss}"


def _missing_lists_the_tail(text):
    miss = driv.missing_sections(text)
    want = ["Traps", "Self-check", "Uncertainties"]
    return miss == want, f"expected {want}, got {miss}"


case("h2-then-h1 answer is complete", lambda: _missing_is_empty(FULL_H2_THEN_H1))
case("all-h2 answer is complete", lambda: _missing_is_empty(FULL_ALL_H2))
case("truncated answer reports the three missing sections",
     lambda: _missing_lists_the_tail(TRUNCATED))


def _counts_exactly_one():
    counts = driv.section_counts(FULL_H2_THEN_H1)
    bad = {k: v for k, v in counts.items() if v != 1}
    return not bad, f"expected each section once, got {bad}"


case("each section is counted once", _counts_exactly_one)


def _title_line_is_not_a_section():
    counts = driv.section_counts("# Chapter 7 - Uncertainties and Errors\n\nbody")
    bad = {k: v for k, v in counts.items() if v}
    return not bad, f"the chapter title was read as a section: {bad}"


case("the chapter title line is not a section", _title_line_is_not_a_section)


def _qa_passes_a_complete_answer():
    issues, notes = qa.check("synthetic", FULL_H2_THEN_H1)
    return not issues, f"expected no issues, got {issues}"


case("QA accepts the complete answer", _qa_passes_a_complete_answer)


def _qa_flags_a_truncated_answer():
    issues, _ = qa.check("synthetic", TRUNCATED)
    ok = any("missing section" in i for i in issues)
    return ok, f"expected a missing-section issue, got {issues}"


case("QA flags the truncated answer", _qa_flags_a_truncated_answer)


# The driver's repair path checks the whole shape, not just the headings.
def _shape_is_empty(text):
    probs = driv.shape_problems(text)
    return probs == [], f"expected no shape problems, got {probs}"


def _shape_lists_the_tail(text):
    probs = driv.shape_problems(text)
    joined = "; ".join(probs)
    want = ["Traps", "Self-check", "Uncertainties"]
    missing = [w for w in want if w not in joined]
    return not missing, f"expected the missing sections in {joined!r}"


def _shape_flags_two_examples():
    probs = driv.shape_problems(TWO_EXAMPLES)
    ok = any("worked examples" in p.lower() for p in probs)
    return ok, f"expected a worked-example problem, got {probs}"


def _shape_counts_three_examples():
    n = driv.worked_example_count(FULL_H2_THEN_H1)
    return n == 3, f"expected 3 worked examples, got {n}"


case("a complete answer has no shape problems",
     lambda: _shape_is_empty(FULL_H2_THEN_H1))
case("the truncated answer reports its missing sections",
     lambda: _shape_lists_the_tail(TRUNCATED))
case("an answer with two worked examples is flagged",
     _shape_flags_two_examples)
case("the worked examples of a complete answer are counted",
     _shape_counts_three_examples)


def _split_answer_keeps_its_examples():
    n = driv.worked_example_count(SPLIT_MID_EXAMPLE)
    return n == 3, f"expected 3 worked examples across the split, got {n}"


def _split_answer_is_not_flagged():
    probs = driv.shape_problems(SPLIT_MID_EXAMPLE)
    return not probs, f"expected no shape problems, got {probs}"


def _replacement_section_wins():
    n = driv.worked_example_count(REPLACED_EXAMPLES)
    return n == 3, f"expected the replacement's 3 examples, got {n}"


def _qa_accepts_the_split_answer():
    issues, _ = qa.check("synthetic", SPLIT_MID_EXAMPLE)
    bad = [i for i in issues if "worked example" in i]
    return not bad, f"expected no worked-example issue, got {bad}"


case("a split answer keeps all of its worked examples",
     _split_answer_keeps_its_examples)
case("a split answer is not flagged",
     _split_answer_is_not_flagged)
case("a replacement section wins over the one it replaces",
     _replacement_section_wins)
case("QA accepts the split answer", _qa_accepts_the_split_answer)


def _level_two_examples_are_counted():
    n = driv.worked_example_count(MIXED_LEVEL_EXAMPLES)
    return n == 3, f"expected 3 worked examples, got {n}"


def _a_continuation_is_not_an_example():
    n = driv.worked_example_count(
        MIXED_LEVEL_EXAMPLES.replace("## Example 2 (continued)\n", ""))
    return n == 3, f"expected 3 worked examples, got {n}"


def _mixed_levels_are_not_flagged():
    probs = driv.shape_problems(MIXED_LEVEL_EXAMPLES)
    return not probs, f"expected no shape problems, got {probs}"


case("examples at level 2 are counted", _level_two_examples_are_counted)
case("a continuation heading is not a new example",
     _a_continuation_is_not_an_example)
case("mixed heading levels are not flagged", _mixed_levels_are_not_flagged)


# The six self-check layouts the agents actually used, each with 8 questions
# and 8 answers.  The QA checker must not report a missing answer for any.
SELF_CHECK_LAYOUTS = {
    "italic line under each question": """
1. Question one?
   *The answer to question one.*
2. Question two?
   *The answer to question two.*
3. Question three?
   *The answer to question three.*
4. Question four?
   *The answer to question four.*
5. Question five?
   *The answer to question five.*
6. Question six?
   *The answer to question six.*
7. Question seven?
   *The answer to question seven.*
8. Question eight?
   *The answer to question eight.*
""",
    "sub block under each question": """
1. Question one?
   <sub>*The answer to question one.*</sub>
2. Question two?
   <sub>*The answer to question two.*</sub>
3. Question three?
   <sub>*The answer to question three.*</sub>
4. Question four?
   <sub>*The answer to question four.*</sub>
5. Question five?
   <sub>*The answer to question five.*</sub>
6. Question six?
   <sub>*The answer to question six.*</sub>
7. Question seven?
   <sub>*The answer to question seven.*</sub>
8. Question eight?
   <sub>*The answer to question eight.*</sub>
""",
    "bold arrow under each question": """
1. Question one?
   **->** The answer to question one.
2. Question two?
   **->** The answer to question two.
3. Question three?
   **->** The answer to question three.
4. Question four?
   **->** The answer to question four.
5. Question five?
   **->** The answer to question five.
6. Question six?
   **->** The answer to question six.
7. Question seven?
   **->** The answer to question seven.
8. Question eight?
   **->** The answer to question eight.
""",
    "arrow on the question line": """
1. Question one? -> The answer to question one.
2. Question two? -> The answer to question two.
3. Question three? -> The answer to question three.
4. Question four? -> The answer to question four.
5. Question five? -> The answer to question five.
6. Question six? -> The answer to question six.
7. Question seven? -> The answer to question seven.
8. Question eight? -> The answer to question eight.
""",
    "dash and bold on the question line": """
1. Question one? - **The answer to question one.**
2. Question two? - **The answer to question two.**
3. Question three? - **The answer to question three.**
4. Question four? - **The answer to question four.**
5. Question five? - **The answer to question five.**
6. Question six? - **The answer to question six.**
7. Question seven? - **The answer to question seven.**
8. Question eight? - **The answer to question eight.**
""",
    "plain answer line under each question": """
1. Question one?
   The answer to question one.
2. Question two?
   The answer to question two.
3. Question three?
   The answer to question three.
4. Question four?
   The answer to question four.
5. Question five?
   The answer to question five.
6. Question six?
   The answer to question six.
7. Question seven?
   The answer to question seven.
8. Question eight?
   The answer to question eight.
""",
    "a separate answer key block": """
1. Question one?
2. Question two?
3. Question three?
4. Question four?
5. Question five?
6. Question six?
7. Question seven?
8. Question eight?

### Answer key

1. The answer to question one.
2. The answer to question two.
3. The answer to question three.
4. The answer to question four.
5. The answer to question five.
6. The answer to question six.
7. The answer to question seven.
8. The answer to question eight.
""",
    "a key block keyed by question label": """
**Q1.** Question one?
**Q2.** Question two?
**Q3.** Question three?
**Q4.** Question four?
**Q5.** Question five?
**Q6.** Question six?
**Q7.** Question seven?
**Q8.** Question eight?

### Answer key

**Q1 - (A).** The answer to question one.
**Q2.** The answer to question two.
**Q3.** The answer to question three.
**Q4.** The answer to question four.
**Q5.** The answer to question five.
**Q6.** The answer to question six.
**Q7.** The answer to question seven.
**Q8.** The answer to question eight.
""",
}


def _make_answer(sc_body):
    """A full chapter answer whose self-check uses the given layout."""
    return FULL_H2_THEN_H1.replace(
        FULL_H2_THEN_H1.split("# 6. Self-check")[1].split("# 7. Uncertainties")[0],
        "\n" + sc_body.strip() + "\n\n",
    )


for _layout, _body in SELF_CHECK_LAYOUTS.items():

    def _mk(body=_body):
        def _fn():
            text = _make_answer(body)
            issues, _ = qa.check("synthetic", text)
            bad = [i for i in issues if "answer" in i]
            return not bad, f"expected no answer issues, got {bad}"
        return _fn

    case("self-check layout: " + _layout, _mk())


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args()

    results = []
    failures = 0
    for name, fn in CASES:
        try:
            ok, detail = fn()
        except Exception as exc:  # a crash is a failure, not a skip
            ok, detail = False, f"raised {exc!r}"
        results.append({"case": name, "ok": bool(ok), "detail": detail})
        if not ok:
            failures += 1

    report = {
        "cases": len(results),
        "failures": failures,
        "results": results,
    }
    out = os.path.join(DOCS, "chapter-tutor-shape-check-report.json")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(report, fh, indent=2)
    print(f"wrote {out}")

    for r in results:
        if not r["ok"] or args.verbose:
            print(f"  {'ok  ' if r['ok'] else 'FAIL'} {r['case']}"
                  + ("" if r["ok"] else f"  -- {r['detail']}"))

    if failures:
        print(f"\n{failures} of {len(results)} CASES FAILED")
        return 1
    print(f"all {len(results)} cases pass")
    return 0


if __name__ == "__main__":
    sys.exit(main())
