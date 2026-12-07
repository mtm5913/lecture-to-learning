# Current synthetic psychology demo

**Current workspace update:** [Lecture selection, concise materials, teacher editing and actual checks](LECTURE-WORKSPACE.md). This section retains the earlier release evidence.

Updated December 7, 2026 at Megan’s request. She found the project-themed lecture confusing and asked for something that sounds like a psychology class. The replacement is an original AI-authored, 550-word fictional classroom monologue about **Memory in Everyday Life**. It uses everyday examples and an exit question, rather than explaining this software project.

**Release:** `psychology-demo-2026-12-07` · **Hosted app:** https://lecture.megan373lab.xyz/
**Approved guide and question prompts:** https://lecture.megan373lab.xyz/library/LVMUGFK38aGu6fldXKNoXg
**Evidence desk:** https://lecture.megan373lab.xyz/review.html?library=LVMUGFK38aGu6fldXKNoXg
**Source:** [psychology lecture](../fixtures/lecture-script.md) · [manifest and fact-check references](../fixtures/source-manifest.json).

## Try it yourself

Reload the teacher desk, click **Load synthetic lecture**, and confirm the title says **P01 · Psychology: Memory in Everyday Life**. Inspect permission, import, prepare a guide or question prompts, inspect citations and enter your own truthful review note before approving. An old workspace can still contain the previous F01 lecture; imports preserve it rather than silently changing existing evidence. The separate prepared psychology example above is a viewing fallback, with approvals explicitly labeled AI test decisions.

Open **Compare with source** and expand **P01-v1-p05**, labeled 03:00–03:45. The extract says a vivid memory does not guarantee an accurate memory, and explicitly does not say every confident memory is false. Check that both qualifications remain visible. Passage p03 distinguishes old learning interfering with new (proactive) from new interfering with old (retroactive). Those make useful tests for a reversed definition or lost negation. Search for `interference`; try the source/version filters and reload.

## Source and factual grounding

This is synthetic text, not a real lecture, recording or machine transcript. Classroom examples and teaching prompts are invented. The six timing ranges are illustrative and do not establish audio accuracy. Source body hash: `956067814240fe47616b164b4fa77393f3c1c20bdfc4aea2b2959a703183b61c`. The preamble is excluded from the imported lecture; the permission/origin fields retain the synthetic disclosure.

The manifest links original concept checks: OpenStax Psychology 2e sections 8.1 (encoding/storage/retrieval), 8.3 (interference and reconstruction), 8.4 (distributed study/practice questions), and Talarico & Rubin’s 2003 study abstract (confidence/vividness versus consistency). These are fact-check references, not textbook text imported into the app. No source gives a guaranteed exam score; clinical diagnosis/treatment is outside the lecture.

## Checks and provenance

- [13 unit tests passed](../evidence/psychology-demo-unit-2026-12-07.txt).
- [11 evidence-desk state checks passed](../evidence/psychology-demo-reader-state-2026-12-07.txt).
- [43 local workflow assertions passed](../evidence/psychology-demo-local-2026-12-07.json), including exact source trace, duplicate/invalid import, permission boundaries and source-change withdrawal/reapproval.
- [43 hosted HTTPS assertions passed](../evidence/psychology-demo-hosted-2026-12-07.json), with matching new runtime fingerprint.
- [Actual hosted browser check](../evidence/psychology-demo-browser-2026-12-07.md) confirmed the load button and question/extract/source trace; prior imports remain intact.
- [Prepared example receipt](../evidence/psychology-demo-example-2026-12-07.json) records two output formats and no retained editing cookie.

The original publishing lecture/evaluation/manifest are retained in [the fixture archive](../fixtures/archive). The earlier architecture comparison is still reproduced against that original fixture; its measured results must not be attributed to the new psychology lecture. Historical evidence and release tags are unchanged. The saved snapshot now shows the psychology guide and is labeled as a snapshot, not live validation.

Runtime fingerprint: `6f76154286f07ec3ecfb3ead5fde44621a0b4d10ef05df58cec52bc52abe3526`. Exact extraction and generic question prompts are unchanged; this sample replacement does not implement paraphrasing, speech-to-text or vector/graph retrieval. Checks and seeded approvals here were AI-executed. Megan’s new personal retest and any new human peer review remain unreported.
