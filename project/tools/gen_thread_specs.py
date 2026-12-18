#!/usr/bin/env python3
"""Generate T3 thread specifications (title + prompt) for every chapter.

Each chapter of every book gets its own top-level thread whose first turn is a
complete, structured explanation of that chapter.  The thread then stays open
so the user can ask follow-up questions in it.

Output: /tmp/thread_specs.json   -> [{book, chapter, title, file, topics, prompt}, ...]
"""
import json
import os
import re
import unicodedata
from pathlib import Path

ROOT = Path(os.environ.get("PHYSICS_ROOT", Path(__file__).resolve().parents[2]))
BOOKS_DIR = ROOT / "project/extracted/text/books"
RULES_FILE = ROOT / "project/docs/chapter-tutors.md"

# --------------------------------------------------------------------------
# chapter title -> project topic slugs (the course's own 21 topics)
# --------------------------------------------------------------------------
TOPIC_MAP = {
    # -- University Physics Vol 1 -----------------------------------------
    "Units and Measurement": ["uncertainties"],
    "Vectors": ["kinematics-2d"],
    "Motion Along a Straight Line": ["kinematics-1d"],
    "Motion in Two and Three Dimensions": ["kinematics-2d"],
    "Newton's Laws of Motion": ["forces"],
    "Applications of Newton's Laws": ["forces", "equations-of-motion"],
    "Work and Kinetic Energy": ["work-and-energy"],
    "Potential Energy and Conservation of Energy": ["potential-energy", "energy-conservation"],
    "Linear Momentum and Collisions": ["collisions"],
    "Fixed-Axis Rotation": ["rotation"],
    "Angular Momentum": ["rotation"],
    "Static Equilibrium and Elasticity": ["forces", "rotation"],
    "Gravitation": ["gravitation"],
    "Fluid Mechanics": [],
    "Oscillations": ["harmonic-motion"],
    "Waves": [],
    "Sound": [],
    # -- University Physics Vol 2 -----------------------------------------
    "Temperature and Heat": ["thermodynamics"],
    "The Kinetic Theory of Gases": ["thermodynamics"],
    "The First Law of Thermodynamics": ["thermodynamics", "heat-pumps"],
    "The Second Law of Thermodynamics": ["thermodynamics", "heat-pumps", "sustainability-flywheels"],
    "Electric Charges and Fields": ["electric-charges-fields"],
    "Gauss's Law": ["electric-charges-fields"],
    "Electric Potential": ["electric-potential-currents"],
    "Capacitance": ["electric-potential-currents"],
    "Current and Resistance": ["electric-potential-currents"],
    "Direct-Current Circuits": ["electric-potential-currents"],
    "Magnetic Forces and Fields": ["magnetic-fields-forces", "generators-motors"],
    "Sources of Magnetic Fields": ["sources-magnetic-field", "generators-motors"],
    "Electromagnetic Induction": ["electromagnetic-induction", "generators-motors"],
    "Inductance": ["electromagnetic-induction"],
    "Alternating-Current Circuits": ["electromagnetic-induction", "generators-motors"],
    "Electromagnetic Waves": [],
    # -- Fundamentals of Physics ------------------------------------------
    "Measurement": ["uncertainties"],
    "Force and Motion—I": ["forces"],
    "Force and Motion—II": ["forces", "equations-of-motion"],
    "Kinetic Energy and Work": ["work-and-energy"],
    "Center of Mass and Linear Momentum": ["collisions"],
    "Rotation": ["rotation"],
    "Rolling, Torque, and Angular Momentum": ["rotation"],
    "Equilibrium and Elasticity": ["forces", "rotation"],
    "Fluids": [],
    "Waves—I": [],
    "Waves—II": [],
    "Temperature, Heat, and the First Law of Thermodynamics": ["thermodynamics", "heat-pumps"],
    "Entropy and the Second Law of Thermodynamics": [
        "thermodynamics", "heat-pumps", "sustainability-flywheels"],
    "Electromagnetic Oscillations and Alternating Current": [
        "electromagnetic-induction", "generators-motors"],
    "Coulomb’s Law": ["electric-charges-fields"],
    "Electric Fields": ["electric-charges-fields"],
    "Gauss’ Law": ["electric-charges-fields"],
    "Circuits": ["electric-potential-currents"],
    "Magnetic Fields": ["magnetic-fields-forces", "generators-motors"],
    "Magnetic Fields Due to Currents": ["sources-magnetic-field", "generators-motors"],
    "Induction and Inductance": ["electromagnetic-induction", "generators-motors"],
    "Electromagnetic Oscillations and Alternating": ["electromagnetic-induction", "generators-motors"],
    "Maxwell’s Equations; Magnetism of Matter": [],
    "Images": [],
    "Interference": [],
    "Diffraction": [],
    "Relativity": [],
    "Photons and Matter Waves": [],
    "More About Matter Waves": [],
    "All About Atoms": [],
    "Conduction of Electricity in Solids": ["electric-potential-currents"],
    "Nuclear Physics": [],
    "Energy from the Nucleus": [],
    "Quarks, Leptons, and the Big Bang": [],

    # -- 10060 Physics summary (student-compiled) -------------------------
    "Measurement and Uncertainties": ["uncertainties"],
    "Experimental Method and Dimensional Analysis": ["uncertainties"],
    "Units of Measurement": ["uncertainties"],
    "Kinematics": ["kinematics-1d", "kinematics-2d"],
    "Forces": ["forces"],
    "Energy, Work, and Power": ["work-and-energy", "energy-conservation"],
    "Momentum, Impulse, and Collisions": ["collisions"],
    "Rotational Motion": ["rotation"],
    "Electric Current and Circuits": ["electric-potential-currents"],
    "Dynamics of Rotation": ["rotation"],
    "Thermodynamics": ["thermodynamics", "heat-pumps"],
    "Fluids and Gases": [],
    "Gravitation": ["gravitation"],
    "Electrostatics": ["electric-charges-fields"],
    "Magnetic Forces and Fields": ["magnetic-fields-forces", "generators-motors"],
    "Electromagnetic Induction": ["electromagnetic-induction", "generators-motors"],
    "Appendix: Constants and Quick Reference": ["uncertainties"],

    # -- Formula booklet 4 (Physics 2: fields and waves) ------------------
    "Constants and unit conversions": ["uncertainties"],
    "Symbols and units": ["uncertainties"],
    "Discrete charge distributions (Chapter 21)": ["electric-charges-fields"],
    "Continuous charge distributions (Chapter 22)": ["electric-charges-fields"],
    "Electric potential (Chapter 23)": ["electric-potential-currents"],
    "Capacitance (Chapter 24)": ["electric-potential-currents"],
    "Electric current (Chapter 25)": ["electric-potential-currents"],
    "Magnetic fields (Chapter 26)": ["magnetic-fields-forces"],
    "Sources of the magnetic field (Chapter 27)": ["sources-magnetic-field"],
    "Induction (Chapter 28)": ["electromagnetic-induction"],
    "AC circuits (Chapter 29)": ["electromagnetic-induction", "generators-motors"],
    "Maxwell and electromagnetic waves (Chapter 30)": [],
    "Properties of light (Chapter 31)": [],
    "Interference and diffraction (Chapter 33)": [],

    # -- Formula booklet 5 (mechanics and thermodynamics) -----------------
    "Vectors (Chapter 1)": ["kinematics-2d"],
    "1D motion (Chapter 2)": ["kinematics-1d"],
    "2D motion (Chapter 3)": ["kinematics-2d"],
    "Newton’s Laws (Chapters 4 and 5)": ["forces", "equations-of-motion"],
    "Work and kinetic energy (Chapter 6)": ["work-and-energy"],
    "Potential energy (Chapter 7)": ["potential-energy", "energy-conservation"],
    "Momentum (Chapter 8)": ["collisions"],
    "Rotation of rigid bodies (Chapter 9)": ["rotation"],
    "Dynamics of rotational motion (Chapter 10)": ["rotation"],
    "Equilibrium and elasticity (Chapter 11)": ["forces", "rotation"],
    "Fluid mechanics (Chapter 12)": [],
    "Gravitation (Chapter 13)": ["gravitation"],
    "Periodic motion (Chapter 14)": ["harmonic-motion"],
    "Temperature and Heat (Chapter 17)": ["thermodynamics"],
    "Thermal properties of matter (Chapter 18)": ["thermodynamics"],
    "First law of thermodynamics (Chapter 19)": ["thermodynamics", "heat-pumps"],
    "Second law of thermodynamics (Chapter 20)": [
        "thermodynamics", "heat-pumps", "sustainability-flywheels"],

    # -- Formula booklet 6 (the numbered topic list) ----------------------
    "Uncertainties": ["uncertainties"],
    "Work and energy": ["work-and-energy"],
    "Power": ["work-and-energy"],
    "Collisions": ["collisions"],
    "Fixed-axis rotation": ["rotation"],
    "Angular momentum": ["rotation"],
    "Harmonic motion": ["harmonic-motion"],
    "Application of magnetic field and forces": [
        "magnetic-fields-forces", "generators-motors"],
    "Sources of magnetic field": ["sources-magnetic-field"],
    "Electromagnetic induction": ["electromagnetic-induction", "generators-motors"],
    "Electric charges and fields": ["electric-charges-fields"],
    "Electric potential and current": ["electric-potential-currents"],
    "Magnetic forces and fields": ["magnetic-fields-forces"],

    # -- 10060 course notes (Danish) --------------------------------------
    "Termodynamik 1 — Temperatur og varme": ["thermodynamics"],
    "Termodynamik 2 — Kinetisk gasteori": ["thermodynamics"],
    "Termodynamik 3 — Første hovedsætning": ["thermodynamics", "heat-pumps"],
    "Termodynamik 4 — Anden hovedsætning": [
        "thermodynamics", "heat-pumps", "sustainability-flywheels"],
    "Varmepumper": ["heat-pumps", "sustainability-flywheels"],
    "Elektriske ladninger og felter": ["electric-charges-fields"],
    "Elektrisk potentiale, strøm og modstand": ["electric-potential-currents"],
    "Magnetiske kræfter og felter": ["magnetic-fields-forces"],
    "Magnetfeltet fra en strøm": ["sources-magnetic-field"],
    "Generatorer og elektromotorer": ["generators-motors", "electromagnetic-induction"],
}

