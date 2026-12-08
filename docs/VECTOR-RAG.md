# Vector RAG: current release and research review

## Optional-topic update

The current patch is `optional-topic-2026-12-07`: [behavior, bounds and actual checks](OPTIONAL-TOPIC.md). Topic entry is optional for both preview and preparation. Earlier vector release and comparison results below remain historical evidence; they are not silently rerun or renamed. Megan’s [reported vector walkthrough](../evidence/megan-vector-walkthrough-2026-12-07.md) is completed; her optional-topic retry is also complete: “it went through without a question.”

## Working output

[Browser-checked encoding questions](https://lecture.megan373lab.xyz/library/GmBKXIFIcEHJj88z5UYOxQ?source=RoT6-_wyL6iwDzHs&format=questions) · [Their integrated evidence desk](https://lecture.megan373lab.xyz/review.html?library=GmBKXIFIcEHJj88z5UYOxQ&source=RoT6-_wyL6iwDzHs).

An AI browser reviewer compared all three generated encoding answers with p01/p02 and their selected source sentences before approving this permitted synthetic example. This is not Megan’s or Daniel’s personal approval. [Browser check record](../evidence/vector-browser.md).

[Hosted-check interference question](https://lecture.megan373lab.xyz/library/ezL_AcHfoQf0dVvBniL-6g?source=A8tABwgMWSwNp-Y1&format=questions) · [Its source comparison](https://lecture.megan373lab.xyz/review.html?library=ezL_AcHfoQf0dVvBniL-6g&source=A8tABwgMWSwNp-Y1). Its answer accurately distinguishes old→new from new→old interference against p03. The initial withdrawn output is retained only as failure evidence, not as the current viewing example.

## Reader and question

A teacher needs useful lecture questions with evidence they can inspect before students use them. A student needs to see which lecture/version supports an answer. Research question: can semantic retrieval find the relevant passage when a teacher describes a topic differently from the transcript, and can a source-bounded model draft useful questions for teacher review?

**Implemented release:** `vector-rag-2026-12-07`; runtime fingerprint `e9af8f2ad811f80fce784218388961408195f1b814e8070a5cead7ca0d053f9d`. Earlier releases used a prepared psychology lesson pack/definition rules; those were not vector RAG. This release closes that gap rather than relabeling the earlier work.

[Teacher workspace](https://lecture.megan373lab.xyz/) · [Runtime identity](https://lecture.megan373lab.xyz/api/version) · [Final hosted vector checks](../evidence/vector-final-hosted.json) · [Storage checks](../evidence/vector-storage.json) · [Setup](../app/README.md) · [Publication, clean-checkout and CI receipt](../evidence/vector-publication.md).

## Permitted original source and trace

[Psychology lecture](../fixtures/lecture-script.md) is project-authored, AI-assisted synthetic text: no real teacher, students, recording or measured timestamps. The [manifest](../fixtures/source-manifest.json) records permission, hash, and original fact-check references. OpenStax pages and Talarico/Rubin are concept-verification references, not imported model input. No permission to ingest arbitrary textbooks is inferred from public access.

The teacher deliberately chooses one lecture, attests permission, and imports it. The normalized text hash deduplicates repeated imports within the workspace. Paragraphs keep passage IDs such as p03. Each paragraph is split into at most 1,200-character chunks with 150-character overlap and parent/offset/hash metadata. Local FastEmbed/ONNX BGE-small-en-v1.5 creates normalized 384-number vectors. SQLite stores actual vectors, source ID, source version, model revision, chunk ID, offsets and text. Exact cosine search considers only the selected lecture/current version/current model. This small corpus does not need an external vector database.

For “Why does an old PIN keep coming to mind?”, p03 (password/interference) ranks first, score 0.658283; lexical search ranks p06 and p05 ahead of p03. Teacher can preview original candidate passages. Only candidates above 0.58 are sent to Groq **after explicit permission for that draft**. The model `openai/gpt-oss-20b` prepares conceptual questions/answer points using those passages. The model selects IDs of original source sentences; the server resolves those IDs to exact source text and checks schema and passage ownership. Draft metadata records query, retrieval scores/chunks, model, source version/hash and provider request ID. The teacher checks meaning, can edit, and approves before publication. Daniel’s integrated evidence desk compares the approved output with original source passages.

A transcript correction produces new versioned embeddings and invalidates prior publication. A generation completing against an outdated version is rejected. Teacher edits create a fresh draft and retain generation provenance, marked teacher-edited; renewed review is required.

## Alternatives and bounded decision

| Approach | Actual advantage | Cost/limit | Decision |
| --- | --- | --- | --- |
| Local lexical retrieval + local prepared/definition draft | Inspectable, no external model call; useful baseline | Depends on matching words/rules; prepared pack does not generalize | Retained as explicitly labeled local baseline |
| Local learned vectors + retrieved-evidence Groq draft | Finds a paraphrased topic and generates source-linked questions from current passages | Model memory, external processing consent, provider availability, possible unsupported answers | Selected for semantic question preparation, with teacher review |

Graph retrieval was researched but not implemented. The current question is passage relevance within one lecture, not traversal of curated prerequisite/entity relationships. A graph would require defining and checking edges with little demonstrated benefit for this first workflow. Vectors find similar meaning; generation/paraphrasing is a separate step. A future graph experiment would need actual relationship questions and checks before claiming improvement.

The six-question experiment is in the hosted receipt: four supported topic questions and two unrelated topics. Vector search improved the PIN query’s first result; both approaches found the confidence passage. For studying, vector ranks recap p06 before detailed p04; it is not universally better. Both unrelated vector queries returned no candidates at 0.58. The cutoff was tuned after exploratory scores on this same tiny fixture; this is **not a held-out accuracy estimate**. A medication question retrieves memory-related text but the generator reports an evidence gap rather than a dosage. No broad accuracy percentage is claimed.

## Checks, observations and decisions

- 33 Python unit checks: workflow, permissions, model-response citation/quote validation and concurrent-change rejection. Model calls in these unit cases are mocked; they do not establish real retrieval.
- 13 evidence-desk state checks: source/version filtering, failure recovery, question rendering and meaning-review labels.
- 59 baseline HTTP checks locally and hosted: import/reimport, invalid inputs, capability permissions, editing, approval and correction withdrawal.
- 7 actual local ONNX/storage checks: real vector shape/norm, repeat-import count, persistence after reconnect, version separation, source isolation and on-demand rebuild. No mock vectors.
- 17/17 final hosted actual vector/provider checks (final fingerprint matched): same-question lexical/vector comparison, consent rejection, generated draft/quotes, private-before-review, unsupported query gap, correction retaining encoding question, anonymous denial. See the receipt for executed results.

**A check that changed the work:** the initial actual Groq draft passed quotation validation but added an unsupported claim about the old PIN being “encoded strongly.” A recap citation also did not support every detail of its answer. The AI reviewer caught this by comparing answers with original passages. That public AI test draft was withdrawn, the drafting instructions were tightened (one passage must support every answer detail; fewer items are allowed), and generation was rerun. A subsequent attempt combined non-adjacent sentences into a fake contiguous quotation; the validator rejected it without creating a draft. Drafting now selects original sentence IDs instead of rewriting quotations. [Rejected attempt](../evidence/vector-quotation-rejection.json). [Initial result, retained honestly](../evidence/vector-initial-review.json). This demonstrates why a valid quote is insufficient to prove answer support; teacher review remains essential. This is an AI-discovered change, **not a fabricated human peer review**.

Megan’s earlier intentional bowl/memory test and successful retry remain [actual human evidence](../evidence/megan-correction-feedback-2026-12-07.md). This new vector release has automated/AI checks; Megan’s vector walkthrough and blank-topic retry are now recorded in the linked walkthrough evidence. [Daniel’s December 8 source-filter/reload check](../evidence/daniel-integrated-check-2026-12-08.md) is now recorded as complete within that scope. The outside peer problem/change/retry review remains unconfirmed. An actual peer should question the tuned cutoff or whether each answer’s one citation supports every detail; record their words, decision and any retest here.

## Checkable stories and cross-review

These owners/reviewers are the agreed work split to use for the new release; they are not claims that either person performed unreported checks.

| Story | Owner | Different reviewer | Observable check |
| --- | --- | --- | --- |
| Teacher chooses one permitted lecture and imports twice without duplicates | Megan | Daniel | Same source ID; no extra vector rows; other lectures absent |
| Teacher describes a topic using different wording and inspects semantic evidence | Megan | Daniel | PIN query retrieves p03; compare lexical ranking |
| Teacher gets useful cited questions or an honest evidence gap | Megan | Daniel | Actual model answers/quotes trace to current passage; unsupported medication request has no dosage |
| Teacher corrects a mistranscribed definition and regenerates safely | Megan | Daniel | Encoding question remains with memory answer in v2; old publication withdrawn |
| Student compares approved answer and original passage/version | Daniel | Megan | Read-only evidence desk resolves current citations; anonymous changes denied |

## Contribution and help

Megan chose the lecture workflow, selected vector research direction, requested this transition, authorized reuse of her existing Groq service, and supplied the usability/correction tests that shaped the system. Daniel built the read-only evidence desk, source/version filters and side-by-side comparison and fixed the three linked peer issues in his component. AI implemented the new embedding/retrieval/generation integration, deployment, automated checks and documentation. Neither teammate is credited with writing AI-produced code or running new checks they have not reported. [Full combined record](COMBINED-CONTRIBUTIONS.md).

## Sources and limits

Technical originals consulted December 7, 2026: [FastEmbed documentation](https://qdrant.github.io/fastembed/), [BGE-small model card](https://huggingface.co/BAAI/bge-small-en-v1.5), [pinned ONNX distribution](https://huggingface.co/Qdrant/bge-small-en-v1.5-onnx-Q/tree/aa8f8b060edb00e03bfdd08813a2949946c8ba55), [Groq structured outputs](https://console.groq.com/docs/structured-outputs). Assets are hash-pinned in [model manifest](../app/embedding-model.json); MIT model. No repository model code is executed.

Limits: source attestation is not independent permission verification; public demo contains only permitted synthetic text. No live recording/STT, institutional sign-in, class roster, account recovery, graph engine, durable provider uptime guarantee, comprehensive abuse controls or independent entailment proof. Exact search is appropriate for this bounded corpus, not a scale benchmark. Provider draft wording can vary; repeated unchanged questions are possible. Passing the tiny checks does not establish classroom reliability. A real teacher must compare answers with the evidence before using or publishing.

Final answer inspection: the actual final provider response distinguishes older→newer proactive interference and newer→older retroactive interference, both supported by selected p03 sentences. The corrected encoding answers reference current v2 p01/p02 and contain “memory,” not “bowl.” The actual unsupported medication response says no evidence discusses dosage. These are bounded AI inspections of the recorded outputs, not independent human evaluation.
