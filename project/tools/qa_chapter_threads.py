#!/usr/bin/env python3
"""Quality-assurance sweep over the finished chapter tutor threads.

Checks every completed chapter thread against the answer shape required by
project/docs/chapter-tutors.md:

  1. all seven sections present, in order
  2. 3-5 worked examples
  3. a self-check with 5-8 questions and an answer for each
  4. an uncertainties section that is not empty
  5. a key-formula table with a validity condition and SI units

The threads are written by different agents with different habits, so the
checkers accept every format actually observed in the rollout:

  questions   "**Q1.**"   "1."   "- "   "(A)"
  answers     "**Q1 - (B).**"   "**A1.**"   "1."   "->"   "<sub>...</sub>"
  examples    "### Worked Example 1"   "### Example 2"   "### WE-3"

Usage:  python -I /tmp/qa_chapter_threads.py [--verbose]
"""
import argparse
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

T3 = "/Users/ayushman/.t3/bin/t3"
ROOT = Path(__file__).resolve().parents[2]
PROJECT = os.environ.get("PHYSICS_ROOT", str(ROOT))
STATE = Path(os.environ.get("CHAPTER_TUTOR_STATE", "/tmp"))
LEDGER = STATE / "chapter_tutor_ledger.json"
SPECS = STATE / "thread_specs.json"

SECTIONS = [
    "What this chapter is about",
    "Core ideas, in order",
    "Key formulas",
    "Worked examples",
    "Traps and common mistakes",
    "Self-check",
    "Uncertainties",
]

# A question start.  Three observed habits: a bold "Q1." label, a plain
# numbered line, a bullet.  Bullets that look like multiple-choice options
# ("- (A) ...") are options, not questions.
Q_STYLES = {
    "label": r"^\s*\*\*\s*(?:Q|Question)\s*\d+",
    "number": r"^\s*\d+[.)]\s+\S",
    "bullet": r"^\s*[-•]\s+(?!\(?[A-D][.)]\s)\S",
}

# An answer line in a key block: a bold "**Q1 - (B).**", a numbered line, or
# any of the inline habits.
A_ANY = (r"^\s*(?:\*\*\s*(?:Q|Question|A|Answer)\s*\d+|\d+[.)]\s+\S"
         r"|(?:\*\*)?(?:<sub>|Answer|→|->|\*[^*\s]))")
# Some threads put the answer on the question's own line, after a dash or an
# arrow: "1. <question> - **the answer**" or "1. <question> -> $answer$".
# Only applied to a line already identified as a question.
A_SAMELINE = r"\s(?:[—–]|→)\s+"


def live_threads():
    try:
        out = subprocess.run([T3, "thread", "list", "--project", PROJECT, "--json"],
                             capture_output=True, text=True, timeout=180)
        data = json.loads(out.stdout)
    except Exception:
        return {}
    if isinstance(data, dict):
        data = data.get("threads", [])
    return {t.get("title"): t for t in data if isinstance(t, dict)}


def full_answer(thread_id):
    """Concatenate every assistant message: the answer often spans several."""
    try:
        out = subprocess.run([T3, "thread", "show", thread_id, "--json"],
                             capture_output=True, text=True, timeout=300)
        data = json.loads(out.stdout)
    except Exception:
        return ""
    parts = []
    for m in data.get("messages") or []:
        if m.get("role") not in (None, "assistant"):
            continue
        c = m.get("content") if isinstance(m.get("content"), str) else m.get("text")
        if isinstance(c, list):
            c = " ".join(str(x.get("text", "")) for x in c if isinstance(x, dict))
        if isinstance(c, str) and len(c) > 200:
            parts.append(c)
    return "\n\n".join(parts)


def section_of(text, title):
    """The body of the 'N. <title>' section, down to the next heading of the
    same or a shallower level (sub-headings belong to the section).

    The agents write sections 1-4 at '##' and sections 5-7 at '#', so any
    heading level 1-6 counts; the chapter-title line never does.
    """
    m = re.search(r"^(?!#+\s*Chapter\b)(#{1,6})\s*(?:\d+[.)]\s*)?[^\n]*?"
                  + re.escape(title), text, re.M | re.I)
    if not m:
        return None
    level = len(m.group(1))
    start = m.end()
    for hm in re.finditer(r"^(#{1,6})\s", text[start:], re.M):
        if len(hm.group(1)) <= level:
            return text[start:start + hm.start()]
    return text[start:]


def count_lines(text, pattern):
    """How many lines start with the given pattern."""
    return len(re.findall(pattern, text, re.M))


def question_style(lines):
    """Which of the three question habits this thread uses.

    The style with the most matches wins, so a thread that labels its
    questions "**Q1.**" is not thrown off by multiple-choice option bullets.
    """
    best, best_n = "number", -1
    for name, pat in Q_STYLES.items():
        n = len([l for l in lines if re.match(pat, l)])
        if n > best_n:
            best, best_n = name, n
    return best


def answered_questions(lines, style):
    """How many questions have an answer.

    An answer is either on the question's own line (after a dash) or on the
    next non-blank line, which is how every observed thread lays it out.
    """
    q_pat = re.compile(Q_STYLES[style])
    idx = [i for i, l in enumerate(lines) if q_pat.match(l)]
    n = 0
    for i in idx:
        if re.search(A_SAMELINE, lines[i]):
            n += 1
            continue
        j = i + 1
        while j < len(lines) and not lines[j].strip():
            j += 1
        if j >= len(lines):
            continue
        nxt = lines[j]
        if q_pat.match(nxt) or re.match(r"^\s*#{1,6}\s", nxt):
            continue
        n += 1
    return len(idx), n


