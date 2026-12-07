# Daniel’s library component — review and integration plan

**December 6, 2026. Review only, as requested by Megan.** No hosted code, release tag, source database or DNS was changed. GitHub issues were subsequently posted at Megan’s explicit request; links are below. This is an AI technical review, not a claimed human peer walkthrough.

Reviewed [component commit `92ad3f914426b7cff0f61e308957603a5185bbe6`](https://github.com/dan38-cmyk/Group-Content-System/tree/92ad3f914426b7cff0f61e308957603a5185bbe6/component) against the shared release `checked-release-2026-12-04`.

## Recommendation

Adopt the component as an **additional read-only evidence desk**, linked from the existing published library. Keep the current teacher desk and regular student reader. It matches `/api/library/<workspace>` today and needs no new database tables, approval logic, mutation endpoint, server or domain. Do not merge Daniel’s entire older proposal repository into the shared repository; select the component files and record their source commit/contribution.

The shared backend remains the authority for approved/current content. Daniel’s renderer shows exact extracts beside their cited passages, with local source/version/text filtering. `credentials: omit` is appropriate for the public reader endpoint; it does not carry teacher editing access. The renderer uses `textContent` rather than HTML interpolation for source text. Exact wording is correctly described as a provenance check, not factual verification.

## Fixes before adoption

### 1. Clear stale records after a failed refresh

[Reader JavaScript, lines 10–11](https://github.com/dan38-cmyk/Group-Content-System/blob/92ad3f914426b7cff0f61e308957603a5185bbe6/component/reader-review.js#L10-L11).

**Reproduced locally:** Load the saved synthetic snapshot, then make the disposable preview’s snapshot request fail. Reload evidence. The UI clears the cards and says no evidence is loaded. Click Apply filters: the old material and all six extracts reappear, while the failure message remains. `record` retains the last successful data and the filter handler calls `render()` on it.

**Risk:** A failed live refresh could redisplay older evidence after the backend has withdrawn or changed it. That server-state sequence was not itself simulated; the retained-record behavior was directly observed using the same loader in snapshot mode.

**Proposed fix:** Set `record` to null at load start and on failure, clear/disable filters when no valid data exists, and distinguish loading/error/current-data states. If retaining cached content deliberately, label it explicitly as stale and do not present it as a refreshed approved result.

**Retest:** Success → failed reload → Apply filters must leave no current cards; restore the endpoint → reload must show fresh data. Also test source withdrawal followed by failed refresh.

### 2. Include the question prompt for question-set material

[Renderer, line 9](https://github.com/dan38-cmyk/Group-Content-System/blob/92ad3f914426b7cff0f61e308957603a5185bbe6/component/reader-review.js#L9).

**Reproduced locally:** Using the real shared backend with a separate local database, prepared and approved one guide and one question set. The anonymous API returned both; question-set content included the `question` prompt. The component displayed 2 materials / 12 extracts but did not display the prompt. Opening a question-set row showed only its source-context text. The visible prompt count was zero.

**Proposed fix:** Display `claim.question` when present, separately from the extracted answer context. Continue comparing the context with its passage; do not call a reading prompt an exact source quotation. Include prompt text in search if the intent is to search the whole published material.

**Retest:** A question set shows its prompt and cited context; guide rendering stays unchanged. This is especially important before replacing the existing reader, which already displays prompts.

### 3. Reject malformed live-library IDs instead of falling back to a snapshot

[Mode selection, lines 4–5](https://github.com/dan38-cmyk/Group-Content-System/blob/92ad3f914426b7cff0f61e308957603a5185bbe6/component/reader-review.js#L4-L5).

**Reproduced locally:** `/review.html?library=bad%21` displayed the saved F01 snapshot instead of an invalid-link error. The snapshot was clearly labeled; this is a routing/reader-expectation issue, not an exposure of private data.

**Proposed fix:** Distinguish an absent library parameter (optional explicitly selected demo mode) from a present invalid parameter (error). For production, require a valid library ID and keep the saved snapshot behind an explicit demo choice or in the local preview only.

## Integration steps after review/fixes

1. Adopt HTML/JS/CSS into the shared app’s static assets with Daniel’s source commit credited. Keep the local preview adapter outside the production server path.
2. Add explicit allowlisted GET routes for `/review.html`, `/reader-review.js` and `/reader-review.css`. Add an Evidence desk link from `/library/<workspace>` to `/review.html?library=<encoded-workspace>`. A separate page avoids collisions with existing JS globals and element IDs.
3. Keep requests same-origin and anonymous. Reuse the existing approved-library endpoint and current-version filtering. Do not add CORS, teacher-cookie forwarding, approval controls or an independent database.
4. Add the new runtime assets to a **new** release manifest and choose a new release ID/tag. Preserve the December 4 tag unchanged. Add LF checkout rules (`.gitattributes`) for future releases; Daniel’s handoff reports Windows CRLF byte-hash differences. That portability report was read, not independently reproduced on Windows here.
5. Run the existing 13 unit / 36 integration checks, then executable component regressions for the three findings, missing/mismatched/duplicate citations, source/version filters, mobile layout, anonymous read access and withdrawal after source changes. Record inputs and actual results rather than only pass flags.
6. Publish only after those checks. The current hostname and Fieldlight stay unchanged. Then have the other group review the **integrated version** and record real feedback, the decision/change and a retry on the same task.

## Checks performed in this review

- Read the source, handoff and partner-provided automated evidence; JavaScript syntax check passed.
- Ran the supplied preview adapter against the shared backend in an isolated local database; the hosted database and shared code were untouched.
- Opened the saved snapshot and live local API mode. Side-by-side extract/source comparison worked; exact p05 wording was visible.
- Reproduced all three findings above. The failure fixture was restored afterward.
- At a 390px viewport, the comparison stacked to one column and document scrollWidth was 375px; no horizontal document overflow was observed. The temporary viewport was reset.
- Source/version filter controls rendered from the real API. This review used one source/version with two output formats; it does not claim an independent multi-source/multi-version filter benchmark.
- Daniel’s eight earlier component checks and 36 shared-app checks are labeled AI-executed in his repository. Their logs were inspected; all were not independently rerun here.

## Portfolio and SQL-app observations

**Portfolio:** Target role is clearly early-career data analyst. A relevant skill is Excel-based defect tracking/data quality. The Experience section describes an Amazon defect dashboard and inventory-process improvements; the case study connects that work to the target role and distinguishes it from formal data-governance/Power BI proficiency. This establishes findable self-reported work, not independent verification of private employer metrics. [Portfolio case study](https://dan38.duckdns.org/projects/portfolio) · [experience](https://dan38.duckdns.org/#experience).

**SQL app:** Submitted both supplied questions to the public `/ask` endpoint with `use_model: true` on December 6. These were new requests, not saved answers. The supported question returned HTTP 200, `generated`, and explained HAVING after aggregation versus WHERE before aggregation, citing returned PostgreSQL passages `pg18-7024a1b24abc-023` and `-015`. This distinction was checked against the [original PostgreSQL tutorial](https://www.postgresql.org/docs/18/tutorial-agg.html).

The Amazon internal-target question returned HTTP 200 with text saying the evidence contained no information about that target; it did not invent a target. The response still had status `generated` and retrieved irrelevant SQL passages. Refusal content passed this single check; retrieval relevance and status presentation remain limitations. Neither check establishes general model reliability.

The portfolio opened in the in-app browser. The SQL IP address was blocked by that browser client but opened in Chrome. Because Chrome was in active use, the two actual SQL requests were submitted through its documented public HTTP API instead of continuing to control the user’s active tab.

The original review did not post messages. Megan subsequently authorized posting the three findings as issues; creation was verified in GitHub under her account. Fixes and retries remain pending, and these AI-assisted checks are not claimed as a completed human workshop review.


## Posted issues — authorized by Megan

- [#1: Old evidence reappears after a failed refresh](https://github.com/dan38-cmyk/Group-Content-System/issues/1)
- [#2: Question-set prompts are omitted](https://github.com/dan38-cmyk/Group-Content-System/issues/2)
- [#3: Malformed live-library IDs fall back to the snapshot](https://github.com/dan38-cmyk/Group-Content-System/issues/3)

All include reproduction steps, expected/actual behavior, source commit and proposed regression checks. No fixes or closures are claimed.


## Follow-up: integrated fixed upstream version

The review above records the earlier `92ad3f9` version. Daniel subsequently supplied commit `5dd7fc537eee4ca2a5de00246f3f6f15ef84be9d` with fixes for all three findings. Megan authorized integration into her repository. That fixed version was adopted; the original issues are historical findings, not claims that the same bugs remain present. Eleven local state regressions, 13 Python unit tests and 43 local HTTP assertions passed; local browser question/p05 comparison and narrow layout were observed. [Combined attribution and checks](COMBINED-CONTRIBUTIONS.md). No GitHub issue closure or new Daniel human review is claimed.
