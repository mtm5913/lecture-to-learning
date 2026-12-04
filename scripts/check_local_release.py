"""Start a clean, disposable database and check the complete local release path."""
import os
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
output=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else ROOT/'evidence/checked-release-local.json'
with tempfile.TemporaryDirectory(prefix='ltl-release-') as temp:
    with socket.socket() as sock:
        sock.bind(('127.0.0.1',0));port=sock.getsockname()[1]
    env=dict(os.environ,LTL_DB=str(Path(temp)/'release.sqlite3'),PORT=str(port),BASE_PATH='')
    with (Path(temp)/'server.log').open('w') as log:
        proc=subprocess.Popen([sys.executable,'app/server.py'],cwd=ROOT,env=env,stdout=log,stderr=log)
        try:
            base=f'http://127.0.0.1:{port}'
            for _ in range(40):
                if proc.poll() is not None: raise RuntimeError('Preview process failed; inspect local environment.')
                try:
                    urllib.request.urlopen(base+'/health',timeout=1);break
                except Exception:time.sleep(.15)
            else:raise RuntimeError('Local release did not become healthy.')
            result=subprocess.run([sys.executable,'scripts/check_release.py',base,str(output)],cwd=ROOT)
            if result.returncode:raise SystemExit(result.returncode)
        finally:
            proc.terminate()
            try:proc.wait(timeout=5)
            except subprocess.TimeoutExpired:proc.kill();proc.wait()
