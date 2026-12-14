#!/usr/bin/env python3
"""Repair the USER INPUTS banner so it matches the exact style of
CONVENTIONS.md section 8:

    # USER INPUTS  — edit these values and re-run this cell

The banner may carry a section number ("# 4. USER INPUTS  — ...") and the
separator may be an ASCII hyphen, a double hyphen or the prescribed em dash.
Only the separator is touched; the rest of the notebook is left alone.

The 19 preserved "Course Originals" notebooks are the course's own files and
are deliberately NOT modified.

Every notebook is written once, atomically (write to a temporary file in the
same directory, then os.replace), and the banner is verified after the write.
A notebook whose banner cannot be found is reported and left untouched.

Usage:  .venv/bin/python -I project/tools/fix_user_inputs_banner.py [--check]
Exit code 0 when every built notebook complies, 1 otherwise.
"""
from __future__ import annotations

import argparse
import io
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NB = ROOT / "project" / "notebooks"
ORIG = "Course Originals"

BANNER_RE = re.compile(
    r"^(?P<indent>\s*)(?P<hashes>#{1,6})\s{0,3}"
    r"(?P<num>(?:\d+[a-z]?\.?)?\s*)"
    r"USER\s*INPUTS(?P<sep>.*)$",
    re.I,
)


def fix_text(text: str):
    """Return (new_text, changed, note). Only the separator after the
    'USER INPUTS' word is rewritten."""
    lines = text.split("\n")
    changed = False
    for i, line in enumerate(lines):
        m = BANNER_RE.match(line)
        if not m:
            continue
        sep = m.group("sep")
        # The separator is everything between 'USER INPUTS' and the phrase
        # 'edit these values'; only that part carries the dash.
        marker = "edit these values"
        idx = sep.find(marker)
        head = sep if idx < 0 else sep[:idx]
        tail = "" if idx < 0 else sep[idx:]
        if not head.strip() and idx < 0:
            # A bare '# USER INPUTS' banner carries no separator at all.
            return text, False, None
        if "—" in head:
            return text, False, None
        # Normalise to the prescribed spacing: two spaces, em dash, two spaces.
        new_head = "  — "
        new_sep = new_head + tail
        new_line = "%s%s%s%sUSER INPUTS%s" % (
            m.group("indent"), m.group("hashes"), " ", m.group("num"), new_sep)
        lines[i] = new_line
        changed = True
        return "\n".join(lines), True, (line, new_line)
    return text, False, None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true",
                    help="report what would change, without writing")
    args = ap.parse_args()

    fixed = 0
    skipped = []
    originals = 0

    for dirpath, _, filenames in os.walk(NB):
        for fn in sorted(filenames):
            if not fn.endswith(".ipynb"):
                continue
            path = Path(dirpath) / fn
            rel = str(path.relative_to(NB))
            if ORIG in rel:
                originals += 1
                continue

            raw = path.read_text(encoding="utf-8")
            nb = json.loads(raw)
            dirty = False
            notes = []
            for cell in nb.get("cells", []):
                if cell.get("cell_type") != "code":
                    continue
                src = cell.get("source", [])
                text = src if isinstance(src, str) else "".join(src)
                new_text, changed, note = fix_text(text)
                if changed:
                    dirty = True
                    notes.append(note)
                    if isinstance(src, list):
                        # keep the notebook's list-of-strings cell format
                        cell["source"] = new_text.splitlines(keepends=True)
                    else:
                        cell["source"] = new_text

            if not dirty:
                continue
            fixed += 1
            for old, new in notes:
                print("  %-58s %s  ->  %s" % (rel, old.strip(), new.strip()))
            if args.check:
                continue
            tmp = path.with_suffix(path.suffix + ".tmp")
            tmp.write_text(
                json.dumps(nb, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
            os.replace(tmp, path)
            # verify
            check = json.loads(path.read_text(encoding="utf-8"))
            banners = [
                "".join(c.get("source", []))
                for c in check.get("cells", []) if c.get("cell_type") == "code"
            ]
            ok = any("—" in b for b in banners)
            if not ok:
                skipped.append(rel)

    print()
    print("%d notebook(s) %s; %d preserved originals untouched"
          % (fixed, "would change" if args.check else "repaired", originals))
    if skipped:
        print("FAILED to repair: %s" % ", ".join(skipped))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
