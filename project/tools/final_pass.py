"""Run the whole deterministic build-and-verify pipeline in one go.

WHY
---
The ecosystem is assembled by many agents, so the final state has to be
reconciled by a FIXED sequence of deterministic steps:

  1. repair the HTML that the agents wrote (wrong relative depth, stray '<'
     in text content, exercise anchors without ids);
  2. rebuild the data files that drive the pages (the ecosystem index, the
     exercise index, the exam coverage table, the manifest);
  3. stamp the audited exam badge on every topic page;
  4. verify: link check, notebook structure check, notebook execution,
     calculator harness, notebook HTML render.

The order matters: repairs come before the rebuild (so the rebuild sees the
repaired pages), the exam badge comes after the coverage rebuild (so the badge
counts come from the audited dataset), and the verification comes last.

Run with:
    .venv/bin/python -I project/tools/final_pass.py              # everything
    .venv/bin/python -I project/tools/final_pass.py --no-exec    # skip the slow
                                                               # notebook runs

Exit code 0 when every step passed, 1 otherwise.  Every step's own report is
written to project/docs/ as well, so this script only summarises.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PY = ROOT / ".venv" / "bin" / "python"
TOOLS = ROOT / "project" / "tools"


def run(name: str, cmd: list[str], allow_fail: bool = False) -> dict:
    t0 = time.time()
    p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    dt = round(time.time() - t0, 1)
    tail = (p.stdout or "").strip().splitlines()
    ok = p.returncode == 0
    print(f"  {'PASS' if ok else 'FAIL':<5s} {dt:7.1f}s  {name}")
    if not ok:
        for line in tail[-12:]:
            print("         " + line)
        if p.stderr:
            for line in p.stderr.strip().splitlines()[-6:]:
                print("         " + line)
    if allow_fail and not ok:
        print(f"         (reported as a finding, not a hard failure)")
    return {"name": name, "ok": ok, "seconds": dt,
            "tail": tail[-6:] if not ok else tail[-1:]}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-exec", action="store_true",
                    help="skip the notebook execution and the notebook HTML "
                         "render (they take the longest)")
    args = ap.parse_args()

    steps = []

    print("1. repairs")
    # The pages an agent is still writing are skipped by the caller through
    # the --exclude options; a fresh run repairs everything that exists.
    steps.append(run("fix_asset_paths",
                     [str(PY), "-I", str(TOOLS / "fix_asset_paths.py"), "--apply"]))
    steps.append(run("fix_lt_entities",
                     [str(PY), "-I", str(TOOLS / "fix_lt_entities.py"), "--apply"]))
    steps.append(run("fix_exercise_anchors",
                     [str(PY), "-I", str(TOOLS / "fix_exercise_anchors.py"), "--apply"]))

    print("\n2. rebuild the data files")
    # count_interactives must run BEFORE build_index/build_manifest: both of
    # them read project/docs/interactive-counts.json, and that file is the
    # honest (runtime) count of calculators and simulations.
    steps.append(run("count_interactives",
                     [str(PY), "-I", str(TOOLS / "count_interactives.py")]))
    steps.append(run("build_index",
                     [str(PY), "-I", str(TOOLS / "build_index.py")]))
    steps.append(run("build_exercise_data",
                     [str(PY), "-I", str(TOOLS / "build_exercise_data.py")]))
    steps.append(run("build_exam_coverage",
                     [str(PY), "-I", str(TOOLS / "build_exam_coverage.py")]))
    # The hard-question page is built from the per-topic JSON, and the build
    # also validates every question: the id prefix, the difficulty, the
    # nine required keys and the LaTeX balance.
    steps.append(run("build_hard_questions",
                     [str(PY), "-I", str(TOOLS / "build_hard_questions.py")]))
    steps.append(run("apply_exam_badges",
                     [str(PY), "-I", str(TOOLS / "apply_exam_badges.py"), "--apply"]))
    steps.append(run("check_prerequisites",
                     [str(PY), "-I", str(TOOLS / "check_prerequisites.py")]))
    steps.append(run("build_source_manifest",
                     [str(PY), "-I", str(TOOLS / "build_source_manifest.py")]))
    # The tools page is generated from the DTU-10060-Physics-Tools repository
    # and embeds the cross-check report, so the cross-check has to run BEFORE
    # the page is built - otherwise the page would quote a stale report.
    # The cross-check is itself a check: it exits 1 when an answer key and
    # the independent solution notebook disagree.
    steps.append(run("check_exam_crosscheck",
                     [str(PY), "-I", str(TOOLS / "check_exam_crosscheck.py")]))
    steps.append(run("build_tools_page",
                     [str(PY), "-I", str(TOOLS / "build_tools_page.py")]))
    steps.append(run("build_manifest",
                     [str(PY), "-I", str(TOOLS / "build_manifest.py")]))
    # the knowledge graph reads the ecosystem index, the exercise index and the
    # exam coverage table, so it has to run after all three; it writes
    # project/web/knowledge-graph.html, which the link check then sees.
    steps.append(run("build_knowledge_graph",
                     [str(PY), "-I", str(TOOLS / "build_knowledge_graph.py")]))

    print("\n3. verify")
    steps.append(run("check_links",
                     [str(PY), "-I", str(TOOLS / "check_links.py")]))
    steps.append(run("check_script_errors",
                     [str(PY), "-I", str(TOOLS / "check_script_errors.py")]))
    steps.append(run("check_calculator_defaults",
                     [str(PY), "-I", str(TOOLS / "check_calculator_defaults.py")]))
    steps.append(run("check_notebooks",
                     [str(PY), "-I", str(TOOLS / "check_notebooks.py")]))
    steps.append(run("check_exercise_index",
                     [str(PY), "-I", str(TOOLS / "check_exercise_index.py")]))
    steps.append(run("check_topic_exercises",
                     [str(PY), "-I", str(TOOLS / "check_topic_exercises.py")]))
    steps.append(run("check_topic_structure",
                     [str(PY), "-I", str(TOOLS / "check_topic_structure.py")]))
    steps.append(run("check_status_labels",
                     [str(PY), "-I", str(TOOLS / "check_status_labels.py")]))
    # Every maths span on the site is rendered with the vendored KaTeX, so a
    # formula KaTeX refuses to parse is caught here and not in the browser.
    steps.append(run("check_math_render",
                     [str(PY), "-I", str(TOOLS / "check_math_render.py")]))
    # Every exam link in the hard-questions set has to name a paper and a
    # question that exist.  The checker reads the item tables out of the
    # paper fragments themselves, so it cannot drift away from the analysis.
    steps.append(run("check_exam_links",
                     [str(PY), "-I", str(TOOLS / "check_exam_links.py")]))

    # The last gate opens EVERY published page in a real browser.  Playwright
    # is not in the project virtual environment (and no new dependency may be
    # added), so this step uses the global interpreter and is skipped - not
    # failed - when that interpreter has no Playwright.
    browser_py = Path("/opt/homebrew/bin/python3")
    if browser_py.exists():
        steps.append(run("check_pages_browser",
                         [str(browser_py), str(TOOLS / "check_pages_browser.py")],
                         allow_fail=True))
        # The hard-question page is the only page with its own controls, so
        # it gets a check that actually uses them.
        steps.append(run("check_hard_questions_ui",
                         [str(browser_py), str(TOOLS / "check_hard_questions_ui.py")],
                         allow_fail=True))
    else:
        print("  SKIP  check_pages_browser  (no /opt/homebrew/bin/python3)")

    if not args.no_exec:
        steps.append(run("run_notebooks",
                         [str(PY), "-I", str(TOOLS / "run_notebooks.py")]))
        steps.append(run("build_notebook_html",
                         [str(PY), "-I", str(TOOLS / "build_notebook_html.py")]))
        # the render copied the notebooks into the web tree, so the link check
        # has to run again to see the new targets
        steps.append(run("check_links (after render)",
                         [str(PY), "-I", str(TOOLS / "check_links.py")]))

    failed = [s for s in steps if not s["ok"]]
    out = ROOT / "project" / "docs" / "final-pass-report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"steps": steps, "failed": [s["name"] for s in failed]},
                              indent=2), encoding="utf-8")

    print(f"\n{len(steps) - len(failed)}/{len(steps)} step(s) passed")
    for s in failed:
        print(f"  FAILED: {s['name']}")
    print("report -> " + str(out.relative_to(ROOT)))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
