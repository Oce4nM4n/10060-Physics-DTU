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
import re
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
    """The topic a payload belongs to.

    The LABEL is authoritative, not the payload's own ``slug`` field.  A
    verifier agent once answered with ``slug = "rotation-hard-questions-
    adversarial-verification"`` - a description of its own job rather than
    the topic - and the collector keyed the verdicts on it, so every finding
    of that topic was silently dropped and the topic looked clean.

    The label is written by the workflow script, which always knows the
    topic; the payload's slug is written by the agent, which can get it
    wrong.  The payload is used only when the label carries no topic.
    """
    if ":" in label:
        topic = label.split(":", 1)[1].strip().split(":")[0].strip()
        if topic and topic != "global":
            return topic
    slug = (payload.get("slug") or "").strip()
    if slug:
        return slug
    return label.strip()


def payload_role(label: str, payload: dict) -> str:
    """Which table a payload belongs to.

    The LABEL decides, not the shape of the payload.  The repair and
    re-check waves spawn agents whose payload also carries a ``slug``, and
    routing one of those into the critique table would OVERWRITE the real
    critic's payload for that topic - the topic's confirmed findings would
    then vanish from its brief without a word.  A payload with no label at
    all is accepted as a critique only when it carries the ``findings``
    array that only a critic returns.
    """
    if label.startswith("critique:global"):
        return "global"
    if label.startswith("adjudicate:"):
        return "adjudication"
    if label.startswith("verify:"):
        return "verdict"
    if label.startswith("critique:"):
        return "critique" if isinstance(payload.get("findings"), list) else "other"
    if label:
        return "other"
    if isinstance(payload.get("findings"), list):
        return "critique"
    return "other"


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


# The verifier writes a prose reason that opens with its own verdict word.
# The reason is the EVIDENCE and the boolean is the machine-readable copy of
# it, so the two have to agree; when they do not, the finding is undecided.
#
# A verifier once opened two of its reasons with "REFUTED." - and explained
# at length why the finding did not hold - while setting the structured field
# to refuted=false, which means "the finding survives".  The collector read
# the boolean, called the finding confirmed, and wrote a repair brief that
# ordered a repair of a defect the verifier had just rejected.  Reading the
# reason as well as the boolean catches that class of mistake.
PROSE_REFUTED = ("refuted", "not real", "invalid", "wrong")
PROSE_CONFIRMED = ("real", "confirmed", "genuine", "correct")

_REASON_TOKEN = re.compile(r"^\s*\**\s*([A-Za-z][A-Za-z ]{0,24}?)\b")


def prose_verdict(reason: str) -> str | None:
    """The verdict word the verifier's reason opens with, or None.

    Only the FIRST word or two of the reason are read, and only a small
    vocabulary counts.  A reason that opens with something else ("The
    sentence is quoted correctly ...") carries no verdict word and is left
    alone - the boolean then decides, as before.
    """
    m = _REASON_TOKEN.match(reason or "")
    if not m:
        return None
    head = m.group(1).strip().lower()
    for word in PROSE_REFUTED:
        if head.startswith(word):
            return "refuted"
    for word in PROSE_CONFIRMED:
        if head.startswith(word):
            return "confirmed"
    return None


def verdict_conflict(verdict: dict) -> bool:
    """Does the reason contradict the boolean it comes with?

    Both directions matter.  A reason that refutes a finding whose boolean
    says "survives" would order a repair of a defect nobody has; a reason
    that confirms a finding whose boolean says "refuted" would drop a real
    defect silently, which is the failure mode that hid eight findings in
    the first place.
    """
    prose = prose_verdict(verdict.get("reason") or "")
    if prose is None:
        return False
    if prose == "refuted":
        return not bool(verdict.get("refuted"))
    return bool(verdict.get("refuted"))


# --------------------------------------------------------------------------
# Matching an adjudication to the finding it settles
# --------------------------------------------------------------------------
# The hand-over to the adjudication wave carried a findingIndex, and that
# index is the position of the finding in ONE critic's findings array.  The
# critic's array is not stable between runs - a later critique of the same
# topic can insert a finding in front of it - so an index that was correct
# when the wave was launched can point at a different finding by the time
# the verdicts come back.  One of the two heat-pumps adjudications did
# exactly that: its index 3 was the consistency finding that the new run
# listed at index 4.
#
# The verdict's REASON is what says which finding it is about: it quotes the
# finding's own text.  So the match is made on the text, and the number is
# only a tie-break.

