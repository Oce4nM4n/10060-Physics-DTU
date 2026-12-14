#!/usr/bin/env python3
"""Assess the repair briefs against the files on disk: is the defect still live?

THE QUESTION
------------
Every finding in a repair brief quotes the *defective* text (in the problem
bullet) and the *wanted* text (in the fix bullet).  After a repair wave the
only question that matters is whether the defective text is still in the file.

So the tool extracts both sets of literals and reports, per finding:

    LIVE      a defective literal is still present and no wanted literal is
              -> the repair did not land; look at this one
    FIXED     a wanted literal is present (whether or not the defective one
              also survives - a second occurrence may be legitimate)
    CHECK     neither could be matched - the brief's wording is a description
              rather than a literal, so a human has to look
    NOFILE    the brief names no file we can open

Two brief formats are supported:

  A. ``## Finding N - SEVERITY / category`` with ``- **location:**``,
     ``- **problem:**`` and ``- **fix:**`` bullets (per-topic verifiers);
  B. ``[SEVERITY] category @ path`` followed by ``PROBLEM:`` / ``FIX:``
     blocks (the global verifier).

Usage:
    .venv/bin/python -I project/tools/assess_repair_briefs.py [slug ...]
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BRIEFS = ROOT / "project" / "docs" / "verify" / "repair-briefs"

PATH_RE = re.compile(r"(?:/Users/ayushman/02-Resources/Physics/)?"
                      r"(project/[A-Za-z0-9_./\-]+\.(?:html|ipynb|md|json))")


def parse_a(text):
    out = []
    for part in re.split(r"\n## Finding ", text)[1:]:
        head = part.split("\n", 1)[0].strip()
        loc = prob = fix = ""
        for line in part.split("\n"):
            s = line.strip()
            if s.startswith("- **location:**"):
                loc = s[len("- **location:**"):].strip()
            elif s.startswith("- **problem:**"):
                prob = s[len("- **problem:**"):].strip()
            elif s.startswith("- **fix:**"):
                fix = s[len("- **fix:**"):].strip()
            elif fix and s and not s.startswith("- "):
                fix += " " + s
        out.append((head, loc, prob, fix))
    return out


def parse_b(text):
    out = []
    for blk in re.split(r"\n(?=\[[A-Z]+\])", text):
        m = re.match(r"\[([A-Z]+)\]\s*([^\n@]+)@\s*([^\n]+)\n", blk)
        if not m:
            continue
        sev, cat, loc = m.group(1), m.group(2).strip(), m.group(3).strip()
        pm = re.search(r"\nPROBLEM:(.*?)(?=\nFIX:)", blk, re.S)
        fm = re.search(r"\nFIX:(.*)", blk, re.S)
        out.append(("%s / %s" % (sev, cat), loc,
                    pm.group(1).strip() if pm else "",
                    fm.group(1).strip() if fm else ""))
    return out


def parse(text):
    seen = set()
    out = []
    for h, l, p, f in parse_a(text) + parse_b(text):
        key = (h, l[:80])
        if key in seen:
            continue
        seen.add(key)
        out.append((h, l, p, f))
    return out


def literals(s):
    out = []
    for pat in (r"`([^`]{3,})`", r"'([^']{6,})'", r'"([^"]{6,})"'):
        for m in re.finditer(pat, s):
            out.append(m.group(1))
    bad = ("project/", "/Users/", "http", "**", "…", "...", "e.g.", "verify:")
    return [q for q in out if not q.startswith(bad) and "\n" not in q and len(q) >= 8]


def resolve(paths):
    out = []
    for p in paths:
        p = p.strip().rstrip(".,;")
        cand = Path(p)
        if not cand.is_absolute():
            cand = ROOT / p
        if cand.exists():
            out.append(cand)
    return out


def main() -> int:
    slugs = sys.argv[1:]
    if not slugs:
        slugs = sorted(p.stem for p in BRIEFS.glob("*.md"))
    total = {"LIVE": 0, "FIXED": 0, "CHECK": 0, "NOFILE": 0}
    live_lines = []
    for slug in slugs:
        bp = BRIEFS / ("%s.md" % slug)
        if not bp.exists():
            print("!! no brief for %s" % slug)
            continue
        findings = parse(bp.read_text(encoding="utf-8"))
        print("\n=== %s  (%d findings) ===" % (slug, len(findings)))
        for head, loc, prob, fix in findings:
            paths = PATH_RE.findall(loc) or PATH_RE.findall(prob) or PATH_RE.findall(fix)
            targets = resolve(paths)
            if not targets:
                print("  ?  %-46s (no file named)" % head)
                total["NOFILE"] += 1
                continue
            blob = "\n".join(t.read_text(encoding="utf-8", errors="replace") for t in targets)
            stale = [q for q in literals(prob) if q in blob]
            fresh = [q for q in literals(fix) if q in blob]
            if fresh:
                status = "FIXED"
            elif stale:
                status = "LIVE"
            else:
                status = "CHECK"
            total[status] += 1
            mark = {"LIVE": "!! ", "FIXED": "ok ", "CHECK": "?? ", "NOFILE": "?  "}[status]
            print("  %s %-46s" % (mark, head))
            if status == "LIVE":
                for q in stale[:4]:
                    print("        stale still present: %r" % (q[:110],))
                live_lines.append("%s | %s" % (slug, head))
            elif status == "CHECK":
                print("        (no literal matched; needs a human look)")
    print("\n%s" % ("  ".join("%s=%d" % kv for kv in total.items())))
    if live_lines:
        print("\nLIVE findings (%d):" % len(live_lines))
        for l in live_lines:
            print("  " + l)
    return 0


if __name__ == "__main__":
    sys.exit(main())
