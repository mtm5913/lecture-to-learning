# Run the current vector RAG release

Use Python **3.13**. Topic input is now optional: leave it blank for a lecture overview, or enter a focus. Clone tag `search-placeholder-2026-12-07` for the exact release. The local baseline still runs without dependencies or a model key; vector drafting requires the setup below.

```sh
git clone --branch search-placeholder-2026-12-07 --depth 1 https://github.com/mtm5913/lecture-to-learning.git
cd lecture-to-learning
python3.13 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python scripts/download_embedding_model.py /tmp/lecture-embedding-model
```

The downloader fetches five pinned ONNX/tokenizer assets (~67 MB weights), verifies every SHA-256, and executes no remote repository code. Runtime inference is local/offline. Direct and transitive package versions from the checked Python 3.13 environment are pinned in requirements.txt. Platform-specific wheel artifacts are not hash-locked.

Supply your own existing Groq key using a protected file outside the repository, for example `/private/path/groq_key`. Do not paste it into committed files or command history. Launch:

```sh
LTL_VECTOR_ENABLED=1 LTL_EMBED_MODEL_PATH=/tmp/lecture-embedding-model GROQ_API_KEY_FILE=/private/path/groq_key LTL_DB=/tmp/lecture-vector.sqlite3 PORT=8088 python app/server.py
```

Open http://localhost:8088. Import a permitted transcript, choose **Semantic search + AI draft**, enter a topic, preview evidence, then explicitly allow selected passages to be sent to Groq. Inspect every answer and citation before approval. Without a configured key, choose **Local baseline**; this does not use vector RAG. No audio recording is implemented.

```sh
python -m unittest discover -s tests -v
node --test tests/reader_state.test.cjs
python scripts/check_local_release.py /tmp/local-baseline-check.json
LTL_EMBED_MODEL_PATH=/tmp/lecture-embedding-model python scripts/check_vector_storage.py /tmp/vector-storage-check.json
python scripts/check_vector.py http://localhost:8088 /tmp/vector-check.json
```

The last command performs real provider calls and writes synthetic test records. It is distinct from unit tests that mock the provider. On macOS with a missing CA configuration, use the system trust bundle `SSL_CERT_FILE=/etc/ssl/cert.pem`; never disable TLS verification.

## Hosted setup and stored data

[Live group app](https://lecture.megan373lab.xyz/) · [Exact runtime identity](https://lecture.megan373lab.xyz/api/version) · [Evidence and limits](../docs/VECTOR-RAG.md).

`compose.yaml` uses the existing HTTPS proxy/network and persistent SQLite volume. Only the group container is rebuilt. Place the authorized existing key in `secrets/groq_key` (directory mode 0700, file readable by container UID10001); Compose mounts it at `/run/secrets/groq_key`. Secret files are excluded from Git and Docker build context. Docker installs pinned packages, downloads/verifies the pinned model during build, and runs unprivileged/read-only with 384 MiB/0.75 CPU and one inference thread. Do not recreate unrelated services or delete the volume.

SQLite stores workspace capability hashes, source text/hash/permission/origin/version, preserved paragraphs, versioned model-specific vector chunks, drafts and generation trace metadata, approval state and review events. Teacher mutations need the workspace’s HttpOnly SameSite cookie. Generating externally additionally needs explicit per-draft consent. Only approved current-version output is public; a teacher may approve their own lecture. This is a demo capability model, not institutional account security. Do not upload confidential student/teacher data.

## Historical setup (before vector RAG)

The following is retained to explain earlier release evidence; its no-dependency/no-vector statements apply to those old tags, not the current release.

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

No audio capture, speech recognition, embedding/vector/graph engine, model-generated paraphrase, SSO, class roster, recovery flow or abuse-rate enforcement. Keyword search returns evidence candidates, not verified answers. The psychology example has a hash-matched prepared learning pack. Other transcripts use local definition rules and selected sentences, with teacher editing and review. This is not a general-purpose summarizer. Permission attestation is recorded, not independently verified. Dates in source headers are not measured audio. Prior Plan files describe intended future features and must not be read as implemented behavior.


## Checked release: exact-version setup

Use the tagged source, not a moving `main` branch:

```sh
git clone --branch definition-corrections-2026-12-07 --depth 1 https://github.com/mtm5913/lecture-to-learning.git
cd lecture-to-learning
python3 -m unittest discover -s tests -v
python3 scripts/check_local_release.py /tmp/lecture-release-check.json
```

The last command starts a temporary local server with a fresh database, checks the complete path and invalid inputs, saves the results, and stops only that server. Python 3.11+ is required; Python 3.13 is the validated version. There is no pip install, model key or external database setup.

To inspect it manually afterward:

```sh
LTL_DB=/tmp/lecture-manual.sqlite3 PORT=8088 python3 app/server.py
```

Open http://localhost:8088, or use `PORT=8090` if 8088 is occupied. Stop with Ctrl+C. This manual database persists at the path you set; the automated runner’s temporary database is discarded after its checks.

Optional isolated Docker setup, without course-server DNS or Traefik:

```sh
docker compose -f compose.local.yaml up -d --build
```

Open http://localhost:8088. Stop with `docker compose -f compose.local.yaml down` (omit `-v` to preserve data). The Docker base is pinned by digest. The course-server `compose.yaml` is separate; do not use it on an unrelated host without adapting its existing proxy/network assumptions. The local Docker command is provided for reproducibility; only the course-server Docker build and Python clean-checkout path were executed in this release.

### Verify the same runtime

Open `/api/version` on the local or hosted system. Confirm release ID `definition-corrections-2026-12-07`, `integrity_ok: true`, and equality of its full `runtime_fingerprint` with `app/release.json` in the tagged checkout. The page footer shows the ID and fingerprint prefix. A fingerprint covers the declared Python, UI and source-fixture files; it does not identify database contents or environment settings. Do not regenerate the manifest merely to make a mismatch pass.

To exercise the same checks on the hosted version (creates a new synthetic workspace):

```sh
python3 scripts/check_release.py https://lecture.megan373lab.xyz /tmp/lecture-hosted-check.json
```

The script retains expected/actual values and source trace, never teacher cookies. If DNS still shows a cached not-found result, wait for it to refresh and retry; do not disable TLS checks. On macOS, a missing Python CA bundle can be addressed with the trusted system bundle as described above.


## Integrated evidence desk

From the teacher desk or student library, choose **Compare with source**. The evidence desk reads the same approved-library endpoint anonymously; source/version/text filters and expandable comparisons reveal exact extracts beside their cited passages. Question prompts are displayed separately from source quotations. Failed reloads clear old evidence and malformed live links never become snapshot mode. The saved synthetic snapshot is explicitly labeled and requires `?demo=snapshot`.

Optional component regression checks require Node.js 22 (no package install):

```sh
node --test tests/reader_state.test.cjs
```

Expected: 13 component state checks, 13 Python unit tests and 43 HTTP integration assertions. State checks use a minimal DOM model; actual browser observations are recorded separately. The December 4 tag remains unchanged as a historical release. See [contributions and integration provenance](../docs/COMBINED-CONTRIBUTIONS.md).
