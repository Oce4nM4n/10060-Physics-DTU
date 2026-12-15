#!/usr/bin/env python3
"""Check that every piece of maths on the site renders with the vendored KaTeX.

WHY
---
A maths span can be perfectly balanced and still be something KaTeX refuses
to parse.  The one that matters here is a superscript whose base is a
spacing command:

    ``20.0\\,^{\\circ}\\mathrm{C}``

LaTeX accepts it; KaTeX does not — it fails with *"Got group of unknown
type: 'internal'"* and the student is shown the raw source instead of a
degree sign.  The working form puts an empty group in front of the
superscript: ``20.0\\,{}^\\circ\\mathrm{C}``.

This tool finds every maths span in the content and renders it with the
KaTeX build that actually ships with the site, so a rendering defect is
caught here rather than in the browser.

WHAT IT CHECKS
--------------
  * ``project/docs/hard-questions/*.json`` — the question set, field by
    field, using exactly the span rules that ``build_hard_questions.py``
    applies when it writes the page.
  * ``project/docs/topics/*.md`` — the topic briefs.  They are the source the
    exercise index is built from, so a formula that KaTeX refuses there
    reaches ``project/docs/exercise-data.json``.
  * ``project/docs/exercise-data.json`` — the exercise index itself.
  * every built HTML page under ``project/web`` — the text between the
    tags, with ``<code>`` and ``<pre>`` blocks removed, so a topic page
    cannot hide the same defect.

Code is removed before the maths is scanned, in the HTML pages and in the
briefs alike: a brief quotes the calculator's JavaScript in inline code,
and that JavaScript holds template placeholders such as ``${v0}`` whose
dollars would otherwise be paired into nonsense spans.

Run with:

    .venv/bin/python -I project/tools/check_math_render.py

Exit code 0 means every span renders.
"""

from __future__ import annotations

import html as html_mod
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HQ = ROOT / "project" / "docs" / "hard-questions"
BRIEFS = ROOT / "project" / "docs" / "topics"
EXERCISE_DATA = ROOT / "project" / "docs" / "exercise-data.json"
WEB = ROOT / "project" / "web"
RENDER = ROOT / "project" / "tools" / "katex_render.js"

TEXT_FIELDS = ("title", "problem", "solution", "answer", "commonTrap", "examLink")

_TAG = re.compile(r"<[^>]+>")
_CODE_BLOCK = re.compile(r"<(code|pre|script|style)\b[^>]*>.*?</\1>", re.S | re.I)

# Markdown code: a fenced block (``` ... ```) or an inline span (` ... `).
# A brief quotes the calculator's JavaScript inline, and that JavaScript
# holds template placeholders such as ${v0}; the dollars in them would be
# paired into nonsense maths spans.
_MD_FENCE = re.compile(r"^```.*?^```", re.S | re.M)
_MD_INLINE = re.compile(r"`[^`\n]*`")


def scan_math(text: str):
    """The span rules of build_hard_questions.py, as a generator.

    Yields ``(kind, span)`` with kind in {"math", "text"}.
    """
    out = []
    buf = []
    i, n = 0, len(text)
    while i < n:
        if text.startswith("$$", i):
            j = text.find("$$", i + 2)
            if j > 0:
                out.append(("text", "".join(buf)))
                buf = []
                out.append(("math", text[i:j + 2]))
                i = j + 2
                continue
        if text.startswith("\\[", i):
            j = text.find("\\]", i + 2)
            if j > 0:
                out.append(("text", "".join(buf)))
                buf = []
                out.append(("math", text[i:j + 2]))
                i = j + 2
                continue
        if text.startswith("\\(", i):
            j = text.find("\\)", i + 2)
            if j > 0:
                out.append(("text", "".join(buf)))
                buf = []
                out.append(("math", text[i:j + 2]))
                i = j + 2
                continue
        if text[i] == "$":
            j = text.find("$", i + 1)
            if j > i + 1 and "\n" not in text[i:j] \
                    and not text[i + 1].isspace() and not text[j - 1].isspace():
                out.append(("text", "".join(buf)))
                buf = []
                out.append(("math", text[i:j + 1]))
                i = j + 1
                continue
        buf.append(text[i])
        i += 1
    out.append(("text", "".join(buf)))
    return out


def html_spans(page: Path):
    """Every maths span in the visible text of a built page."""
    raw = page.read_text(encoding="utf-8", errors="replace")
    raw = _CODE_BLOCK.sub(" ", raw)
    raw = _TAG.sub(" ", raw)
    text = html_mod.unescape(raw)
    for kind, seg in scan_math(text):
        if kind == "math":
            yield seg


def markdown_spans(path: Path):
    """Every maths span in a brief, with the code removed."""
    raw = path.read_text(encoding="utf-8", errors="replace")
    raw = _MD_FENCE.sub(" ", raw)
    raw = _MD_INLINE.sub(" ", raw)
    for kind, seg in scan_math(raw):
        if kind == "math":
            yield seg


def collect():
    spans = []

    for path in sorted(HQ.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        for q in data.get("questions", []):
            for field in TEXT_FIELDS:
                value = q.get(field)
                if not isinstance(value, str):
                    continue
                for kind, seg in scan_math(value):
                    if kind == "math":
                        spans.append({
                            "where": "%s:%s/%s" % (path.name, q.get("id"), field),
                            "source": seg,
                        })

    for path in sorted(BRIEFS.glob("*.md")):
        rel = path.relative_to(ROOT)
        for seg in markdown_spans(path):
            spans.append({"where": "brief:%s" % rel, "source": seg})

    if EXERCISE_DATA.exists():
        data = json.loads(EXERCISE_DATA.read_text(encoding="utf-8"))
        for row in data.get("exercises", []) if isinstance(data, dict) else data:
            if not isinstance(row, dict):
                continue
            for field in ("answer", "problem", "title"):
                value = row.get(field)
                if not isinstance(value, str):
                    continue
                for kind, seg in scan_math(value):
                    if kind == "math":
                        spans.append({
                            "where": "exercise-data:%s/%s"
                                     % (row.get("id") or row.get("exerciseId"), field),
                            "source": seg,
                        })

    for page in sorted(WEB.rglob("*.html")):
        rel = page.relative_to(ROOT)
        for seg in html_spans(page):
            spans.append({"where": "web:%s" % rel, "source": seg})

    return spans


def main() -> int:
    if not RENDER.exists():
        print("missing %s" % RENDER, file=sys.stderr)
        return 2

    spans = collect()
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False,
                                     encoding="utf-8") as fh:
        json.dump(spans, fh)
        tmp = fh.name

    try:
        proc = subprocess.run([ "node", str(RENDER), tmp],
                              capture_output=True, text=True, check=False)
    finally:
        Path(tmp).unlink(missing_ok=True)

    if proc.returncode != 0:
        print(proc.stderr.strip(), file=sys.stderr)
        return 2

    failures = json.loads(proc.stdout or "[]")

    print("maths spans checked : %d" % len(spans))
    print("render failures     : %d" % len(failures))
    for f in failures:
        print("  ! %s\n      %s\n      %s" % (f["where"], f["source"], f["error"]))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
