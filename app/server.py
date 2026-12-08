"""Standard-library HTTP service. Teacher workspace uses an unguessable capability cookie."""
import json
import os
import re
import sys
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse, parse_qs

sys.path.insert(0,str(Path(__file__).parent))
import core
import rag,semantic
from version import release_status

ROOT=Path(__file__).parent
BASE_PATH=os.environ.get('BASE_PATH','').rstrip('/')
DB_PATH=os.environ.get('LTL_DB',str(ROOT/'data.sqlite3'))
Path(DB_PATH).parent.mkdir(parents=True,exist_ok=True)
with core.connect(DB_PATH) as db: core.init(db)
FIXTURE=ROOT.parent/'fixtures/lecture-script.md'

class Handler(BaseHTTPRequestHandler):
    def log_message(self,fmt,*args):
        # Capability URLs and headers are intentionally excluded from access logs.
        pass

    def send(self,status,data,ctype='application/json',cookie=None):
        raw=(json.dumps(data) if ctype=='application/json' else data).encode()
        self.send_response(status)
        self.send_header('Content-Type',ctype+'; charset=utf-8')
        self.send_header('Content-Length',str(len(raw)))
        self.send_header('Cache-Control','no-store')
        self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('Referrer-Policy','no-referrer')
        self.send_header('Content-Security-Policy',"default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'")
        if cookie: self.send_header('Set-Cookie',cookie)
        self.end_headers(); self.wfile.write(raw)

    def auth(self,db):
        try:
            cookies=SimpleCookie(self.headers.get('Cookie',''))
            value=cookies['ltl'].value
            ws,token=value.split('.',1)
        except (KeyError,ValueError):
            raise PermissionError('Open the teacher desk to create or resume a workspace.')
        if not core.authorize(db,ws,token): raise PermissionError('Teacher workspace access required.')
        return ws

    def do_GET(self):
        try:
            path=urlparse(self.path).path; q=parse_qs(urlparse(self.path).query)
            if path=='/api/rag-status': return self.send(200,rag.status())
            if path=='/api/version': return self.send(200,release_status())
            if path=='/health':
                release=release_status()
                return self.send(200 if release['integrity_ok'] else 503,{'status':'ok' if release['integrity_ok'] else 'release_mismatch','mode':'extractive-transcript-build','release':release})
            if path in ('/','/index.html') or re.fullmatch(r'/library/[A-Za-z0-9_-]+',path):
                return self.send(200,(ROOT/'static/index.html').read_text(encoding='utf-8').replace('__BASE_PATH__',BASE_PATH),'text/html')
            assets={'/app.js':('app.js','text/javascript'),'/style.css':('style.css','text/css'),
                    '/review.html':('review.html','text/html'),'/reader-review.js':('reader-review.js','text/javascript'),
                    '/reader-review.css':('reader-review.css','text/css'),'/reader-sample.json':('reader-sample.json','application/json')}
            if path in assets:
                name,ctype=assets[path]
                content=(ROOT/'static'/name).read_text(encoding='utf-8')
                return self.send(200,json.loads(content) if ctype=='application/json' else content,ctype)
            if path=='/api/fixture':
                return self.send(200,{'title':'P01 · Psychology: Memory in Everyday Life','origin':'Repository fixture: fixtures/lecture-script.md (AI-authored synthetic text)',
                    'permission':'Project-authored synthetic fixture; public demonstration only; no teacher or student data.',
                    'timing':'illustrative','text':('## '+FIXTURE.read_text(encoding='utf-8').split('\n## ',1)[1]).strip()})
            with core.connect(DB_PATH) as db:
                if path=='/api/lectures': return self.send(200,core.lecture_index(db,self.auth(db)))
                if path=='/api/state': return self.send(200,core.snapshot(db,self.auth(db),q.get('source',[None])[0]))
                match=re.fullmatch(r'/api/library/([A-Za-z0-9_-]+)',path)
                if match:
                    if not db.execute('SELECT id FROM workspaces WHERE id=?',(match[1],)).fetchone(): raise LookupError('Library not found.')
                    return self.send(200,core.library(db,match[1],q.get('source',[None])[0],q.get('version',[None])[0],q.get('q',[''])[0]))
            raise LookupError('Not found.')
        except PermissionError as e: self.send(401,{'error':str(e)})
        except LookupError as e: self.send(404,{'error':str(e)})
        except ValueError as e: self.send(400,{'error':str(e)})
        except RuntimeError as e: self.send(503,{'error':str(e)})
        except Exception: self.send(500,{'error':'Request failed. Retry or report this error.'})

    def do_POST(self):
        try:
            # Same-origin JSON prevents cross-site form submission and capability use.
            origin=self.headers.get('Origin')
            if origin and urlparse(origin).netloc != self.headers.get('Host'):
                raise PermissionError('Cross-origin changes are not allowed.')
            if self.headers.get('Content-Type','').split(';')[0]!='application/json':
                raise ValueError('Send JSON.')
            n=int(self.headers.get('Content-Length','0'))
            if n<0 or n>150000: raise ValueError('Request too large.')
            data=json.loads(self.rfile.read(n) or b'{}')
            if not isinstance(data,dict): raise ValueError('Expected an object.')
            path=urlparse(self.path).path
            with core.connect(DB_PATH) as db:
                if path=='/api/workspace':
                    try: ws=self.auth(db);return self.send(200,{'workspace':ws})
                    except PermissionError: pass
                    ws,token=core.new_workspace(db)
                    secure='; Secure' if self.headers.get('X-Forwarded-Proto')=='https' else ''
                    return self.send(201,{'workspace':ws},cookie=f'ltl={ws}.{token}; HttpOnly; SameSite=Strict; Path={BASE_PATH or "/"}; Max-Age=2592000'+secure)
                ws=self.auth(db)
                if path=='/api/import': return self.send(200,core.import_source(db,ws,data))
                m=re.fullmatch(r'/api/sources/([A-Za-z0-9_-]+)/revise',path)
                if m: return self.send(200,core.revise(db,ws,m[1],data))
                if path=='/api/prepare-rag': return self.send(200,rag.prepare(db,ws,data))
                if path=='/api/prepare': return self.send(200,core.make_draft(db,ws,data.get('source'),data.get('format')))
                m=re.fullmatch(r'/api/drafts/([A-Za-z0-9_-]+)/edit',path)
                if m: return self.send(200,core.edit_draft(db,ws,m[1],data))
                m=re.fullmatch(r'/api/drafts/([A-Za-z0-9_-]+)/review',path)
                if m: return self.send(200,core.review(db,ws,m[1],data))
                if path=='/api/retrieve':
                    s=core.owned_source(db,ws,data.get('source'))
                    method=data.get('method','keyword')
                    if method not in ('keyword','full','vector'): raise ValueError('Unknown approach.')
                    query=str(data.get('query','')).strip()
                    if len(query)>500: raise ValueError('Question too long.')
                    if method=='vector':
                        if not semantic.enabled():raise ValueError('Vector retrieval is not enabled.')
                        if query and not 3<=len(query)<=500:raise ValueError('An optional topic must contain 3–500 characters.')
                        return self.send(200,dict(semantic.select_evidence(db,s,core.passages(db,s['id'],s['version']),query),method='vector',notice='Similarity identifies candidates, not verified support.'))
                    items=core.retrieve(core.passages(db,s['id'],s['version']),query,method)
                    return self.send(200,{'method':method,'passages':items,'notice':'Evidence candidates only. Inspect support; relevance is not verified.' if items else 'No matching evidence. Try another wording or inspect the full transcript.'})
            raise LookupError('Not found.')
        except PermissionError as e: self.send(401,{'error':str(e)})
        except LookupError as e: self.send(404,{'error':str(e)})
        except (ValueError,TypeError,KeyError) as e: self.send(400,{'error':str(e)})
        except RuntimeError as e: self.send(503,{'error':str(e)})
        except Exception: self.send(500,{'error':'Request failed. Retry or report this error.'})

if __name__=='__main__':
    port=int(os.environ.get('PORT','8080'))
    print(f'Lecture to Learning listening on {port}',flush=True)
    ThreadingHTTPServer(('0.0.0.0',port),Handler).serve_forever()
