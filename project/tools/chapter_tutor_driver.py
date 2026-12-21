#!/usr/bin/env python3
"""Drive the chapter-tutor thread rollout.

Reads the spec list, keeps at most MAX_CONCURRENT chapter threads running at
any moment, and starts the next chapter's thread as soon as a slot frees up.
Threads already created (by the MCP batch) are detected by title and adopted
rather than duplicated.

A ledger of every thread (id, title, status, link, reply size) is written to
/tmp/chapter_tutor_ledger.json so the run is resumable and auditable.

Usage:  python -I /tmp/chapter_tutor_driver.py [--max N] [--only-slug SLUG]
"""
import argparse
import json
import os
import re
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

T3 = str(Path.home() / ".t3" / "bin" / "t3")
ROOT = Path(__file__).resolve().parents[2]
PROJECT = os.environ.get("PHYSICS_ROOT", str(ROOT))
STATE = Path(os.environ.get("CHAPTER_TUTOR_STATE", "/tmp"))
SPECS = STATE / "thread_specs.json"
LEDGER = STATE / "chapter_tutor_ledger.json"
LOG = STATE / "chapter_tutor_driver.log"

PROVIDER = "claudeAgent"
MODEL = "anthropic/nvidia_nim/minimaxai/minimax-m3.1-flash"
EFFORT = "xhigh"

MAX_CONCURRENT = 5
POLL_SECONDS = 15

NUDGE = (
    "Continue: finish the chapter explanation now, following the required answer "
    "shape in project/docs/chapter-tutors.md, and then stop. Do not ask any "
    "question of the student."
)

RETRY_MSG = (
    "Your previous run stopped before the chapter explanation was finished. "
    "Carry on from where you left off: read whatever is left of the chapter text "
    "file, then give the complete, structured explanation of the whole chapter "
    "following the required answer shape in project/docs/chapter-tutors.md, and "
    "then stop. Do not ask any question of the student."
)

MAX_RETRIES = 2
MAX_REPAIRS = 3

# The answer shape required by project/docs/chapter-tutors.md.  A run can
# finish without error and still stop early, so "completed" is not enough:
# these sections must actually be there.
REQUIRED_SECTIONS = [
    "What this chapter is about",
    "Core ideas",
    "Key formulas",
    "Worked examples",
    "Traps",
    "Self-check",
    "Uncertainties",
]

# The required answer shape also asks for 3-5 worked examples.  A chapter can
# carry every heading and still be thin in the worked examples - FOP Chapter 22
# (Electric Fields) shipped with two - so the repair path checks for it too.
MIN_WORKED_EXAMPLES = 3

# How the agents label a worked example: "### Worked Example 1",
# "### Example 2", "### WE-3", "### Problem 4".  The level varies: an agent
# that splits its answer over two messages can carry the second half of the
# examples at level 2, and FOP Chapter 22 does.  A heading that continues an
# earlier example ("## Example 2 (continued)") is not a new example.
WORKED_EXAMPLE_HEADING = (
    r"^#{2,6}\s*(?:Worked\s+)?(?:Example|Problem|Exercise|WE[-\s]?\d+)\b"
    r"(?![^\n]*\bcontinued\b)")

START_ARGS = [
    "--provider", PROVIDER,
    "--model", MODEL,
    "--option", f"effort={EFFORT}",
]