# short book code used in the thread title
BOOK_CODE = {
    "university-physics-vol1": "UP1",
    "university-physics-vol2": "UP2",
    "fundamentals-of-physics": "FOP",
    "physics-10060-summary": "10060",
    "formula-booklet-4": "FB4",
    "formula-booklet-5": "FB5",
    "formula-booklet-6": "FB6",
    "course-notes": "NOTE",
}

BOOK_ORDER = [
    "university-physics-vol1",
    "university-physics-vol2",
    "fundamentals-of-physics",
    "physics-10060-summary",
    "formula-booklet-4",
    "formula-booklet-5",
    "formula-booklet-6",
    "course-notes",
]

# per-book framing note added to the brief
BOOK_NOTE = {
    "physics-10060-summary": (
        "This is the course's own student-compiled summary. It is the material the "
        "exam is set from, so treat its conventions, constants and worked numbers "
        "as authoritative for this course. It is a summary, not a textbook: where "
        "it is thin, say so rather than inventing detail, and use the matching "
        "textbook chapter for the full treatment."),
    "formula-booklet-4": (
        "This is a FORMULA booklet: dense, formula-first notes, one page per topic, "
        "with almost no prose. Your explanation has to do the work the booklet does "
        "not do - say what each symbol is, what the formula means, when it is valid, "
        "and what the surrounding assumptions are. Do not simply restate the formula "
        "list; explain the physics."),
    "formula-booklet-5": (
        "This is a FORMULA booklet: dense, formula-first notes, one page per topic, "
        "with almost no prose. Your explanation has to do the work the booklet does "
        "not do - say what each symbol is, what the formula means, when it is valid, "
        "and what the surrounding assumptions are. Do not simply restate the formula "
        "list; explain the physics."),
    "formula-booklet-6": (
        "This is a numbered FORMULA booklet: one line per formula, with almost no "
        "prose. Your explanation has to do the work the booklet does not do - say "
        "what each symbol is, what the formula means, when it is valid, and what the "
        "surrounding assumptions are. Do not simply restate the formula list; explain "
        "the physics."),
    "course-notes": (
        "This note is written in DANISH. Write your explanation in English, but keep "
        "the Danish terms and give an English gloss the first time each appears "
        "(the course's own vocabulary is what the exam uses). Translate the content, "
        "do not merely report that it is Danish. The note also says which OpenStax "
        "chapter it covers - use that as the context for what is examinable."),
}


