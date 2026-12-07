# Checked release

**Release ID:** `checked-release-2026-12-04`  
**Pinned source commit:** [`c66281e9a332b1741dbe861b60dc731e97246b18`](https://github.com/mtm5913/lecture-to-learning/commit/c66281e9a332b1741dbe861b60dc731e97246b18)  
**Exact source:** [tagged checkout](https://github.com/mtm5913/lecture-to-learning/tree/checked-release-2026-12-04) · [download ZIP](https://github.com/mtm5913/lecture-to-learning/archive/refs/tags/checked-release-2026-12-04.zip)

**Hosted system:** https://lecture.megan373lab.xyz/  
**Prepared reader output:** https://lecture.megan373lab.xyz/library/JWLJHSWfASrYsEYtM6ZIuA  
**Hosted runtime identity:** https://lecture.megan373lab.xyz/api/version  
**Exact-version setup:** [tagged setup instructions](https://github.com/mtm5913/lecture-to-learning/blob/checked-release-2026-12-04/app/README.md#checked-release-exact-version-setup)

The supplied checkpoint is due **December 11, 2026, 11:59 p.m. Eastern**. Present in class December 8 or 10; complete the demo by December 10 at 2:20 p.m. Eastern. A class presentation is not claimed complete.

## Same-version verification

The footer identifies the release and fingerprint prefix. `/api/version` reports `integrity_ok: true` and full runtime fingerprint:

```text
ee7cb47bc3ef70937de56e4d698229f8ab71844719339868055377fd95425758
```

Compare it with [`app/release.json` in the tag](https://github.com/mtm5913/lecture-to-learning/blob/checked-release-2026-12-04/app/release.json). The declared Python/UI/source-fixture files are hashed, and a modified test copy was detected by a negative test. The fingerprint identifies runtime content, not database contents or server settings. Do not regenerate the manifest to hide a mismatch. The Docker Python base is pinned by digest; local setup requires only Python’s standard library.

AI actually cloned this tag from GitHub into a new directory and ran the full integration checker with an empty, temporary database. This is fresh-checkout reproduction by automation, not a claim that a second human has run it. The hosted Linux service passed the same checker and fingerprint comparison. [Source/reproduction metadata](../evidence/checked-release-source.json) and [successful tagged-version CI](https://github.com/mtm5913/lecture-to-learning/actions/runs/47439988017) link the result to this version.

## Run and check it yourself

```sh
git clone --branch checked-release-2026-12-04 --depth 1 https://github.com/mtm5913/lecture-to-learning.git
cd lecture-to-learning
python3 -m unittest discover -s tests -v
python3 scripts/check_local_release.py /tmp/lecture-local-check.json
```

Expected: 13 unit tests and 36 integration assertions pass. The integration runner starts its own temporary server/database and stops it afterward. To use the interface manually:

```sh
LTL_DB=/tmp/lecture-review.sqlite3 PORT=8088 python3 app/server.py
```

Open http://localhost:8088. Hosted comparison:

```sh
python3 scripts/check_release.py https://lecture.megan373lab.xyz /tmp/lecture-hosted-check.json
```

This creates new synthetic test records in an isolated teacher workspace. It does not alter another workspace or Fieldlight. See the setup page for optional standalone Docker instructions, CA-bundle guidance and cleanup. Docker-on-a-new-laptop instructions are provided but were not independently executed; the actual Docker build ran on the course server.

## One output traced to its source

Open the prepared reader output, then **Inspect source p05 · v1**. The displayed extract states that a timestamp helps locate audio but does not guarantee accurate transcription. It matches source passage `F01-v1-p05` in the [synthetic lecture](../fixtures/lecture-script.md), with illustrative label `01:40–02:05`. There is no actual recording, so the label is not a verified audio timestamp.

The source manifest records [original file and imported-body hashes](../fixtures/source-manifest.json). The app excludes the script’s provenance preamble and revision footnote, preserves its six headed paragraphs, stores source version 1 and passage IDs, and creates six structured exact extracts. Approval makes that version public through the reader link. A transcript revision withdraws old output until a fresh draft is reviewed. Test records in the raw result preserve the compared source/output wording; `trace_before_revision` is historical version-1 evidence, because that test subsequently exercises version-2 withdrawal/reapproval.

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

| Execution | Actual result | Evidence |
|---|---|---|
| Local workflow/version unit tests | 13 passed, including altered-runtime detection | [Unit output](../evidence/checked-release-unit.txt) · [tests](../tests) |
| Local clean-database integration | 36/36 passed | [Raw expected/actual results](../evidence/checked-release-local.json) |
| Fresh clone of published tag, empty database | 36/36 passed with matching fingerprint | [Fresh-checkout results](../evidence/checked-release-clean-checkout.json) |
| Real hosted HTTPS, Linux | 36/36 passed with matching fingerprint | [Hosted results](../evidence/checked-release-hosted.json) |
| Browser retest after DNS-cache issue | Chrome: release page, import, repeat import, guide preparation and p05 trace observed. Fresh in-app tab: verified release page loaded | [Browser/availability record](../evidence/checked-release-browser.md) |

The 36 assertions include malformed JSON, wrong content type, missing title, blank/oversized transcript, missing permission basis, no permission attestation, invalid output format and invalid version filter. Expected/actual HTTP statuses and safe error text are retained. Invalid imports leave zero sources. Reimporting normalized CRLF text reuses the source. Anonymous/other-workspace mutations are denied; drafts/returned/stale output are excluded from reader views. Revised output must be prepared and approved again.

A lexical/full-context alternative was already [executed at Build](../evidence/build-alternative.md). No vector or graph experiment is claimed. Selected Build behavior remains exact paragraph extraction for a short source; it is not a model-generated summary or evidence that the lecture itself is true.

## Actual member contributions and cross-checks

| Person / assistance | Completed contribution supported by existing evidence | Teammate check status |
|---|---|---|
| Megan | Lecture workflow, earlier RAG research, teacher-approval clarification, combined design and direction of AI-assisted Build/release preparation | [Completed a bounded personal walkthrough on December 6](../evidence/megan-walkthrough-2026-12-06.md): inspected permission/provenance, imported/reimported, compared exact wording, approved, checked reader citations and tried a missing title. Found that the expected paraphrasing feature is absent. This checks current library/publication behavior, not Daniel’s unintegrated component. Earlier page-load failure remains in the history. |
| Daniel | Original searchable-library design, source/version/mobile-citation and source-change-review requirements; architecture research | No new integrated-system check by Daniel has been supplied. Record what he actually checked for Megan and its result when it happens. |
| AI | Release code, manifest/check runners, deployment, unit/integration checks, fresh-checkout run, technical records and Chrome retest | These do not count as either student personally performing the tests or as independent peer review. |

[Research provenance](research-notes.md) · [Daniel’s original proposal](https://github.com/dan38-cmyk/Group-Content-System/blob/de003bb/RESEARCH.md) · [combined decision](combined-decision.md).

## Limits and unfinished work

No recording/speech-to-text, verified audio timestamps, embedding/vector/graph retrieval, generated paraphrase, school authentication or production abuse controls. Megan’s reported walkthrough is recorded; no independent teacher/student usefulness study, new outside-peer feedback, completed Daniel cross-check or in-class presentation is recorded. The initial page-load issue was real. After cache refresh, both Chrome and a fresh in-app tab loaded the release. See the availability record for the failure, diagnosis and observed retests; these do not establish uptime or universal DNS-cache behavior.

## Changed / checked / next

**Changed:** Versioned the runtime; pinned source/base image; added exact-version setup, repeat/invalid-input checks and safe result records. **Checked:** 13 unit tests and 36 assertions in the original checkout, a fresh tagged checkout and the hosted service; output/source trace and browser availability retested by AI. **Personal check:** Megan’s [reported walkthrough](../evidence/megan-walkthrough-2026-12-06.md) confirms the bounded user path and identifies the missing paraphrasing capability. **Next:** Daniel adds his actual teammate-check observation; obtain peer feedback and respond with a change/retest when appropriate; present in class and submit separate contribution lines.

[Prepared Canvas text for each member](../CHECKED-RELEASE-SUBMISSION.md).
