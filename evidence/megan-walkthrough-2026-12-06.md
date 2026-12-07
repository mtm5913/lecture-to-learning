# Megan’s walkthrough — December 6, 2026

**Actor:** Megan, reporting her own actions and observations in chat. AI organized this record and updated the shared documentation. These are user-reported results, separate from the earlier AI automation. They do not establish Daniel’s check or an outside peer review.

**System:** https://lecture.megan373lab.xyz/  
**Release under review:** `checked-release-2026-12-04` (the existing shared release; Megan did not separately report checking the footer/version endpoint).

## Source and permission inspected

- Origin: `Repository fixture: fixtures/lecture-script.md (AI-authored synthetic text)`.
- Permission basis: `Project-authored synthetic fixture; public demonstration only; no teacher or student data.`
- Megan inspected the illustrative time labels. For clarity, the source’s six ranges are formatted here as `00:00–00:25`, `00:25–00:50`, `00:50–01:15`, `01:15–01:40`, `01:40–02:05`, and `02:05–02:30`. These normalize her shorthand notation; they are not measured audio timestamps.
- She checked the permission box before importing.

## Actual actions and observations

| Action reported by Megan | Actual observation |
|---|---|
| Import synthetic source | “Source imported. Inspect passages, then prepare a draft.” |
| Import the same source again | “Repeat import detected: existing source reused.” |
| Prepare cited guide | “Draft prepared. Review its evidence before publishing.” |
| Inspect the cited source passages | All checked output used the same wording as the transcript source. |
| Confirm inspection, enter review note and approve | “Approved version is now visible in the read-only library.” |
| Open the read-only library | Citations were visible. |
| Attempt import without a lecture title | Browser displayed “please fill out this field.” This is a client-side required-field observation; no server HTTP rejection is inferred from it. |

**Review note Megan entered:** “I checked each source, and they were all the exact same wording”.

## Expectation, finding and scope limit

Megan expected the guide to contain paraphrases while the source showed the original wording. She found the output was instead exact transcript extracts, as the interface disclosed. She noted that this makes it difficult to check whether paraphrasing would work.

**Finding:** This walkthrough supports the import/deduplication, citation inspection, teacher-role approval, publication visibility and missing-title UI path in this one synthetic session. It does **not** validate paraphrase accuracy or demonstrate that a summarization/paraphrasing feature exists. Matching wording establishes preservation of the supplied text, not the lecture’s factual truth.

**Decision recorded by AI from the current implementation:** Keep the release description accurate: exact extraction is working; paraphrasing remains unimplemented. Treat Megan’s expectation as a real product gap to discuss for a later change. No paraphrasing feature was added and no paraphrase retest is claimed. Adding it would require a new version and checks that changed wording remains supported, preserves conditions/numbers/negations, and flags missing evidence.

## Remaining checks and work

Megan did not report testing transcript revision/withdrawal, source/version filters, modified/missing citations, the question-set format, or a fresh local checkout in this walkthrough. Those remain separate from the automated checks already linked in the Checked release record. Her reader-library inspection checks behavior related to Daniel’s library design, but his separately prepared evidence-desk component has not been integrated or personally tested by her in this session.

Daniel’s personal teammate check, the outside group’s review, integration/fix retests and the class presentation still need actual evidence. This walkthrough is a completed bounded personal check, not proof that all planned features or acceptance stories are complete.