def slugify(text, maxlen=60):
    text = unicodedata.normalize("NFKD", text)
    text = text.replace("—", "-").replace("–", "-").replace("’", "").replace("'", "")
    text = re.sub(r"[^0-9A-Za-z]+", "-", text).strip("-").lower()
    if len(text) > maxlen:
        text = text[:maxlen].rstrip("-")
    return text


def build_prompt(book_meta, ch, topics, brief_path):
    return f"""\
You are the dedicated tutor thread for **Chapter {ch['number']}, "{ch['title']}"** of \
**{book_meta['title']}** ({book_meta['publisher']}).

Your job in this first turn is to give the student a **complete, structured explanation \
of the entire chapter**, and then stop. The student will come back to THIS thread with \
follow-up questions, so keep the thread alive and answer their later questions from \
the same material.

## Read these two files first

1. The shared rules that bind this thread - source-of-truth (never open a PDF), \
physics-accuracy (check against official solutions, 9.81 vs 9.82, sign conventions, \
validity conditions, all algebraic roots, no invented exam statistics), copyright, and \
the required shape of the answer:

        {RULES_FILE}

2. This chapter's brief - the exact chapter text file to read, its page range, its \
section list, and the course material that covers the same physics:

        {brief_path}

Then work through the chapter text file named in that brief, in full, reading it in \
chunks with Read until you have covered all of it.

## After you finish

Stop after the explanation. Do not ask what to do next, do not create files, do not \
edit anything in the repository, and do not start work on other chapters. This thread \
belongs to this one chapter; the student will post follow-up questions here.

Begin.
"""


