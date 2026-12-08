# Checked release

**Current December 7 vector update:** [Implemented vector RAG, current checks, source trace and limits](VECTOR-RAG.md). The prior release description below is historical. The published portfolio is maintained at https://mtm5913.github.io/Career-Research/portfolio.html#lecture-to-learning .

**Current workspace update:** [Lecture selection, concise materials, teacher editing and actual checks](LECTURE-WORKSPACE.md). This section retains the earlier release evidence.

**December 7 sample update:** The current demo uses a synthetic psychology lecture. [New source, example and executed checks](PSYCHOLOGY-DEMO.md). The integrated-release evidence below is retained as the earlier version.

**Current release:** [`integrated-library-2026-12-06`](https://github.com/mtm5913/lecture-to-learning/tree/integrated-library-2026-12-06). This combines Megan’s teacher workflow and Daniel’s fixed read-only evidence desk. [Combined outcome and detailed contributions](COMBINED-CONTRIBUTIONS.md).

**Hosted system:** https://lecture.megan373lab.xyz/
**Prepared reader output:** https://lecture.megan373lab.xyz/library/JWLJHSWfASrYsEYtM6ZIuA
**Side-by-side evidence desk:** https://lecture.megan373lab.xyz/review.html?library=JWLJHSWfASrYsEYtM6ZIuA
**Runtime identity:** https://lecture.megan373lab.xyz/api/version
**Setup:** [exact-version instructions](../app/README.md#checked-release-exact-version-setup).

Due December 11, 2026, 11:59 p.m. Eastern; present December 8 or 10 and complete the demo by December 10, 2:20 p.m. Eastern. Presentation and Canvas submission are not claimed complete.

**Pinned source commit:** [`ab0fbe8`](https://github.com/mtm5913/lecture-to-learning/commit/ab0fbe862e794cea5b1696a8f2730622eb2899a9). [Reproduction metadata](../evidence/integration-source-2026-12-06.json) · [successful GitHub checks](https://github.com/mtm5913/lecture-to-learning/actions/runs/47739869678).

## Same-version verification

Expected release ID `integrated-library-2026-12-06`, `integrity_ok: true`, runtime fingerprint:

```text
55a8d61c43d46814d39c3177e7d232fb9399ea9053996af806b26dcf03cd6177
```

Compare `/api/version` with the tagged `app/release.json`. The manifest covers 11 declared runtime/source files including the evidence desk; it does not identify database contents or server settings. Do not regenerate it to hide a mismatch. The original [December 4 release and evidence](https://github.com/mtm5913/lecture-to-learning/blob/checked-release-2026-12-04/docs/CHECKED-RELEASE.md) remain unchanged in Git history. The pinned Docker base is unchanged.

## Run and check it yourself

```sh
git clone --branch integrated-library-2026-12-06 --depth 1 https://github.com/mtm5913/lecture-to-learning.git
cd lecture-to-learning
python3 -m unittest discover -s tests -v
python3 scripts/check_local_release.py /tmp/lecture-local-check.json
```

Expected: 13 unit tests and 43 integrated HTTP assertions. The runner owns and stops its temporary server/database. Optional component state checks require Node.js 22 with no package install: `node --test tests/reader_state.test.cjs` (11 checks). To explore manually, run `LTL_DB=/tmp/lecture-review.sqlite3 PORT=8088 python3 app/server.py` and open http://localhost:8088. See setup for optional Docker and trusted CA-bundle guidance.

To check the public HTTPS service, run `python3 scripts/check_release.py https://lecture.megan373lab.xyz /tmp/lecture-hosted-check.json`. It creates isolated synthetic test records and retains no editing cookie in the results.

## One output traced to its source

Open the prepared reader output, then **Inspect source p05 · v1**. The displayed extract states that a timestamp helps locate audio but does not guarantee accurate transcription. It matches source passage `F01-v1-p05` in the [synthetic lecture](../fixtures/lecture-script.md), with illustrative label `01:40–02:05`. There is no actual recording, so the label is not a verified audio timestamp.

The source manifest records [original file and imported-body hashes](../fixtures/source-manifest.json). The app excludes the script’s provenance preamble and revision footnote, preserves its six headed paragraphs, stores source version 1 and passage IDs, and creates six structured exact extracts. Approval makes that version public through the reader link. A transcript revision withdraws old output until a fresh draft is reviewed. Test records in the raw result preserve the compared source/output wording; `trace_before_revision` is historical version-1 evidence, because that test subsequently exercises version-2 withdrawal/reapproval.

The student library and teacher desk now link to **Compare with source**. Daniel’s desk uses the same anonymous approved-library API; filters source/version/text and shows exact extracts beside cited passages. Question prompts are separate from source quotations. Failed reloads clear evidence, and malformed live IDs do not fall back to saved snapshots. [Component provenance and fixes](COMBINED-CONTRIBUTIONS.md#daniel).

## What is stored

| Record | Stored content | Location / exposure |
|---|---|---|
| Workspace | Random ID, hash of editing capability and creation time | SQLite; capability itself is only in the browser’s HttpOnly cookie, not evidence |
| Source | Title, origin, permission basis, text, normalized hash, current version, timing status | SQLite; teacher workspace API |
| Passage version | Source/version ID, paragraph ID, heading, time label and text | SQLite; cited passages appear with approved output |
| Output draft | Source version, guide/question format, exact extracts, citations and status | SQLite; unpublished work is hidden from anonymous readers |
| Review history | Import/preparation/revision/approval/return events, note and time | SQLite; teacher view |
| Published view | Only approved output matching the current source version | Anyone holding its read-only library link |

The server stores SQLite in a persistent Docker volume; a prior [restart/persistence check](../evidence/build-deployment.json) exists. The browser cookie controls editing access. There is no class roster, SSO, teacher-identity verification, automatic retention/deletion policy, recovery account or tested backup process. Use synthetic/non-sensitive permitted text only.

## Permission and review rules

| Action | Required permission / decision |
|---|---|
| Import | Workspace editing capability plus explicit permission attestation, origin and permission basis |
| Correct transcript / prepare output | Editing capability for that source’s workspace; stale edits rejected |
| Approve or return | Same workspace capability and review note; approval also requires source-inspection confirmation |
| Approve own lecture | Allowed; no second teacher required |
| View/search published material | Read-only library link; never grants editing capability |
| Change source after approval | New source version; prior output becomes stale and is withdrawn pending renewed review |

The person operating the teacher workspace reviews output. In automation, test approvals are labeled as **AI test decisions**, not teacher or peer review. Permission attestation records a user’s declaration; it does not independently verify legal permission or identity. Megan and Daniel reviewing one another’s project work remains distinct from application approval.

## Actual integrated checks

- [13 Python unit tests passed](../evidence/integration-unit-2026-12-06.txt).
- [11 component state tests passed](../evidence/integration-reader-state-2026-12-06.txt), including the three reported regression cases. These use a minimal DOM model, not a browser.
- [43 local HTTP assertions passed](../evidence/integration-local-2026-12-06.json), including repeat import, invalid input, anonymous/cross-workspace mutation rejection, source revision withdrawal, asset routing and approved question prompts/citations through the shared API.
- [43 fresh-tagged-checkout assertions passed](../evidence/integration-clean-checkout-2026-12-06.json); the same fresh clone also passed all 11 state tests.
- [43 hosted HTTPS assertions passed](../evidence/integration-hosted-2026-12-06.json), with matching release fingerprint. The existing approved example remained available after deployment.
- [Actual local and hosted browser observations](../evidence/integration-browser-2026-12-06.md): teacher import → question preparation/approval → evidence desk; p05 prompt/extract/source trace; narrow layout.

All checks above are AI-executed. The [actual lexical/full-context alternative](../evidence/build-alternative.md) remains valid Build evidence; vector/graph experiments are not claimed.

## Actual member contributions and cross-checks

[Detailed Megan / Daniel / AI attribution](COMBINED-CONTRIBUTIONS.md). Megan supplied the lecture workflow and teacher-review rule and completed her [December 6 walkthrough](../evidence/megan-walkthrough-2026-12-06.md). Daniel supplied the library design and working evidence desk and fixed all three reported component findings in upstream commit `5dd7fc5`. AI connected the components, wrote/executed the integration checks and prepared deployment/records at Megan’s request. Neither person is credited with AI-only tests. Megan’s reported walkthrough predates the integrated desk; At that release Daniel’s human check was pending; [Daniel’s December 8 source-filter/reload check](../evidence/daniel-integrated-check-2026-12-08.md) now records his reported observation of approved questions after applying the source filter and reloading evidence. No further teacher actions are inferred.

## Limits and unfinished work

No recording/speech-to-text, verified audio timestamps, vector/graph retrieval, model paraphrasing, institutional authentication, recovery or production abuse controls. The synthetic example’s own fictional classroom-access rule is lecture content, not a claim that the public demo enforces class membership. Matching text does not prove lecture truth. Human cross-checks of the newly integrated version, offered outside-group feedback and in-class presentation remain pending.

## Changed / checked / next

**Changed:** Integrated Daniel’s fixed evidence desk into Megan’s teacher/publication system and versioned the added assets. **Checked:** 13 unit tests, 11 component state checks, 43 HTTP assertions in both the local/fresh-tagged checkout and hosted HTTPS service, passing GitHub checks, and browser source trace/narrow layout. **Next:** Obtain each member’s actual cross-check and peer feedback; present in class. [Canvas text](../CHECKED-RELEASE-SUBMISSION.md).
