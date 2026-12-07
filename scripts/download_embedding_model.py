"""Download only pinned public ONNX/tokenizer assets; never execute repository code."""
import argparse,hashlib,json,ssl,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('directory');a=p.parse_args()
spec=json.loads((ROOT/'app/embedding-model.json').read_text())
out=Path(a.directory);out.mkdir(parents=True,exist_ok=True)
for name,expected in spec['files'].items():
 target=out/name
 if target.exists() and hashlib.sha256(target.read_bytes()).hexdigest()==expected:continue
 url=f"https://huggingface.co/{spec['repository']}/resolve/{spec['revision']}/{name}"
 with urllib.request.urlopen(url,timeout=120) as response:raw=response.read()
 if hashlib.sha256(raw).hexdigest()!=expected:raise RuntimeError('Embedding asset hash mismatch: '+name)
 target.write_bytes(raw)
print(json.dumps({'model':spec['model'],'revision':spec['revision'],'directory':str(out),'verified_files':len(spec['files'])}))