def file_format(slug):
    """How the chapter text file is laid out, per book."""
    if slug in ("university-physics-vol1", "university-physics-vol2",
                "fundamentals-of-physics"):
        return ("It begins with a header block (book, chapter, printed page range, "
                "section list), then the chapter body with page markers of the form\n"
                "`=== printed page N (pdf page M) ===`.")
    if slug == "course-notes":
        return ("It begins with a header block (book, chapter, source file), then the "
                "note body. The note is one continuous HTML-to-text document; its\n"
                "sections are numbered heading lines such as ` 1 Newtons gravitationslov`.")
    return ("It begins with a header block (book, chapter, extracted page range, "
            "section list), then the chapter body.")


def build_brief(book_meta, ch, topics):
    path = BOOKS_DIR / book_meta["slug"] / ch["file"]
    sec_lines = "\n".join(
        "- {num} {title}{pg}".format(
            num=s["number"], title=s["title"],
            pg=f"   (printed p.{s['page']})" if s.get("page") else "")
        for s in ch["sections"]) or "- (no section list was recovered)"

    topic_block = ""
    if topics:
        rows = []
        for t in topics:
            rows.append(
                f"- Topic brief (course framing, worked examples, exam links):\n"
                f"    {ROOT / f'project/docs/topics/{t}.md'}\n"
                f"- Hard questions + official solutions + the traps they target:\n"
                f"    {ROOT / f'project/docs/hard-questions/{t}.json'}")
        topic_block = (
            "\n## Course material covering the same physics\n\n"
            + "\n".join(rows)
            + "\n\nUse these to check your numbers against the official solutions, to pick up\n"
              "the exact conventions the course and the exam use, and to know which mistakes\n"
              "the exam punishes. You do NOT need to reproduce them - the explanation must\n"
              "stand on its own, and the textbook chapter is the primary source.\n")

    note_block = ""
    if book_meta["slug"] in BOOK_NOTE:
        note_block = ("\n## What kind of material this is\n\n"
                      + BOOK_NOTE[book_meta["slug"]] + "\n")

    p_first = ch.get("printed_first_page")
    p_last = ch.get("printed_last_page")
    if p_first is None:
        pages = "n/a (this chapter is one continuous document)"
    else:
        pages = (f"{p_first} - {p_last} (pdf pages {ch.get('pdf_first_page')} - "
                 f"{ch.get('pdf_last_page')})")

    n = ch["characters"]
    size = (f"it is large - roughly {n:,} characters"
            if n > 20000 else
            f"roughly {n:,} characters - short enough to read in one or two Read calls")

    return f"""\
# Chapter brief - {book_meta['title']}, Chapter {ch['number']}: {ch['title']}

| Field | Value |
|---|---|
| **Book** | {book_meta['title']} ({book_meta['publisher']}) |
| **Chapter** | {ch['number']} - {ch['title']} |
| **Printed pages** | {pages} |
| **Chapter text file** | {path} |

## Chapter text file

Read this file in full, in chunks with Read ({size}). \
{file_format(book_meta['slug'])}
{note_block}
## Section list

{sec_lines}
{topic_block}"""


