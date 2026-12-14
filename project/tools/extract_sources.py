"""Extract text from ALL course source material into project/extracted/.

Covers:
  * every PDF in the workspace (course decks, exercise sheets, solutions, exams,
    formula booklets) via `pdftotext -layout`
  * the self-contained HTML notes (`noter-*.html`, `dex-*.html`) - these carry
    MathJax LaTeX that pdftotext would destroy, so they are parsed to text
    while keeping the LaTeX source
  * the .docx formula booklet
  * the Maple .mw file
  * every .pptx lecture deck - a PPTX is a zip of DrawingML, so the slide text
    is read straight out of ppt/slides/slideN.xml together with the speaker
    notes in ppt/notesSlides/notesSlideN.xml.  No PDF is involved and no
    PowerPoint-compatible tool is needed.

Run with:  .venv/bin/python -I project/tools/extract_sources.py
Idempotent; rewrites the manifest each run.
"""

from __future__ import annotations

import hashlib
import html as htmllib
import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "project" / "extracted" / "text"
OUT.mkdir(parents=True, exist_ok=True)

# Large reference textbooks: extract TOC only, not full text.
BIG_REFERENCE = {
    "fundamentals-of-physics-textbook.pdf",
    "University_Physics_Volume_1.pdf",
    "University_Physics_Volume_2.pdf",
}

# Directories that hold duplicate copies of material already present elsewhere.
# Still extracted (cheap) but flagged so agents can prefer one canonical copy.
DUP_HINTS = ("10060 Physics (Polytechnical Foundation)", "allSlides", "springContent", "fallContent")


def slug(path: Path) -> str:
    rel = path.relative_to(ROOT)
    s = re.sub(r"[^A-Za-z0-9]+", "_", str(rel)).strip("_")
    return s[:150]


def pdf_pages(p: Path) -> int:
    try:
        out = subprocess.run(
            ["pdfinfo", str(p)], capture_output=True, text=True, timeout=60
        ).stdout
        m = re.search(r"^Pages:\s+(\d+)", out, re.M)
        return int(m.group(1)) if m else -1
    except Exception:
        return -1


def extract(p: Path, dest: Path, pages: str | None = None) -> int:
    cmd = ["pdftotext", "-layout"]
    if pages:
        cmd += ["-f", pages.split("-")[0], "-l", pages.split("-")[1]]
    cmd += [str(p), str(dest)]
    subprocess.run(cmd, capture_output=True, timeout=600)
    return dest.stat().st_size if dest.exists() else 0


# --------------------------------------------------------------------------
# HTML notes (MathJax).  We keep the LaTeX source and drop the chrome.
# --------------------------------------------------------------------------

_TAG_RE = re.compile(r"<[^>]+>")
_SCRIPT_RE = re.compile(r"<(script|style)\b.*?</\1>", re.S | re.I)


def extract_html(p: Path, dest: Path) -> int:
    raw = p.read_text(encoding="utf-8", errors="replace")
    # Keep the mathjax source intact: these notes put LaTeX in the body text.
    body = _SCRIPT_RE.sub(" ", raw)
    body = re.sub(r"<!--.*?-->", " ", body, flags=re.S)
    # Block-level tags become newlines so the text stays readable.
    body = re.sub(r"</(p|div|li|h[1-6]|tr|section|article|table|br)\s*>", "\n", body, flags=re.I)
    body = re.sub(r"<(br|hr)\s*/?>", "\n", body, flags=re.I)
    body = re.sub(r"</t[dh]\s*>", " | ", body, flags=re.I)
    body = _TAG_RE.sub(" ", body)
    body = htmllib.unescape(body)
    body = re.sub(r"[ \t\xa0]+", " ", body)
    body = re.sub(r"\n\s*\n\s*\n+", "\n\n", body)
    dest.write_text(body, encoding="utf-8")
    return dest.stat().st_size


