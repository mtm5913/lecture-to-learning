"""Check the runtime against a tracked content manifest, without exposing credentials."""
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

def release_status():
    path=ROOT/'app/release.json'
    if not path.exists():
        return {'release_id':'development','integrity_ok':False,'reason':'Release manifest missing.'}
    manifest=json.loads(path.read_text(encoding='utf-8'))
    actual={}
    for name in manifest['files']:
        file=(ROOT/name).resolve()
        if not file.is_relative_to(ROOT) or not file.is_file():
            actual[name]=None
        else:
            actual[name]=hashlib.sha256(file.read_bytes()).hexdigest()
    fingerprint=hashlib.sha256(json.dumps(actual,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    return {'release_id':manifest['release_id'],'expected_fingerprint':manifest['runtime_fingerprint'],
            'runtime_fingerprint':fingerprint,'integrity_ok':actual==manifest['files'] and fingerprint==manifest['runtime_fingerprint'],
            'python_requirement':manifest['python_requirement'],'mode':'local learning drafts with teacher editing; no speech-to-text or external model'}