def main():
    specs = []
    for slug in BOOK_ORDER:
        meta = json.loads((BOOKS_DIR / slug / "_index.json").read_text(encoding="utf-8"))
        book_meta = {
            "slug": slug,
            "title": meta["book"],
            "publisher": meta["publisher"],
        }
        code = BOOK_CODE[slug]
        briefs_dir = BOOKS_DIR / slug / "_briefs"
        briefs_dir.mkdir(parents=True, exist_ok=True)
        for ch in meta["chapters"]:
            topics = TOPIC_MAP.get(ch["title"], [])
            brief_path = briefs_dir / f"{ch['number']:02d}.md"
            brief_path.write_text(build_brief(book_meta, ch, topics), encoding="utf-8")
            specs.append({
                "book": slug,
                "book_title": meta["book"],
                "code": code,
                "chapter": ch["number"],
                "chapter_title": ch["title"],
                "file": ch["file"],
                "brief": str(brief_path),
                "pages": [ch.get("printed_first_page"), ch.get("printed_last_page")],
                "characters": ch["characters"],
                "topics": topics,
                "thread_title": f"{code} Ch{ch['number']} — {ch['title']}",
                "prompt": build_prompt(book_meta, ch, topics, brief_path),
            })
    out = Path(os.environ.get("CHAPTER_TUTOR_STATE", "/tmp")) / "thread_specs.json"
    out.write_text(json.dumps(specs, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"wrote {len(specs)} specs -> {out}")
    print("total prompt chars:", sum(len(s["prompt"]) for s in specs))
    from collections import Counter
    print(Counter(s["book"] for s in specs))
    unmapped = [s["thread_title"] for s in specs if not s["topics"]]
    print("chapters with no course-topic mapping:", len(unmapped))
    for t in unmapped:
        print("   ", t)


if __name__ == "__main__":
    main()
