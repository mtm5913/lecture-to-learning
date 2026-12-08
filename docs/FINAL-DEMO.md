# Current vector RAG presentation

Use your portfolio project section to introduce the reader: a teacher preparing accurate, reviewable lecture questions, and students checking the evidence behind answers.

1. Open [the teacher desk](https://lecture.megan373lab.xyz/). Select a lecture; deliberately import the permitted synthetic psychology example if needed. Explain that it is written synthetic text, not captured classroom audio.
2. Choose Questions and Semantic search + AI draft. Enter “What is encoding?” or a paraphrased interference topic. Preview evidence, then explicitly permit Groq processing. Show one generated question and its original sentence/passage.
3. Explain the division: local BGE embeddings retrieve current-version passages by meaning; Groq drafts text from that evidence; neither similarity nor a valid citation proves support. Teacher checks/edits/approves. Open the read-only student view and Daniel’s evidence desk.
4. Show the [same-query comparison and actual checks](VECTOR-RAG.md). PIN wording retrieves p03 first with vectors; lexical search ranks it third. Studying still ranks recap before detailed practice. Two unrelated questions have no thresholded evidence; a medication request is declined as unsupported.
5. Show the improvement: an unsupported model inference was caught in source review and withdrawn; sentence-ID quotations avoid the later noncontiguous-quote failure. Megan’s earlier intentional transcript test also led to a correction fix. The new vector check confirms encoding still appears with the corrected memory answer.
6. Identify contributions honestly: Megan’s workflow/research/design direction and reported personal checks; Daniel’s integrated evidence desk/filters/comparisons/fixes; AI implementation/checking help. Do not claim a new personal or outside-peer vector retest before it happens.

Use [current source/architecture/setup/evidence](VECTOR-RAG.md), linked from the shared README’s Checked release section. Submit your own direct portfolio project URL for Group Final. Group Improve uses the shared record plus your own contribution line. Keep the same portfolio URL while updating evidence.

**Reader decision:** open the original passage behind an answer. Pause if the answer adds a detail the passage does not support, cites an outdated version, reverses interference direction, omits a qualification or presents an unsupported medical answer. Teachers can return/edit instead of publishing.

**Unfinished:** recording/transcription, institutional sign-in/roster, broad independent evaluation, outside peer problem/change/retry feedback and class presentation. Megan’s vector walkthrough/blank-topic retry and Daniel’s bounded source-filter/reload check are recorded. Real classroom data is outside this public synthetic demo’s scope.

## Historical demo guide (earlier release)

The instructions below explain earlier evidence only. Their statements that vector RAG is absent apply to that earlier release, not the current system.

# Group final: presentation and remaining work

**Updated workflow:** Open the teacher desk, select one lecture (or Add a lecture), then choose Study guide or Questions and prepare/review that format. The psychology example is optional under Add a lecture → Try an example instead. Questions/points are editable; original evidence is expandable. [Current behavior and sample links](LECTURE-WORKSPACE.md). Earlier exact-extract demo instructions below describe a prior release.

Prepared December 7, 2026. This is a rehearsal guide, not evidence that anyone presented or completed the pending checks.

## Submission and schedule

- Present Tuesday, December 8 or Thursday, December 10, 1–2:20 p.m. Eastern, GITC 3600. Finish individual and group demos by 2:20 p.m. on December 10.
- Group Final uses **Website URL**: each member submits their own direct group-project article on their portfolio. Do not submit the portfolio homepage, repository article draft or app URL as that final article link.
- Submit by the existing Canvas final due time; the supplied directions do not specify that final due timestamp. Confirm it in Canvas rather than borrowing the Improve deadline.
- Keep editing the same article URL through the existing Improve deadline; no repeat final-URL submission is required.
- Group Improve is separate: each member submits the shared record and one honest contribution line by Friday, December 11, 11:59 p.m. Eastern.

## Ready now

[Prepared Megan article](GROUP-PROJECT-ARTICLE.md) · [shared Checked release](CHECKED-RELEASE.md) · [contributions](COMBINED-CONTRIBUTIONS.md) · [code](https://github.com/mtm5913/lecture-to-learning) · [exact release](https://github.com/mtm5913/lecture-to-learning/tree/integrated-library-2026-12-06).

The portfolio article is published at https://mtm5913.github.io/Career-Research/work/lecture-to-learning.html . Use that direct URL for Group Final. Daniel must use his own article and his own actual contribution/check claims.

## Short presentation: aim for about five minutes, then questions

### 1. Reader and problem — about 30 seconds

Start from the portfolio article once published. Explain: “Our reader is a student returning to a lecture. We want them to see the material and the evidence behind it. The teacher controls review and publication. This working version starts from written transcripts; it does not record or transcribe audio yet.”

### 2. Trace one source — about 90 seconds

Open https://lecture.megan373lab.xyz/ in the same browser used for rehearsal. Load the synthetic lecture. Show origin, permission basis and the labeled illustrative timestamps. Confirm permission, import and inspect p05. Explain that source/version/passages are stored in SQLite. Prepare a guide and inspect its cited passage. Enter your own truthful review note and approve only after you inspect it. Open the read-only library, choose **Compare with source**, and expand p05.

Point to the exact extract and original passage. Say what matches and what cannot be established: the wording is traceable; source truth and actual audio accuracy are not proven. If question prompts are shown, distinguish them from source quotations. Do not present an earlier AI approval as your own review.

### 3. Show a check and improvement — about 60 seconds

Repeat an import to show deduplication. A missing lecture title demonstrates browser validation; the separate automated HTTP evidence covers server rejection. Describe Megan’s actual earlier walkthrough and her finding that paraphrases are absent.

Open [issue 2](https://github.com/dan38-cmyk/Group-Content-System/issues/2) and its [fix commit](https://github.com/dan38-cmyk/Group-Content-System/commit/5dd7fc537eee4ca2a5de00246f3f6f15ef84be9d), then show question materials in the desk if prepared during rehearsal. Explain that prompts are now distinct from exact quotations. Alternatively show [issue 1](https://github.com/dan38-cmyk/Group-Content-System/issues/1) and the failed-load regression in the saved state-test results; do not claim a live failure was induced if it was not.

Name the check actor: Megan’s walkthrough was personally reported; component/HTTP regressions were AI-run. An issue fix is real improvement evidence but does not replace the required human peer feedback.

### 4. Architecture and tradeoff — about 45 seconds

“We considered vector passage retrieval and an evidence-linked graph. The Plan provisionally favored vector retrieval, but neither engine is implemented in this release. We actually compared full transcript evidence with keyword top-three retrieval. Keyword search missed one paraphrased question; all six passages were retained for this short guide. That preserves coverage but is less selective. We need independent questions and longer sources before choosing a semantic-retrieval implementation.”

The executed comparison used the archived original publishing fixture, not the new psychology lecture. Open [executed comparison](../evidence/build-alternative.md) if asked. The graph diagram is a design exercise, not an executed graph test. Do not describe the implemented system as vector RAG.

### 5. Contributions and limits — about 45 seconds

Megan: explain your workflow/research/approval decisions, AI-assisted direction and actual walkthrough. Daniel: explain your component, filters/comparison and issue fixes, then identify whatever teammate check you actually completed. If no new personal test is recorded, say it remains pending. Both disclose AI assistance without attributing AI-only tests to yourselves.

Close the demo with remaining work: audio transcription, generated paraphrases, semantic retrieval, real class authentication and human usefulness testing. Leave time for questions.

## Prepared viewing fallback

If a fresh import fails during the demo, show the previously prepared output and identify it as an existing example, not a new successful run:

- Library: https://lecture.megan373lab.xyz/library/LVMUGFK38aGu6fldXKNoXg
- Evidence desk: https://lecture.megan373lab.xyz/review.html?library=LVMUGFK38aGu6fldXKNoXg
- Permitted original fixture: https://github.com/mtm5913/lecture-to-learning/blob/psychology-demo-2026-12-07/fixtures/lecture-script.md

Teacher access is tied to that browser cookie. A different browser creates a different workspace. Use only synthetic/non-sensitive permitted input. Rehearse source changes in your own workspace; avoid withdrawing the preserved viewing example.

## Questions to prepare for

**What can a reader verify?** The extract’s wording, cited passage, recorded source origin/version and published state. Open p05 to demonstrate.

**What should make them pause?** Missing/mismatched evidence, a stale version, transcription errors, an unsupported answer or an unreviewed draft. Exact matching text is not proof that the source is true. The synthetic source has no real audio.

**Why not a graph or vectors already?** The first complete workflow uses six passages. The actual comparison supports retaining full evidence for this fixture; it does not validate semantic retrieval. Vector implementation remains a gap against the original plan.

**Who approves?** The person holding the teacher workspace capability may review and approve their own lecture. Readers have no edit/publish actions. This is demo permission control, not school identity verification.

**What changed after review?** Link the three issues and Daniel’s fix commit; show the prompt now displayed separately or explain the regression result. Identify AI versus human checking honestly.

## Still requires people or portfolio access

- Keep the published portfolio URL above stable as actual feedback and retests are added.
- Megan: personally try the integrated comparison screen and record source/version, action, expected result and actual result.
- Daniel: personally check the teacher workflow and record what he checked for Megan. Each person updates their own article.
- Have the offered outside group follow the source trace, question an assumption/tradeoff and report a real observation. Record who reviewed, feedback, team decision, linked change and actual retry if appropriate. Do not invent feedback or require a new issue if existing evidence already fits.
- Present in class; afterward record actual date, presenters and questions. Submit the article URL in Group Final by its Canvas due time.

## Group Improve contribution line for Megan — current evidence

Shared record: https://github.com/mtm5913/lecture-to-learning#checked-release

I defined the lecture/review workflow and teacher self-approval rule, directed the AI-assisted integration, and personally checked import/reimport, cited wording, approval, library citations and missing-title validation; my walkthrough identified the unimplemented paraphrasing feature. My integrated-desk retest and outside-peer feedback remain pending.

Update this line only after new personal work actually happens. It is not the Website URL field for Group Final.
