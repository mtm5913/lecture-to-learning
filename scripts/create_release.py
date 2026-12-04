"""Regenerate the release manifest only when preparing an intentionally new release."""
import hashlib
import json
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
FILES=['app/core.py','app/server.py','app/version.py','app/static/app.js','app/static/index.html','app/static/style.css','fixtures/lecture-script.md']
files={name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in FILES}
fingerprint=hashlib.sha256(json.dumps(files,sort_keys=True,separators=(',',':')).encode()).hexdigest()
manifest={'release_id':sys.argv[1] if len(sys.argv)>1 else 'checked-release-2026-12-04',
          'python_requirement':'Python 3.11+; validated using Python 3.13',
          'runtime_fingerprint':fingerprint,'files':files}
(ROOT/'app/release.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps({'release_id':manifest['release_id'],'runtime_fingerprint':fingerprint},indent=2))