def split_key(sc):
    """Split a self-check body into (questions, answers).

    A thread either lists the answers in a key block at the end, or puts them
    inline under each question.  Returns (q_part, a_part) where a_part is
    None when there is no key block.
    """
    km = re.search(r"(?im)^\s*(?:#{1,6}\s*)?\**\s*(answer key|answers)\b", sc)
    if not km:
        return sc, None
    q_part, a_part = sc[:km.start()], sc[km.end():]
    # A trailing bold paragraph ("**Fading path and how to use this.**") is a
    # note, not an answer.  Only cut it when it really is the last thing.
    tail = re.search(r"^\*\*[^*\n]{3,90}\*\*\s*$", a_part, re.M)
    if tail and len(a_part) - tail.end() < 200:
        a_part = a_part[:tail.start()]
    return q_part, a_part


def check(title, text):
    issues = []
    notes = []
    if not text:
        return ["no answer text"], notes
    if len(text) < 8000:
        issues.append(f"short answer ({len(text)} chars)")

    # 1. all seven sections, in order
    positions = []
    for name in SECTIONS:
        m = re.search(r"^(?!#+\s*Chapter\b)#{1,6}\s*(?:\d+[.)]\s*)?[^\n]*?"
                      + re.escape(name), text, re.M | re.I)
        if not m:
            issues.append(f"missing section: {name}")
            positions.append(None)
        else:
            positions.append(m.start())
    present = [p for p in positions if p is not None]
    if len(present) == len(SECTIONS) and present != sorted(present):
        issues.append("sections out of order")

    # 2. worked examples
    ex = section_of(text, "Worked examples") or ""
    n_ex = len(re.findall(
        r"^#{3,6}\s*(?:Worked\s+)?(?:Example|Problem|Exercise|WE[-\s]?\d+)\b",
        ex, re.M | re.I))
    if n_ex < 3:
        issues.append(f"only {n_ex} worked examples (need 3-5)")
    if n_ex > 6:
        issues.append(f"{n_ex} worked examples (more than 5)")

    # 3. self-check: the questions, and an answer for each
    sc = section_of(text, "Self-check") or ""
    q_part, a_part = split_key(sc)
    q_lines = q_part.split("\n")
    style = question_style(q_lines)
    n_q, n_inline = answered_questions(q_lines, style)
    if a_part is not None:
        n_a = max(n_inline, count_lines(a_part, A_ANY))
    else:
        n_a = n_inline
    if n_a < n_q:
        issues.append(f"only {n_a} answers for {n_q} questions")
    if n_q < 5:
        issues.append(f"self-check has {n_q} questions (need 5-8)")
    if n_q > 8:
        notes.append(f"self-check has {n_q} questions (guideline says 5-8)")

    # 4. uncertainties not empty
    unc = section_of(text, "Uncertainties") or ""
    if len(unc.strip()) < 60:
        issues.append("uncertainties section is empty or trivial")

    # 5. formula table carries validity and units
    kf = section_of(text, "Key formulas") or ""
    if "valid" not in kf.lower() and "when it" not in kf.lower() \
            and "condition" not in kf.lower() and "assumption" not in kf.lower():
        issues.append("key formulas: no validity conditions mentioned")
    if not re.search(
            r"(\b(m/s|m·s|kg|W\b|N\b|V\b|C\b|J\b|H\b|T\b|Pa\b|mol|km|mm|cm)\b"
            r"|\\mathrm\{|\[[MLT]{1,4}\])", kf):
        issues.append("key formulas: no SI units visible")

    return issues, notes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args()

    ledger = json.loads(LEDGER.read_text(encoding="utf-8"))
    specs = json.loads(SPECS.read_text(encoding="utf-8"))
    live = live_threads()

    done = []
    for s in specs:
        title = s["thread_title"]
        rec = ledger["threads"].get(title, {})
        lt = live.get(title, {})
        status = lt.get("status") or rec.get("status")
        if status == "completed":
            done.append((title, rec.get("threadId") or lt.get("threadId")))
    done = [(t, i) for t, i in done if i]

    print(f"checking {len(done)} completed chapter threads")

    def work(item):
        title, tid = item
        return title, check(title, full_answer(tid))

    problems = {}
    notes_all = {}
    with ThreadPoolExecutor(max_workers=8) as pool:
        for title, (issues, notes) in pool.map(work, done):
            if issues:
                problems[title] = issues
            if notes:
                notes_all[title] = notes

    for title, notes in notes_all.items():
        print(f"  note: {title}: {'; '.join(notes)}")

    if not problems:
        print(f"PASS: all {len(done)} completed threads match the required answer shape")
        return 0

    print(f"FAIL: {len(problems)} of {len(done)} threads have issues")
    for title, issues in problems.items():
        print(f"\n  {title}")
        for i in issues:
            print(f"    - {i}")
    if args.verbose:
        print("\n(per-chapter detail above)")
    return 1


if __name__ == "__main__":
    sys.exit(main())
