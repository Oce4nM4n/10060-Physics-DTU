#!/usr/bin/env python3
"""Collect the findings of a verification workflow into project/docs/verify/<slug>.md.

WHY
---
The verification workflow (project/tools/wave3-verify.js) asks one agent per
topic to check a topic page against its brief and report its findings with a
fixed schema.  The workflow's own return value is a summary; the findings
themselves live in the workflow transcript, under the session directory, and
have to be unpacked from there.

The transcript is written by the harness, so the shape of it is not ours to
choose.  There are two places the payload can be read from:

  * ``journal.jsonl``     - one JSON object per event; a "result" event holds
                            the agent's return value as a PYTHON REPR (single
                            quotes, True/False), not as JSON, so it cannot be
                            parsed with json.loads and ast.literal_eval chokes
                            on the escaped quotes inside the prose.
  * ``agent-<id>.jsonl``  - the raw message stream of one agent; the agent
                            calls the StructuredOutput tool with its payload
                            as a tool_use INPUT, which is ordinary JSON.

The second source is the reliable one, so this tool reads the agent
transcripts and falls back to the journal only for the label mapping.

Each topic's findings are written as a Markdown file that the repair workflow
can read without any further parsing:

    project/docs/verify/<slug>.md

Run with:
    .venv/bin/python -I project/tools/collect_verify_findings.py <workflow-dir>

The workflow directory is the ``runId`` folder under
``~/.claude/projects/<project>/<session>/subagents/workflows/``.

Exit code 0 when at least one findings file was written, 1 otherwise.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VERIFY_DIR = ROOT / "project" / "docs" / "verify"

SEVERITY_ORDER = {"CRITICAL": 0, "MAJOR": 1, "MINOR": 2, "NIT": 3}


def load_journal(run_dir: Path) -> tuple[dict[str, str], dict[str, str]]:
    """Return (agentId -> label, agentId -> raw result string)."""
    labels: dict[str, str] = {}
    results: dict[str, str] = {}
    journal = run_dir / "journal.jsonl"
    if not journal.exists():
        return labels, results
    for line in journal.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        etype = event.get("type")
        agent_id = event.get("agentId")
        if not agent_id:
            continue
        if etype == "started" and event.get("label"):
            labels[agent_id] = event["label"]
        elif etype == "result":
            results[agent_id] = event.get("result") or ""
    return labels, results


def structured_payloads(run_dir: Path) -> dict[str, dict]:
    """Return agentId -> the payload the agent passed to StructuredOutput."""
    out: dict[str, dict] = {}
    for path in sorted(run_dir.glob("agent-*.jsonl")):
        agent_id = path.name[len("agent-"):-len(".jsonl")]
        payload = None
        try:
            for line in path.read_text(encoding="utf-8").splitlines():
                if not line.strip():
                    continue
                try:
                    event = json.loads(line)
                except json.JSONDecodeError:
                    continue
                message = event.get("message") or {}
                content = message.get("content")
                if not isinstance(content, list):
                    continue
                for block in content:
                    if block.get("type") != "tool_use":
                        continue
                    name = (block.get("name") or "")
                    if name in ("StructuredOutput", "mcp__workflow__StructuredOutput"):
                        inp = block.get("input")
                        if isinstance(inp, dict):
                            payload = inp
        except OSError:
            continue
        if payload is not None:
            out[agent_id] = payload
    return out


def slug_of(label: str, payload: dict) -> str:
    """The topic slug of a verification agent."""
    slug = (payload.get("slug") or "").strip()
    if slug:
        return slug
    if ":" in label:
        return label.split(":", 1)[1].strip()
    return label.strip()


def render(slug: str, label: str, payload: dict) -> str:
    findings = payload.get("findings") or []
    lines: list[str] = []
    lines.append(f"{label}")
    lines.append(
        f"slug={slug} "
        f"formulas {payload.get('formulasCorrect', '?')}/{payload.get('formulasChecked', '?')} "
        f"calcs {payload.get('calculatorsPassing', '?')}/{payload.get('calculatorsTotal', '?')} "
        f"notebooks {payload.get('notebooksPassing', '?')}"
    )
    lines.append(f"verdict: {payload.get('verdict', 'UNKNOWN')}")
    lines.append("")

    if not findings:
        lines.append("No findings: every checked item passed.")
        lines.append("")
    for finding in findings:
        severity = str(finding.get("severity", "MINOR")).upper()
        category = finding.get("category", "content")
        location = finding.get("location", "")
        lines.append(f"--- [{severity}] {category} @ {location}")
        lines.append(f"PROBLEM: {finding.get('problem', '')}")
        lines.append(f"FIX: {finding.get('fix', '')}")
        lines.append("")

    notes = (payload.get("notes") or "").strip()
    if notes:
        lines.append("--- NOTES")
        lines.append(notes)
        lines.append("")

    limits = payload.get("couldNotCheck") or payload.get("limits") or ""
    if isinstance(limits, list):
        limits = "\n".join(str(x) for x in limits)
    if limits:
        lines.append("--- COULD NOT BE CHECKED")
        lines.append(str(limits).strip())
        lines.append("")

    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir", help="the workflow run directory (the runId folder)")
    ap.add_argument("--dry-run", action="store_true",
                    help="print what would be written and write nothing")
    args = ap.parse_args()

    run_dir = Path(args.run_dir).expanduser().resolve()
    if not run_dir.is_dir():
        print(f"not a directory: {run_dir}", file=sys.stderr)
        return 1

    labels, _ = load_journal(run_dir)
    payloads = structured_payloads(run_dir)
    if not payloads:
        print(f"no StructuredOutput payload found in {run_dir}", file=sys.stderr)
        return 1

    VERIFY_DIR.mkdir(parents=True, exist_ok=True)
    written = 0
    for agent_id, payload in sorted(payloads.items(),
                                    key=lambda kv: (kv[1].get("slug") or labels.get(kv[0], ""))):
        label = labels.get(agent_id, f"verify:{payload.get('slug', 'unknown')}")
        slug = slug_of(label, payload)
        if not slug or not slug.isascii() or "/" in slug:
            continue
        findings = payload.get("findings") or []
        text = render(slug, label, payload)
        target = VERIFY_DIR / f"{slug}.md"
        if args.dry_run:
            print(f"--- would write {target.relative_to(ROOT)} "
                  f"({len(findings)} finding(s))")
            continue
        target.write_text(text, encoding="utf-8")
        written += 1
        print(f"wrote {target.relative_to(ROOT)}  "
              f"({len(findings)} finding(s), verdict {payload.get('verdict', '?')})")

    if args.dry_run:
        print(f"\n{len(payloads)} payload(s) seen")
    else:
        print(f"\n{written} finding file(s) written")
    return 0 if written or args.dry_run else 1


if __name__ == "__main__":
    sys.exit(main())
