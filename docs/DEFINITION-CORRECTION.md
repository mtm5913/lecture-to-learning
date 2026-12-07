# Questions survive corrected transcript definitions

Current patch release: `definition-corrections-2026-12-07`. [Megan’s actual walkthrough and clarified scenario](../evidence/megan-correction-feedback-2026-12-07.md).

The teacher corrects an incorrectly transcribed definition and rebuilds questions. For the reported case, changing “Encoding gets information into a bowl” to “Encoding gets information into memory” retains **What is encoding?** and updates its answer to **Getting information into memory.** The question cites p01 in the new transcript version. Storage and retrieval remain separate questions. Old material is stale/withdrawn until new review.

The local fallback now recognizes current action definitions such as gets/keeps/brings, ordinary definition forms and colon definitions, including coordinated clauses. Questions retain their source order. The prepared example pack is still used only when the exact cited text matches; mismatched old answers are never reused. This remains a bounded local parser, not general AI understanding or speech recognition. A teacher must check the source’s correctness and the answer’s meaning.

**Try the fix:** refresh the teacher desk, select the affected lecture, save the corrected transcript, choose Questions and click Rebuild questions. Look for What is encoding?, its new answer, the new version and original passage. Review before publishing. Rebuilding the same unchanged transcript may yield the same questions; it does not promise new variations.

## Actual checks

- [25 Python tests passed](../evidence/definition-correction-unit-2026-12-07.txt), including the exact reported edit, the clarified bowl → memory correction, question retention, answer updates, source version, stale prior output, coordinated clauses, internal commas and negation.
- [13 reader state checks passed](../evidence/definition-correction-reader-state-2026-12-07.txt).
- [59 hosted HTTPS assertions passed](../evidence/definition-correction-hosted-2026-12-07.json), including the exact corrected-direction regression. Pinned source: [`abaf60b`](https://github.com/mtm5913/lecture-to-learning/commit/abaf60b).
- [59 local HTTP assertions passed](../evidence/definition-correction-local-2026-12-07.json), including both directions. The intentionally incorrect intermediate source is a negative control left private, not public teaching material.

All checks above were AI-executed. Megan personally retried the fix and reported “okay the fix works” on December 7. [Her intentional test, bug report and successful retry](../evidence/megan-correction-feedback-2026-12-07.md#megans-personal-retry--successful) are recorded separately from AI checks. The broader [single-lecture workspace](LECTURE-WORKSPACE.md) remains in place, with its earlier evidence preserved.
