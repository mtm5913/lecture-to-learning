# Lecture to Learning: materials students can check against their source

**Current December 7 vector update:** [Implemented vector RAG, current checks, source trace and limits](VECTOR-RAG.md). The prior release description below is historical. The published portfolio is maintained at https://mtm5913.github.io/Career-Research/portfolio.html#lecture-to-learning .

**Current version:** The lecture-focused workspace supersedes the exact-extract behavior described in this earlier draft. [Current workflow, prepared/local generation limits, actual feedback, example and checks](LECTURE-WORKSPACE.md). The live portfolio article is maintained separately.

*By Megan McNeal · Group Content System · Prepared December 7, 2026*

**Published portfolio article:** https://mtm5913.github.io/Career-Research/work/lecture-to-learning.html . The repository copy supports the shared record; submit the portfolio URL for Group Final.

[Try the teacher desk](https://lecture.megan373lab.xyz/) · [Read an approved guide](https://lecture.megan373lab.xyz/library/LVMUGFK38aGu6fldXKNoXg) · [Compare the guide with its source](https://lecture.megan373lab.xyz/review.html?library=LVMUGFK38aGu6fldXKNoXg) · [Project code](https://github.com/mtm5913/lecture-to-learning) · [Shared team record](https://github.com/mtm5913/lecture-to-learning#checked-release)

## The reader and the problem

Our intended reader is a student revisiting a lecture. A study guide is useful only if the student can find the explanation behind it, and a teacher needs a way to inspect and approve the materials before students use them. Those needs guided our design; we have not completed a teacher/student usefulness study.

I chose educational-content publishing: a teacher supplies a lecture, and the system prepares reviewable learning materials. Our original goal includes recording and transcription. The working checkpoint starts with a written transcript and produces exact cited extracts or fixed question prompts. It does not yet listen to a lecture or write an AI summary.

## One source through the working system

Our demonstration source is a fictional introductory psychology class about memory, written as a lecturer’s spoken explanation with everyday examples: an [AI-authored synthetic lecture](https://github.com/mtm5913/lecture-to-learning/blob/psychology-demo-2026-12-07/fixtures/lecture-script.md). It contains no real teacher or student data, and its permission basis is project-authored synthetic material for a public demonstration. The [source manifest](https://github.com/mtm5913/lecture-to-learning/blob/psychology-demo-2026-12-07/fixtures/source-manifest.json) records provenance and hashes. Its timestamps are illustrative, not measured audio.

The teacher loads the transcript, inspects the origin and permission basis, confirms permission and imports it. The server stores the source and its version in SQLite, preserving six headed passages. Preparing a guide creates six exact extracts linked to those passages. The teacher inspects the evidence and enters a review note before approving publication. The teacher can approve materials from their own lecture.

Students use a read-only library link. Daniel’s integrated evidence desk lets them filter by source/version and compare the published text with the cited passage. Editing access belongs to the teacher workspace’s browser cookie; the reader link grants no editing or approval permission. This demonstration has no institutional login or class roster, so public links are only for permitted non-sensitive material. Changing the source withdraws the old publication until the new version is prepared and approved.

## An output a reader can verify

In the [approved guide’s evidence desk](https://lecture.megan373lab.xyz/review.html?library=LVMUGFK38aGu6fldXKNoXg), open **P01-v1-p05**. It explains that a vivid memory does not guarantee an accurate memory; confidence alone does not establish accuracy. The published extract and cited transcript passage can be compared directly. Names, numbers and negations deserve particular attention.

A reader can verify that the displayed extract preserves the supplied transcript wording and identifies its source/version. That does not establish that the original lecture is true or correctly transcribed. There is no original audio for this synthetic example. A missing or mismatched citation, a changed source version, an error in the transcript or absent evidence should make a person pause before using or publishing the material. Approval records a review decision; it is not proof of factual truth.

## Why this architecture

Our research compared vector passage retrieval with an evidence-linked concept graph. Vectors are a candidate for finding differently worded questions; a graph could support relationships across concepts. The [research record](https://github.com/mtm5913/lecture-to-learning/blob/main/docs/research-notes.md) links original technical sources and my earlier notes. The [graph alternative](https://github.com/mtm5913/lecture-to-learning/blob/main/docs/alternative-comparison.md) was a paper exercise, not a running graph engine. Vector retrieval was the provisional direction in the Plan, with graph retrieval reserved for questions that justify it.

For the implemented short-source path, we compared complete-transcript evidence with keyword top-three retrieval. The original publishing-workflow fixture was retained for reproducibility; it is separate from the new psychology demonstration. The [actual experiment](https://github.com/mtm5913/lecture-to-learning/blob/main/evidence/build-alternative.md) found that keyword search missed the intended evidence for a paraphrased timestamp question, while complete context retained it. Complete context also returned irrelevant passages for an absent topic. We retained all six passages for guide preparation and kept keyword search as an inspection aid with an explicit no-match response. These bounded fixture results do not establish general retrieval accuracy.

The working release uses relational source/version/review records, exact extracts and lexical search. **Neither vector nor graph retrieval is implemented.** A longer lecture and independent questions would be needed to evaluate whether semantic retrieval adds enough value. That is an unfinished part of our original direction.

## What I checked

In my [December 6 walkthrough](https://github.com/mtm5913/lecture-to-learning/blob/main/evidence/megan-walkthrough-2026-12-06.md), I inspected the source and permission information, imported the synthetic lecture, imported it again and saw the existing source reused. I prepared a guide, compared its wording with the sources, approved it and saw citations in the reader library. Leaving the title blank produced the browser’s required-field message.

I expected paraphrases, but the guide contained exact transcript extracts, as the page stated. That showed me a real limit: I could check preserved wording, but I could not evaluate paraphrasing because that feature does not exist. My walkthrough predates the newly integrated evidence desk; I have not yet supplied a personal retest of that screen.

The integrated release also has [13 Python unit tests](https://github.com/mtm5913/lecture-to-learning/blob/main/evidence/integration-unit-2026-12-06.txt), [11 component state checks](https://github.com/mtm5913/lecture-to-learning/blob/main/evidence/integration-reader-state-2026-12-06.txt) and [43 hosted HTTP assertions](https://github.com/mtm5913/lecture-to-learning/blob/main/evidence/integration-hosted-2026-12-06.json). A [fresh tagged checkout](https://github.com/mtm5913/lecture-to-learning/blob/main/evidence/integration-clean-checkout-2026-12-06.json) passed the same 43 assertions. These were AI-executed checks, not tests I personally ran. They cover repeat imports, invalid inputs, permissions, publication/version handling and component behavior; they do not prove educational usefulness or paraphrase quality.

## Review findings and what changed

The AI-assisted review of Daniel’s first component, posted with my authorization, found three concrete problems:

- [Issue 1: old evidence reappeared after a failed refresh](https://github.com/dan38-cmyk/Group-Content-System/issues/1). The fixed version clears old evidence and disables filters after failure.
- [Issue 2: question prompts were omitted](https://github.com/dan38-cmyk/Group-Content-System/issues/2). Prompts now appear separately from source quotations and are included in search.
- [Issue 3: malformed library IDs fell back to a saved snapshot](https://github.com/dan38-cmyk/Group-Content-System/issues/3). Invalid live links now show an error; snapshot mode requires an explicit choice.

Daniel supplied [the fixes](https://github.com/dan38-cmyk/Group-Content-System/commit/5dd7fc537eee4ca2a5de00246f3f6f15ef84be9d), and that fixed component was integrated into our release. The state regressions passed, and AI checked the combined source trace in the browser. This is an actual issue → change → automated retest record. It is not a completed independent human peer-review cycle. The offered outside-group review still needs its actual feedback, decision and any change/retest recorded.

## My contribution and our combined result

I chose the lecture workflow, brought my earlier RAG research, clarified teacher self-approval and directed the AI-assisted build and integration in my repository. My personal check is the walkthrough described above. Daniel contributed the searchable-library design, source/version review requirements, the read-only evidence desk and the three component fixes. [Our full contribution record](https://github.com/mtm5913/lecture-to-learning/blob/main/docs/COMBINED-CONTRIBUTIONS.md) distinguishes our work from AI assistance and identifies pending human checks.

The combined result is one path from a permitted transcript to teacher-approved materials that students can inspect beside their cited passages. AI assisted with code, deployment, documentation and automated checks. Neither student is credited with AI-only test execution.

## What remains unfinished

Audio capture, speech-to-text, AI paraphrasing and vector/graph retrieval remain unbuilt. Illustrative timestamps do not verify real audio. Production identity/class access, recovery and abuse controls are also outside this checkpoint. I still need to personally retest the integrated desk; Daniel needs to report his own check of the teacher workflow. Independent human feedback and the in-class presentation have not been recorded as completed.

The [pinned integrated release and reproducible setup](https://github.com/mtm5913/lecture-to-learning/blob/main/docs/CHECKED-RELEASE.md) let another person run the same version. I will keep this portfolio article at the same URL as actual Improve feedback and retests are added.
