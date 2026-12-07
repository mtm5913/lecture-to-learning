# Vector release publication verification

December 7, 2026. AI-executed checks, not a human teammate or outside peer review.

- Runtime/source tag: `vector-rag-2026-12-07`, commit `73525c03cc4ccd2088abe5aed7df32a9bf50c39e`.
- Final hosted fingerprint: `e9af8f2ad811f80fce784218388961408195f1b814e8070a5cead7ca0d053f9d`; matched the checked local manifest.
- Actual final hosted checks: [59 baseline HTTP assertions](vector-baseline-hosted.json), [17 vector/provider assertions](vector-final-hosted.json), all passed.
- Fresh clone of the pushed tag into an independent temporary checkout: 33 Python unit checks, 13 reader component checks, [59 clean-database HTTP assertions](vector-clean-checkout.json), all passed. Model assets were hash-verified and actual embedding/storage checks are separately recorded in [vector-storage.json](vector-storage.json).
- GitHub release-check workflow succeeded for that exact commit: [main run](https://github.com/mtm5913/lecture-to-learning/actions/runs/47947948798), [tag run](https://github.com/mtm5913/lecture-to-learning/actions/runs/47947949601).
- Group container healthy after deployment. An observed sample after actual embeddings/model calls used 271.4 MiB of its 384 MiB limit. This is one observation, not a load benchmark. A diagnostic that tried loading a second embedding process inside the same constrained container was killed; routine server inference uses a single shared model and serialized embedding calls. No concurrency capacity claim is made.
- Only the group service was recreated; existing group SQLite data/older approved examples were retained. The initial AI example with unsupported inference was explicitly withdrawn after inspection.
- Existing Groq credential was reused by authorized server-side copy into an excluded secret mount; its value was not printed, saved in evidence or committed. Runtime embedding inference is local; consenting teachers send selected evidence to Groq for generation.

The public browser-checked encoding example and source trace are in [vector-browser.md](vector-browser.md). Human retry of this new vector release, outside group feedback and class presentation remain pending. Earlier reported human checks stay credited as earlier evidence.
