# Single-lecture workspace and useful learning materials

**Current release:** `lecture-workspace-2026-12-07`. Updated in response to [Megan’s actual December 7 usability feedback](../evidence/megan-workspace-feedback-2026-12-07.md).

[Teacher desk](https://lecture.megan373lab.xyz/) · [Concise psychology study guide](https://lecture.megan373lab.xyz/library/si4M3AQcKGm7K14zdzXlRA?source=5iq8BzDngI84UV2s) · [Practice questions](https://lecture.megan373lab.xyz/library/si4M3AQcKGm7K14zdzXlRA?source=5iq8BzDngI84UV2s&format=questions) · [Evidence comparison](https://lecture.megan373lab.xyz/review.html?library=si4M3AQcKGm7K14zdzXlRA&source=5iq8BzDngI84UV2s) · [Source lecture](../fixtures/lecture-script.md).

## Changed behavior

The teacher chooses a saved lecture; only that source, its latest current-format draft and its decisions appear. The chooser loads title/version metadata rather than rendering every transcript. Adding a lecture is a separate collapsed task: select a .txt/.md file or paste a transcript, inspect permission and save. The optional psychology example requires an explicit selection and still needs permission confirmation and Save lecture; nothing is imported automatically.

Study guide and Questions are separate tabs. The psychology lesson has **five concise key points and ten distinct questions**, including What is encoding?, What is interference in memory?, proactive/retroactive examples and whether confident memories must be accurate. Greetings and classroom transitions remain only in the original source. Students try questions with answer points initially hidden; citations separately reveal the original wording. Shared links retain the selected lecture. The evidence desk compares meaning for reworded learning points instead of requiring word-for-word equality.

A teacher can edit/add/remove questions or key points and select their supporting passages. Saving makes a fresh draft; any published material in that format is withdrawn until renewed inspection/note/approval. Invalid or foreign-workspace citations/edits are rejected. Source changes still invalidate prior material.

## What prepares the materials

The psychology example uses an **AI-prepared lesson pack**, with each item matched to the hash of its cited original paragraph. This is prepared example content, not live language-model generation. If a paragraph changes, its prepared answers are not silently reused. Other transcripts use local definition rules for questions and selected sentences for guide points; teachers can revise/add their own items. When no clear definitions are found, the question editor asks the teacher to add questions rather than repeating a generic prompt or inventing answers.

This provides useful, reviewable materials for the example and a bounded teacher editing workflow. It is not a general-purpose paraphrasing model. No transcript goes to an external model. Audio recording/speech-to-text, PDF import, vector/graph retrieval and institutional sign-in/class access are unimplemented. The browser capability cookie remains the editing boundary, and public reader links are for permitted non-sensitive material only.

## Actual checks

- [20 Python tests](../evidence/workspace-unit-2026-12-07.txt): concise prepared points, qualifications, distinct concept questions, generic definition handling, changed-source hash guard, scoped state, edit/reference validation, publication withdrawal/review and existing permission/version tests.
- [13 reader state checks](../evidence/workspace-reader-state-2026-12-07.txt): prior failed-load/invalid-ID regressions, question search, meaning-review distinction and hiding multiple lecture outputs until one is selected.
- [53 local HTTP assertions](../evidence/workspace-local-2026-12-07.json): complete path plus multiple-lecture isolation, metadata-only chooser, editing permission/citation checks and renewed approval.
- [53 hosted HTTPS assertions passed](../evidence/workspace-hosted-2026-12-07.json), with the new fingerprint. Pinned source: [`fbe6fba`](https://github.com/mtm5913/lecture-to-learning/commit/fbe6fba).
- [Actual browser checks and one detected/fixed format-selection issue](../evidence/workspace-browser-2026-12-07.md).
- [Prepared public example](../evidence/workspace-example-2026-12-07.json): seeded approvals are AI-labeled; no editing cookie retained.

These are AI-executed checks. Megan subsequently reported that the redesigned questions looked good and found a definition-correction bug. [Actual follow-up and correction patch](DEFINITION-CORRECTION.md); she subsequently personally retried the patch and confirmed it works, as recorded in the linked feedback. Daniel’s existing evidence-desk contribution is preserved, with integration changes to selected-lecture navigation and reworded-meaning comparison. No new Daniel or outside-group review is fabricated. Earlier release/source/experiment records remain historical.

Runtime fingerprint: `91dd7994859cc57c48853e64b1e0e3c6610722232cd8d8a4451765b95257be2a`. The release tag is [lecture-workspace-2026-12-07](https://github.com/mtm5913/lecture-to-learning/tree/lecture-workspace-2026-12-07).
