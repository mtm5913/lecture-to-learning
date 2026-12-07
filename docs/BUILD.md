# Build — source to reviewable output

**Updated December 4, 2026.** Working transcript-first slice of Lecture to Learning. The supplied checkpoint is due **Friday, December 11, 11:59 p.m. Eastern**. Present December 8 or 10; the demo must be complete by **December 10, 2:20 p.m. Eastern**. These user-supplied checkpoint dates supersede the earlier Plan schedule for this submission.

## Open the system and evidence

- **Teacher desk:** https://lecture.megan373lab.xyz/
- **Prepared read-only example:** https://lecture.megan373lab.xyz/library/JWLJHSWfASrYsEYtM6ZIuA
- **Repository:** https://github.com/mtm5913/lecture-to-learning
- **Permitted source:** [synthetic lecture script](../fixtures/lecture-script.md) and [source manifest](../fixtures/source-manifest.json).
- **Actual checks:** [18 current-host HTTP checks](../evidence/hostname-http-checks.json), [original Build HTTP checks](../evidence/build-http-checks.json), [workflow tests](../tests/test_workflow.py), [browser check record](../evidence/build-browser-checks.md).
- **Meaningful alternative:** [full context versus keyword experiment](../evidence/build-alternative.md) with [raw results](../evidence/build-comparison.json).
- **Run it / deployment:** [setup instructions](../app/README.md). **Class walkthrough:** [demo script](demo-script.md).

## Dedicated project address

The demo moved from the temporary Fieldlight subpath to **lecture.megan373lab.xyz** at Megan’s request. Fieldlight’s DNS record, route and application stay unchanged. The group database/volume is preserved. Reader links keep the same library ID under the new hostname. Browser editing cookies do not cross hostnames; the new teacher desk creates a new editing workspace if you have no cookie there. [Migration verification](../evidence/hostname-migration.md). Earlier check records retain their original execution URLs.

## What is working

A teacher workspace imports permitted transcript text, records origin/permission/hash, and splits it into evidence passages. Reimporting the same normalized text reuses the source. The teacher can inspect/correct the transcript, prepare an extractive guide or template-based question set, open each citation, and approve or return it with a note. Approval publishes that exact transcript version to a separate read-only library. Students can search approved text and filter source/version. Revising a source withdraws older outputs and blocks their approval until a new version is prepared and reviewed. SQLite persists source versions, drafts and review events on the server.

The teacher who imported the source can approve it. A secure browser capability cookie protects editing; the student link exposes only approved output and its supporting passages. **Anyone with the student link can read the synthetic example**. This is not institutional student authentication or a private class roster.

## Trace you can follow

1. Open the teacher desk. Choose **Load synthetic lecture**. Its origin and permission basis identify project fixture F01; attest permission before import.
2. The system imports six original headed paragraphs and excludes the script’s provenance preamble/revision footnote. [Manifest](../fixtures/source-manifest.json) distinguishes file hash from imported-body hash. There is no recording.
3. **Inspect 6 source passages** shows stable passage IDs, wording and illustrative time labels. Corrections create an actual database version, preserving prior passages.
4. **Prepare cited guide** creates six structured exact extracts with claim-to-passage references. **Prepare question prompts** uses a fixed reading prompt per passage and the source passage as answer context. It is not AI question generation or an automatic summary.
5. The teacher opens citations and decides **Approve and publish** or **Return for correction**. Record a note and confirm inspection. The prepared example’s approval note explicitly identifies an AI test, not a teacher/peer observation.
6. Open **read-only library**. Search approved material and open the same source citation. The public output labels timing as illustrative. After a transcript change, refresh the library: older output disappears until renewed approval.

For example, fixture p05 says timestamps help locate audio but do not guarantee accurate transcription. The output retains the whole condition. Citation IDs alone would not establish truth; this extractive path preserves the source text but cannot prove the original source is factually accurate.

## Alternative tried and architecture decision

