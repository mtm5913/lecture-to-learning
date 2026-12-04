# Run Lecture to Learning

Python 3.11+ standard library only. No model API key or package install is required.

```sh
python3 -m unittest discover -s tests -v
python3 scripts/compare_build.py
LTL_DB=/tmp/lecture-learning.sqlite3 PORT=8080 python3 app/server.py
```

Open http://localhost:8080. The teacher desk creates a random workspace capability in an HttpOnly, SameSite=Strict cookie. SQLite stores its hash, source versions, review events and drafts. Keep that cookie to resume editing; no password recovery is implemented. Read-only library links reveal approved synthetic materials, not teacher access. The demo is not designed for confidential classroom data or production identity management.

Live integration check (creates synthetic test records):

```sh
python3 scripts/check_hosted.py https://lecture.megan373lab.xyz
```

On a macOS Python installation missing its CA store, use the trusted system bundle (`SSL_CERT_FILE=/etc/ssl/cert.pem`); never disable certificate verification.

## Existing course-server deployment

`compose.yaml` adds only project `lecture-to-learning`, network `hosting-web`, a persistent named volume and the HTTPS route `lecture.megan373lab.xyz`. It uses the existing Traefik with a dedicated hostname and TLS certificate. No host port is published. The app runs unprivileged with 192 MiB memory and 0.25 CPU limits. Fieldlight remains at https://fieldlight.megan373lab.xyz/ with its own unchanged router and container.

Copy Dockerfile, compose.yaml, .dockerignore, app/ and fixtures/ into an isolated checkout on the authorized server; then run:

```sh
docker compose up -d --build
docker compose ps
```

The source directory and named volume are separate. Recreate only this app, never the proxy or another Compose project. Preserve the volume to keep records. Inspect/review changes before any future deployment.

## Known scope limits

No audio capture, speech recognition, embedding/vector/graph engine, model-generated paraphrase, SSO, class roster, recovery flow or abuse-rate enforcement. Keyword search returns evidence candidates, not verified answers. Guides are exact paragraph extracts; questions use a fixed generic prompt. Permission attestation is recorded, not independently verified. Dates in source headers are not measured audio. Prior Plan files describe intended future features and must not be read as implemented behavior.
