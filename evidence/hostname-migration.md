# Dedicated hostname migration — December 4, 2026

Requested by Megan so the group project has its own identity and Fieldlight retains its existing address.

**Group demo:** https://lecture.megan373lab.xyz/

**Preserved approved example:** https://lecture.megan373lab.xyz/library/JWLJHSWfASrYsEYtM6ZIuA

**Photography RAG app, unchanged:** https://fieldlight.megan373lab.xyz/

## Changes actually applied

- Added only DNS A record `lecture.megan373lab.xyz → 137.184.201.122`, TTL 600, in Porkbun. Visually confirmed the existing Fieldlight A record stayed unchanged.
- Updated only the `lecture-to-learning` Compose service: root base path, dedicated Host rule, and Let's Encrypt TLS. Removed its temporary Fieldlight subpath rule and prefix stripping.
- Recreated only the group container; preserved its existing named database volume. Did not change/restart Fieldlight, its DNS record, its container, or the shared proxy.
- Updated current demo, setup, class-demo and Build links. Original Build check files retain their original execution addresses as historical evidence.

## Actual verification

- Authoritative DNS and resolver 1.1.1.1 returned the expected new A record.
- HTTPS health returned 200 with certificate validation enabled (initial local check used curl `--resolve` to supply the public IP, without bypassing TLS).
- [All 18 live HTTP workflow assertions passed at the new hostname](hostname-http-checks.json), executed from the course server with normal DNS and certificate validation.
- Existing prepared library still contains its approved guide, version 1, at the same library ID under the new hostname.
- Fieldlight container remained healthy with its original uptime, and its separate host route was untouched. Its post-migration photography-query check is recorded below.

## DNS cache boundary

This computer's default DNS resolver cached the earlier NXDOMAIN result (the domain’s negative-cache lifetime is up to 1800 seconds). At the last inspected response it had approximately 1487 seconds remaining. Chrome/IAB therefore initially showed a DNS-not-found page even though the authoritative/public resolver and remote HTTPS checks succeeded. This is a local/upstream DNS cache delay, not a TLS bypass or claimed successful browser walkthrough at the new hostname. Retry the new address once the cache expires; no Fieldlight address change is needed.

## Browser sessions

Teacher editing cookies are host-specific and cannot automatically transfer from Fieldlight to the new lecture hostname. The database is preserved and the approved reader link works. A first visit to the new teacher desk creates a fresh teacher workspace unless that browser already has a lecture-host cookie. No teacher capability is copied into links or public evidence.

**Fieldlight post-migration check:** A live waterfall photography question returned HTTP 200, status `generated`, with the moving-water passage `PHOTO-06-C02`. The returned answer retained slower shutter / steady camera guidance. No Fieldlight configuration or source data was modified.
