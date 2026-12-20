# DTU 10060 Physics (PG) — Learning & Computational Study Ecosystem

Credit to https://github.com/SFSteffensen/DTU-10060-Physics-Tools for some of the physics tools under tools/ 

A self-contained, offline study environment for the DTU course **10060 Physics (PG)**
(= 10018 Physics 1, Polytechnical Foundation). It covers both semesters of the course:
the spring **mechanics** half and the autumn **thermal physics + electromagnetism** half.

Everything here is static HTML + vanilla ES2019 JavaScript + Python/Jupyter notebooks.
There is **no build step, no npm runtime dependency and no framework**. Open
`project/web/index.html` in a browser and it works.

---

## 1. Layout

```
project/
  web/                         the static site
    index.html                 central landing page (curriculum, topics, notebooks,
                               knowledge graph, exam preparation, method)
    topics/<slug>/index.html   one website per topic (21 topics)
    exercises/index.html       central exercise index (every course exercise)
    exams/index.html           exam-training page (format, traps, self-test)
    notebooks/index.html       notebook hub (read in browser / download .ipynb)
    assets/
      css/physics.css          the design system (shared, do not edit per topic)
      js/physics.js            Phys.calculator / Phys.canvasStage / Phys.animate
      js/ecosystem-data.js     GENERATED - drives the homepage
      vendor/katex/            vendored KaTeX, for offline math rendering
  notebooks/<Dir>/<slug>_*.ipynb    the notebook ecosystem (one main notebook per topic)
  docs/
    CONVENTIONS.md             the shared contract every builder obeys
    CURRICULUM.md              the 21 topics, the source manifest, the gaps
    source-manifest.md         every inspected source file (410 rows)
    topic-source-map.json      topic -> original source paths
    topic-sources.json         topic -> resolved extracted-text paths
    topics/<slug>.md           one curriculum brief per topic (12 sections)
    exams/exam-analysis.md     cross-paper examination analysis
    exams/papers/<key>.md      one per-paper question inventory (15 sources)
    exams/exams-2024-2025.md   earlier careful analysis of two papers
    opgave-transcription-notes.md  legibility issues in the handwritten problem sets
    qa-report.md               the final QA audit
  extracted/
    text/                      every source file converted to text (pdftotext / HTML)
    notebooks/                 every course notebook dumped to text
    text/opgave-transcripts/   35 vision transcripts of the handwritten weekly sets
  tools/                       the build and verification scripts
```

---

## 2. Running it

**The site.** Open `project/web/index.html` directly, or serve the folder:

```bash
cd project/web && python3 -m http.server 8000
# -> http://localhost:8000/
```

`file://` works too — every script is local and there is no fetch/XHR anywhere.

**The notebooks.** The project venv already has everything:

```bash
.venv/bin/python -m jupyter lab project/notebooks/
```

---

## 3. Tooling

| Command | What it does |
|---|---|
| `.venv/bin/python -I project/tools/extract_sources.py` | Extract every PDF/HTML/DOCX/IPYNB in the workspace to text under `project/extracted/` |
| `.venv/bin/python -I project/tools/build_manifest.py` | Regenerate `topic-sources.json` and `source-manifest.md` |
| `.venv/bin/python -I project/tools/build_index.py` | Regenerate `project/web/assets/js/ecosystem-data.js` from the real files |
| `node project/tools/calc_harness.js project/web/topics/<slug>/index.html` | Headless run of every calculator on a topic page; exit 0 = all ok |
| `.venv/bin/python -I project/tools/run_notebooks.py --slug <slug>` | Execute notebooks headlessly; reports PASS/FAIL per notebook |
| `.venv/bin/python -I project/tools/build_notebook_html.py` | Execute + render every notebook to a self-contained HTML page under `project/web/notebooks/` |
| `.venv/bin/python -I project/tools/check_links.py` | Deterministic link/anchor/structure check across all pages |

The workflow scripts under `project/tools/` (`wave-briefs.js`, `wave-exams.js`,
`wave2-build.js`, `wave3-verify.js`, `wave4-integrate.js`,
`vision-transcribe*.js`) are the multi-agent build recipes. They are the
reproducible record of how the ecosystem was built.

---

## 4. The shared contracts

* **`Phys.calculator(spec)`** — a solver with declared fields (unit, default,
  step, range), validation, a step-by-step derivation shown to the student, a
  method explanation and an optional warning. It never returns a hard-coded
  answer. See `project/docs/CONVENTIONS.md` §6.
* **`Phys.canvasStage(canvas, opts)` + `Phys.animate(fn, draw)`** — a world→screen
  stage with a fixed-timestep accumulator, used for the simulations. See
  `CONVENTIONS.md` §7.
* **Notebooks** — nine sections, a clearly delimited `USER INPUTS` block near the
  top, matplotlib with the Agg backend, and a self-check section that asserts
  physically expected results and prints PASS/FAIL. See `CONVENTIONS.md` §8.

---

## 5. Ground rules

These are enforced by the builders and re-checked by the verification wave:

* **Never open a PDF.** Every source is read from `project/extracted/text/*.txt`.
* `g = 9.81 m/s²` unless the source says otherwise — and the page says which.
* Every equation states its validity conditions and is labelled
  FUNDAMENTAL LAW / DERIVED FORMULA UNDER ASSUMPTIONS / APPROXIMATION /
  MATHEMATICAL IDENTITY.
* Every number is checked against the course's own official solutions.
* No invented exam statistics: every count names the paper it came from.
* Exercise and exam material is paraphrased in original prose, never reproduced.
* File ownership is strict — a topic builder writes only inside its own topic
  directory and its own notebook directory.
