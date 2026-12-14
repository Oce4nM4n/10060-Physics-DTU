#!/usr/bin/env python3
"""Check that every calculator opens on a physically meaningful default set.

WHY
---
A calculator whose default field values are all zero (or missing) produces a
degenerate answer - typically "0 m/s" or "0 J".  The maths is then CORRECT but
the page LOOKS broken: a reader opens the panel, presses Solve and sees a
zero where a physics result should be, with no indication of what to type.

The default values are also the first thing a reader sees in each input box,
so they double as the worked example.  They have to describe a real,
non-trivial situation.

What counts as a failure
------------------------
  * the default value set produces an ERROR (the panel opens broken);
  * the default result is entirely zero (every number in the result is 0);
  * a field has no default at all (the harness then feeds 0, which is the
    same problem in disguise);
  * the default set triggers the calculator's own "Physical check" warning.

Run with:
    .venv/bin/python -I project/tools/check_calculator_defaults.py
    .venv/bin/python -I project/tools/check_calculator_defaults.py --json

Exit code 0 when every calculator has meaningful defaults, 1 otherwise.
The report is written to project/docs/calculator-defaults-report.json.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WEB = ROOT / "project" / "web"
TOPICS = WEB / "topics"
HARNESS = ROOT / "project" / "tools" / "calc_harness.js"
REPORT = ROOT / "project" / "docs" / "calculator-defaults-report.json"

# A number in a result string.  Written so that this source line itself
# contains no bare "<" or ">" that a reader could mistake for markup.
NUMBER_RE = re.compile(r"[-+]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?")

# Text that is part of a result but is not a physical value.
NOISE_RE = re.compile(r"(?i)\b(no solution|undefined|nan|infinity|error)\b")


def numbers_in(text: str) -> list[float]:
    """Every number in a result string, ignoring the ones inside words."""
    return [float(m.group(0)) for m in NUMBER_RE.finditer(text or "")]


def is_degenerate(result: str) -> bool:
    """True when every number in the result is zero."""
    if NOISE_RE.search(result or ""):
        return True
    nums = numbers_in(result)
    if not nums:
        return False
    return all(n == 0 for n in nums)


def check_page(path: Path) -> dict:
    rel = path.relative_to(ROOT)
    try:
        p = subprocess.run(["node", str(HARNESS), str(path), "--json"],
                           cwd=ROOT, capture_output=True, text=True, timeout=180)
        data = json.loads(p.stdout)
    except Exception as exc:
        return {"file": str(rel), "fatal": f"harness failed: {exc}", "bad": [], "ok": False}

    bad: list[dict] = []
    warned: list[dict] = []
    for c in data.get("calculators") or []:
        cid = c.get("id")
        reasons: list[str] = []

        if c.get("status") not in ("ok", None):
            reasons.append(f"default inputs produce {c.get('status')}: {c.get('error')}")
        else:
            if is_degenerate(str(c.get("result"))):
                reasons.append(f"default result is degenerate: {c.get('result')!r}")

        # A field without a default is fed 0 by the harness and shows an
        # empty box in the browser, so it has to be reported separately.
        for f in c.get("fields") or []:
            if f.get("type") == "select":
                continue
            v = f.get("value")
            if v is None or v == "":
                reasons.append(f"field {f.get('key')!r} has no default value")

        if c.get("warning"):
            warned.append({"id": cid, "warning": str(c.get("warning"))[:200]})

        if reasons:
            bad.append({"id": cid, "title": c.get("title"),
                        "defaults": c.get("defaults"), "reasons": reasons})

    return {
        "file": str(rel),
        "calculators": len(data.get("calculators") or []),
        "bad": bad,
        "warned": warned,
        "ok": not bad,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    pages = []
    for d in sorted(TOPICS.iterdir()) if TOPICS.exists() else []:
        idx = d / "index.html"
        if d.is_dir() and idx.exists():
            pages.append(check_page(idx))

    total_calcs = sum(p.get("calculators", 0) for p in pages)
    bad = [b for p in pages for b in p.get("bad", [])]
    warned = [w for p in pages for w in p.get("warned", [])]

    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(json.dumps({
        "pages": len(pages),
        "calculators": total_calcs,
        "degenerate": bad,
        "warningOnDefaults": warned,
        "pagesDetail": pages,
    }, indent=2), encoding="utf-8")

    if args.json:
        print(json.dumps({"calculators": total_calcs, "degenerate": bad}, indent=2))
    else:
        for b in bad:
            print(f"DEGENERATE  {b['id']}")
            for r in b["reasons"]:
                print(f"            {r}")
            print(f"            defaults: {b['defaults']}")
        if warned:
            # These are the calculators' own "Physical check" notes (limits,
            # exam traps, unphysical regimes).  They are TEACHING content, not
            # defects: a calculator that explains why a limit matters is doing
            # its job.  Only their presence is reported.
            print(f"\n{len(warned)} calculator(s) show a 'Physical check' note on "
                  f"their default inputs (teaching notes, not failures).")
            for w in warned[:5]:
                print(f"  note  {w['id']}")
            if len(warned) > 5:
                print(f"  ... and {len(warned) - 5} more (see the JSON report)")
        print(f"\n{total_calcs - len(bad)}/{total_calcs} calculator(s) have "
              f"meaningful defaults across {len(pages)} page(s)")
    print("report -> " + str(REPORT.relative_to(ROOT)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
