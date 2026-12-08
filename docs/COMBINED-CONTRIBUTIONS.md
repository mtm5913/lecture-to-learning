# Combined system and contribution record

**December 8 status update:** [Daniel’s December 8 source-filter/reload check](../evidence/daniel-integrated-check-2026-12-08.md) is complete as reported in his own shared-README commit. Megan’s vector walkthrough and blank-topic retry are also recorded. Outside classmate problem/change/retry evidence, presentation and Canvas submissions remain unconfirmed. Earlier dated integration statements below describe the evidence available at that time.

**Current workspace update:** [Lecture selection, concise materials, teacher editing and actual checks](LECTURE-WORKSPACE.md). This section retains the earlier release evidence.

**December 7 sample update:** The current demo uses a synthetic psychology lecture. [New source, example and executed checks](PSYCHOLOGY-DEMO.md). The integrated-release evidence below is retained as the earlier version.

**Integrated version:** `integrated-library-2026-12-06`. [Hosted teacher desk](https://lecture.megan373lab.xyz/) · [approved example](https://lecture.megan373lab.xyz/library/JWLJHSWfASrYsEYtM6ZIuA) · [evidence desk for that example](https://lecture.megan373lab.xyz/review.html?library=JWLJHSWfASrYsEYtM6ZIuA) · [release checks](CHECKED-RELEASE.md).

## Combined outcome

One system now connects Megan’s lecture-to-learning workflow with Daniel’s read-only evidence desk: permitted synthetic transcript → versioned passages → extractive guide or fixed question prompts → teacher inspection and approval → searchable published library → source/version/text filters and side-by-side published text versus cited passage. Both desks use the same backend and publication rules. Changing the source withdraws old approved output until renewed review. A teacher may approve their own lecture. The student desk cannot edit or approve.

The integration lives in Megan’s repository and deployment. Daniel’s repository/branch has not been changed by this integration. The original December 4 release tag is preserved. Fieldlight’s address and application remain separate.

## Megan

Megan chose the lecture-based educational publishing problem, defined the teacher/transcript/review/publication path, supplied prior RAG research and clarified that the lecture’s teacher may approve their own materials. She directed the AI-assisted implementation and this integration on her repository. [Combined design decision](combined-decision.md) · [research notes](research-notes.md).

Her actual December 6 walkthrough inspected synthetic origin/permission and timestamps, imported and repeated an import, prepared and inspected a guide, approved it, saw library citations and tried a missing title. She identified that the output was exact transcript wording, so paraphrasing quality could not be evaluated. [Her reported observations](../evidence/megan-walkthrough-2026-12-06.md). This predates the newly integrated evidence desk; no personal retest of that new desk is claimed.

## Daniel

Daniel contributed the original searchable learning-library proposal, source/version filtering, mobile citation usability and renewed review after source changes. He then supplied the read-only library evidence desk: its HTML, CSS, JavaScript, explicit synthetic snapshot and integration instructions. The desk compares published extracts with cited passages and flags missing, duplicated or mismatched references. [Original proposal](https://github.com/dan38-cmyk/Group-Content-System/blob/de003bb/RESEARCH.md) · [component branch](https://github.com/dan38-cmyk/Group-Content-System/tree/review4-component/component).

The initial reviewed component was commit [`92ad3f9`](https://github.com/dan38-cmyk/Group-Content-System/commit/92ad3f914426b7cff0f61e308957603a5185bbe6). Daniel’s updated commit [`5dd7fc5`](https://github.com/dan38-cmyk/Group-Content-System/commit/5dd7fc537eee4ca2a5de00246f3f6f15ef84be9d) fixes the three reported findings: failed reloads reviving old evidence, omitted question prompts and malformed live links falling back to a snapshot. **The integrated files were copied from this fixed commit.** [Issue 1](https://github.com/dan38-cmyk/Group-Content-System/issues/1) · [issue 2](https://github.com/dan38-cmyk/Group-Content-System/issues/2) · [issue 3](https://github.com/dan38-cmyk/Group-Content-System/issues/3).

His supplied work and checks disclose AI assistance. Credit here identifies his submitted component and design contribution, not a claim that he personally hand-wrote every line or performed our integration tests. At the original integration, no Daniel human walkthrough had been supplied. His December 8 source-filter/reload check is now recorded above; it is not a report of every teacher action. His portfolio and individual SQL/RAG app are separate deliverables and were not merged into this system.

## Integration and assistance

At Megan’s request, AI reviewed and adopted Daniel’s four fixed component assets, added explicitly allowed server routes and Compare with source links, connected the same anonymous approved-library endpoint, added navigation and release identity, and added defensive clearing after a partially malformed response. UTF-8 reads and LF checkout rules improve cross-platform consistency. The release manifest now covers the added assets. The database schema, editing-cookie permissions and teacher self-approval rule are retained.

AI wrote and executed 11 component state regressions, extended the server integration checker to 43 assertions, ran the 13 Python unit tests and checked the local browser flow. Those are automation/AI observations, not either student’s personal checks or independent human peer feedback. [State results](../evidence/integration-reader-state-2026-12-06.txt) · [unit results](../evidence/integration-unit-2026-12-06.txt) · [local integrated results](../evidence/integration-local-2026-12-06.json) · [browser observations](../evidence/integration-browser-2026-12-06.md).

The combined code is pinned at [`ab0fbe8`](https://github.com/mtm5913/lecture-to-learning/commit/ab0fbe862e794cea5b1696a8f2730622eb2899a9). Deployment passed [43 hosted assertions](../evidence/integration-hosted-2026-12-06.json); a fresh clone of the published tag passed [43 assertions](../evidence/integration-clean-checkout-2026-12-06.json) and all 11 component state tests. [Successful GitHub run](https://github.com/mtm5913/lecture-to-learning/actions/runs/47739869678). The preserved example and new comparison link were also checked in the hosted browser. These are AI-run checks.

## Human checks and limits — original integration and current update

The original integration requested new human checks. Megan has since reported use of Compare with source, and Daniel’s December 8 entry confirms source filtering and evidence reload in the combined desk. Their recorded observations are linked above. A separate exact-tag setup run or teacher-workflow test by Daniel is not established by that entry. The offered outside-group review and class presentation still need real evidence. Do not convert AI checks into student or peer claims.

This checkpoint processes a labeled synthetic written transcript. It does not listen to audio, transcribe speech, generate paraphrases, implement vector/graph retrieval, verify lecture truth or provide institutional identity/class access controls. Public read-only links are appropriate only for permitted non-sensitive demonstration material. A matching citation establishes preserved source wording, not factual correctness.

## Vector RAG transition — December 7

[Current release, actual checks and limitations](VECTOR-RAG.md). Megan requested the original vector direction be implemented and authorized her existing Groq service. Her lecture-selection/concept-question/correction feedback remains credited. Daniel’s original integrated evidence desk continues to review the generated output; no new personal Daniel retest is invented. AI implemented and tested the local ONNX embeddings, SQLite vector index, scoped retrieval, consent-gated Groq drafting, provenance and updated deployment/docs. Megan’s vector walkthrough/blank-topic retry and Daniel’s bounded December 8 filter/reload check are now recorded. Outside peer problem/change/retry evidence remains unconfirmed. Earlier contribution/test counts above are dated history.
