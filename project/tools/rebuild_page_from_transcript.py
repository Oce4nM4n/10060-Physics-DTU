#!/usr/bin/env python3
"""Rebuild a page from a workflow agent's transcript (Write + Edit replay).

WHY
---
The site pages were built by workflow agents that write a skeleton with the
Write tool and then grow it with a long series of Edit calls.  The upstream
model provider is unreliable: an agent whose request is interrupted is
retried, and the retry starts the page again from a skeleton - which
momentarily destroys the finished page on disk.

The transcripts are the authoritative record of what was built.  Every
Write and Edit tool call is stored there with its arguments, so the page can
be reconstructed exactly:

    Write  -> the file becomes the tool's `content`
    Edit   -> the tool's `old_string` is replaced by its `new_string`

This script replays that sequence for one target file and writes the result
to a file of your choice.  It NEVER overwrites the live page unless you pass
--apply, because the agent that is currently rebuilding the page may well
finish it properly.

Run with:
    .venv/bin/python -I project/tools/rebuild_page_from_transcript.py \
        --workflow <workflow-run-dir> --target topics/thermodynamics/index.html \
        --out /tmp/thermodynamics.html

    # list what each agent transcript would produce, without writing anything
    .venv/bin/python -I project/tools/rebuild_page_from_transcript.py \
        --workflow <workflow-run-dir> --target topics/thermodynamics/index.html \
        --list

Exit code 0 when at least one reconstruction succeeded, 1 otherwise.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WF_ROOT = (Path.home() / ".claude/projects/-Users-ayushman-02-Resources-Physics"
           / "c5cf9a5b-abc4-4a78-b0e4-159cbfd1a3cf/subagents/workflows")


def tool_events(path: Path) -> list[dict]:
    """Every tool_use event in a transcript, in order, with its error flag."""
    events: list[dict] = []
    errors: set[str] = set()
    with path.open(encoding="utf-8", errors="replace") as fh:
        for line in fh:
            try:
                rec = json.loads(line)
            except Exception:
                continue
            stack = [rec]
            while stack:
                node = stack.pop()
                if isinstance(node, dict):
                    t = node.get("type")
                    if t == "tool_result":
                        if node.get("is_error"):
                            errors.add(str(node.get("tool_use_id", "")))
                    elif t == "tool_use" and isinstance(node.get("input"), dict):
                        events.append({
                            "id": str(node.get("id", "")),
                            "name": node.get("name"),
                            "input": node["input"],
                        })
                    stack.extend(node.values())
                elif isinstance(node, list):
                    stack.extend(node)
    # the stack walk loses the order, so re-read in file order instead
    ordered: list[dict] = []
    with path.open(encoding="utf-8", errors="replace") as fh:
        for line in fh:
            try:
                rec = json.loads(line)
            except Exception:
                continue
            found: list[dict] = []

            def walk(node):
                if isinstance(node, dict):
                    if node.get("type") == "tool_use" and isinstance(node.get("input"), dict):
                        found.append({
                            "id": str(node.get("id", "")),
                            "name": node.get("name"),
                            "input": node["input"],
                        })
                    for v in node.values():
                        walk(v)
                elif isinstance(node, list):
                    for v in node:
                        walk(v)

            walk(rec)
            ordered.extend(found)
    for ev in ordered:
        ev["failed"] = ev["id"] in errors
    return ordered


def replay(events: list[dict], target_suffix: str) -> tuple[str | None, list[str]]:
    """Replay Write/Edit calls that touch the target file."""
    text: str | None = None
    problems: list[str] = []
    for ev in events:
        inp = ev["input"]
        fp = str(inp.get("file_path", ""))
        if not fp.endswith(target_suffix):
            continue
        name = ev.get("name")
        if name == "Write":
            content = inp.get("content")
            if not isinstance(content, str):
                continue
            if ev.get("failed"):
                problems.append("Write failed (tool reported an error)")
                continue
            text = content
        elif name == "Edit":
            if text is None:
                problems.append("Edit before any Write")
                continue
            old = inp.get("old_string")
            new = inp.get("new_string")
            if not isinstance(old, str) or not isinstance(new, str):
                continue
            if ev.get("failed"):
                problems.append("Edit failed (tool reported an error): "
                                + old.strip().splitlines()[0][:70])
                continue
            if inp.get("replace_all"):
                if old not in text:
                    problems.append("old_string not found (replace_all): "
                                    + old.strip().splitlines()[0][:70])
                    continue
                text = text.replace(old, new)
            else:
                if old not in text:
                    problems.append("old_string not found: "
                                    + old.strip().splitlines()[0][:70])
                    continue
                text = text.replace(old, new, 1)
    return text, problems


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--workflow", required=True,
                    help="workflow run directory name (e.g. wf_e3aadb76-8f8) "
                         "or an absolute path")
    ap.add_argument("--target", required=True,
                    help="path of the file to rebuild, relative to project/web")
    ap.add_argument("--agent", default="",
                    help="restrict to one agent transcript file name")
    ap.add_argument("--out", default="", help="write the result here")
    ap.add_argument("--apply", action="store_true",
                    help="overwrite the live file under project/web")
    ap.add_argument("--list", action="store_true",
                    help="only report what each transcript would produce")
    args = ap.parse_args()

    wf = Path(args.workflow)
    if not wf.is_absolute():
        wf = WF_ROOT / wf
    if not wf.is_dir():
        print("no such workflow directory: " + str(wf), file=sys.stderr)
        return 1

    target = args.target.lstrip("/")
    suffix = "/" + target

    rows = []
    for f in sorted(wf.glob("agent-*.jsonl")):
        if args.agent and args.agent not in f.name:
            continue
        events = tool_events(f)
        if not any(ev["input"].get("file_path", "").endswith(suffix) for ev in events):
            continue
        text, problems = replay(events, suffix)
        rows.append({
            "agent": f.name,
            "bytes": len(text.encode("utf-8")) if text else 0,
            "problems": problems,
            "text": text,
        })

    if not rows:
        print("no transcript touched " + target)
        return 1

    rows.sort(key=lambda r: r["bytes"], reverse=True)
    for r in rows:
        print(f"{r['agent'][:34]:36s} {r['bytes']:8d} bytes  "
              f"{len(r['problems'])} problem(s)")
        for p in r["problems"][:5]:
            print("      " + p)
    if args.list:
        return 0

    best = rows[0]
    if not best["text"]:
        print("the largest reconstruction is empty", file=sys.stderr)
        return 1

    out = Path(args.out) if args.out else (ROOT / "project" / "docs" / "recovered"
                                           / Path(target).name)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(best["text"], encoding="utf-8")
    print(f"wrote {best['bytes']} bytes -> {out}")

    if args.apply:
        live = ROOT / "project" / "web" / target
        live.parent.mkdir(parents=True, exist_ok=True)
        live.write_text(best["text"], encoding="utf-8")
        print(f"applied to {live}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
