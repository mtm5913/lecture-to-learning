"""Regenerate the release manifest only when preparing an intentionally new release."""
import hashlib
import json
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
FILES=['app/semantic.py','app/rag.py','app/embedding-model.json','requirements.txt','app/learning.py','fixtures/psychology-learning-materials.json','app/core.py','app/server.py','app/version.py','app/static/app.js','app/static/index.html','app/static/style.css','fixtures/lecture-script.md','fixtures/source-manifest.json','app/static/review.html','app/static/reader-review.js','app/static/reader-review.css','app/static/reader-sample.json']
files={name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in FILES}
fingerprint=hashlib.sha256(json.dumps(files,sort_keys=True,separators=(',',':')).encode()).hexdigest()
if len(sys.argv)!=2: raise SystemExit('Usage: python3 scripts/create_release.py NEW_RELEASE_ID')
manifest={'release_id':sys.argv[1],
          'python_requirement':'Python 3.13; pinned embedding runtime dependencies',
          'runtime_fingerprint':fingerprint,'files':files}
(ROOT/'app/release.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps({'release_id':manifest['release_id'],'runtime_fingerprint':fingerprint},indent=2))
