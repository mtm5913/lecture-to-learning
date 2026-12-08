# Megan’s reported vector-version walkthrough — December 7

Human observations reported by Megan, not invented tests:

- PIN topic preview returned p03 (0.655624) and p06 (0.62811), with the relevant interference/password text.
- Initial output was a study guide because the selected page/format was guide; it showed explanations rather than question prompts. After opening Questions, she reported one question was generated.
- She found a mandatory review note awkward and asked what Return for correction does. The note records what was checked; it cannot prove review. Return marks the draft as returned/unpublished and does not automatically repair it. No claim she clicked Return was made.
- She reported student view worked and “everything worked.”
- Missing-evidence test displayed: “The provided evidence does not contain any information about medication doses for memory improvement.”
- She then tried rebuilding a study guide without an entered question and received “Enter a topic/question (3–500 characters) and choose a format.” She requested that this input become optional.

Decision/change: keep the explicit teacher review/approval and external-processing consent steps. Make the topic optional for guide/question preparation and evidence preview. Blank input prepares a lecture overview; an entered topic narrows retrieval. Megan subsequently retried the optional-topic patch and reported, “it went through without a question.” This confirms her preparation attempt succeeded with no entered topic/question. The optional-topic personal retest is complete. This report does not establish a separate retest of every generated item or both formats. Outside-group peer review and presentation are not inferred from this walkthrough.

## Optional-topic personal retest — completed

Exact user report: “it went through without a question”

Observed result: preparation accepted a blank topic/question after the patch. The previous validation failure is resolved in Megan’s reported use. This is human-reported evidence, distinct from the automated guide/question checks. Daniel’s [December 8 source-filter/reload check](daniel-integrated-check-2026-12-08.md) is now recorded separately. Outside-peer problem/change/retry feedback and class presentation remain unconfirmed.

## Evidence-desk search clarification

Megan opened the expanded approved PIN question and its p03 interference passage. She searched for “encoding” and received “No approved material matches this lecture and these filters.” The approved question set contained the PIN/interference material, so this did not establish missing transcript content: this control searches published learning materials, not the complete transcript. Megan requested replacing the vague “Find text” label with “Search published materials.”

Changed the visible/accessibility label accordingly and changed its example placeholder to “Try PIN or interference.” Filtering behavior is unchanged. Release: `search-label-2026-12-07`. The 13 evidence-desk component checks passed. Her retry of this wording change is not claimed. This is Megan’s usability feedback, not outside-peer feedback.

Megan subsequently requested removing “Try PIN or interference” because it was specific to the example. Removed the placeholder entirely; “Search published materials” remains the field label. Release: `search-placeholder-2026-12-07`. No filtering behavior changed.
