# Executed Build alternative — full context vs keyword passages

**AI-executed December 4, 2026.** Reproduce with `python3 scripts/compare_build.py`. [Exact inputs, expected IDs and returned IDs](build-comparison.json).

Both methods use the same six F01 paragraphs. Full context returns all paragraphs. Keyword retrieval tokenizes text, removes a documented stopword list, weights matching terms by inverse document frequency and keeps at most three paragraphs. It is lexical search, not BM25, semantic vectors or graph traversal. No embedding/model call occurred.

| Method | Expected-passage recall, seven answerable cases | Mean evidence characters, same cases |
|---|---:|---:|
| Full transcript | 1.0000 | 1475.0 |
| Keyword top-three | 0.8571 | 451.1 |

Six directly worded questions retrieved their expected passage with keyword search. P1, “Can a locator certify faithful speech recognition?”, was intended to refer to the p05 warning that timestamps do not guarantee transcript accuracy. It returned no keyword match. Full context necessarily includes p05 because it returns everything. M1, photosynthesis, has no supporting passage; keyword returned no results, while full context returned all six irrelevant passages. M1 is excluded from recall, not treated as a success just because an empty expected set is satisfied.

**Decision:** Retain all passages when preparing the short extractive guide. Keyword retrieval is an inspection/search aid with an explicit no-match response, not a reliable completeness filter. A longer lecture may make full context unwieldy; evaluate semantic retrieval or a stronger lexical method on independent questions before changing the architecture.

**Limits:** AI-authored fixture, AI-labeled expected evidence, eight purpose-selected questions, no independent benchmark and no repeated model generation. Character counts measure context size, not token costs, latency, correctness or usability. This actual experiment replaces no unrun vector/graph claim: the Plan’s graph presentation remains a paper exercise.
