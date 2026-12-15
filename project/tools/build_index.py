"""Build the ecosystem data file that drives the central homepage.

Scans project/web/topics/*/index.html for topic metadata and
project/notebooks/**/*.ipynb for notebooks, then writes
project/web/assets/js/ecosystem-data.js

Run with:  .venv/bin/python -I project/tools/build_index.py
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WEB = ROOT / "project" / "web"
NBDIR = ROOT / "project" / "notebooks"

# The RUNTIME counts produced by project/tools/count_interactives.py.  They are
# authoritative: a page that builds its calculators from an array of specs
# calls Phys.calculator once but shows five, so a static search under-counts.
RUNTIME_COUNTS: dict[str, dict] = {}
_counts_file = ROOT / "project" / "docs" / "interactive-counts.json"
if _counts_file.exists():
    try:
        RUNTIME_COUNTS = json.loads(_counts_file.read_text(encoding="utf-8")).get("perTopic", {})
    except Exception:
        RUNTIME_COUNTS = {}

# Topic metadata for the homepage. The per-page <meta> tags override these.
FALLBACK = {
    "kinematics-1d": ("Kinematics in One Dimension", "HIGH", "Lecture 1", "Textbook ch. 3"),
    "kinematics-2d": ("Kinematics in Two Dimensions", "HIGH", "Lecture 2", "Textbook ch. 4"),
    "uncertainties": ("Uncertainties and Experimental Method", "HIGH", "Lecture 3, Lecture 4", "Experimental method"),
    "forces": ("Forces and Newton's Laws", "HIGH", "Lecture 5, Lecture 6", "Textbook ch. 5-6"),
    "equations-of-motion": ("Equations of Motion and Numerical Simulation", "HIGH", "Lecture 7", "Numerical methods"),
    "work-and-energy": ("Work, Energy and Power", "HIGH", "Lecture 8", "Textbook ch. 7"),
    "potential-energy": ("Potential Energy and Conservative Forces", "HIGH", "Potential Energy lecture", "Formula booklet"),
    "energy-conservation": ("Energy Conservation", "MEDIUM", "Lecture 9", "Textbook ch. 8"),
    "collisions": ("Collisions and Momentum", "HIGH", "Lecture 10", "Textbook ch. 9"),
    "rotation": ("Rotation, Torque and Angular Momentum", "HIGH", "Lecture 11, Lecture 12", "Textbook ch. 10-11"),
    "harmonic-motion": ("Harmonic Motion and Oscillations", "HIGH", "Lecture 7 + textbook", "Formula booklet ch. 9"),
    "gravitation": ("Gravitation", "MEDIUM", "Autumn Lecture 6", "Formula booklet"),
    "thermodynamics": ("Thermodynamics", "HIGH", "Autumn Lectures 1-4", "Formula booklet ch. 10"),
    "heat-pumps": ("Heat Pumps and Refrigerators", "HIGH", "Autumn Lecture 5", "Formula booklet"),
    "sustainability-flywheels": ("Sustainability and Flywheel Energy Storage", "MEDIUM", "Theme Day / Lecture 13", "Applied synthesis"),
    "electric-charges-fields": ("Electric Charges and Fields", "HIGH", "EM Lecture 7", "Formula booklet ch. 12"),
    "electric-potential-currents": ("Electric Potential and Currents", "HIGH", "EM Lecture 8", "Formula booklet ch. 13"),
    "magnetic-fields-forces": ("Magnetic Fields and Forces", "HIGH", "EM Lecture 9", "Formula booklet ch. 14-15"),
    "sources-magnetic-field": ("Sources of Magnetic Fields", "HIGH", "EM Lecture 10", "Formula booklet ch. 16"),
    "electromagnetic-induction": ("Electromagnetic Induction", "HIGH", "EM Lecture 11", "Formula booklet ch. 17"),
    "generators-motors": ("Generators and Electric Motors", "HIGH", "EM Lecture 12", "Formula booklet"),
}

# Curriculum order (index -> slug), from project/docs/CURRICULUM.md
ORDER = list(FALLBACK.keys())

# The curriculum prerequisite edges.  They are read from the single
# machine-readable source (project/docs/prerequisites.json) rather than being
# repeated here, so the homepage, the central knowledge graph and
# project/docs/CURRICULUM.md cannot drift apart.  project/tools/
# check_prerequisites.py asserts that the CURRICULUM.md diagram agrees.
PREREQUISITES: dict[str, list[str]] = {}
_prereq_file = ROOT / "project" / "docs" / "prerequisites.json"
if _prereq_file.exists():
    for _a, _b in json.loads(_prereq_file.read_text(encoding="utf-8"))["edges"]:
        PREREQUISITES.setdefault(_b, []).append(_a)

# Which topics each topic is most usefully linked to.
RELATED = {
    "kinematics-1d": ["kinematics-2d", "uncertainties", "equations-of-motion", "forces"],
    "kinematics-2d": ["kinematics-1d", "forces", "equations-of-motion", "gravitation"],
    "uncertainties": ["equations-of-motion", "forces", "work-and-energy", "collisions"],
    "forces": ["kinematics-1d", "kinematics-2d", "gravitation", "work-and-energy"],
    "equations-of-motion": ["kinematics-1d", "forces", "harmonic-motion", "uncertainties"],
    "work-and-energy": ["forces", "potential-energy", "energy-conservation", "collisions"],
    "potential-energy": ["work-and-energy", "energy-conservation", "harmonic-motion", "gravitation"],
    "energy-conservation": ["work-and-energy", "potential-energy", "collisions", "rotation"],
    "collisions": ["work-and-energy", "rotation", "energy-conservation"],
    "rotation": ["collisions", "work-and-energy", "harmonic-motion"],
    "harmonic-motion": ["equations-of-motion", "rotation", "potential-energy"],
    "gravitation": ["forces", "kinematics-2d", "potential-energy"],
    "thermodynamics": ["work-and-energy", "equations-of-motion", "heat-pumps", "rotation"],
    "heat-pumps": ["thermodynamics", "sustainability-flywheels", "energy-conservation"],
    "sustainability-flywheels": ["work-and-energy", "rotation", "thermodynamics", "heat-pumps"],
    "electric-charges-fields": ["electric-potential-currents", "magnetic-fields-forces"],
    "electric-potential-currents": ["electric-charges-fields", "magnetic-fields-forces", "sources-magnetic-field"],
    "magnetic-fields-forces": ["electric-charges-fields", "sources-magnetic-field", "electromagnetic-induction"],
    "sources-magnetic-field": ["magnetic-fields-forces", "electric-potential-currents", "electromagnetic-induction"],
    "electromagnetic-induction": ["sources-magnetic-field", "magnetic-fields-forces", "generators-motors"],
    "generators-motors": ["electromagnetic-induction", "magnetic-fields-forces", "sustainability-flywheels"],
}

# Curriculum blocks used for homepage grouping.
BLOCKS = [
    ("Mechanics", ["kinematics-1d", "kinematics-2d", "uncertainties", "forces",
                   "equations-of-motion", "work-and-energy", "potential-energy",
                   "energy-conservation", "collisions", "rotation",
                   "harmonic-motion", "gravitation"]),
    ("Thermal physics and sustainability", ["thermodynamics", "heat-pumps",
                                             "sustainability-flywheels"]),
    ("Electromagnetism", ["electric-charges-fields", "electric-potential-currents",
                           "magnetic-fields-forces", "sources-magnetic-field",
                           "electromagnetic-induction", "generators-motors"]),
]

META_RE = {
    "title": re.compile(r'<meta\s+name="topic-title"\s+content="([^"]*)"', re.I),
    "priority": re.compile(r'<meta\s+name="topic-priority"\s+content="([^"]*)"', re.I),
    "summary": re.compile(r'<meta\s+name="topic-summary"\s+content="([^"]*)"', re.I),
    "lectures": re.compile(r'<meta\s+name="topic-lectures"\s+content="([^"]*)"', re.I),
    "chapters": re.compile(r'<meta\s+name="topic-chapters"\s+content="([^"]*)"', re.I),
}


def read_meta(html: str, key: str) -> str | None:
    m = META_RE[key].search(html)
    return m.group(1).strip() if m else None


def count_calculators(html: str) -> int:
    return len(re.findall(r"Phys\.calculator\s*\(", html))


def count_simulations(html: str) -> int:
    return len(re.findall(r"class=[\"']sim[\"']", html))


def count_formulas(html: str) -> int:
    return len(re.findall(r"class=[\"']formula[\"']", html))


def count_hard_questions() -> int:
    """How many hard questions the question files hold in total."""
    import json

    src = ROOT / "project" / "docs" / "hard-questions"
    total = 0
    for path in sorted(src.glob("*.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            continue
        questions = data.get("questions")
        if isinstance(questions, list):
            total += len(questions)
    return total


def scan_topics() -> list[dict]:
    topics = []
    tdir = WEB / "topics"
    if not tdir.exists():
        return topics
    for slug_dir in sorted(tdir.iterdir()):
        if not slug_dir.is_dir():
            continue
        index = slug_dir / "index.html"
        if not index.exists():
            continue
        html = index.read_text(encoding="utf-8", errors="replace")
        fb_title, fb_prio, fb_lect, fb_chap = FALLBACK.get(
            slug_dir.name, (slug_dir.name.replace("-", " ").title(), "MEDIUM", "", "")
        )
        # A page may build its calculators from an array of specs and call
        # Phys.calculator once inside a loop, so the RUNTIME count from
        # project/tools/count_interactives.py is the honest number.  The
        # static count is only the fallback for a page the harness never
        # scanned.
        #
        # The fallback must NOT be used when the harness DID scan the page
        # and found nothing: "0 or static" turns a real zero into the
        # static number, which is how a page that lost its calculators and
        # simulations kept advertising three of them.
        rec = RUNTIME_COUNTS.get(slug_dir.name)
        if rec is None:
            n_calc = count_calculators(html)
            n_sim = count_simulations(html)
        else:
            n_calc = rec.get("calculators", 0)
            n_sim = rec.get("simulations", 0)
        topics.append({
            "slug": slug_dir.name,
            "title": read_meta(html, "title") or fb_title,
            "priority": (read_meta(html, "priority") or fb_prio).upper(),
            "summary": read_meta(html, "summary") or "",
            "lectures": read_meta(html, "lectures") or fb_lect,
            "chapters": read_meta(html, "chapters") or fb_chap,
            "url": f"topics/{slug_dir.name}/index.html",
            "calculators": n_calc,
            "simulations": n_sim,
            "formulas": count_formulas(html),
            "bytes": len(html.encode("utf-8")),
            "related": RELATED.get(slug_dir.name, []),
            "prerequisites": PREREQUISITES.get(slug_dir.name, []),
        })
    return topics


def scan_notebooks() -> list[dict]:
    out = []
    if not NBDIR.exists():
        return out
    for p in sorted(NBDIR.rglob("*.ipynb")):
        rel = p.relative_to(NBDIR)
        folder = rel.parts[0] if len(rel.parts) > 1 else "General"
        name = p.stem
        slug = name.split("_")[0]
        title = name.replace("_", " ")
        try:
            head = p.read_text(encoding="utf-8", errors="replace")[:4000]
            mt = re.search(r'"title"\s*:\s*"([^"]{3,120})"', head)
            if mt and not mt.group(1).startswith("python"):
                title = mt.group(1)
        except Exception:
            pass
        out.append({
            "file": str(rel).replace("\\", "/"),
            "folder": folder,
            "name": name,
            "title": title,
            "topic": slug,
            "primary": name.endswith("_main"),
            "url": "notebooks/" + str(rel).replace("\\", "/"),
        })
    return out


def main() -> int:
    topics = scan_topics()
    nbs = scan_notebooks()

    by_slug = {t["slug"]: t for t in topics}
    for nb in nbs:
        t = by_slug.get(nb["topic"])
        if t:
            nb.setdefault("topicTitle", t["title"])
        else:
            nb.setdefault("topicTitle", nb["folder"])

    blocks = []
    for name, slugs in BLOCKS:
        members = [s for s in slugs if s in by_slug]
        if members:
            blocks.append({"name": name, "topics": members})

    payload = {
        "topics": topics,
        "notebooks": nbs,
        "blocks": blocks,
        "order": [s for s in ORDER if s in by_slug] + [s for s in by_slug if s not in ORDER],
        "stats": {
            "topics": len(topics),
            "notebooks": len(nbs),
            "calculators": sum(t["calculators"] for t in topics),
            "simulations": sum(t["simulations"] for t in topics),
            "formulas": sum(t["formulas"] for t in topics),
            "hardQuestions": count_hard_questions(),
        },
    }

    dest = WEB / "assets" / "js" / "ecosystem-data.js"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(
        "/* GENERATED by project/tools/build_index.py - do not edit by hand. */\n"
        "window.ECOSYSTEM = " + json.dumps(payload, indent=2, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )

    print(f"topics   : {len(topics)}")
    print(f"notebooks: {len(nbs)}")
    print(f"calc/sim/formula: {payload['stats']['calculators']}/"
          f"{payload['stats']['simulations']}/{payload['stats']['formulas']}")
    print("-> " + str(dest.relative_to(ROOT)))
    missing = [t["slug"] for t in topics if not t["summary"]]
    if missing:
        print("WARNING: no topic-summary meta tag on: " + ", ".join(missing))
    return 0


if __name__ == "__main__":
    sys.exit(main())
