# Optional topic — December 7, 2026

Megan tried rebuilding a guide without a question and received the old 3–500 character validation error. RAG does not require a teacher-entered question. The teacher’s actual task is preparing lecture materials, so topic entry is now optional.

**Current release:** `optional-topic-2026-12-07`, fingerprint `6b7e784eb39e0ffa99afdb7af86c72ecdd81878aa654cef92e7cd22204a5b761`.

[Open teacher workspace](https://lecture.megan373lab.xyz/) · [Actual hosted result](../evidence/optional-topic-hosted.json) · [Unit results](../evidence/optional-topic-unit.txt) · [Component results](../evidence/optional-topic-reader.txt) · [Setup](../app/README.md).

## Changed behavior

- Blank/whitespace topic: prepare a guide or question set across the selected lecture’s evidence. Preview also works with no entered topic.
- Entered topic: existing focused vector retrieval remains; a nonempty topic must still be 3–500 characters.
- Consent to send selected permitted passages to Groq, source/version scoping, draft privacy and teacher review are unchanged.
- A teacher can prepare either format without first inventing a question. The field says optional and explains blank-topic behavior.

For blank input, the app selects up to eight seed paragraphs distributed across the lecture. Excerpts from those paragraphs become automatic retrieval queries; the actual local embedding model retrieves up to two candidates for each. Candidates are merged round-robin into at most twelve parent passages. Groq identifies major concepts in the retrieved evidence and drafts up to six distinct supported items. This is a bounded lecture overview, not a promise that every concept in a long lecture appears. Metadata and the preview report passage coverage; teachers should inspect for omissions. The six-paragraph synthetic lecture has complete passage coverage in the actual check. This is not an executed graph system or a guarantee of comprehensive summarization.

## Actual checks

AI-run, not new human checks: 34 Python unit checks, 13 reader component checks and 12 actual hosted optional-topic assertions passed. The hosted check used the permitted psychology fixture and real local embeddings/Groq: blank preview, all six fixture passages represented, required external consent, guide creation with whitespace topic, question creation with whitespace topic, correct format/overview metadata, private drafts pending review, and the entered PIN topic still retrieving p03 first. See the actual receipt for draft text and source quotations. These new synthetic drafts were not automatically published.

Megan’s preceding walkthrough confirmed question generation, student view and the missing-evidence banner. [Her exact reported observations and usability feedback](../evidence/megan-vector-walkthrough-2026-12-07.md). Her personal retry is now complete: she reported “it went through without a question,” confirming blank-topic preparation succeeded. This does not imply she separately retested both formats or every output item; no outside peer or class presentation is invented.

Contribution: Megan identified the unnecessary question requirement and requested this change. AI implemented/deployed it and ran the checks. Daniel’s integrated evidence desk remains unchanged and continues to review approved output. Prior [vector architecture and comparison](VECTOR-RAG.md) and [combined contributions](COMBINED-CONTRIBUTIONS.md) remain linked.
