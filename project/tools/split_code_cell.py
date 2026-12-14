"""Split an over-long code cell in a notebook at an explicit marker line.

WHY
---
CONVENTIONS.md §8 says: "No cell may exceed ~60 lines of code. Break things
up."  Two cells of project/notebooks/Kinematics/kinematics-1d_main.ipynb
broke that rule after the parallel implementation was merged into it (the
bang-bang profile cell and the self-check cell).

WHY NOT AN AUTOMATIC SPLITTER
-----------------------------
Splitting a code cell automatically is dangerous: a split in the middle of a
function definition, a list literal or a multi-line call produces a notebook
that no longer runs, and the breakage only shows up at execution time.  This
tool therefore takes the split point EXPLICITLY - the text of the line that
must start the second cell - and refuses to act if that line is not present.
A split can therefore never be silent, and it can never land in the wrong
place by accident.

Run with:
    .venv/bin/python -I project/tools/split_code_cell.py \
        --notebook project/notebooks/Kinematics/kinematics-1d_main.ipynb \
        --cell 15 --before "# --- the triangular case"

    .venv/bin/python -I project/tools/split_code_cell.py --check
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# The splits this project needs.  Each entry names the notebook, the FIRST
# LINE of the cell that must be split, and the marker that starts the second
# half.  The cell index is resolved by content, so the list stays valid when
# other cells are inserted above it.
PLANNED_SPLITS = [
    {
        "notebook": "project/notebooks/Kinematics/kinematics-1d_main.ipynb",
        "cell_startswith": "5.3b  The bang-bang (time-optimal) profile",
        "before": "# --- the triangular case",
    },
    {
        "notebook": "project/notebooks/Kinematics/kinematics-1d_main.ipynb",
        "cell_startswith": "The self-check: checks 01-05",
        "before": "# 15 -- the landing time found a second way",
    },
]


def src_of(cell: dict) -> str:
    s = cell.get("source", "")
    return "".join(s) if isinstance(s, list) else s


def set_src(cell: dict, text: str) -> None:
    lines = text.split("\n")
    cell["source"] = [line + "\n" for line in lines[:-1]] + ([lines[-1]] if lines else [])


def split_cell(cell: dict, marker: str) -> tuple[dict, dict]:
    """Split a code cell into two at the line containing `marker`."""
    text = src_of(cell)
    lines = text.split("\n")
    hits = [i for i, line in enumerate(lines) if line.startswith(marker)]
    if len(hits) != 1:
        raise SystemExit(
            f"the marker {marker!r} must occur exactly once at the start of a "
            f"line; it occurs {len(hits)} times")
    cut = hits[0]
    head = "\n".join(lines[:cut]).rstrip("\n")
    tail = "\n".join(lines[cut:]).rstrip("\n")
    if not head or not tail:
        raise SystemExit("the split would produce an empty cell")
    first = dict(cell)
    set_src(first, head)
    second = dict(cell)
    set_src(second, tail)
    # the two halves must stay independent: no cell may depend on an
    # execution count, so both keep the original's (probably null) value
    second["execution_count"] = None
    second["outputs"] = []
    return first, second


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--notebook", help="path of the notebook to split")
    ap.add_argument("--cell", type=int, help="index of the code cell to split")
    ap.add_argument("--before", help="marker that starts the second half")
    ap.add_argument("--check", action="store_true",
                    help="report the planned splits without changing anything")
    args = ap.parse_args()

    if args.notebook and args.cell is not None and args.before:
        path = ROOT / args.notebook
        nb = json.loads(path.read_text(encoding="utf-8"))
        cell = nb["cells"][args.cell]
        if cell.get("cell_type") != "code":
            raise SystemExit(f"cell {args.cell} is not a code cell")
        first, second = split_cell(cell, args.before)
        nb["cells"][args.cell:args.cell + 1] = [first, second]
        path.write_text(json.dumps(nb, indent=1, ensure_ascii=False) + "\n",
                        encoding="utf-8")
        print(f"{path.name}: split cell {args.cell} into "
              f"{len(src_of(first).splitlines())} + "
              f"{len(src_of(second).splitlines())} lines")
        return 0

    if args.notebook or args.cell is not None or args.before:
        raise SystemExit("--notebook, --cell and --before must be given together")

    print("planned splits:")
    for plan in PLANNED_SPLITS:
        path = ROOT / plan["notebook"]
        if not path.exists():
            print(f"  --   {path.name}: not present, skipped")
            continue
        nb = json.loads(path.read_text(encoding="utf-8"))
        # Locate the cell by the MARKER, not by its docstring: several cells
        # of a notebook can share a docstring, and the marker is what the
        # split actually keys on.
        target = None
        for i, c in enumerate(nb["cells"]):
            if any(line.startswith(plan["before"])
                   for line in src_of(c).splitlines()):
                target = i
                break
        if target is None:
            print(f"  --   {path.name}: cell {plan['cell_startswith']!r} not found")
            continue
        n = len(src_of(nb["cells"][target]).splitlines())
        hits = sum(1 for line in src_of(nb["cells"][target]).splitlines()
                   if line.startswith(plan["before"]))
        print(f"  {'OK  ' if hits == 1 else 'BAD '} {path.name} cell {target}: "
              f"{n} lines, marker {plan['before']!r} found {hits}x")
    return 0


if __name__ == "__main__":
    sys.exit(main())