def log(msg):
    line = f"[{time.strftime('%H:%M:%S')}] {msg}"
    print(line, flush=True)
    try:
        with LOG.open("a", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except Exception:
        pass


def t3_run(args, stdin=None, timeout=3600):
    """Run the t3 CLI. Returns (returncode, stdout, stderr)."""
    proc = subprocess.run(
        [T3] + args,
        input=stdin,
        capture_output=True,
        text=True,
        timeout=timeout,
    )
    return proc.returncode, proc.stdout, proc.stderr


def t3_json(args, stdin=None, timeout=3600):
    rc, out, err = t3_run(args, stdin, timeout)
    if rc != 0:
        raise RuntimeError(f"t3 {' '.join(args)} -> rc={rc}: {err[:600]}")
    out = out.strip()
    if not out:
        raise RuntimeError(f"t3 {' '.join(args)} -> empty stdout")
    return json.loads(out)


def existing_threads():
    data = t3_json(["thread", "list", "--project", PROJECT, "--json"], timeout=180)
    return data if isinstance(data, list) else data.get("threads", [])


def spec_key(spec):
    return spec["thread_title"]


def load_ledger():
    if LEDGER.exists():
        try:
            led = json.loads(LEDGER.read_text(encoding="utf-8"))
            led.setdefault("threads", {})
            led.setdefault("done", [])
            led.setdefault("failed", [])
            return led
        except Exception:
            pass
    return {"threads": {}, "done": [], "failed": []}


def save_ledger(ledger):
    tmp = LEDGER.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(ledger, indent=2, ensure_ascii=False), encoding="utf-8")
    tmp.replace(LEDGER)


def reply_of(data):
    reply = data.get("output") or data.get("reply") or data.get("text") or ""
    if isinstance(reply, dict):
        reply = json.dumps(reply, ensure_ascii=False)
    if not reply and isinstance(data.get("messages"), list):
        # the answer can be split over several assistant messages; count them all
        parts = []
        for m in data["messages"]:
            if not isinstance(m, dict):
                continue
            if m.get("role") not in (None, "assistant"):
                continue
            c = m.get("text")
            if not isinstance(c, str):
                c = m.get("content")
            if isinstance(c, list):
                c = " ".join(str(x.get("text", "")) for x in c if isinstance(x, dict))
            if isinstance(c, str) and len(c) > 500:
                parts.append(c)
        reply = "\n\n".join(parts)
    return reply


def answer_text(thread_id):
    """Every assistant message of a thread, concatenated.

    A long explanation is often split over several assistant messages, so the
    whole answer has to be reassembled before it can be judged complete.
    """
    data = t3_json(["thread", "show", thread_id, "--json"], timeout=300)
    parts = []
    for m in data.get("messages") or []:
        if m.get("role") not in (None, "assistant"):
            continue
        c = m.get("content") if isinstance(m.get("content"), str) else m.get("text")
        if isinstance(c, list):
            c = " ".join(str(x.get("text", "")) for x in c if isinstance(x, dict))
        if isinstance(c, str) and len(c) > 200:
            parts.append(c)
    return "\n\n".join(parts)


def section_counts(text):
    """How many times each required section heading appears.

    The agents are inconsistent about heading level: some write sections 1-4
    at ``##`` and sections 5-7 at ``#``.  So any level 1-6 counts, and the
    chapter-title line (``# Chapter 5 - ...``) never does.
    """
    counts = {}
    for name in REQUIRED_SECTIONS:
        pat = r"^(?!#+\s*Chapter\b)#{1,6}\s*(?:\d+[.)]\s*)?[^\n]*?" + re.escape(name)
        counts[name] = len(re.findall(pat, text, re.M | re.I))
    return counts


def missing_sections(text):
    """Which of the required sections are absent from the answer."""
    return [name for name, n in section_counts(text).items() if n == 0]


def required_sections(text):
    """Every required-section heading in the answer, in text order.

    Returns a list of (start, level, name).  The heading has to carry the
    section name right after its number, so a stray '### 2.4 Traps to avoid'
    is not mistaken for the 'Traps' section.
    """
    hits = []
    for name in REQUIRED_SECTIONS:
        pat = (r"^(?!#+\s*Chapter\b)(#{1,6})\s*(?:\d+[.)]\s*)?"
               + re.escape(name) + r"\b")
        for m in re.finditer(pat, text, re.M | re.I):
            hits.append((m.start(), len(m.group(1)), name))
    hits.sort()
    return hits


