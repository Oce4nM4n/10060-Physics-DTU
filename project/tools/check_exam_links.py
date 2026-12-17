#!/usr/bin/env python3
"""Check that every examLink in the hard-questions set names a real item.

The hard-questions brief (``project/docs/HARD-QUESTIONS-BRIEF.md`` §5) allows
an ``examLink`` only when the writer actually checked the paper analysis, and
§2.3 of the same brief forbids invented exam statistics.  An agent's eye is
not enough for that: a link can name the right paper and the wrong question
number, or a paper that the analysis deliberately leaves out of its counts.

This checker does the part that IS deterministic:

  * the cited source is one of the analysed papers (or the course exercise
    set), so the reference can be checked at all;
  * the cited question number exists in that source;
  * the cited item's topic agrees with the topic of the hard question that
    cites it, unless the link text explicitly marks it as a related item.

The item-to-topic mapping is read from the paper fragments themselves
(``project/docs/exams/papers/*.md`` and ``exams-2024-2025.md``), so the
checker cannot silently disagree with the analysis: when a fragment is
edited, the checker follows it.  Nothing here is hard-coded per question.

Run with:  .venv/bin/python -I project/tools/check_exam_links.py
Exit code 0 when no errors, 1 otherwise.  Warnings never fail the run.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HQ = ROOT / "project" / "docs" / "hard-questions"
EXAMS = ROOT / "project" / "docs" / "exams"
TEXT = ROOT / "project" / "extracted" / "text"


# --------------------------------------------------------------------------
# The sources a link may cite
# --------------------------------------------------------------------------
# Each paper fragment holds its own question-by-question table in a
# "## 3. Question-by-question table" section; the first column is the
# question number and the second is the topic slug.  The two papers of the
# 2024/2025 cluster have no fragment of their own and live in the shared
# file instead, in sections 3.1 and 3.2.  For those two, the cluster file is
# the stated authority (exam-analysis.md §4.3 resolves Summer 2024 Q6 to
# `uncertainties` on the strength of the cluster file), so it is the source
# the checker uses; the fragment is kept as a second source and the two are
# compared.
#
# For the training set the Danish fragment is the authority for the same
# reason (exam-analysis.md §4.3, on the reading of the option lists).

PAPER_SOURCES: dict[str, tuple[str, str]] = {
    "may 2017": ("papers/201705.md", r"^## 3\.\s"),
    "august 2017": ("papers/201708.md", r"^## 3\.\s"),
    "may 2019": ("papers/201905.md", r"^## 3\.\s"),
    "may 2020": ("papers/202005.md", r"^## 3\.\s"),
    "summer 2024": ("exams-2024-2025.md", r"^### 3\.1\s"),
    "summer 2025": ("exams-2024-2025.md", r"^### 3\.2\s"),
    "december 2024": ("papers/dec2024.md", r"^## 3\.\s"),
    "december 2025": ("papers/dec2025.md", r"^## 3\.\s"),
    "training set": ("papers/examstraening2024.md", r"^## 3\.\s"),
    "course quiz": ("papers/quizzes-glossary.md", r"^### 3\.1\s"),
}

# Sources that are read for comparison only, never for the answer.
SECOND_SOURCES: dict[str, tuple[str, str]] = {
    "summer 2024 (fragment)": ("papers/summer2024.md", r"^## 3\.\s"),
    "training set (English edition)": ("papers/examtraining2025.md", r"^## 3\.\s"),
}

# The course exercise set that two heat-pumps questions cite.  It is not an
# exam paper, but it is a source the ecosystem analyses, and the numbers are
# checked the same way.
EXERCISE_SOURCES: dict[str, tuple[str, str]] = {
    "exercise-5": ("Exercises_and_Solutions_Problems_Lecture5_heatpump_pdf.txt",
                   r"^\s*Problem\s+(\d+)\s*:"),
}

# The course-10062 paper of 2 June 2025 is deliberately left out of the exam
# analysis counts, but it exists in the workspace and its items are cited by
# course number in the topic briefs.  A link to it is only allowed when it
# names the course, so that it cannot be mistaken for the course-10060
# "Summer 2025" paper; the question numbers are checked against the paper
# itself, and the topic of an item cannot be checked (there is no analysis
# of this paper).
UNCOUNTED_SOURCES: dict[str, tuple[str, str]] = {
    "course-10062 june 2025": (
        "10060_Physics_Polytechnical_Foundation_Spring_2026_12102026_601_PM_202506_Exam_Copy_pdf.txt",
        r"Spørgsmål/Question\s+(\d+)\."),
}

# Spelling variants that name the same paper.  A link may use any of them;
# the year + month has to be unambiguous, because "December 2024" and
# "December 2024 training set" are two different papers.
ALIASES: list[tuple[str, str]] = [
    (r"\bmay\s+2017\b", "may 2017"),
    (r"\baug(ust)?\s+2017\b", "august 2017"),
    (r"\bmay\s+2019\b", "may 2019"),
    (r"\bmay\s+2020\b", "may 2020"),
    (r"\bsummer\s+2024\b", "summer 2024"),
    (r"\bsummer\s+2025\b", "summer 2025"),
    (r"\bdec(ember)?\s+2024\b", "december 2024"),
    (r"\bdec(ember)?\s+2025\b", "december 2025"),
]

TRAINING_RE = re.compile(r"training|straening|træning", re.IGNORECASE)
QUIZ_RE = re.compile(r"course\s+quiz\s+(\d+)", re.IGNORECASE)
# The course exercise may be cited as "Exercise-5 Problem 3" or, in the
# explicit wording the note below asks for, as "Course exercise 5
# (Lecture 5), Problem 3" — the parenthetical and the comma are
# optional, and the number after "Problem" is what is checked.
EXERCISE_RE = re.compile(
    r"(?:course\s+)?exercise[-\s]?5\b(?:\s*\([^)]*\))?\s*[,\-\u2013\u2014]?\s*problem\s+(\d+)",
    re.IGNORECASE,
)
EXCLUDED_RE = re.compile(r"\bjune\s+2025\b", re.IGNORECASE)
SLUG_RE = re.compile(r"`([a-z0-9][a-z0-9\-]*)`")

# Words that mark a citation as "a related item", so that a topic
# difference is deliberate rather than an accident.
RELATED_MARKERS = (
    "same idea", "the same", "same ", "here", "analogue", "analog",
    "related", "context:", "context:", "also asks", "also asks",
)


# --------------------------------------------------------------------------
# Parsing the sources
# --------------------------------------------------------------------------

def parse_md_table(path: Path, heading_re: str) -> dict[int, tuple[str, list[str]]]:
    """question number -> (primary topic slug, secondary slugs).

    The table is the one under the given heading.  Rows whose first cell is
    not an integer are the header and the separator, and are skipped.
    """
    lines = path.read_text(encoding="utf-8").splitlines()
    start = None
    for i, line in enumerate(lines):
        if re.search(heading_re, line):
            start = i
            break
    if start is None:
        raise SystemExit("no section matching %r in %s" % (heading_re, path))
    level = len(lines[start]) - len(lines[start].lstrip("#"))

    items: dict[int, tuple[str, list[str]]] = {}
    for line in lines[start + 1:]:
        if line.startswith("#"):
            if len(line) - len(line.lstrip("#")) <= level:
                break
            continue
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2:
            continue
        number = re.fullmatch(r"\**(\d+)\**", cells[0].strip())
        if not number:
            continue
        slugs = SLUG_RE.findall(cells[1])
        if not slugs:
            continue
        items[int(number.group(1))] = (slugs[0], slugs[1:])
    return items


def parse_numbered_text(path: Path, pattern: str) -> dict[int, tuple[str, list[str]]]:
    """Problem numbers of a numbered source, keyed the same way as a table."""
    items: dict[int, tuple[str, list[str]]] = {}
    rx = re.compile(pattern, re.MULTILINE)
    for match in rx.finditer(path.read_text(encoding="utf-8")):
        items[int(match.group(1))] = ("", [])
    return items


def load_sources() -> dict[str, tuple[str, dict[int, tuple[str, list[str]]]]]:
    """canonical label -> (source file, items)."""
    out: dict[str, tuple[str, dict[int, tuple[str, list[str]]]]] = {}
    for label, (rel, heading) in PAPER_SOURCES.items():
        path = EXAMS / rel
        out[label] = (rel, parse_md_table(path, heading))
    for label, (rel, heading) in SECOND_SOURCES.items():
        path = EXAMS / rel
        out[label] = (rel, parse_md_table(path, heading))
    for label, (name, pattern) in EXERCISE_SOURCES.items():
        path = TEXT / name
        out[label] = ("extracted/text/" + name, parse_numbered_text(path, pattern))
    for label, (name, pattern) in UNCOUNTED_SOURCES.items():
        path = TEXT / name
        out[label] = ("extracted/text/" + name, parse_numbered_text(path, pattern))
    return out


# --------------------------------------------------------------------------
# Parsing a link
# --------------------------------------------------------------------------

HEAD_SEPARATORS = (" — ", " -- ", " - ", " – ")


def split_link(link: str) -> tuple[str, str]:
    """Split a link into its head (paper + question numbers) and the rest."""
    best = None
    for sep in HEAD_SEPARATORS:
        i = link.find(sep)
        if i != -1 and (best is None or i < best[0]):
            best = (i, sep)
    if best is None:
        return link.strip(), ""
    return link[: best[0]].strip(), link[best[0] + len(best[1]):].strip()


def question_numbers(head: str) -> list[int]:
    """Every question number the head names, ranges expanded."""
    numbers: list[int] = []
    rest = head
    for match in re.finditer(r"Q\s*(\d+)\s*[-–—]\s*Q?\s*(\d+)", head):
        lo, hi = int(match.group(1)), int(match.group(2))
        if lo <= hi:
            numbers.extend(range(lo, hi + 1))
    rest = re.sub(r"Q\s*(\d+)\s*[-–—]\s*Q?\s*(\d+)", " ", head)
    for match in re.finditer(r"Q\s*(\d+)", rest):
        numbers.append(int(match.group(1)))
    return sorted(set(numbers))


def resolve(head: str, sources) -> tuple[str, str | None, str]:
    """Decide what the head cites.

    Returns (kind, canonical label, note).  ``kind`` is one of
    "paper", "quiz", "exercise", "excluded" or "unknown".
    """
    quiz = QUIZ_RE.search(head)
    if quiz:
        return "quiz", "course quiz", ""

    if EXERCISE_RE.search(head):
        return "exercise", "exercise-5", ""

    if TRAINING_RE.search(head):
        return "paper", "training set", ""

    if EXCLUDED_RE.search(head):
        if re.search(r"10062", head):
            # The course is named, so the reference is unambiguous; the item
            # is outside the analysis counts, which the report says.
            return "uncounted", "course-10062 june 2025", (
                "the course-10062 paper of 2 June 2025 is left out of the exam "
                "analysis counts (exam-analysis.md §3.2 and §11 row 20), so its "
                "items carry no count")
        return "excluded", None, (
            "the 2 June 2025 course-10062 paper is deliberately left out of "
            "the exam analysis counts (exam-analysis.md §3.2 and §11 row 20), "
            "so \"June 2025\" alone is ambiguous with the course-10060 "
            "\"Summer 2025\" paper"
        )

    for pattern, label in ALIASES:
        if re.search(pattern, head, re.IGNORECASE):
            return "paper", label, ""

    return "unknown", None, "no analysed paper or course source matches this heading"


def cited_numbers(kind: str, head: str) -> list[int]:
    """The numbers the head cites, in the way that kind names them.

    A paper writes them as "Q6"; a course quiz is named by its number
    ("Course quiz 9"); a course exercise by its problem number
    ("Exercise-5 Problem 3", "Course exercise 5 (Lecture 5), Problem 3").
    """
    if kind == "quiz":
        match = QUIZ_RE.search(head)
        return [int(match.group(1))] if match else []
    if kind == "exercise":
        match = EXERCISE_RE.search(head)
        return [int(match.group(1))] if match else []
    return question_numbers(head)


# --------------------------------------------------------------------------
# The check
# --------------------------------------------------------------------------

def check(exam_links: list[tuple[str, str, str]]) -> tuple[list[str], list[str], list[str]]:
    """exam_links: (topic, question id, link) -> (errors, warnings, notes)."""
    sources = load_sources()
    errors: list[str] = []
    warnings: list[str] = []
    notes: list[str] = []

    # The fragments and the cluster file describe the same papers, so the
    # numbers they list have to agree.  A difference is not an error in the
    # hard questions, but it is worth knowing about: the analysis states
    # which reading wins (exam-analysis.md §4.3).
    for canonical, second in (("summer 2024", "summer 2024 (fragment)"),
                              ("training set", "training set (English edition)")):
        main_items = sources[canonical][1]
        other_items = sources[second][1]
        if set(main_items) != set(other_items):
            only_main = sorted(set(main_items) - set(other_items))
            only_other = sorted(set(other_items) - set(main_items))
            notes.append(
                "sources %s and %s disagree about the item numbers: %s only in the "
                "first, %s only in the second"
                % (canonical, second, only_main, only_other))

    for topic, qid, link in exam_links:
        head, rest = split_link(link)
        kind, label, why = resolve(head, sources)

        if kind == "unknown":
            errors.append(
                "%s  %s\n    link: %s\n    problem: %s\n    fix: cite an analysed paper "
                "and question number, e.g. \"December 2024 Q26 - ...\", or set the "
                "field to null" % (topic, qid, link, why))
            continue

        if kind == "excluded":
            errors.append(
                "%s  %s\n    link: %s\n    problem: %s\n    fix: name the course number, "
                "e.g. \"course-10062 June 2025 Q20 - ...\", or cite a course-10060 item"
                % (topic, qid, link, why))
            continue

        assert label is not None
        source_name, items = sources[label]
        numbers = cited_numbers(kind, head)

        if not numbers:
            errors.append(
                "%s  %s\n    link: %s\n    problem: the heading names no question number\n"
                "    fix: write the paper and the question, e.g. \"December 2024 Q26 - ...\""
                % (topic, qid, link))
            continue

        missing = [n for n in numbers if n not in items]
        if missing:
            errors.append(
                "%s  %s\n    link: %s\n    problem: %s has no question %s (the source "
                "numbers 1-%d)\n    fix: use a question number that exists in %s"
                % (topic, qid, link, label,
                   ", ".join("Q%d" % n for n in missing),
                   max(items) if items else 0, source_name))
            continue

        if kind == "exercise":
            notes.append(
                "%s  %s\n    link: %s\n    note: this cites a course exercise, not an exam "
                "item; it is traceable to %s, so say so in the link text"
                % (topic, qid, link, source_name))
            continue

        if kind == "uncounted":
            notes.append(
                "%s  %s\n    link: %s\n    note: this cites the course-10062 paper of "
                "2 June 2025, which is outside the exam analysis counts; the question "
                "number is checked against the paper itself (%s)"
                % (topic, qid, link, source_name))
            continue

        # The cited item's own topic must be the topic of the question that
        # cites it, or the link text has to mark the item as a related one.
        primary, secondaries = items[numbers[0]]
        all_topics = {primary, *secondaries}
        for n in numbers[1:]:
            p, s = items[n]
            all_topics.add(p)
            all_topics.update(s)

        if topic not in all_topics:
            marked = any(marker in rest.lower() for marker in RELATED_MARKERS)
            if marked:
                notes.append(
                    "%s  %s\n    link: %s\n    note: the cited item is filed under %s; the "
                    "link marks it as a related item"
                    % (topic, qid, link, ", ".join(sorted(t for t in all_topics if t))))
            else:
                warnings.append(
                    "%s  %s\n    link: %s\n    problem: the cited item is filed under %s in "
                    "%s, not under %s\n    fix: say in the link text that it is a related "
                    "item, or cite an item of this topic"
                    % (topic, qid, link, ", ".join(sorted(t for t in all_topics if t)),
                       source_name, topic))

    return errors, warnings, notes


def collect_links() -> tuple[list[tuple[str, str, str]], int, int]:
    links: list[tuple[str, str, str]] = []
    total = 0
    with_link = 0
    for path in sorted(HQ.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        topic = data.get("topic", path.stem)
        for question in data.get("questions", []):
            total += 1
            link = question.get("examLink")
            if link:
                with_link += 1
                links.append((topic, question.get("id", "?"), link))
    return links, total, with_link


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", action="store_true",
                    help="write project/docs/exam-link-report.json as well")
    args = ap.parse_args()

    links, total, with_link = collect_links()
    errors, warnings, notes = check(links)

    print("exam-link check")
    print("  hard questions: %d, with a link: %d, without: %d"
          % (total, with_link, total - with_link))
    print("  errors: %d, warnings: %d, notes: %d"
          % (len(errors), len(warnings), len(notes)))

    for title, items in (("ERROR", errors), ("WARN ", warnings), ("NOTE ", notes)):
        for item in items:
            print("\n%s %s" % (title, item))

    if args.report:
        report = {
            "questions": total,
            "withLink": with_link,
            "withoutLink": total - with_link,
            "errors": errors,
            "warnings": warnings,
            "notes": notes,
        }
        out = ROOT / "project" / "docs" / "exam-link-report.json"
        out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n",
                       encoding="utf-8")
        print("\nwrote %s" % out.relative_to(ROOT))

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
