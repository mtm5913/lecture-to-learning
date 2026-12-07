# Megan’s follow-up walkthrough and correction bug — December 7

Megan personally examined the redesigned questions and reported that the first encoding question and the changes looked good. She then changed the encoding definition to test whether the answer would update and found the encoding question disappeared after transcript correction/preparation. She also observed that rebuilding an unchanged short transcript did not produce different questions; that variation was not her main concern.

Her actual test sentence was: “Encoding gets information into a bowl, storage keeps it available over time, and retrieval brings it back when we need it. Those are different processes, so a memory problem does not always have the same explanation.” She intentionally used an incorrect definition to make answer changes obvious.

She clarified the intended real workflow: a microphone could mistranscribe “into memory” as “into a bowl”; the teacher corrects it back to “into memory,” and encoding should remain available as a question with the corrected answer. Audio transcription itself is still not implemented; this is a transcript-correction scenario.

Root cause: any changed passage stopped matching the prepared psychology answer pack (correct behavior against stale evidence), but the fallback recognized only explicit “is/means/refers to” definitions, not “Encoding gets …” or the coordinated storage/retrieval clauses. All the prepared p01 definition questions could therefore disappear. Fallback items were also appended after later passages, making order unstable.

Fix: extract current definition clauses, including action wording and coordinated clauses, preserve commas/negation inside answers, and keep questions in source-passage order. Never reuse a mismatched prepared answer. Rebuilding unchanged text is intentionally deterministic; the interface now says Rebuild and explains that unchanged text may give the same questions.

AI tests reproduce both directions: memory → deliberately incorrect bowl shows a bowl-derived PRIVATE draft, and bowl → corrected memory retains one encoding question with the corrected memory answer and p01 citation/new source version. Storage/retrieval remain present, old drafts become stale and publication stays withdrawn until renewed review. No deliberately incorrect test answer is approved for public use.

This records actual positive user observations and an actual defect report. Automated retests remain distinct from Megan’s personal retry, recorded below. No new external peer review is inferred.


## Megan’s personal retry — successful

On December 7, after receiving the fixed app link, Megan reported: “okay the fix works.” This is her own reported confirmation of the corrected-definition question behavior. It completes her retry of this specific defect; the earlier intentional mistake and discovery remain her testing contribution. Browser/device, an independent footer/version inspection and additional steps beyond that confirmation were not supplied and are not inferred. This is not an outside-peer review or class-presentation record.