_TOKEN_RE = re.compile(r"[a-z0-9]{3,}")


def _tokens(text: str) -> set[str]:
    """The lower-case words of a text, three letters or longer."""
    return set(_TOKEN_RE.findall((text or "").lower()))


def quoted_snippet(text: str) -> str:
    """The first quoted string in a location field."""
    m = re.search(r"'([^']{12,})'|\"([^\"]{12,})\"", text or "")
    if not m:
        return ""
    return (m.group(1) or m.group(2)).strip()


def match_score(finding: dict, adjudication: dict) -> float:
    """How well an adjudication verdict describes a finding.

    A verdict whose reason quotes the finding's own quoted snippet scores
    high; otherwise the share of the finding's words that the reason repeats
    decides.  The scale is deliberately coarse - this is a tie-break, not a
    language model.
    """
    location = finding.get("location") or ""
    snippet = quoted_snippet(location)
    reason = adjudication.get("reason") or ""
    score = 0.0
    if snippet and snippet.lower() in reason.lower():
        score += 2.0
    f_tokens = _tokens(location + " " + (finding.get("problem") or ""))
    if f_tokens:
        score += len(f_tokens & _tokens(reason)) / len(f_tokens)
    return score


# A verdict has to be about the finding clearly enough to act on.
MATCH_FLOOR = 0.5


def assign_adjudications(conflicts: list[dict],
                         adjudications: list[dict]) -> dict[int, dict]:
    """Which conflicting finding does each adjudication verdict settle?

    The answer is a map from the position of a conflicting finding to the
    verdict that settles it.  Every verdict goes to the one finding it
    describes best, and a verdict that describes no finding clearly enough
    settles nothing - an unmatched verdict leaves the finding undecided,
    which is the safe outcome: it is not repaired and it is not dismissed.
    """
    if not conflicts or not adjudications:
        return {}
    scores = [[match_score(f, a) for a in adjudications] for f in conflicts]
    out: dict[int, dict] = {}
    for j in range(len(adjudications)):
        best_i = None
        best = 0.0
        tie = False
        for i in range(len(conflicts)):
            s = scores[i][j]
            if s > best:
                best, best_i, tie = s, i, False
            elif s == best and s > 0:
                tie = True
        if best_i is None or tie or best < MATCH_FLOOR:
            continue
        out[best_i] = adjudications[j]
    return out


def write_atomic(path: Path, text: str) -> None:
    """Write a file so that a reader never sees half of it.

    A repair agent may be reading one of these briefs at the moment the
    collector rewrites it.  A plain write_text truncates the file first, so
    a reader in that window sees an empty or partial brief; writing to a
    temporary file in the same directory and renaming it makes the swap
    atomic.
    """
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(path)


