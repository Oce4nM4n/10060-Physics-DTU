"""Check (and regenerate) the curriculum prerequisite edges.

project/docs/prerequisites.json is the single machine-readable source for the
prerequisite relation.  It is mirrored twice, and this script keeps both
mirrors honest:

  * the ASCII diagram in project/docs/CURRICULUM.md section 2 ("Cross-topic
    prerequisite edges") — kept for readability;
  * a generated edge table immediately below that diagram — authoritative and
    machine-checked.

With --apply the generated table is rewritten from the JSON; without it the
script only checks and reports.  The checks are:

  * every endpoint is a real topic;
  * no edge is a self-loop and no edge is repeated;
  * the relation is acyclic;
  * every topic that appears in the hand-drawn diagram is an edge endpoint;
  * the generated table in CURRICULUM.md is byte-identical to the one this
    script generates from the JSON.

Run with:
    .venv/bin/python -I project/tools/check_prerequisites.py
    .venv/bin/python -I project/tools/check_prerequisites.py --apply

Exit code 0 when everything agrees, 1 otherwise.  A report is written to
project/docs/prerequisite-check-report.json.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "project" / "docs"
PREREQ = DOCS / "prerequisites.json"
CURRICULUM = DOCS / "CURRICULUM.md"
REPORT = DOCS / "prerequisite-check-report.json"

BEGIN = "<!-- BEGIN GENERATED prerequisite table -->"
END = "<!-- END GENERATED prerequisite table -->"

SLUG_RE = re.compile(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*")


def edge_table(edges: list[tuple[str, str]]) -> str:
    out = [BEGIN, "", "The table below is **generated** from "
           "`project/docs/prerequisites.json` by "
           "`project/tools/check_prerequisites.py --apply`; it is the "
           "authoritative list. The diagram above is kept for readability.", "",
           "| prerequisite | → | topic |", "|---|---|---|"]
    for a, b in edges:
        out.append("| `%s` | → | `%s` |" % (a, b))
    out.append("")
    out.append(END)
    return "\n".join(out)


def main() -> int:
    apply = "--apply" in sys.argv
    problems: list[str] = []

    data = json.loads(PREREQ.read_text(encoding="utf-8"))
    edges = [tuple(e) for e in data["edges"]]

    slugs = sorted(p.name for p in (ROOT / "project" / "web" / "topics").iterdir()
                   if (p / "index.html").exists())

    seen = set()
    for a, b in edges:
        if a not in slugs:
            problems.append("edge %s -> %s: %s is not a topic" % (a, b, a))
        if b not in slugs:
            problems.append("edge %s -> %s: %s is not a topic" % (a, b, b))
        if a == b:
            problems.append("edge %s -> %s: self-loop" % (a, b))
        if (a, b) in seen:
            problems.append("edge %s -> %s: repeated" % (a, b))
        seen.add((a, b))

    # ---- the diagram and the generated table in CURRICULUM.md -----------
    text = CURRICULUM.read_text(encoding="utf-8")
    i = text.index("### Cross-topic prerequisite edges")
    j = text.index("\n## ", i)
    section = text[i:j]
    fence = re.search(r"```.*?\n(.*?)```", section, re.S)
    block = fence.group(1) if fence else ""
    # The diagram carries prose annotations in parentheses ("(methods for
    # every topic)", "(via work-and-energy, rotation, gravitation)").  They
    # are removed first, otherwise their words look like topic names.
    clean = re.sub(r"\([^)]*\)", " ", block)
    box = r"[─│┌┐└┘├┤┬┴┼▲▼►◄]"
    mentioned = set()
    for m in SLUG_RE.finditer(clean):
        tok = m.group(0)
        if "-" in tok:
            mentioned.add(tok)
            continue
        before = clean[max(0, m.start() - 4):m.start()]
        after = clean[m.end():m.end() + 4]
        if re.search(box, before) or re.search(box, after):
            mentioned.add(tok)
    in_json = {s for e in edges for s in e}
    for slug in sorted(mentioned - in_json):
        problems.append("the diagram mentions %s but no edge uses it" % slug)
    for slug in sorted(in_json - mentioned):
        problems.append("%s is an edge endpoint but the diagram never names it" % slug)

    want = edge_table(edges)
    if BEGIN in text and END in text:
        got = text[text.index(BEGIN):text.index(END) + len(END)]
        if got != want:
            problems.append("the generated prerequisite table in CURRICULUM.md is "
                            "out of date (run check_prerequisites.py --apply)")
            if apply:
                text = text.replace(got, want)
    else:
        problems.append("CURRICULUM.md has no generated prerequisite table")
        if apply:
            k = text.index("\n## ", i)
            text = text[:k] + "\n\n" + want + "\n" + text[k:]

    # every topic must appear in the relation
    isolated = [s for s in slugs if s not in in_json]
    if isolated:
        problems.append("topics with no prerequisite edge at all: %s"
                        % ", ".join(isolated))

    # ---- the relation must be acyclic -----------------------------------
    adj: dict[str, list[str]] = {}
    for a, b in edges:
        adj.setdefault(a, []).append(b)
    state: dict[str, int] = {}

    def visit(n: str) -> None:
        state[n] = 1
        for m in adj.get(n, []):
            if state.get(m) == 1:
                problems.append("cycle: %s -> %s" % (n, m))
            elif state.get(m, 0) == 0:
                visit(m)
        state[n] = 2

    for s in slugs:
        if state.get(s, 0) == 0:
            visit(s)

    if apply:
        tmp = CURRICULUM.with_suffix(".md.tmp")
        tmp.write_text(text, encoding="utf-8")
        tmp.replace(CURRICULUM)

    report = {
        "edges": len(edges),
        "topics": len(slugs),
        "applied": apply,
        "problems": problems,
        "ok": not problems,
    }
    REPORT.write_text(json.dumps(report, indent=2), encoding="utf-8")

    if problems:
        print("prerequisite check: %d problem(s)" % len(problems))
        for p in problems:
            print("  - " + p)
        print("report -> " + str(REPORT.relative_to(ROOT)))
        return 1
    print("prerequisite check: %d edges over %d topics, diagram and table agree, "
          "acyclic" % (len(edges), len(slugs)))
    print("report -> " + str(REPORT.relative_to(ROOT)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
