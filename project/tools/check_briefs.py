#!/usr/bin/env python3
"""Check that every topic brief exists and has the full 12-section structure.

    .venv/bin/python -I project/tools/check_briefs.py [--verbose]

Exit code 0 when all briefs are present and structurally complete, 1 otherwise.
The brief is the specification the website and notebook builders implement, so a
brief that is missing a section silently produces a page that is missing it too.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DOCS = os.path.join(ROOT, "project", "docs")
TOPICS = os.path.join(DOCS, "topics")

SLUGS = [
    "kinematics-1d", "kinematics-2d", "uncertainties", "forces", "equations-of-motion",
    "work-and-energy", "potential-energy", "energy-conservation", "collisions", "rotation",
    "harmonic-motion", "gravitation", "thermodynamics", "heat-pumps",
    "sustainability-flywheels", "electric-charges-fields", "electric-potential-currents",
    "magnetic-fields-forces", "sources-magnetic-field", "electromagnetic-induction",
    "generators-motors",
]

REQUIRED_SECTIONS = [
    "Topic identity and scope",
    "Concepts",
    "Equation catalogue",
    "Derivations",
    "Problem categories",
    "Common misconceptions and traps",
    "Calculator specifications",
    "Simulation specifications",
    "Exercise index",
    "Notebook plan",
    "Examination relevance",
    "Uncertainties and open questions",
]

SMELLS = [
    ("<!--CONTINUE-->", "truncation marker"),
    ("TODO", "TODO placeholder"),
    ("FIXME", "FIXME placeholder"),
    ("TBD", "TBD placeholder"),
    ("Lorem ipsum", "placeholder text"),
]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args()

    problems: list[str] = []
    rows = []

    for slug in SLUGS:
        path = os.path.join(TOPICS, f"{slug}.md")
        if not os.path.exists(path):
            problems.append(f"{slug}: brief file is MISSING ({path})")
            rows.append((slug, 0, 0, 0, "missing"))
            continue

        text = open(path, encoding="utf-8").read()
        lines = text.count("\n") + 1

        heads = re.findall(r"^##\s+(\d+)\.\s*(.+?)\s*$", text, flags=re.M)
        nums = [int(n) for n, _ in heads]
        titles = [t for _, t in heads]

        # A heading with no body is a placeholder, not a section. Require real
        # content under every required heading.
        bodies: dict[str, int] = {}
        for i, (num, title) in enumerate(heads):
            start = text.find(f"## {num}. {title}")
            end = len(text)
            for j in range(i + 1, len(heads)):
                n2, t2 = heads[j]
                pos = text.find(f"## {n2}. {t2}", start + 1)
                if pos != -1:
                    end = pos
                    break
            bodies[title] = len(text[start:end].strip())

        MIN_BODY = 400  # characters of substance under a section heading

        missing = []
        thin = []
        for want in REQUIRED_SECTIONS:
            match = [t for t in titles if want.lower() in t.lower()]
            if not match:
                missing.append(want)
            elif bodies.get(match[0], 0) < MIN_BODY:
                thin.append(f"{want} ({bodies.get(match[0], 0)} chars)")

        if missing:
            problems.append(f"{slug}: missing section(s) {missing}")
        if thin:
            problems.append(f"{slug}: section(s) present but empty/too thin: {thin}")

        if nums and nums != list(range(1, len(nums) + 1)):
            problems.append(f"{slug}: section numbers are not 1..{len(nums)} (got {nums})")

        for needle, what in SMELLS:
            if needle in text:
                problems.append(f"{slug}: contains {what} ({needle!r})")

        if "PHYSICS_EOF" in text:
            problems.append(f"{slug}: contains a raw heredoc delimiter")

        n_calc = len(re.findall(r"^\s*[-*|]?\s*\*{0,2}id\*{0,2}\s*[:|]", text, flags=re.M))
        n_eq = len(re.findall(r"\$\$", text)) // 2
        if missing:
            status = f"missing {len(missing)} section(s)"
        elif thin:
            status = f"{len(thin)} thin section(s)"
        else:
            status = "ok"
        rows.append((slug, lines, n_eq, n_calc, status))

    width = max(len(r[0]) for r in rows)
    print(f"{'slug'.ljust(width)}  {'lines':>6}  {'eq':>4}  {'fields':>6}  status")
    for slug, lines, n_eq, n_calc, status in rows:
        print(f"{slug.ljust(width)}  {lines:6d}  {n_eq:4d}  {n_calc:6d}  {status}")

    ok = sum(1 for r in rows if r[4] == "ok")
    print(f"\nSUMMARY: {ok}/{len(SLUGS)} briefs present and structurally complete")

    report = {
        "total": len(SLUGS),
        "ok": ok,
        "problems": problems,
        "rows": [
            {"slug": s, "lines": l, "display_equations": e, "id_fields": c, "status": st}
            for s, l, e, c, st in rows
        ],
    }
    out = os.path.join(DOCS, "brief-check-report.json")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(report, fh, indent=2)
    print(f"wrote {out}")

    if problems:
        print(f"\n{len(problems)} PROBLEM(S):")
        for p in problems:
            print("  -", p)
        return 1
    print("no problems")
    return 0


if __name__ == "__main__":
    sys.exit(main())
