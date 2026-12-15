#!/usr/bin/env python3
"""Collect the hard-questions critique into repair briefs.

The critique workflow (``project/tools/wave9-critique-hard-questions.js``) runs
one independent critic per topic and then an adversarial verifier for every
finding the critic reported.  The verifier's job is to REFUTE the finding; a
finding survives only if the verifier could not refute it.

This tool unpacks that transcript and writes:

    project/docs/verify/hard-questions/<slug>.md   one repair brief per topic
    project/docs/verify/hard-questions/findings.json  machine-readable form
    project/docs/verify/hard-questions/_summary.md   the run summary

The repair briefs are what the fix agents read, so they carry, for each
surviving finding: the severity, the category, the question it applies to, the
quoted location, what is wrong, and the concrete repair.

WHY THE TRANSCRIPT AND NOT THE WORKFLOW'S RETURN VALUE
------------------------------------------------------
The workflow's return value is a summary; the findings themselves live in the
agent transcripts, under the session directory, and have to be unpacked from
there.  Two sources exist:

  * ``journal.jsonl``     - one JSON object per event; a "started" event holds
    the agent label, which is how a payload is matched to its topic.
  * ``agent-<id>.jsonl``  - the raw message stream of one agent; the agent
    calls the StructuredOutput tool with its payload as a tool_use INPUT, which
    is ordinary JSON.

The second source holds the payload; the first supplies the label mapping.

USAGE
-----
    .venv/bin/python -I project/tools/collect_hq_critique.py <run_dir> [--dry-run]
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path("/Users/ayushman/02-Resources/Physics")
OUT_DIR = ROOT / "project/docs/verify/hard-questions"

SEVERITY_ORDER = {"MAJOR": 0, "MINOR": 1, "NIT": 2}


def load_journal(run_dir: Path) -> dict[str, str]:
    """agentId -> the label the workflow gave that agent."""
    labels: dict[str, str] = {}
    journal = run_dir / "journal.jsonl"
    if not journal.exists():
        return labels
    for line in journal.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        agent_id = event.get("agentId")
        if not agent_id:
            continue
        if event.get("type") == "started" and event.get("label"):
            labels[agent_id] = event["label"]
    return labels


def structured_payloads(run_dir: Path) -> dict[str, dict]:
    """agentId -> the payload the agent passed to StructuredOutput."""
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
                    name = block.get("name") or ""
                    if name in ("StructuredOutput", "mcp__workflow__StructuredOutput"):
                        inp = block.get("input")
                        if isinstance(inp, dict):
                            payload = inp
        except OSError:
            continue
        if payload is not None:
            out[agent_id] = payload
    return out


def payload_times(run_dir: Path) -> dict[str, float]:
    """agentId -> when that agent's transcript was last written.

    A workflow that is resumed re-runs some agents, so the same finding can
    have been verified twice.  The later verdict is the one that counts, and
    the transcript's mtime is what orders them.
    """
    out: dict[str, float] = {}
    for path in run_dir.glob("agent-*.jsonl"):
        agent_id = path.name[len("agent-"):-len(".jsonl")]
        try:
            out[agent_id] = path.stat().st_mtime
        except OSError:
            continue
    return out


def slug_from_label(label: str, payload: dict) -> str:
    slug = (payload.get("slug") or "").strip()
    if slug:
        return slug
    if ":" in label:
        return label.split(":", 1)[1].strip().split(":")[0]
    return label.strip()


def verdicts_from_payload(payload: dict) -> list[dict]:
    """The verdicts one verifier agent produced.

    Two shapes have to be understood.  The first version of the workflow
    spawned one verifier per finding, and that agent answered with a single
    verdict object.  The current version gives one verifier the whole finding
    list and it answers with an array of verdicts.  A transcript may hold
    either, so both are unpacked here into the same flat list.
    """
    if isinstance(payload.get("verdicts"), list):
        return [v for v in payload["verdicts"] if isinstance(v, dict)]
    if "refuted" in payload:
        return [payload]
    return []


def render_brief(slug: str, findings: list[dict], critic: dict | None) -> str:
    lines = [f"# Hard questions — repair brief: {slug}", ""]
    if critic:
        lines += [
            "*Critic verdict:* %s &nbsp;&nbsp; *questions checked:* %s &nbsp;&nbsp; "
            "*hardest question:* %s" % (critic.get("verdict", "?"),
                                        critic.get("questionsChecked", "?"),
                                        critic.get("hardestTitle", "?")),
            "",
        ]
    if not findings:
        lines += ["No surviving finding: every finding the critic reported was "
                  "refuted by the adversarial verifier.", ""]
        return "\n".join(lines)

    lines += [
        "Every finding below survived an adversarial verification pass: a second "
        "agent tried to refute it and could not. Each entry states where the "
        "defect is, what is wrong, and the concrete repair.",
        "",
        "The file under repair is `project/docs/hard-questions/%s.json`." % slug,
        "",
    ]
    for n, f in enumerate(findings, 1):
        lines += [
            "## F%d — %s" % (n, f.get("severity", "MINOR")),
            "",
            "* **Category:** %s" % f.get("category", "?"),
            "* **Question:** `%s`" % f.get("questionId", "?"),
            "* **Where:** %s" % f.get("location", "?"),
            "",
            "**Problem.** %s" % f.get("problem", ""),
            "",
            "**Fix.** %s" % f.get("fix", ""),
            "",
        ]
        if f.get("reason"):
            lines += ["*Verified by:* %s" % f["reason"], ""]
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir", help="the workflow run directory (the runId folder)")
    ap.add_argument("--dry-run", action="store_true",
                    help="print what would be written and write nothing")
    ap.add_argument("--slugs-only", action="store_true",
                    help="print the topics that have at least one confirmed "
                         "finding, one per line, and write nothing")
    ap.add_argument("--accumulate", action="store_true",
                    help="keep the findings of an earlier run in "
                         "findings.json and _summary.md, so the two artefacts "
                         "describe every run of the pipeline and not only the "
                         "last one.  A topic that this run also critiqued "
                         "replaces its earlier entry.")
    args = ap.parse_args()

    run_dir = Path(args.run_dir).expanduser().resolve()
    if not run_dir.is_dir():
        print("not a directory: %s" % run_dir, file=sys.stderr)
        return 1

    labels = load_journal(run_dir)
    payloads = structured_payloads(run_dir)
    times = payload_times(run_dir)
    if not payloads:
        print("no StructuredOutput payload found in %s" % run_dir, file=sys.stderr)
        return 1

    critiques: dict[str, dict] = {}
    verdicts: dict[str, list[dict]] = {}
    global_payload = None

    for agent_id, payload in payloads.items():
        label = labels.get(agent_id, "")
        if label.startswith("critique:global"):
            global_payload = payload
            continue
        if label.startswith("verify:"):
            slug = (payload.get("slug") or "").strip()
            mtime = times.get(agent_id, 0.0)
            for v in verdicts_from_payload(payload):
                verdicts.setdefault(slug, []).append(dict(v, slug=slug, _mtime=mtime))
            continue
        slug = slug_from_label(label, payload)
        if not slug or "/" in slug:
            continue
        critiques[slug] = payload

    # The verifier payload carries the index of the finding it checked; the
    # critic's own findings array is the canonical order.  A resumed workflow
    # can verify the same finding twice; the later verdict is the one that
    # counts.
    all_findings: dict[str, list[dict]] = {}
    for slug, crit in critiques.items():
        vs = sorted(verdicts.get(slug, []), key=lambda x: x.get("_mtime", 0.0))
        confirmed = []
        for i, f in enumerate(crit.get("findings") or []):
            v = None
            for x in vs:
                if x.get("findingIndex") == i:
                    v = x
            if v is not None and v.get("refuted") is False:
                f = dict(f)
                f["reason"] = v.get("reason", "")
                f["slug"] = slug
                confirmed.append(f)
        confirmed.sort(key=lambda f: (SEVERITY_ORDER.get(f.get("severity", "MINOR"), 3),
                                      f.get("questionId", ""), f.get("location", "")))
        all_findings[slug] = confirmed

    if global_payload:
        all_findings["global"] = sorted(
            (dict(f, slug="global") for f in (global_payload.get("findings") or [])),
            key=lambda f: SEVERITY_ORDER.get(f.get("severity", "MINOR"), 3))

    total = sum(len(v) for v in all_findings.values())
    print("topics critiqued : %d" % len(critiques))
    print("confirmed findings: %d" % total)

    if args.slugs_only:
        # The coordinator needs the list of topics that actually have a
        # repair to do.  A topic whose every finding was refuted has no
        # repair, and sending it to the repair wave would only burn an
        # agent.
        print("\n".join(slug for slug in sorted(all_findings)
                        if slug != "global" and all_findings[slug]))
        return 0

    if args.dry_run:
        for slug in sorted(all_findings):
            print("--- would write %s  (%d finding(s))"
                  % ((OUT_DIR / (slug + ".md")).relative_to(ROOT),
                     len(all_findings[slug])))
        return 0

    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # An earlier run's confirmed findings, when the caller asks for them to
    # be kept.  The pipeline critiques a few topics at a time, so by the end
    # there have been several runs, and the two artefacts are more useful
    # when they describe all of them rather than only the last one.
    earlier: dict[str, list[dict]] = {}
    earlier_runs: list[str] = []
    prev_path = OUT_DIR / "findings.json"
    if args.accumulate and prev_path.exists():
        try:
            prev = json.loads(prev_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            prev = {}
        for f in (prev.get("findings") or []):
            if isinstance(f, dict) and f.get("slug"):
                earlier.setdefault(f["slug"], []).append(f)
        earlier_runs = [str(r) for r in (prev.get("runs") or [])]
        if prev.get("runDir"):
            earlier_runs.append(str(prev["runDir"]))

    merged: dict[str, list[dict]] = dict(earlier)
    merged.update(all_findings)
    all_findings = merged
    total = sum(len(v) for v in all_findings.values())

    written = 0
    for slug in sorted(all_findings):
        text = render_brief(slug, all_findings[slug], critiques.get(slug))
        (OUT_DIR / (slug + ".md")).write_text(text, encoding="utf-8")
        written += 1
        print("wrote %s  (%d finding(s))"
              % ((OUT_DIR / (slug + ".md")).relative_to(ROOT), len(all_findings[slug])))

    runs = earlier_runs + [str(run_dir)]
    # The same run directory can appear twice - once as the old "runDir" key
    # and once as the current run - so the list is de-duplicated, keeping
    # the order.
    seen: set[str] = set()
    runs = [r for r in runs if not (r in seen or seen.add(r))]
    payload = {
        "runDir": str(run_dir),
        "runs": runs,
        "topicsCritiqued": sorted(critiques),
        "totalConfirmed": total,
        "bySlug": {k: len(v) for k, v in sorted(all_findings.items())},
        "findings": [f for slug in sorted(all_findings) for f in all_findings[slug]],
    }
    (OUT_DIR / "findings.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("wrote %s" % (OUT_DIR / "findings.json").relative_to(ROOT))

    lines = ["# Hard-questions critique — run summary", "",
             "*Run directories:*"]
    for r in runs:
        lines.append("  * `%s`" % r)
    lines += ["",
              "*Topics critiqued in this run:* %d" % len(critiques), "",
              "*Confirmed findings (all runs):* %d" % total, "",
              "| Topic | Confirmed findings |", "|---|---|"]
    for slug in sorted(all_findings):
        lines.append("| `%s` | %d |" % (slug, len(all_findings[slug])))
    lines.append("")
    (OUT_DIR / "_summary.md").write_text("\n".join(lines), encoding="utf-8")
    print("wrote %s" % (OUT_DIR / "_summary.md").relative_to(ROOT))
    print("\n%d brief(s) written" % written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
