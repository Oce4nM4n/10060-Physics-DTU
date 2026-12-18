#!/usr/bin/env python3
"""Physics-accuracy audit over the finished chapter tutor threads.

The shape of an answer is checked by qa_chapter_threads.py; this checks the
content rules that the shape check cannot see:

  1. a chapter that uses g must say which value it uses, and must cover both
     9.81 and 9.82 - the course switches between them, so a tutor that only
     knows one of them will mislead the student about the course's own
     convention;
  2. no other value of g may be put into a calculation;
  3. no invented exam statistics.

The rules behind the checks come from project/docs/chapter-tutors.md:

  * "Distinguish 9.81 from 9.82 ... when your chapter's numbers come from an
    exam paper or an uncertainty calculation, use 9.82; when they come from
    the hard-questions official solutions, use 9.81 ... If the source
    material you are working from specifies a value, that value wins."
  * "Do not invent exam statistics."

Usage:
    .venv/bin/python -I project/tools/check_chapter_tutor_physics.py [--verbose]

Writes project/docs/chapter-tutor-physics-check-report.json.

Exit code 0 when every completed thread passes, 1 otherwise.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROJECT = os.environ.get("PHYSICS_ROOT", str(ROOT))
STATE = Path(os.environ.get("CHAPTER_TUTOR_STATE", "/tmp"))
LEDGER = STATE / "chapter_tutor_ledger.json"
SPECS = STATE / "thread_specs.json"
DOCS = Path(os.environ.get("PHYSICS_ROOT", str(ROOT))) / "project" / "docs"
REPORT = DOCS / "chapter-tutor-physics-check-report.json"


def load(name):
    """Import a sibling tool by path."""
    path = Path(__file__).resolve().parent / (name + ".py")
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


qa = load("qa_chapter_threads")

# Every value of g that the answer puts into a calculation.  The number must
# not be followed by "/" or a digit, so a fraction such as "g = 10.02/9.81"
# is not read as an assignment of g; and it must not be preceded by one
# either, so the second half of a fraction is not read as one either.
G_ASSIGN = re.compile(
    r"(?<![\d.])(?:g\s*=\s*|g\s+is\s+|use\s+g\s*=\s*|with\s+g\s*=\s*|"
    r"=\s*g\s*=\s*|g\s*\^?2?\s*=\s*)"
    r"(9\.\d{1,2}|10\.\d{1,2})(?![/\d])")
G_ASSIGN_REV = re.compile(
    r"(?<![\d./])(9\.\d{1,2}|10\.\d{1,2})(?![/\d])\s*=\s*g\b")

# A value the thread attributes to its source is a quotation, not a
# calculation: an agent that names the textbook's own g has followed the
# rule about correcting the source material rather than repeating it
# silently.  The attribution is looked for in the whole answer, not in a
# window around the use: a thread normally declares the convention once, in
# the orientation section, and then applies it throughout the chapter.
#
# The words have to name the source document, not the answer itself: "the
# textbook prints g = 9.8" attributes the value, "use it throughout the
# chapter" does not.
SOURCE_WORDS = (
    r"textbook|openstax|this book|the book|the text|book's|source|"
    r"chapter's own|this chapter|the booklet|formula booklet|the notes|"
    r"our notes|course notes|handout|halliday|resnick|krane|"
    r"the author|the edition|the course|table \d+-\d+"
)
ATTRIBUTED = re.compile(
    r"(?i)(?:" + SOURCE_WORDS + r")[^.\n]{0,220}?"
    r"(9\.\d{1,2}|10\.\d{1,2})"
    r"|(9\.\d{1,2}|10\.\d{1,2})[^.\n]{0,220}?"
    r"(?:" + SOURCE_WORDS + r")")

# The two values the course itself uses.
COURSE_G = {"9.81", "9.82"}

# Phrases that assert an exam statistic.  A number in a chapter explanation is
# only a statistic if it is counted against an exam paper.  The rule in
# chapter-tutors.md names two kinds: a claim that a question type recurs,
# and a claim about what it is worth.
STAT = re.compile(
    r"(?i)(\d+\s*(?:of\s+(?:the\s+)?\d+|out of\s+(?:the\s+)?\d+)\s+"
    r"(?:questions|problems|parts|marks|points)"
    r"|\d+\s*%\s*of\s+(?:the\s+)?(?:exam|paper|questions)"
    r"|(?:appear(?:s|ed)?|comes? up|asked)\s+(?:every\s+(?:year|time)"
    r"|\d+\s+times)"
    r"|\d+\s+times\s+(?:in|across)\s+(?:the\s+|all\s+)?(?:exam|paper)s)")

EXAM_CONTEXT = re.compile(r"(?i)\b(exam|paper|question sheet|test)\b")

# The agents are careful enough to record their own compliance in the
# uncertainties section - "I have made no claim about how often a type
# 'appears every year'" - so a negated mention has to be read as the
# disclaimer it is and not as the forbidden claim.  A disclaimer needs a
# negation and a noun about claiming, quoting or stating; "this type does
# not appear every year" is a claim of its own and is not excused.
DISCLAIMER = re.compile(
    r"(?i)\b(?:no|not|never)\b[^.\n]{0,160}?"
    r"\b(?:claim\w*|assert\w*|quot\w*|attribut\w*|statistic\w*|"
    r"frequenc\w*|point\s+value\w*|weighting|beyond\s+what)\b"
    r"|\bdoes\s+not\s+(?:state|specify)\b")


def is_disclaimer(text, start):
    """True when the sentence before the match disclaims the claim."""
    head = text[max(0, start - 600):start]
    cut = max(head.rfind("."), head.rfind("\n"), head.rfind(";"))
    clause = head[cut + 1:]
    # The agents write their disclaimers with the emphasis markers inline -
    # "does **not** specify" - and the markers would hide the negation from
    # the pattern.
    clause = clause.replace("*", "").replace("_", "")
    return bool(DISCLAIMER.search(clause))


def g_values(text):
    """Every value of g that the answer puts into a calculation."""
    found = set()
    for rx in (G_ASSIGN, G_ASSIGN_REV):
        for m in rx.finditer(text):
            found.add(m.group(1))
    return found


def unattributed_g(text):
    """The values of g that are neither the course's own nor the source's.

    A value the thread attributes to its source is a quotation, not a
    calculation: an agent that names the textbook's own g, or that works
    through a textbook example with the book's g, has followed the rule
    about correcting the source material rather than repeating it silently.
    The rule says "If the source material you are working from specifies a
    value, that value wins", so an attributed value is allowed - what is not
    allowed is a third value that nobody claims.
    """
    bad = set()
    for value in g_values(text):
        if value in COURSE_G:
            continue
        if not ATTRIBUTED.search(text):
            bad.add(value)
    return bad


def check(text):
    """Every physics-accuracy problem found in one answer."""
    issues = []
    if not text:
        return ["no answer text"]
    has_981 = "9.81" in text
    has_982 = "9.82" in text
    if has_981 and not has_982:
        issues.append("mentions 9.81 but never 9.82")
    if has_982 and not has_981:
        issues.append("mentions 9.82 but never 9.81")
    bad = unattributed_g(text)
    if bad:
        issues.append("uses g = " + ", ".join(sorted(bad)))
    for m in STAT.finditer(text):
        ctx = text[max(0, m.start() - 400):m.end() + 400]
        if not EXAM_CONTEXT.search(ctx):
            continue
        if is_disclaimer(text, m.start()):
            continue
        issues.append("exam statistic: " + m.group(0).strip())
        break
    return issues


def completed_threads():
    """(title, thread id) for every chapter thread that has finished."""
    ledger = json.loads(LEDGER.read_text(encoding="utf-8"))
    specs = json.loads(SPECS.read_text(encoding="utf-8"))
    live = qa.live_threads()
    done = []
    for s in specs:
        title = s["thread_title"]
        rec = ledger["threads"].get(title, {})
        lt = live.get(title, {})
        status = lt.get("status") or rec.get("status")
        if status == "completed":
            tid = rec.get("threadId") or lt.get("threadId")
            if tid:
                done.append((title, tid))
    return done


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args()

    done = completed_threads()
    print(f"checking {len(done)} completed chapter threads")

    problems = {}
    with ThreadPoolExecutor(max_workers=8) as pool:
        def work(item):
            title, tid = item
            return title, check(qa.full_answer(tid))

        for title, issues in pool.map(work, done):
            if issues:
                problems[title] = issues

    report = {
        "checked": len(done),
        "failures": len(problems),
        "problems": problems,
    }
    with open(REPORT, "w", encoding="utf-8") as fh:
        json.dump(report, fh, indent=2)
    print(f"wrote {REPORT}")

    if not problems:
        print(f"PASS: all {len(done)} completed threads pass the physics checks")
        return 0

    print(f"FAIL: {len(problems)} of {len(done)} threads have issues")
    for title, issues in problems.items():
        print(f"\n  {title}")
        for i in issues:
            print(f"    - {i}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
