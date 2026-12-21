#!/usr/bin/env python3
"""Build a compact, offline-capable search index for the exam companion.

Reads project/web/search-index.json (full-site index, 2,581 records) and emits
project/web/exams/search-data.json containing only the records useful in an
exam: formulas (equation + explanation + when-to-use), exam strategy/trap
records and the Exam Day Kit sections, grouped by topic.

The emitted file is small enough to inline in a page, so the scoped lookup
works directly from file:// with no network access.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WEB = ROOT / "project" / "web"
INDEX = WEB / "search-index.json"
OUT = WEB / "exams" / "search-data.json"

# Records we keep for the in-exam scoped lookup.
KEEP_TYPES = {"formula", "exam", "exam_mode"}

# Field order for the compact record.
FIELDS = ["id", "type", "topic", "title", "equation", "explanation",
          "whenToUse", "trap", "url", "anchor", "tags"]


def split_body(body: str) -> dict:
    """Pull labelled parts (Interpretation/Assumptions/When to use/Trap/Terms)
    out of a formula body string. Returns whatever labels are present."""
    parts: dict = {}
    # Normalise the delimiter used between the equation and the prose.
    body = body.replace(" | ", "\n")
    for label in ("Interpretation", "Assumptions", "When to use", "Trap", "Terms"):
        m = re.search(label + r"\s*:\s*(.*?)(?=\n[A-Z][a-z]+(?:\s+[a-z]+)*\s*:|$)",
                      body, re.S)
        if m:
            val = m.group(1).strip()
            # Stop at the next section marker if it leaked in.
            parts[label] = re.sub(r"\s+", " ", val)
    return parts


def compact(it: dict) -> dict | None:
    topic = it.get("topic") or ""
    typ = it.get("type")
    if typ not in KEEP_TYPES:
        return None
    body = it.get("body") or ""
    parts = split_body(body) if typ == "formula" else {}
    equation = it.get("meta", {}).get("equation") or ""
    if not equation and typ == "formula":
        # Fall back to the title (which usually holds the LaTeX equation).
        equation = it.get("title") or ""
    rec = {
        "id": it.get("id", ""),
        "type": typ,
        "topic": topic,
        "title": it.get("title", "") or "",
        "equation": equation,
        "explanation": parts.get("Interpretation") or it.get("explanation") or "",
        "whenToUse": parts.get("When to use") or "",
        "trap": parts.get("Trap") or "",
        "url": it.get("url", "") or "",
        "anchor": it.get("anchor", "") or "",
        "tags": it.get("tags") or [],
    }
    return rec


def group_by_topic(recs: list[dict]) -> dict:
    grouped: dict = {}
    for r in recs:
        grouped.setdefault(r["topic"] or "_general", []).append(r)
    return grouped


def main() -> int:
    data = json.loads(INDEX.read_text(encoding="utf-8"))
    items = data.get("items", [])
    recs = [r for r in (compact(it) for it in items) if r]
    recs.sort(key=lambda r: (r["topic"], r["type"], r["title"]))
    out = {
        "version": 1,
        "count": len(recs),
        "byTopic": group_by_topic(recs),
        "all": recs,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, separators=(",", ":")), encoding="utf-8")
    print(f"wrote {OUT}  ({len(recs)} records, "
          f"{OUT.stat().st_size / 1024:.1f} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
