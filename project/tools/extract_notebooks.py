"""Dump every course notebook's full content (code + markdown + outputs) to text.

Run with:  .venv/bin/python -I project/tools/extract_notebooks.py
Output: project/extracted/notebooks/<slug>.txt  and  _index.json
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import nbformat

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "project" / "extracted" / "notebooks"
OUT.mkdir(parents=True, exist_ok=True)


def slug(p: Path) -> str:
    return re.sub(r"[^A-Za-z0-9]+", "_", str(p.relative_to(ROOT))).strip("_")[:150]


def render(nb) -> str:
    lines = []
    lines.append(f"# NOTEBOOK: {nb.metadata.get('title', '')}")
    lines.append(f"# kernelspec: {nb.metadata.get('kernelspec', {}).get('display_name', '')}")
    lines.append(f"# cells: {len(nb.cells)}")
    lines.append("")
    for i, c in enumerate(nb.cells):
        kind = c.cell_type
        src = c.source
        lines.append(f"\n{'='*78}\n### CELL {i} [{kind}]\n{'='*78}")
        lines.append(src)
        if kind == "code":
            for o in c.get("outputs", []):
                ot = o.get("output_type")
                if ot == "stream":
                    lines.append(f">> {o.get('name', 'stdout')}:")
                    lines.append(o.get("text", ""))
                elif ot == "execute_result":
                    lines.append(">> result:")
                    lines.append(o.get("data", {}).get("text/plain", ""))
                elif ot == "error":
                    lines.append(f">> ERROR: {o.get('ename')}: {o.get('evalue')}")
                    lines.append("\n".join(o.get("traceback", [])))
                elif ot == "display_data":
                    imgs = o.get("data", {}).get("image/png", "")
                    lines.append(f">> [display_data image, {len(imgs)} b64 chars]")
    return "\n".join(lines)


def main() -> int:
    nbs = sorted(
        p
        for p in ROOT.rglob("*.ipynb")
        if ".git" not in p.parts
        and ".venv" not in p.parts
        and "project" not in p.parts
    )
    index = []
    for p in nbs:
        try:
            nb = nbformat.read(p, as_version=4)
        except Exception as e:
            print(f"READ_FAIL {p}: {e}")
            index.append(
                {"path": str(p.relative_to(ROOT)), "status": f"READ_FAIL: {e}"}
            )
            continue
        text = render(nb)
        s = slug(p)
        (OUT / f"{s}.txt").write_text(text)
        code_cells = sum(1 for c in nb.cells if c.cell_type == "code")
        md_cells = sum(1 for c in nb.cells if c.cell_type == "markdown")
        errs = sum(
            1
            for c in nb.cells
            if c.cell_type == "code"
            for o in c.get("outputs", [])
            if o.get("output_type") == "error"
        )
        imgs = sum(
            1
            for c in nb.cells
            if c.cell_type == "code"
            for o in c.get("outputs", [])
            if "image/png" in o.get("data", {})
        )
        index.append(
            {
                "path": str(p.relative_to(ROOT)),
                "slug": s,
                "text_file": f"project/extracted/notebooks/{s}.txt",
                "cells": len(nb.cells),
                "code_cells": code_cells,
                "md_cells": md_cells,
                "stored_errors": errs,
                "stored_images": imgs,
                "bytes": p.stat().st_size,
                "status": "extracted",
            }
        )
        print(f"{len(nb.cells):>4} cells ({code_cells}c/{md_cells}m) "
              f"err={errs} img={imgs}  {p.relative_to(ROOT)}")

    (OUT / "_index.json").write_text(json.dumps(index, indent=2))
    print(f"\n{len(index)} notebooks -> {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
