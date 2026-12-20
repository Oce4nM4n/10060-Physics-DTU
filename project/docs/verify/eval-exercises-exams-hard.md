# Evaluation: exercises, exams & hard questions

QA evaluation of the DTU 10060 Physics static study site exercise index, hard questions, and exam training pages. Read-only inspection only; no files were modified.

## Summary

The central exercise index carries the expected 525 exercise rows, the hard-questions index carries the expected 95 problems, and the exams index carries 16 exam records (15 cards + traps section). Counts match `search-index.json` exactly (exercise=525, hard_question=95, exam=16) with no duplicate record ids. Hard questions and exams are clean. The exercise index is structurally complete (every row has all required fields and a non-empty description) but has two real defect clusters: 35 duplicate ex-ids (non-unique across topics, causing ambiguous deep-linking) and 119 ex-ids whose official-answer row is missing from the target topic page (unresolved deep-links).

## Exercises — project/web/exercises/index.html

- [medium] `exercises/index.html` — 35 duplicate ex-ids across rows (e.g. `E1`–`E8` each appear in 3 topics: electric-potential-currents, sustainability-flywheels, gravitation; `E9`–`E21` appear in 2 topics each; plus `CH8-P5`/`CH8-P8`, `DEC2024-Q21`…`Q26`, `DEC2025-Q21`/`Q23`, `EMW5-EX3`/`EX4`, `JUN2025-10062-Q23`/`24`/`25`). 78 row occurrences share a non-unique id. Because deep-links are keyed by ex-id alone, duplicates make the official-answer anchor ambiguous (the search index registers only the first topic page seen for a given id). Suggested fix: make ex-ids globally unique (topic-qualified, e.g. `gravitation-E1`) or disambiguate deep-links by topic + id.
- [medium] `exercises/index.html` — 119 ex-ids have no resolvable topic-page row / anchor id missing on the target topic page (deep-link gap). Breakdown by topic: harmonic-motion 4, kinematics-1d 9, kinematics-2d 19, magnetic-fields-forces 35, potential-energy 19, sources-magnetic-field 25, sustainability-flywheels 8. Confirmed by inspection: `sources-magnetic-field/index.html` carries only 10 ex-id rows against 35 central-table rows; `sustainability-flywheels/index.html` carries zero ex-id rows against 8 central-table rows. Suggested fix: add the missing official-answer rows (span.ex-id with matching id) to the topic pages, or re-classify those central-table rows so data-topic points at a topic page that actually hosts them.
- Clean: 525 `.ex-row` records (expected 525) — all present. Every row has ex-id span, data-topic, data-category, data-level, data-block, data-family, and a non-empty `.ex-desc` description cell (0 missing fields, 0 empty descriptions). All 21 topics covered.

## Hard questions — project/web/hard-questions/index.html

- Clean: 95 `.hq-problem` records (expected 95). Every problem has a wrapper id ending in `-hq-N`, an `hq-meta`, a non-empty body, and all `-hq-N` wrapper anchor ids resolve on the page. No duplicate wrapper ids.

## Exams — project/web/exams/index.html

- Clean: 15 `.type-card` exam cards plus the `#traps` section = 16 exam records (expected ~16; matches search-index `exam=16`). The traps section (`<section id="traps">`) is present. No broken internal anchor links on the page.

## Global defects + Metrics block

Cross-check against `project/web/search-index.json`: exercise=525 (expected 525) ✓; hard_question=95 (expected 95) ✓; exam=16 (expected ~16) ✓; duplicate record ids in search index: 0 ✓.

| Metric | Value | Expected | Status |
|---|---|---|---|
| Exercise rows checked (.ex-row) | 525 | 525 | OK |
| Rows missing required fields (ex-id span, data-topic/category/level/block/family, .ex-desc) | 0 | 0 | OK |
| Rows with empty / missing .ex-desc | 0 | 0 | OK |
| Distinct ex-ids | 482 | 525 (unique) | 35 duplicate ids |
| Duplicate ex-ids (distinct) | 35 | 0 | Defect |
| Deep-links missing / unresolved (ex-id not on target topic page) | 119 | 0 | Defect |
| Hard-question records (.hq-problem) | 95 | 95 | OK |
| HQ missing wrapper / meta / body / unresolved anchors | 0 | 0 | OK |
| Exam records (cards + traps) | 16 | ~16 | OK |
| Search-index duplicate record ids | 0 | 0 | OK |

Total defects logged: 154 (35 duplicate ex-ids + 119 unresolved deep-links).

No files were modified.
