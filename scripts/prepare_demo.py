"""Publish a labeled synthetic viewing example; never persist editing capability."""
import argparse
import hashlib
import http.cookiejar
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, build_opener, HTTPCookieProcessor
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('base_url');p.add_argument('receipt');p.add_argument('--snapshot');a=p.parse_args()
base=a.base_url.rstrip('/');client=build_opener(HTTPCookieProcessor(http.cookiejar.CookieJar()))
def request(path,data=None):
 req=Request(base+path,data=None if data is None else json.dumps(data).encode(),headers={} if data is None else {'Content-Type':'application/json'})
 with client.open(req,timeout=20) as r:return json.load(r)
manifest=json.loads((ROOT/'fixtures/source-manifest.json').read_text(encoding='utf-8'))
text='## '+(ROOT/'fixtures/lecture-script.md').read_text(encoding='utf-8').split('\n## ',1)[1].strip()
assert hashlib.sha256(text.encode()).hexdigest()==manifest['imported_body_sha256']
ws=request('/api/workspace',{})['workspace']
f={'title':'P01 · Psychology: Memory in Everyday Life','origin':'Repository fixture: fixtures/lecture-script.md (AI-authored synthetic psychology lecture)','permission':manifest['permission_basis'],'timing':'illustrative','permitted':True,'text':text}
s=request('/api/import',f)
for kind in ['guide','questions']:
 d=request('/api/prepare',{'source':s['id'],'format':kind})
 request('/api/drafts/'+d['id']+'/review',{'action':'approve','checked':True,'note':'AI-prepared synthetic viewing example: learning points and question answers compared against citations; not Megan, Daniel or independent human approval.'})
lib=request('/api/library/'+ws)
assert len(lib['items'])==2
for item in lib['items']:
 passages={p['pid']:p['text'] for p in item['passages']}
 assert item['content'] and all(c['citation'] in passages and c['text'] for c in item['content'])
receipt={'actor':'AI-prepared public synthetic example; not a human teammate check','source_id':'P01','stored_source_id':s['id'],'source_hash':manifest['imported_body_sha256'],'library_url':base+'/library/'+ws,'evidence_desk_url':base+'/review.html?library='+ws,'public_api':base+'/api/library/'+ws,'formats':['guide','questions'],'source_trace':'p05: vivid memory does not guarantee accurate memory','created_at_utc':datetime.now(timezone.utc).isoformat(),'teacher_cookie_saved':False}
Path(a.receipt).write_text(json.dumps(receipt,indent=2)+'\n')
if a.snapshot:
 lib['items']=[i for i in lib['items'] if i['format']=='guide']
 lib['snapshot_captured_at']=receipt['created_at_utc'];lib['snapshot_source']=receipt['public_api']
 Path(a.snapshot).write_text(json.dumps(lib,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