def section_body(text, title):
    """The body of the thread's current 'N. <title>' section.

    The section ends where the next required section begins - not at the next
    heading of any kind.  An answer is often split over several assistant
    messages, and the split can fall inside a section: FOP Chapter 22
    continues '## Example 2 (continued)' at the top of its second message,
    which is a level-2 heading that would otherwise look like the end of the
    'Worked examples' section and hide examples 3, 4 and 5.

    When a section appears more than once - a later message replacing an
    earlier one - the last version wins: that is the thread's current one.
    """
    hits = required_sections(text)
    idx = [i for i, h in enumerate(hits) if h[2] == title]
    if not idx:
        return None
    i = idx[-1]
    nl = text.find("\n", hits[i][0])
    start = len(text) if nl < 0 else nl + 1
    end = hits[i + 1][0] if i + 1 < len(hits) else len(text)
    return text[start:end]


def worked_example_count(text):
    """How many worked examples the answer carries.

    Only the examples inside the 'Worked examples' section count: an agent
    that explains a concept with a worked illustration in section 2 has not
    delivered the 3-5 worked examples the answer shape asks for.
    """
    body = section_body(text, "Worked examples")
    if body is None:
        return 0
    return len(re.findall(WORKED_EXAMPLE_HEADING, body, re.M | re.I))


def shape_problems(text):
    """Everything wrong with the answer's shape.

    Missing sections and too few worked examples are both defects against
    project/docs/chapter-tutors.md, so both have to be repaired - a thread
    that carries all seven headings can still be too thin to study from.
    """
    problems = []
    for name in missing_sections(text):
        problems.append("the section '" + name + "' is missing")
    n = worked_example_count(text)
    if n < MIN_WORKED_EXAMPLES:
        problems.append(
            "the 'Worked examples' section has only %d example(s); it needs "
            "at least %d" % (n, MIN_WORKED_EXAMPLES))
    return problems


def record_from(data, spec, extra=None):
    thread = data.get("thread") if isinstance(data.get("thread"), dict) else {}
    rec = {
        "threadId": data.get("threadId") or thread.get("threadId") or data.get("id"),
        "title": spec["thread_title"],
        "link": data.get("link") or thread.get("link"),
        "status": data.get("status") or thread.get("status"),
        "reply_chars": len(reply_of(data)),
        "book": spec["book"],
        "chapter": spec["chapter"],
        "chapter_title": spec["chapter_title"],
        "brief": spec["brief"],
        "topics": spec["topics"],
    }
    if extra:
        rec.update(extra)
    return rec


def wait_for_existing(thread_id, spec):
    """A thread with this title already exists - wait for it and record it."""
    for _ in range(120):
        rc, out, _ = t3_run(["thread", "show", thread_id, "--json"], timeout=180)
        if rc == 0 and out.strip():
            try:
                data = json.loads(out)
            except Exception:
                data = {}
            status = data.get("status") or (data.get("thread") or {}).get("status")
            if status in ("completed", "failed", "cancelled", "interrupted"):
                return record_from(data, spec, {"adopted": True})
            if status == "waiting":
                # the agent asked a question; answer it and keep going
                t3_run(["thread", "send", thread_id, NUDGE, "--wait", "--json"],
                       timeout=3600)
                continue
        time.sleep(20)
    return record_from({}, spec, {"adopted": True, "status": "timeout"})


def retry_thread(rec, spec):
    """Re-run a thread whose run failed, keeping the context it already built."""
    tid = rec.get("threadId")
    rc, out, err = t3_run(["thread", "send", tid, RETRY_MSG, "--wait", "--json"],
                          timeout=3600)
    data = {}
    if out.strip():
        try:
            data = json.loads(out)
        except Exception:
            data = {}
    if rc != 0 and not data.get("messages"):
        # re-read the thread: a failed run may still have left a reply behind
        try:
            data = t3_json(["thread", "show", tid, "--json"], timeout=300)
        except Exception:
            data = {}
    else:
        # the message list can lag behind the end of the run; re-read so the
        # ledger records the real size of the answer
        try:
            fresh = t3_json(["thread", "show", tid, "--json"], timeout=300)
            if isinstance(fresh, dict) and fresh.get("messages"):
                data = fresh
        except Exception:
            pass
    return record_from(data, spec, {"retried": True,
                                    "retries": (rec.get("retries") or 0) + 1})


