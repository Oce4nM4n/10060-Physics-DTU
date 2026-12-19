# Content expansion and generalized search — December 2026

This note records the active implementation wave. It is a coordination
document, not a replacement for `CONVENTIONS.md`.

## 1. Content expansion

Four implementation agents are running with **maximum reasoning effort** and
non-overlapping file ownership. No more than four agents are active at once.

| Agent | Topic pages owned |
|---|---|
| Mechanics | `kinematics-1d`, `kinematics-2d`, `forces`, `equations-of-motion`, `harmonic-motion` |
| Energy and rotation | `uncertainties`, `work-and-energy`, `potential-energy`, `energy-conservation`, `collisions`, `rotation`, `gravitation` |
| Thermal physics | `thermodynamics`, `heat-pumps`, `sustainability-flywheels` |
| Electromagnetism | `electric-charges-fields`, `electric-potential-currents`, `magnetic-fields-forces`, `sources-magnetic-field`, `electromagnetic-induction`, `generators-motors` |

Each page receives:

* at least one new first-principles derivation or validity/limit analysis;
* original basic, standard and exam-style worked examples;
* one additional meaningful calculator or simulation;
* concrete trap discrimination and source-supported exam links;
* at least two relevant cross-topic links.

Agents may read all extracted course text, but may edit only their own topic
HTML files. Existing exercise ids, calculators, simulations and anchors must be
preserved. Every changed topic is tested with `project/tools/calc_harness.js`;
the orchestrator reruns the deterministic and browser gates after integration.

## 2. Generalized site search

The search layer will be generated rather than hand-maintained so that it
cannot drift from the website. Its first release will include:

* a generated offline index at `project/web/assets/js/search-index.js`;
* a search page at `project/web/search/index.html`;
* coverage of topic pages, central pages, notebook hub entries, notebook
  markdown/code (without binary output payloads), exercises, hard questions,
  and the tools page;
* token, phrase and prefix matching with lightweight field weighting;
* filtering by content type, topic and difficulty/priority where available;
* highlighted snippets, stable deep links and keyboard access;
* no network dependency and no framework.

The builder will live at `project/tools/build_search_index.py`. It will be run
after the content wave so that the index includes all new examples. The search
page will be linked from the central homepage and each topic sidebar.

## 3. Critique wave

After the four content agents finish and the search integration is verified,
four independent critique agents will audit the entire site in four
non-overlapping slices: mechanics, energy/rotation, thermal/sustainability and
electromagnetism/central functionality. Each critic must independently
re-derive numerical claims, exercise the calculators and simulations, follow
cross-links, and check the generalized search against representative queries.
Findings will be returned to the orchestrator for repair before a final gate
pass.
