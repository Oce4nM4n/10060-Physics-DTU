#!/usr/bin/env python3
"""Regression tests for the chapter-tutor physics check.

The physics gate (check_chapter_tutor_physics.py) decides whether a chapter
thread may be handed to the student.  Its rules are mostly regular
expressions, and regular expressions over prose drift into false positives
easily - the first version of this gate flagged eight threads for "using
g = 9.80" when every one of them was quoting its own textbook's printed
value, and it read "g = 10.02/9.81" as an assignment of g.

The synthetic cases below pin down the behaviour that matters:

  * a value of g that nobody claims is a failure;
  * a value the thread attributes to its source is allowed, however far
    away the attribution sits from the use;
  * a fraction is not an assignment of g;
  * a chapter that discusses g has to cover both of the course's values;
  * a number next to the word "exam" is only a statistic if it is counted
    against an exam paper.

    .venv/bin/python -I project/tools/check_chapter_tutor_physics_rules.py [--verbose]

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


phys = load("check_chapter_tutor_physics")


def flagged(text):
    """The issues the physics gate reports for one answer."""
    return phys.check(text)


def case(name, text, want, contains=None):
    """Check that the gate reports exactly the expected problems."""
    def run():
        got = flagged(text)
        if want == "clean":
            if got:
                return False, "expected no problems, got " + repr(got)
            return True, ""
        if want == "any":
            if not got:
                return False, "expected a problem, got none"
            if contains and not any(contains in g for g in got):
                return False, "expected " + repr(contains) + " in " + repr(got)
            return True, ""
        if got != want:
            return False, "expected " + repr(want) + ", got " + repr(got)
        return True, ""
    return (name, run)


BOTH = ("The course uses g = 9.81 m/s^2 in the hard-question solutions and "
        "g = 9.82 m/s^2 in the exam papers, so state which one you mean.")

CASES = [
    case("an answer that never mentions g is clean",
         "A block slides down a frictionless incline and reaches the bottom "
         "with speed v. The energy equation mgh = 1/2 mv^2 gives h = v^2/(2g).",
         "clean"),

    case("an answer that uses 9.81 must also cover 9.82",
         "We take g = 9.81 m/s^2 and use it throughout the chapter.",
         ["mentions 9.81 but never 9.82"]),

    case("an answer that uses 9.82 must also cover 9.81",
         "We take g = 9.82 m/s^2 and use it throughout the chapter.",
         ["mentions 9.82 but never 9.81"]),

    case("an answer that covers both course values is clean",
         BOTH + " Here we use g = 9.81 m/s^2.",
         "clean"),

    case("an unclaimed third value of g is flagged",
         "We take g = 9.80 m/s^2 and use it throughout the chapter.",
         "any", "g = 9.80"),

    case("a bare 9.8 that nobody claims is flagged",
         "Taking g = 9.8 m/s^2, the height is h = v^2/(2g).",
         "any", "g = 9.8"),

    case("a value the textbook prints is allowed",
         "The textbook's own sample problems in this edition print "
         "g = 9.80 m/s^2, so the worked example below keeps that value.",
         "clean"),

    case("a value 'this book' prints is allowed",
         "This book uses g = 9.8 m/s^2 throughout its sample problems, "
         "and we quote it when we work one of them.",
         "clean"),

    case("an attribution far from the use is still an attribution",
         "## 1. What this chapter is about\n\n"
         "The textbook prints g = 9.8 m/s^2 in its own examples.\n\n"
         + "## 2. Core ideas\n\n" + ("Filler prose about the chapter. " * 200)
         + "\n\n## 4. Worked examples\n\n"
           "**Setup.** A ball falls from rest, and we use the book's own "
           "g = 9.8 m/s^2.\n",
         "clean"),

    case("a fraction is not an assignment of g",
         "From the kinematics we get g = 10.02/9.81 for the ratio, and the "
         "height follows. " + BOTH,
         "clean"),

    case("the reverse form '9.81 = g' is read as an assignment",
         "Here 9.80 = g is the convention printed in the source. " + BOTH,
         "clean"),

    case("an empty answer is reported",
         "",
         ["no answer text"]),

    case("an invented exam statistic is flagged",
         "This question type appears every year and is worth 10 of the 20 "
         "marks on the exam paper.",
         "any", "exam statistic"),

    case("a counted question count next to the word exam is flagged",
         "In the 2025 exam, 7 of 12 questions were about conservation of "
         "energy.",
         "any", "exam statistic"),

    case("a number near the word exam that is not a statistic is allowed",
         "The exam paper for the December sitting carries 20 questions in "
         "total. " + BOTH,
         "clean"),

    case("the course material saying a statistic is not specified is allowed",
         "How often this question type comes up is not specified in the "
         "course material. " + BOTH,
         "clean"),

    case("a disclaimer about the claim is not the claim",
         "I have made no claim about how often a type \"appears every year\"; "
         "the course material does not state a frequency. " + BOTH,
         "clean"),

    case("a disclaimer that says 'not asserting' is not the claim",
         "I am not asserting any per-question point value or "
         "\"appears every year\" claim. " + BOTH,
         "clean"),

    case("a negative frequency claim is still a claim",
         "This question type does not appear every year in the exam papers. "
         + BOTH,
         "any", "exam statistic"),

    case("a disclaimer with inline emphasis is still a disclaimer",
         "The course material does **not** specify that these topics appear "
         "every year - the older papers contain no such question. " + BOTH,
         "clean"),
]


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
    out = os.path.join(DOCS, "chapter-tutor-physics-rules-report.json")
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