def repair_thread(rec, spec, problems):
    """Ask a thread whose answer does not meet the required shape to fix it.

    Each kind of problem needs its own instruction, because the agent cannot
    fix a section that is missing and a section that is too thin in the same
    way: a missing section is written on, while a thin section is replaced.
    """
    tid = rec.get("threadId")
    parts = [
        "Your answer does not yet meet the required answer shape. The "
        "following problems remain: " + "; ".join(problems) + ".",
    ]
    if any("is missing" in p for p in problems):
        parts.append(
            "To supply the missing sections, continue from where you left "
            "off and write those sections now - do not rewrite the sections "
            "you have already written.")
    if any("Worked examples" in p for p in problems):
        parts.append(
            "To supply the missing worked examples, send one message that "
            "replaces the thread's whole 'Worked examples' section: begin it "
            "with the heading '## 4. Worked examples' and then give every "
            "worked example the section needs - the ones you already wrote, "
            "restated in full, plus the new one or ones - each with its "
            "setup, the algebra, the answer and a sanity check. Write "
            "nothing else in that message, and do not repeat the other "
            "sections of the chapter.")
    parts.append(
        "Follow the required answer shape in project/docs/chapter-tutors.md, "
        "and then stop. Do not ask any question of the student.")
    msg = " ".join(parts)
    rc, out, err = t3_run(["thread", "send", tid, msg, "--wait", "--json"],
                          timeout=3600)
    data = {}
    if out.strip():
        try:
            data = json.loads(out)
        except Exception:
            data = {}
    try:
        fresh = t3_json(["thread", "show", tid, "--json"], timeout=300)
        if isinstance(fresh, dict) and fresh.get("messages"):
            data = fresh
    except Exception:
        pass
    return record_from(data, spec, {"repaired": True,
                                    "repairs": (rec.get("repairs") or 0) + 1})


def start_thread(spec):
    """Start one chapter tutor thread and wait for its first turn to finish."""
    title = spec["thread_title"]
    last = None
    for attempt in (1, 2, 3):
        # never duplicate: if a thread with this title already exists, reuse it
        existing = None
        try:
            for t in existing_threads():
                if (t.get("title") or "") == title:
                    existing = t
                    break
        except Exception:
            pass
        if existing and existing.get("threadId"):
            log(f"  '{title}' already exists ({existing.get('status')}); reusing")
            return wait_for_existing(existing["threadId"], spec)

        rc, out, err = t3_run(
            ["thread", "start", "--title", title] + START_ARGS +
            ["--wait", "--json", PROJECT, "-"],
            stdin=spec["prompt"], timeout=3600)

        if rc == 0:
            try:
                data = json.loads(out)
            except Exception as exc:
                last = f"unparseable JSON: {exc}: {out[:300]}"
            else:
                # the run is finished, but the message list can lag behind by a
                # moment; re-read the thread so the ledger records the real size
                tid = data.get("threadId") or (data.get("thread") or {}).get("threadId")
                if tid:
                    time.sleep(5)
                    try:
                        fresh = t3_json(["thread", "show", tid, "--json"], timeout=180)
                        if isinstance(fresh, dict) and fresh.get("messages"):
                            data = fresh
                    except Exception:
                        pass
                return record_from(data, spec)

        elif rc == 2:
            # the agent stopped to ask a question; answer it and wait again
            log(f"  '{title}' asked a question (rc=2); answering and continuing")
            try:
                data = json.loads(out)
            except Exception:
                data = {}
            tid = data.get("threadId") or (data.get("thread") or {}).get("threadId")
            if tid:
                t3_run(["thread", "send", tid, NUDGE, "--wait", "--json"], timeout=3600)
                return wait_for_existing(tid, spec)
            last = "rc=2 but no thread id in output"

        else:
            last = f"rc={rc}: {err[:400] or out[:400]}"
            # a failed run may still have left a thread behind with a reply
            try:
                for t in existing_threads():
                    if (t.get("title") or "") == title and t.get("status") == "completed":
                        return wait_for_existing(t["threadId"], spec)
            except Exception:
                pass

        log(f"  attempt {attempt} for {title} failed: {last}")
        if attempt == 3:
            raise RuntimeError(str(last))
        time.sleep(20)
    raise RuntimeError("unreachable")