[Executed comparison](../evidence/build-alternative.md): full-transcript evidence returned all six passages; lexical top-three retrieval reduced text but missed a deliberately paraphrased question. On seven answerable fixture cases, expected-passage recall was 1.000 for full context and 0.8571 for keyword. This is not an answer-accuracy or speed benchmark. The expected evidence is AI-labeled on a purpose-written synthetic corpus.

**Build choice:** Use complete, exact paragraph extracts for the first short guide so keyword misses do not omit lecture topics. Offer lexical retrieval separately for inspecting candidate evidence and approved-library search. Use SQLite for the small deployed workflow. Vector/graph retrieval and PostgreSQL/pgvector remain planned alternatives from research; neither was implemented or tested in this Build. This is an explicit bounded change from the provisional Plan, not a claim to have built RAG.

## Actual checks and boundaries

- [Ten local workflow tests passed](../evidence/build-unit-checks.txt): permission/deduplication, workspace isolation, exact citations/qualifiers, hidden drafts/returned work, teacher self-approval, source-change withdrawal, stale-approval rejection, filters/gaps, format supersession and stale-edit prevention.
- Eighteen assertions passed against the live HTTPS service using a separate synthetic test workspace. Raw [check names, execution time and results](../evidence/build-http-checks.json) are retained; no teacher cookies are in evidence.
- Real hosted browser flow passed: import, duplicate detection, preparation, six citation inspections, approval, reader view and missing-topic search. At 390px an opened p05 citation remained readable without horizontal overflow. [Details](../evidence/build-browser-checks.md).
- [Restart check](../evidence/build-deployment.json): approved output survived restarting only this app; the existing Fieldlight root still returned HTTP 200. This does not establish uptime or backup recovery.
- Extractive generation does not invent model prose; this reduces one failure mode but does not demonstrate teacher usefulness, transcription accuracy or broad retrieval quality.

**Not run / not built:** audio recording/transcription, verified audio timestamps, embeddings/vector/graph retrieval, generated paraphrases, institutional authentication, independent teacher/student usability, real peer review and class presentation. Arbitrary lecture uploads are text-only and require permission attestation; that is not independent legal permission verification. Avoid real private classroom material in this demo. Browser cookie loss loses teacher editing access; production account/recovery controls and abuse limits remain future work.

## Who contributed

| Member / assistance | Actual contribution supported by record | Evidence | Still needed |
|---|---|---|---|
| Megan | Defined the lecture-to-learning workflow, supplied earlier RAG research, clarified teacher approval, directed the combined design, and authorized the synthetic Build path | [Research notes](research-notes.md), [combined decision](combined-decision.md), this chat’s Build request | [Personal walkthrough recorded December 6](../evidence/megan-walkthrough-2026-12-06.md); paraphrasing gap identified; class explanation remains to be observed |
| Daniel | Designed the original searchable learning library, source/version filters, mobile citation checks and source-change review; proposed PostgreSQL/pgvector | [Original proposal](https://github.com/dan38-cmyk/Group-Content-System/blob/de003bb/RESEARCH.md), [contribution record](https://github.com/dan38-cmyk/Group-Content-System/blob/de003bb/LEARNING.md), README team confirmation | Review/test the working integrated library and record actual observations; no new implementation/testing by Daniel is claimed |
| AI assistance | Wrote this implementation, tests, deployment configuration and evidence; executed the recorded tests/browser checks | [Application](../app), [tests](../tests), [check records](../evidence) | Does not substitute for either learner’s understanding or peer feedback |

The pieces now integrate the lecture passage workflow with the approved searchable library. A commit count is not an individual learning claim.

## Changed / checked / next

**Changed:** Added and hosted a persistent transcript-to-guide/review/library path. **Checked:** Ten workflow tests, eighteen live HTTP assertions, the hosted browser path and the full-context/keyword experiment. **Personal check:** [Megan’s walkthrough](../evidence/megan-walkthrough-2026-12-06.md) is recorded. **Next:** Daniel records his own check; both members rehearse; obtain real peer feedback and respond with changes/retests where warranted; present December 8 or 10. Keep all results in this shared record.

[Canvas Build submission notes](../BUILD-SUBMISSION.md). Presentation and Canvas submission remain human actions, not completed by this record.
