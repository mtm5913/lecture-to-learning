"""Exercise the real deployed HTTP workflow using synthetic data only.
Teacher capability cookies stay in memory and are never included in evidence.
"""
import http.cookiejar
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, build_opener, HTTPCookieProcessor

base=sys.argv[1].rstrip('/') if len(sys.argv)>1 else 'http://127.0.0.1:8080'
opener=build_opener(HTTPCookieProcessor(http.cookiejar.CookieJar()))
public=build_opener()
checks=[]
def request(path,payload=None,client=opener):
    req=Request(base+path,data=json.dumps(payload).encode() if payload is not None else None,
                headers={'Content-Type':'application/json'} if payload is not None else {})
    try:
        r=client.open(req,timeout=20)
        return r.status,json.load(r)
    except HTTPError as e:return e.code,json.load(e)
def check(name,passed):
    checks.append({'check':name,'passed':bool(passed)})
    if not passed:raise AssertionError(name)

check('HTTPS health',request('/health')[1]['status']=='ok')
_,w=request('/api/workspace',{});ws=w['workspace']
check('new teacher workspace and private state',request('/api/state')[0]==200)
check('no public teacher state',request('/api/state',client=public)[0]==401)
_,f=request('/api/fixture');f['permitted']=True
bad=dict(f,permitted=False)
check('permission attestation required',request('/api/import',bad)[0]==400)
_,s=request('/api/import',f);sid=s['id']
check('repeat import deduplicated',request('/api/import',f)[1].get('duplicate') is True)
_,d=request('/api/prepare',{'source':sid,'format':'guide'});did=d['id']
check('draft hidden from public library',request('/api/library/'+ws,client=public)[1]['items']==[])
check('read-only visitor cannot approve',request('/api/drafts/'+did+'/review',{'action':'approve','checked':True,'note':'invalid visitor'},public)[0]==401)
check('review confirmation required',request('/api/drafts/'+did+'/review',{'action':'approve','note':'missing checkbox'})[0]==400)
check('teacher approves own import',request('/api/drafts/'+did+'/review',{'action':'approve','checked':True,'note':'AI HTTPS integration check: exact synthetic extract, not independent human review.'})[0]==200)
lib=request('/api/library/'+ws,client=public)[1]
check('approved version visible with six evidence passages',len(lib['items'])==1 and len(lib['items'][0]['passages'])==6)
check('version filter excludes other version',request('/api/library/'+ws+'?version=9',client=public)[1]['items']==[])
check('missing-topic gap',request('/api/library/'+ws+'?q=photosynthesis',client=public)[1]['gap'])
_,snapshot=request('/api/state')
texts={p['pid']:p['text'] for p in snapshot['sources'][0]['passages']}
check('every output extract matches its cited passage',all(c['text']==texts[c['citation']] for c in lib['items'][0]['content']))
revised=f['text'].replace('Names, numbers','Names, examples, numbers')
check('transcript revision saves',request('/api/sources/'+sid+'/revise',{'text':revised,'version':1})[0]==200)
check('revision withdraws published output',request('/api/library/'+ws,client=public)[1]['items']==[])
check('stale approval rejected',request('/api/drafts/'+did+'/review',{'action':'approve','checked':True,'note':'stale'})[0]==400)
_,d2=request('/api/prepare',{'source':sid,'format':'guide'})
request('/api/drafts/'+d2['id']+'/review',{'action':'approve','checked':True,'note':'AI HTTPS integration recheck of revised synthetic transcript.'})
check('new version reapproved and visible',request('/api/library/'+ws,client=public)[1]['items'][0]['version']==2)
check('server state survives fresh GET',request('/api/state')[1]['sources'][0]['version']==2)
result={'executed_at_utc':datetime.now(timezone.utc).isoformat(),'base_url':base,'actor':'AI-executed HTTPS API integration checks',
        'checks':checks,'passed':sum(c['passed'] for c in checks),'total':len(checks),'fixture':'F01 synthetic text; timestamps illustrative',
        'limits':'No audio transcription, vector search, student identity/authentication, independent human source review, load test or live classroom presentation.'}
path=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).resolve().parents[1]/'evidence/build-http-checks.json'
path.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'passed':result['passed'],'total':len(checks),'evidence':str(path)},indent=2))