def busy_chapter_threads(specs):
    """Titles of the chapter-tutor threads that are live on the server."""
    titles = {spec_key(s) for s in specs}
    live = []
    try:
        for t in existing_threads():
            title = t.get("title") or ""
            if title in titles and t.get("status") in (
                "running", "starting", "queued", "preparing"):
                live.append(title)
    except Exception as exc:
        log(f"  (thread list probe failed: {exc})")
    return live


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max", type=int, default=MAX_CONCURRENT)
    ap.add_argument("--only-slug", default=None, help="restrict to one book slug")
    args = ap.parse_args()

    specs = json.loads(SPECS.read_text(encoding="utf-8"))
    if args.only_slug:
        specs = [s for s in specs if s["book"] == args.only_slug]

    ledger = load_ledger()
    lock = threading.Lock()
    # Titles of the chapters whose thread THIS process created and whose worker
    # is still running.  Everything else live on the server is a foreign thread
    # (started by an earlier run of the driver) and still occupies a slot.
    own = set()
    # Threads whose run failed and still need their explanation.
    retry_queue = []
    # Threads that finished early and still need the sections they never wrote.
    repair_queue = []
    spec_by_title = {spec_key(s): s for s in specs}

    # Adopt threads already created outside this driver (the MCP batch).
    known = {spec_key(s) for s in specs}
    for t in existing_threads():
        title = t.get("title") or ""
        if title in known:
            with lock:
                rec = ledger["threads"].get(title)
                if rec is None or not rec.get("threadId"):
                    ledger["threads"][title] = {
                        "threadId": t.get("threadId"),
                        "title": title,
                        "link": t.get("link"),
                        "status": t.get("status"),
                        "book": None, "chapter": None, "chapter_title": None,
                    }
    save_ledger(ledger)

    already = set(ledger["threads"])
    pending = [s for s in specs if spec_key(s) not in already]
    log(f"specs={len(specs)} already-created={len(already)} pending={len(pending)} "
        f"max_concurrent={args.max}")

    # Do not pile on top of threads that are still live from an earlier batch.
    # Only wait until a slot is free: a thread that is still running holds one
    # slot, not the whole run.
    while True:
        live = busy_chapter_threads(specs)
        if len(live) < args.max:
            break
        log(f"waiting for a free slot ({len(live)} live)...")
        time.sleep(30)

    # Refresh the adopted threads now that they have settled, so the ledger
    # carries their final status and the true size of their explanation.
    # The reply size is recomputed from the thread itself rather than trusted
    # from the ledger: an earlier run under-counted it by keeping only the last
    # assistant message instead of the whole answer.
    waiting = []
    adopted = [t for t in existing_threads() if (t.get("title") or "") in known]
    for t in adopted:
        title = t.get("title") or ""
        rec = ledger["threads"].get(title)
        if not rec:
            continue
        rec["status"] = t.get("status")
        rec["threadId"] = t.get("threadId") or rec.get("threadId")
        rec["link"] = t.get("link") or rec.get("link")

    def measure(rec):
        try:
            data = t3_json(["thread", "show", rec["threadId"], "--json"], timeout=300)
            return len(reply_of(data)), (data.get("status")
                                         or (data.get("thread") or {}).get("status"))
        except Exception:
            return None, None

    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(measure, [ledger["threads"][t.get("title")]
                                          for t in adopted
                                          if t.get("title") in ledger["threads"]]))
    for t, (size, status) in zip(
            [t for t in adopted if t.get("title") in ledger["threads"]], results):
        rec = ledger["threads"][t.get("title")]
        if size is not None:
            rec["reply_chars"] = size
        if status:
            rec["status"] = status
        if rec.get("status") == "waiting":
            waiting.append(rec)
    save_ledger(ledger)

    # A thread that stopped to ask the student a question must be nudged on,
    # otherwise its chapter never gets its explanation.
    for rec in waiting:
        log(f"  '{rec['title']}' is waiting for an answer; nudging it on")
        try:
            t3_run(["thread", "send", rec["threadId"], NUDGE, "--wait", "--json"],
                   timeout=3600)
            data = t3_json(["thread", "show", rec["threadId"], "--json"], timeout=180)
            rec["status"] = data.get("status") or (data.get("thread") or {}).get("status")
            rec["reply_chars"] = len(reply_of(data))
        except Exception as exc:
            log(f"  nudge failed for {rec['title']}: {exc}")
    save_ledger(ledger)

    # A thread that was adopted from an earlier run is measured while it is
    # still writing, so its recorded reply size is only a snapshot.  Keep
    # re-measuring those threads (and any suspiciously small answer) until they
    # have finished, so the ledger ends up with the real size of every
    # explanation.
    def reconcile_once():
        with lock:
            targets = [
                (title, rec) for title, rec in ledger["threads"].items()
                if rec.get("threadId") and (
                    rec.get("status") != "completed"
                    or (rec.get("reply_chars") or 0) < 3000)
            ]
        if not targets:
            return
        with ThreadPoolExecutor(max_workers=8) as pool:
            sizes = list(pool.map(lambda t: measure(t[1]), targets))
        changed = False
        with lock:
            for (title, rec), (size, status) in zip(targets, sizes):
                if size is None:
                    continue
                if size != rec.get("reply_chars"):
                    changed = True
                rec["reply_chars"] = size
                if status:
                    if status != rec.get("status"):
                        changed = True
                    rec["status"] = status
                if status == "completed" and title not in ledger["done"]:
                    ledger["done"].append(title)
                    changed = True
                if (status == "failed" and title in spec_by_title
                        and (rec.get("retries") or 0) < MAX_RETRIES
                        and title not in retry_queue):
                    retry_queue.append(title)
                    changed = True
                    log(f"  '{title}' failed; queued for retry")
            if changed:
                save_ledger(ledger)
        log(f"reconciled {len(targets)} chapter threads")

    def audit_one(item):
        title, rec = item
        try:
            return title, rec, shape_problems(answer_text(rec["threadId"]))
        except Exception:
            return title, rec, []

    def audit_complete():
        """Find threads whose finished answer still falls short of the
        required shape.  A run can end without an error and still stop
        mid-answer, or finish with all seven headings but too little worked
        material to study from."""
        with lock:
            # A thread whose repair turn is still running is mid-flight: its
            # answer is about to change, so judging it now would report the
            # very problem the repair is fixing.
            in_flight = set(own)
            targets = [
                (title, rec) for title, rec in ledger["threads"].items()
                if rec.get("threadId") and rec.get("status") == "completed"
                and (rec.get("repairs") or 0) < MAX_REPAIRS
                and title not in repair_queue
                and title not in in_flight
            ]
        if not targets:
            return
        with ThreadPoolExecutor(max_workers=8) as pool:
            found = list(pool.map(audit_one, targets))
        for title, rec, probs in found:
            if not probs:
                continue
            with lock:
                rec["problems"] = probs
                repair_queue.append(title)
            log(f"  '{title}' needs work: {'; '.join(probs)}; queued for repair")
        with lock:
            save_ledger(ledger)

    def reconciler():
        while True:
            time.sleep(180)
            try:
                reconcile_once()
            except Exception as exc:
                log(f"  reconcile failed: {exc}")
            try:
                audit_complete()
            except Exception as exc:
                log(f"  audit failed: {exc}")

    threading.Thread(target=reconciler, daemon=True).start()
    try:
        reconcile_once()
    except Exception as exc:
        log(f"  initial reconcile failed: {exc}")
    try:
        audit_complete()
    except Exception as exc:
        log(f"  initial audit failed: {exc}")

    def worker(spec, rec=None, kind=None):
        title = spec["thread_title"]
        try:
            if kind == "repair":
                rec = repair_thread(rec, spec, rec.get("problems") or ["Uncertainties"])
            elif rec is None:
                rec = start_thread(spec)
            else:
                rec = retry_thread(rec, spec)
        except Exception as exc:
            log(f"FAILED {title}: {exc}")
            with lock:
                if rec is None:
                    ledger["failed"].append({"title": title, "error": str(exc)})
                else:
                    # keep it queued: the reconciler will try it again until
                    # MAX_RETRIES is reached
                    rec["last_error"] = str(exc)
                    ledger["threads"][title] = rec
                save_ledger(ledger)
            return
        finally:
            # the slot this worker held is free again.  If the chapter turned out
            # to be a thread that already existed, it is not ours: leave it out
            # of `own` so it keeps counting against the concurrency cap.
            with lock:
                own.discard(title)
        # A run can finish without error and still stop early, or stop with
        # all seven headings but too little worked material: check the answer
        # really matches the required shape, and queue a repair if it does not.
        try:
            probs = shape_problems(answer_text(rec["threadId"]))
        except Exception:
            probs = []
        if probs:
            rec["problems"] = probs
            with lock:
                if (rec.get("repairs") or 0) < MAX_REPAIRS and title not in repair_queue:
                    repair_queue.append(title)
            log(f"  '{title}' needs work: {'; '.join(probs)}; queued for repair")
        with lock:
            ledger["threads"][spec_key(spec)] = rec
            if title not in ledger["done"]:
                ledger["done"].append(title)
            save_ledger(ledger)
        log(f"done  {title}  status={rec.get('status')} "
            f"reply={rec.get('reply_chars')} chars")

    running = []
    index = 0
    while index < len(pending) or running or retry_queue or repair_queue:
        running = [t for t in running if t.is_alive()]
        # The cap is global: threads started by an earlier run of this driver are
        # still running on the server and still occupy a slot.
        with lock:
            own_now = set(own)
        live = busy_chapter_threads(specs)
        foreign = [t for t in live if t not in own_now]
        while (len(running) < args.max
               and len(foreign) + len(running) < args.max
               and (repair_queue or retry_queue or index < len(pending))):
            with lock:
                kind = None
                title = None
                if repair_queue:
                    kind, title = "repair", repair_queue.pop(0)
                elif retry_queue:
                    kind, title = "retry", retry_queue.pop(0)
            if title is None:
                spec = pending[index]
                index += 1
                with lock:
                    own.add(spec["thread_title"])
                th = threading.Thread(target=worker, args=(spec,), daemon=True)
                th.start()
                running.append(th)
                log(f"start {spec['thread_title']}  "
                    f"(slots now {len(foreign) + len(running)})")
            else:
                spec = spec_by_title[title]
                rec = ledger["threads"].get(title)
                if not rec:
                    continue
                with lock:
                    own.add(title)
                th = threading.Thread(target=worker, args=(spec, rec, kind), daemon=True)
                th.start()
                running.append(th)
                log(f"{kind} {title}  (slots now {len(foreign) + len(running)})")
            time.sleep(4)
        if running:
            time.sleep(POLL_SECONDS)

    with lock:
        save_ledger(ledger)
    log(f"ALL DONE: {len(ledger['done'])} finished, {len(ledger['failed'])} failed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
