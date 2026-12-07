# Actual browser checks — December 7, 2026

Actor: AI operating the in-app browser; not a human teammate or outside peer review.

- Selected the psychology example deliberately under Add a lecture, confirmed its synthetic permission and saved it. One selected lecture appeared; other lecture bodies did not appear.
- Selected Questions and Semantic search + AI draft; entered “What is encoding?” Preview showed p01 (0.727437) and p02 (0.668519), with original text expandable.
- Explicitly checked permission to send these selected synthetic passages to Groq. Actual generation produced three questions: “What is encoding in memory processes?”, “What can hinder effective encoding?”, “How can encoding be improved?”
- Compared each answer with its source: information into memory (p01); insufficient attention hinders encoding (p02); connecting a concept with existing understanding works with meaning (p02). Opened every selected supporting quotation and the full original passage. These three observed answers were consistent with the synthetic original; no universal answer-entailment claim.
- Opened “How this draft was prepared”: current source version, BGE-small model revision, actual chunk IDs/scores and Groq model were visible. It explicitly warned that similarity/quotation checks do not establish meaning.
- Approved with note explicitly identifying the AI browser review. Student view showed these questions, separately expandable answer points and p01/p02 original citations.
- Opened Daniel’s integrated evidence desk. Live read-only mode loaded the same selected lecture’s three questions and reported zero reference issues, with meaning still requiring human review. No edit/publish controls appeared there.

Public example: https://lecture.megan373lab.xyz/library/GmBKXIFIcEHJj88z5UYOxQ?source=RoT6-_wyL6iwDzHs&format=questions

Desk: https://lecture.megan373lab.xyz/review.html?library=GmBKXIFIcEHJj88z5UYOxQ&source=RoT6-_wyL6iwDzHs

Browser trace ran against fingerprint a2706d15350485def3a147272bfe3fc063fe09bbaa49c29e58331c0a7a955fd4. Final release additionally pins transitive dependencies, retains the previous query in the preparation field and corrects the About text; generation/retrieval logic is unchanged. Final hosted HTTP receipt records the final fingerprint separately.

A transient gateway/404 occurred while the container was being recreated. The subsequent healthy release loaded and completed the above path. No recording or human review is inferred from these checks.