def extract_docx(p: Path, dest: Path) -> int:
    try:
        with zipfile.ZipFile(p) as z:
            xml = z.read("word/document.xml").decode("utf-8", "replace")
    except Exception:
        return 0
    # paragraph and cell boundaries
    xml = re.sub(r"</w:p>", "\n", xml)
    xml = re.sub(r"</w:tc>", " | ", xml)
    xml = re.sub(r"<w:tab[^>]*/>", "\t", xml)
    xml = re.sub(r"<w:br[^>]*/>", "\n", xml)
    text = _TAG_RE.sub("", xml)
    text = htmllib.unescape(text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n\s*\n\s*\n+", "\n\n", text)
    dest.write_text(text, encoding="utf-8")
    return dest.stat().st_size


# --------------------------------------------------------------------------
# PPTX lecture decks.  A .pptx is a zip of DrawingML: each slide is
# ppt/slides/slideN.xml and each speaker note is
# ppt/notesSlides/notesSlideN.xml.  Paragraphs are <a:p>...</a:p> and the text
# runs inside them are <a:t>...</a:t>; the runs must be concatenated in order
# because a single sentence is usually split across several runs.
# --------------------------------------------------------------------------

_A_P_RE = re.compile(r"<a:p(?:\s[^>]*)?>(.*?)</a:p>", re.S)
_A_T_RE = re.compile(r"<a:t(?:\s[^>]*)?>(.*?)</a:t>", re.S)
_SLIDE_RE = re.compile(r"ppt/slides/slide(\d+)\.xml$")
_NOTES_RE = re.compile(r"ppt/notesSlides/notesSlide(\d+)\.xml$")
_NOTES_RELS_RE = re.compile(r"ppt/notesSlides/_rels/notesSlide(\d+)\.xml\.rels$")


def _drawingml_paragraphs(xml: str) -> list[str]:
    out: list[str] = []
    for pm in _A_P_RE.finditer(xml):
        runs = _A_T_RE.findall(pm.group(1))
        text = "".join(htmllib.unescape(r) for r in runs).strip()
        if text:
            out.append(text)
    return out


def _drawingml_slides(z: zipfile.ZipFile, pattern: re.Pattern[str]) -> dict[int, list[str]]:
    slides: dict[int, list[str]] = {}
    for name in z.namelist():
        m = pattern.search(name)
        if not m:
            continue
        try:
            xml = z.read(name).decode("utf-8", "replace")
        except Exception:
            continue
        slides[int(m.group(1))] = _drawingml_paragraphs(xml)
    return slides


def _notes_owner_map(z: zipfile.ZipFile) -> dict[int, int]:
    """Map a speaker-note part to the slide it belongs to.

    ppt/notesSlides/notesSlideN.xml is NOT slide N: PowerPoint numbers the note
    parts in their own order, so notesSlide2.xml can belong to slide6.xml.  The
    only reliable link is the relationship file
    ppt/notesSlides/_rels/notesSlideN.xml.rels, which points at the slide.
    """
    owners: dict[int, int] = {}
    for name in z.namelist():
        m = _NOTES_RELS_RE.search(name)
        if not m:
            continue
        try:
            xml = z.read(name).decode("utf-8", "replace")
        except Exception:
            continue
        targets = re.findall(r'Target="[^"]*?slides/slide(\d+)\.xml"', xml)
        if targets:
            owners[int(m.group(1))] = int(targets[0])
    return owners


def extract_pptx(p: Path, dest: Path) -> int:
    try:
        with zipfile.ZipFile(p) as z:
            slides = _drawingml_slides(z, _SLIDE_RE)
            raw_notes = _drawingml_slides(z, _NOTES_RE)
            owners = _notes_owner_map(z)
    except Exception:
        return 0
    # Re-key the notes onto the slide they actually belong to.
    notes: dict[int, list[str]] = {}
    unmapped = 0
    for n, body in raw_notes.items():
        if not body:
            continue
        owner = owners.get(n)
        if owner is None:
            # No relationship found: keep the note but do not pretend it is
            # authoritative - it is reported as unmapped in the header.
            owner = n
            unmapped += 1
        notes.setdefault(owner, []).extend(body)
    lines: list[str] = []
    lines.append(f"# Source: {p.relative_to(ROOT)}")
    lines.append("# Format: PowerPoint (OOXML). Text extracted from the "
                 "DrawingML of each slide; speaker notes are quoted under the "
                 "slide they belong to. Images, equations stored as pictures and "
                 "animations are NOT represented in this text.")
    lines.append(f"# Slides: {len(slides)}   slides with speaker notes: {len(notes)}"
                 + (f"   notes parts without an owner relationship: {unmapped}"
                    if unmapped else ""))
    lines.append("")
    for n in sorted(slides):
        body = slides[n]
        head = f"--- Slide {n} ---"
        if not body:
            lines.append(head + "  [no text on this slide]")
        else:
            lines.append(head)
            lines.extend(body)
        if n in notes and notes[n]:
            lines.append(f"  [speaker notes, slide {n}]")
            lines.extend("    " + t for t in notes[n])
        lines.append("")
    dest.write_text("\n".join(lines), encoding="utf-8")
    return dest.stat().st_size


def main() -> int:
    pdfs = sorted(
        p
        for p in ROOT.rglob("*.pdf")
        if ".git" not in p.parts
        and ".venv" not in p.parts
        and "project" not in p.parts
    )
    manifest = []
    seen_sha: dict[str, str] = {}
    for p in pdfs:
        rel = p.relative_to(ROOT)
        name = slug(p)
        txt = OUT / f"{name}.txt"
        pages = pdf_pages(p)
        big = p.name in BIG_REFERENCE
        sha = hashlib.sha1(p.read_bytes()).hexdigest()[:12]
        size = 0
        if big:
            # extract front matter + TOC and a middle sample only
            for tag, rng in (("toc", "1-40"), ("sample", "100-120")):
                d = OUT / f"{name}__{tag}.txt"
                extract(p, d, rng)
            size = txt.stat().st_size if txt.exists() else 0
        else:
            size = extract(p, txt)
        dup = ""
        if sha in seen_sha:
            dup = seen_sha[sha]
        else:
            seen_sha[sha] = str(rel)
        manifest.append(
            {
                "path": str(rel),
                "name": p.name,
                "dir": str(rel.parent),
                "pages": pages,
                "bytes": p.stat().st_size,
                "sha1": sha,
                "text_file": str(txt.relative_to(ROOT)),
                "text_bytes": size,
                "reference_textbook": big,
                "duplicate_of": dup,
                "status": (
                    "reference_partial" if big
                    else ("extracted" if size > 0 else "EXTRACTION_FAILED")
                ),
            }
        )
        print(f"{pages:>5}p  {size:>9}B  {'DUP' if dup else '   '}  {rel}")

    # ---- HTML notes -------------------------------------------------------
    htmls = sorted(
        p
        for p in ROOT.rglob("*.html")
        if ".git" not in p.parts
        and ".venv" not in p.parts
        and "project" not in p.parts
    )
    for p in htmls:
        rel = p.relative_to(ROOT)
        name = slug(p)
        txt = OUT / f"{name}.txt"
        size = extract_html(p, txt)
        manifest.append(
            {
                "path": str(rel),
                "name": p.name,
                "dir": str(rel.parent),
                "pages": -1,
                "bytes": p.stat().st_size,
                "sha1": hashlib.sha1(p.read_bytes()).hexdigest()[:12],
                "text_file": str(txt.relative_to(ROOT)),
                "text_bytes": size,
                "reference_textbook": False,
                "duplicate_of": "",
                "status": "extracted" if size > 0 else "EXTRACTION_FAILED",
            }
        )
        print(f"{'html':>5}  {size:>9}B       {rel}")

    # ---- docx / pptx / other ---------------------------------------------
    for pat in ("*.docx", "*.pptx", "*.mw", "*.csv"):
        for p in sorted(ROOT.rglob(pat)):
            if ".git" in p.parts or ".venv" in p.parts or "project" in p.parts:
                continue
            rel = p.relative_to(ROOT)
            name = slug(p)
            txt = OUT / f"{name}.txt"
            if p.suffix == ".docx":
                size = extract_docx(p, txt)
            elif p.suffix == ".pptx":
                size = extract_pptx(p, txt)
            else:
                size = p.stat().st_size
                txt.write_bytes(p.read_bytes())
            manifest.append(
                {
                    "path": str(rel),
                    "name": p.name,
                    "dir": str(rel.parent),
                    "pages": -1,
                    "bytes": p.stat().st_size,
                    "sha1": hashlib.sha1(p.read_bytes()).hexdigest()[:12],
                    "text_file": str(txt.relative_to(ROOT)),
                    "text_bytes": size,
                    "reference_textbook": False,
                    "duplicate_of": "",
                    "status": "extracted" if size > 0 else "EXTRACTION_FAILED",
                }
            )
            print(f"{p.suffix:>5}  {size:>9}B       {rel}")

    (OUT / "_manifest.json").write_text(json.dumps(manifest, indent=2))
    print(f"\n{len(manifest)} source files processed -> {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