def render_brief(slug: str, findings: list[dict], critic: dict | None,
                 unverified: list[dict] | None = None,
                 conflicting: list[dict] | None = None) -> str:
    lines = [f"# Hard questions — repair brief: {slug}", ""]
    if critic:
        lines += [
            "*Critic verdict:* %s &nbsp;&nbsp; *questions checked:* %s &nbsp;&nbsp; "
            "*hardest question:* %s" % (critic.get("verdict", "?"),
                                        critic.get("questionsChecked", "?"),
                                        critic.get("hardestTitle", "?")),
            "",
        ]
    unverified = unverified or []
    conflicting = conflicting or []
    if not findings:
        if unverified or conflicting:
            # Saying "every finding was refuted" here would be a lie: the
            # verifier simply had not reported yet, or its own reason and its
            # own boolean disagreed.  The topic is not clean, it is undecided.
            lines += [
                "**No confirmed finding yet.** The critic reported %d finding(s); "
                "%d have no verifier verdict yet and %d have a verdict whose "
                "reason contradicts its own boolean.  They are listed at the end "
                "of this brief, but they are NOT confirmed and must not be "
                "repaired on the strength of this brief alone." % (
                    len(unverified) + len(conflicting) + len(findings),
                    len(unverified), len(conflicting)),
                "",
            ]
        else:
            lines += ["No surviving finding: every finding the critic reported was "
                      "refuted by the adversarial verifier.", ""]
            return "\n".join(lines)

    lines += [
        "Every finding below survived an adversarial verification pass: a second "
        "agent tried to refute it and could not. Each entry states where the "
        "defect is, what is wrong, and the concrete repair.",
        "",
        "A finding here may ALREADY have been applied by an earlier repair "
        "wave.  Open the question and check that the defect is still there "
        "before you change anything; if it is gone, say so instead of "
        "repairing it again.",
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

    if unverified:
        lines += [
            "---",
            "",
            "## Not yet verified — do not repair on the strength of this brief",
            "",
            "The critic reported these, but no verdict has been recorded for "
            "them yet: the verifier never reported one (it died, or the wave "
            "never spawned one), and no adjudication has settled them either.  "
            "They are listed so that nothing is silently dropped; a repair "
            "agent must leave them alone unless a verifier or an "
            "adjudication confirms them.",
            "",
        ]
        for n, f in enumerate(unverified, 1):
            lines += [
                "* **U%d** — %s, `%s`: %s" % (
                    n, f.get("severity", "MINOR"), f.get("questionId", "?"),
                    (f.get("problem") or "")[:300]),
                "",
            ]

    if conflicting:
        lines += [
            "---",
            "",
            "## Undecided — the verifier's reason and its own verdict disagree",
            "",
            "For these findings the verifier wrote a reason that refutes (or "
            "confirms) the finding while its structured verdict said the "
            "opposite.  Neither the reason nor the boolean can be trusted, so "
            "the finding is neither confirmed nor refuted.  A repair agent "
            "must leave these alone until an adjudication says which it is.",
            "",
        ]
        for n, f in enumerate(conflicting, 1):
            lines += [
                "* **C%d** — %s, `%s`: %s" % (
                    n, f.get("severity", "MINOR"), f.get("questionId", "?"),
                    (f.get("problem") or "")[:300]),
                "",
                "  * *The verifier's reason:* %s" % (f.get("reason") or "")[:600],
                "",
            ]
    return "\n".join(lines)


def self_test() -> int:
    """Check the verdict-reading rules against the cases that occurred.

    The collector is the only thing between a verifier's words and a repair
    agent's edit, so its reading of a verdict has to be right.  These cases
    are the ones that actually happened in the two critique runs.
    """
    cases = [
        # (reason, refuted, expected conflict)
        ("REAL, verified end to end. (1) Counting every string field ...",
         False, False),
        ("REAL. The string '...' appears verbatim in the file ...",
         False, False),
        ("REFUTED. The sentence is quoted correctly and it is true that ...",
         False, True),
        ("REFUTED. The clause is quoted accurately, but the physics ...",
         False, True),
        ("REFUTED. The arithmetic is right.", True, False),
        ("REAL and unambiguous.", True, True),
        ("The sentence is quoted correctly and it is true that ...",
         False, False),
        ("", False, False),
    ]
    bad = 0
    checks = 0
    for reason, refuted, expected in cases:
        checks += 1
        got = verdict_conflict({"reason": reason, "refuted": refuted})
        if got != expected:
            bad += 1
            print("FAIL  conflict=%s expected=%s  reason=%r"
                  % (got, expected, reason[:60]))
    # the label, not the payload, decides which topic a verdict belongs to
    checks += 1
    if slug_from_label("verify:rotation", {"slug": "rotation-hard-questions-adversarial-verification"}) != "rotation":
        bad += 1
        print("FAIL  the label must decide the topic")
    checks += 1
    if slug_from_label("critique:global", {"slug": "x"}) != "x":
        bad += 1
        print("FAIL  a label with no topic must fall back to the payload")

    # An adjudication has to be matched to the finding it discusses by its
    # text: the index in the hand-over goes stale when a later critique of
    # the same topic inserts a finding in front of it.  These are the two
    # heat-pumps findings, with the index the hand-over actually carried.
    conflicts = [
        {"location": "problem: 'the heat-pump COP read from the manufacturer's "
                     "curve for that band's outdoor and supply temperature' "
                     "(the table has only Band / Heating power / Hours / COP "
                     "columns)",
         "problem": "The problem tells the reader that each band's COP was "
                    "read off a curve at that band's outdoor and supply "
                    "temperature."},
        {"location": "solution: 'The cold period consumes the most electricity "
                     "(its low COP multiplies a large heat demand), so it "
                     "carries the largest weight'",
         "problem": "The relation is stated backwards."},
    ]
    ads = [
        {"reason": "REFUTED - no datum is missing and nothing is contradicted. "
                   "The quoted clause does appear verbatim in HQ-3's problem "
                   "('the heat-pump COP read from the manufacturer's curve for "
                   "that band's outdoor and supply temperature'), and the "
                   "table's columns are indeed only 'Band | Heating power "
                   "P_i | Hours per year t_i | COP K_i'.",
         "refuted": True},
        {"reason": "CONFIRMED - real but NIT-level: the parenthetical states "
                   "the COP relation in the wrong direction. The text exists "
                   "verbatim in HQ-3's solution (c): 'The cold band consumes "
                   "the most electricity (its low COP multiplies a large heat "
                   "demand), so it carries the largest weight'.",
         "refuted": False},
    ]
    assignment = assign_adjudications(conflicts, ads)
    checks += 1
    if assignment.get(0) is not ads[0] or assignment.get(1) is not ads[1]:
        bad += 1
        print("FAIL  the adjudication must be matched by text, not by index")
    # a verdict that describes no finding clearly enough settles nothing
    checks += 1
    if assign_adjudications(conflicts, [{"reason": "No idea.", "refuted": True}]):
        bad += 1
        print("FAIL  an unmatched verdict must settle nothing")

    # An adjudication can also settle a finding whose verifier NEVER
    # reported - the two equations-of-motion findings of the first round, for
    # which the wave9 fan-out died before reaching them.  They are matched
    # by the same text rule.
    unverified_case = [
        {"location": "commonTrap: '1/k_t = sqrt(24) = 4.899'",
         "problem": "The expression is dimensionally incomplete: the brief "
                    "writes 1/k_t = sqrt(24*epsilon/(m*sigma^2)).",
         "_kind": "unverified"},
    ]
    ads2 = [
        {"reason": "CONFIRMED. The quoted text '1/k_t = sqrt(24) = 4.899' does "
                   "appear in HQ-5's commonTrap, and the equation is "
                   "dimensionally incomplete without the epsilon, m and sigma "
                   "factors the brief gives: 1/k_t = sqrt(24*epsilon/(m*sigma^2)).",
         "refuted": False},
    ]
    checks += 1
    if assign_adjudications(unverified_case, ads2).get(0) is not ads2[0]:
        bad += 1
        print("FAIL  an adjudication must settle a finding that has no verdict")

    # The label decides which table a payload belongs to.  A repair agent's
    # payload carries a `slug` too, and routing it into the critique table
    # overwrote the real critic's payload for that topic - which silently
    # dropped every confirmed finding of the topic from its brief.
    roles = [
        ("critique:rotation", {"slug": "rotation", "findings": []}, "critique"),
        ("critique:rotation", {"slug": "rotation"}, "other"),
        ("critique:global", {"slug": "x", "findings": []}, "global"),
        ("verify:rotation", {"slug": "rotation", "verdicts": []}, "verdict"),
        ("adjudicate:rotation", {"slug": "rotation", "verdicts": []}, "adjudication"),
        ("repair:rotation", {"slug": "rotation", "findingsFixed": 2}, "other"),
        ("repair:rotation", {"slug": "rotation", "findings": []}, "other"),
        ("recheck:rotation", {"slug": "rotation", "findings": []}, "other"),
        ("", {"slug": "rotation", "findings": []}, "critique"),
        ("", {"slug": "rotation"}, "other"),
    ]
    for label, payload, expected in roles:
        checks += 1
        got = payload_role(label, payload)
        if got != expected:
            bad += 1
            print("FAIL  role=%s expected=%s  label=%r" % (got, expected, label))

    if bad:
        print("\n%d self-test failure(s)" % bad)
        return 1
    print("collector self-test: %d case(s) OK" % checks)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir", nargs="*",
                    help="the workflow run directory (the runId folder).  "
                         "Several directories may be given: the critique, the "
                         "verification and the adjudication of a topic can "
                         "live in different runs, and one run cannot know "
                         "about the others.")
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
    ap.add_argument("--self-test", action="store_true",
                    help="check the verdict-reading rules and exit")
    args = ap.parse_args()

    if args.self_test:
        return self_test()

    if not args.run_dir:
        print("no run directory given", file=sys.stderr)
        return 1

    run_dirs = [Path(r).expanduser().resolve() for r in args.run_dir]
    for run_dir in run_dirs:
        if not run_dir.is_dir():
            print("not a directory: %s" % run_dir, file=sys.stderr)
            return 1

    # Several runs are read into one set of tables.  The agent ids are
    # random, so two runs cannot collide on one.
    labels: dict[str, str] = {}
    payloads: dict[str, dict] = {}
    times: dict[str, float] = {}
    for run_dir in run_dirs:
        labels.update(load_journal(run_dir))
        payloads.update(structured_payloads(run_dir))
        times.update(payload_times(run_dir))
    if not payloads:
        print("no StructuredOutput payload found in %s"
              % ", ".join(str(r) for r in run_dirs), file=sys.stderr)
        return 1

    critiques: dict[str, dict] = {}
    verdicts: dict[str, list[dict]] = {}
    adjudications: dict[str, list[dict]] = {}
    global_payload = None

    for agent_id, payload in payloads.items():
        label = labels.get(agent_id, "")
        role = payload_role(label, payload)
        if role == "global":
            global_payload = payload
            continue
        if role == "adjudication":
            # The adjudication of a contested finding: a fresh agent that read
            # the file itself.  Its verdict outranks a self-contradicting
            # verification verdict.
            slug = slug_from_label(label, payload)
            mtime = times.get(agent_id, 0.0)
            for v in verdicts_from_payload(payload):
                adjudications.setdefault(slug, []).append(
                    dict(v, slug=slug, _mtime=mtime))
            continue
        if role == "verdict":
            slug = slug_from_label(label, payload)
            mtime = times.get(agent_id, 0.0)
            for v in verdicts_from_payload(payload):
                verdicts.setdefault(slug, []).append(dict(v, slug=slug, _mtime=mtime))
            continue
        if role != "critique":
            # A repair or re-check agent, not a critic.  Let it pass.
            continue
        slug = slug_from_label(label, payload)
        if not slug or "/" in slug:
            continue
        critiques[slug] = payload

    # The verifier payload carries the index of the finding it checked; the
    # critic's own findings array is the canonical order.  A resumed workflow
    # can verify the same finding twice; the later verdict is the one that
    # counts.
    #
    # A finding the critic reported but for which no verdict exists is NOT
    # refuted and NOT confirmed: the verifier had not reported yet.  Keeping
    # the two apart matters, because a topic whose verifier is still running
    # otherwise looks exactly like a clean topic.
    #
    # A third case exists: the verifier reported a verdict whose own reason
    # contradicts its own boolean.  That finding is undecided too - it must
    # not be repaired, and it must not be counted as refuted either.
    all_findings: dict[str, list[dict]] = {}
    all_unverified: dict[str, list[dict]] = {}
    all_conflicting: dict[str, list[dict]] = {}
    for slug, crit in critiques.items():
        vs = sorted(verdicts.get(slug, []), key=lambda x: x.get("_mtime", 0.0))
        ads = sorted(adjudications.get(slug, []), key=lambda x: x.get("_mtime", 0.0))
        confirmed = []
        # Everything that is neither confirmed nor dismissed is UNDECIDED,
        # and undecided comes in two kinds:
        #
        #   unverified - the verifier never reported a verdict for this
        #                finding (it died, or the wave never spawned one);
        #   conflict   - the verifier reported a verdict whose own reason
        #                contradicts its own boolean.
        #
        # Both are settled the same way, by an adjudication that read the
        # file itself.  A finding the adjudication refuted is dismissed; one
        # it confirmed is repaired; one it does not match stays undecided and
        # is never repaired.
        undecided: list[dict] = []
        for i, f in enumerate(crit.get("findings") or []):
            v = None
            for x in vs:
                if x.get("findingIndex") == i:
                    v = x
            if v is None:
                undecided.append(dict(f, slug=slug, findingIndex=i,
                                      _kind="unverified"))
                continue
            if verdict_conflict(v):
                # The verification is self-contradictory.  An adjudication
                # settles it - but the adjudication is matched below, on the
                # text of the finding, not on this index.
                undecided.append(dict(f, slug=slug, findingIndex=i,
                                      reason=v.get("reason", ""),
                                      _kind="conflict"))
                continue
            if v.get("refuted") is False:
                f = dict(f)
                f["reason"] = v.get("reason", "")
                f["slug"] = slug
                f["findingIndex"] = i
                confirmed.append(f)

        assignment = assign_adjudications(undecided, ads)
        unverified: list[dict] = []
        conflicting: list[dict] = []
        for k, f in enumerate(undecided):
            a = assignment.get(k)
            if a is None or verdict_conflict(a):
                if f.get("_kind") == "conflict":
                    conflicting.append(f)
                else:
                    unverified.append(f)
                continue
            if a.get("refuted") is False:
                g = dict(f)
                g["reason"] = a.get("reason", "")
                g["adjudicated"] = True
                g.pop("_kind", None)
                confirmed.append(g)
        confirmed.sort(key=lambda f: (SEVERITY_ORDER.get(f.get("severity", "MINOR"), 3),
                                      f.get("questionId", ""), f.get("location", "")))
        all_findings[slug] = confirmed
        all_unverified[slug] = unverified
        all_conflicting[slug] = conflicting

    if global_payload:
        all_findings["global"] = sorted(
            (dict(f, slug="global") for f in (global_payload.get("findings") or [])),
            key=lambda f: SEVERITY_ORDER.get(f.get("severity", "MINOR"), 3))

    total = sum(len(v) for v in all_findings.values())
    pending = sum(len(v) for v in all_unverified.values())
    conflicted = sum(len(v) for v in all_conflicting.values())
    print("topics critiqued : %d" % len(critiques))
    print("confirmed findings: %d" % total)
    if pending:
        print("awaiting a verdict: %d finding(s) in %d topic(s)"
              % (pending, sum(1 for v in all_unverified.values() if v)))
    if conflicted:
        print("UNDECIDED (verdict contradicts itself): %d finding(s) in %d topic(s)"
              % (conflicted, sum(1 for v in all_conflicting.values() if v)))

    if args.slugs_only:
        # The coordinator needs the list of topics that actually have a
        # repair to do.  A topic whose every finding was refuted has no
        # repair, and sending it to the repair wave would only burn an
        # agent.  A topic whose verifier has not reported yet is NOT in the
        # list either: its findings are not confirmed, so repairing them
        # would be acting on an unverified claim.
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
        text = render_brief(slug, all_findings[slug], critiques.get(slug),
                             all_unverified.get(slug),
                             all_conflicting.get(slug))
        write_atomic(OUT_DIR / (slug + ".md"), text)
        written += 1
        print("wrote %s  (%d finding(s))"
              % ((OUT_DIR / (slug + ".md")).relative_to(ROOT), len(all_findings[slug])))

    runs = earlier_runs + [str(r) for r in run_dirs]
    # The same run directory can appear twice - once as the old "runDir" key
    # and once as the current run - so the list is de-duplicated, keeping
    # the order.
    seen: set[str] = set()
    runs = [r for r in runs if not (r in seen or seen.add(r))]
    payload = {
        "runDir": str(run_dirs[-1]),
        "runs": runs,
        "topicsCritiqued": sorted(critiques),
        "totalConfirmed": total,
        "bySlug": {k: len(v) for k, v in sorted(all_findings.items())},
        "findings": [f for slug in sorted(all_findings) for f in all_findings[slug]],
        "awaitingVerdict": {k: len(v) for k, v in sorted(all_unverified.items()) if v},
        "unverifiedFindings": [f for slug in sorted(all_unverified)
                               for f in all_unverified[slug]],
        "undecidedVerdict": {k: len(v) for k, v in sorted(all_conflicting.items()) if v},
        "undecidedFindings": [f for slug in sorted(all_conflicting)
                              for f in all_conflicting[slug]],
    }
    write_atomic(OUT_DIR / "findings.json",
                 json.dumps(payload, indent=2, ensure_ascii=False) + "\n")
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
    if all_unverified:
        pending_total = sum(len(v) for v in all_unverified.values())
        lines += ["## Awaiting a verdict", "",
                  "%d finding(s) the critic reported have no verifier verdict "
                  "yet.  They are neither confirmed nor refuted and must not be "
                  "repaired until a verifier confirms them." % pending_total, "",
                  "| Topic | Awaiting a verdict |", "|---|---|"]
        for slug in sorted(all_unverified):
            if all_unverified[slug]:
                lines.append("| `%s` | %d |" % (slug, len(all_unverified[slug])))
        lines.append("")
    if all_conflicting:
        conflict_total = sum(len(v) for v in all_conflicting.values())
        lines += ["## Undecided — the verifier contradicts itself", "",
                  "%d finding(s) the critic reported have a verifier verdict "
                  "whose reason says the opposite of its own boolean.  The "
                  "reason is the evidence, but the pair cannot both be right, "
                  "so these findings are neither confirmed nor refuted and "
                  "must not be repaired until an adjudication decides them."
                  % conflict_total, "",
                  "| Topic | Undecided |", "|---|---|"]
        for slug in sorted(all_conflicting):
            if all_conflicting[slug]:
                lines.append("| `%s` | %d |" % (slug, len(all_conflicting[slug])))
        lines.append("")
    write_atomic(OUT_DIR / "_summary.md", "\n".join(lines))
    print("wrote %s" % (OUT_DIR / "_summary.md").relative_to(ROOT))
    print("\n%d brief(s) written" % written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
