# Checked-release browser and availability record

December 4, 2026. Actor distinctions are intentional.

## Actual user report

Megan reported: “the demo is still showing the page cant load.” This is an actual failed availability observation, not a successful workflow review or a substitute for Daniel’s cross-check.

## AI diagnosis and retest

- Normal resolver initially returned NXDOMAIN with approximately 614 seconds of negative-cache lifetime remaining, while HTTPS directed to the correct public IP returned a healthy app with normal certificate validation.
- The public resolver subsequently returned the expected A record, but local OS/browser caches differed. A macOS cache flush alone did not make command-line resolution succeed at that moment.
- In Chrome, AI opened the host-cache controls, cleared the host cache, returned to the existing `https://lecture.megan373lab.xyz/` tab and reloaded. The actual teacher desk rendered successfully.
- Footer observed: `checked-release-2026-12-04 · verified runtime · ee7cb47bc3ef`.
- AI loaded F01, attested synthetic permission, imported it, repeated the import and observed “Repeat import detected: existing source reused.”
- AI prepared a cited guide and opened p05. The output and source both retained “does not guarantee” and the illustrative timing label. The guide was left as a draft for the user to inspect; this browser approval was not fabricated.

This is a real Chrome observation. It does not prove all resolver caches or the in-app browser refreshed simultaneously. Local HTTPS API checks and hosted HTTPS checks are separate records. No certificate warning was bypassed and no Fieldlight DNS/service change was made.

## Remaining human evidence

Megan’s subsequent successful walkthrough and Daniel’s actual teammate review have not been reported. In-class presentation is pending. Add their own observations when supplied.


## Final in-app retest

After public DNS refreshed, AI opened `https://lecture.megan373lab.xyz/` in a fresh in-app browser tab. The actual teacher desk loaded with source-input controls, review/library sections and footer `checked-release-2026-12-04 · verified runtime · ee7cb47bc3ef`. The working tab was kept open for Megan. This resolves the observed in-app availability problem for that retest; it is still an AI observation, not Megan’s report of a successful walkthrough.
