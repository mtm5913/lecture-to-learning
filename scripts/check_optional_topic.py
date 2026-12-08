"""Actual hosted blank-topic preparation, with permitted synthetic text only."""
import json,sys,http.cookiejar
from pathlib import Path
from urllib.request import Request,build_opener,HTTPCookieProcessor
from urllib.error import HTTPError
base=sys.argv[1].rstrip('/');client=build_opener(HTTPCookieProcessor(http.cookiejar.CookieJar()));checks=[];trace={}
def request(path,data=None):
 req=Request(base+path,data=None if data is None else json.dumps(data).encode(),headers={} if data is None else {'Content-Type':'application/json'})
 try:
  with client.open(req,timeout=70) as r:return r.status,json.load(r)
 except HTTPError as e:return e.code,json.load(e)
def check(name,ok,actual):
 checks.append({'check':name,'passed':bool(ok),'actual':actual})
 if not ok:raise AssertionError(name)
failure=None
try:
 _,trace['release']=request('/api/version')
 check('expected optional-topic release',trace['release']['release_id']=='optional-topic-2026-12-07',trace['release'])
 _,w=request('/api/workspace',{});_,f=request('/api/fixture');f['permitted']=True;_,s=request('/api/import',f);sid=s['id']
 code,r=request('/api/retrieve',{'source':sid,'method':'vector','query':''})
 check('blank preview selects lecture overview',code==200 and r.get('selection_mode')=='lecture-overview',r.get('coverage',r))
 check('short fixture has all passages represented',r['coverage']['complete_passage_coverage'],r['coverage']);trace['preview']=r
 code,r=request('/api/prepare-rag',{'source':sid,'format':'guide','goal':''})
 check('blank topic still requires external processing consent',code==400,r)
 for format_ in ['guide','questions']:
  code,r=request('/api/prepare-rag',{'source':sid,'format':format_,'goal':'   ','allow_external':True})
  check('blank '+format_+' creates actual model draft',code==200 and 'id' in r,r)
  _,state=request('/api/state?source='+sid);d=next(x for x in state['drafts'] if x['id']==r['id']);trace[format_]=d
  check(format_+' records overview provenance and no entered question',d['metadata']['query']=='' and d['metadata']['selection_mode']=='lecture-overview',d['metadata']['coverage'])
  check(format_+' has source-linked items in correct format',bool(d['content']) and all(bool(i['question'])==(format_=='questions') and i['support_quotes'] for i in d['content']),d['content'])
 _,lib=request('/api/library/'+w['workspace']);check('new drafts remain private pending review',not lib['items'],{'items':len(lib['items'])})
 code,r=request('/api/retrieve',{'source':sid,'method':'vector','query':'Why does an old PIN keep coming to mind?'})
 check('entered focus still retrieves interference',code==200 and r['selection_mode']=='focused' and r['passages'][0]['pid']=='p03',{'first':r['passages'][0]['pid']})
except Exception as e:failure=str(e)
result={'actor':'AI actual hosted checks and real Groq drafts; no teacher cookie saved','passed':sum(x['passed'] for x in checks),'total':len(checks),'failure':failure,'checks':checks,'trace':trace}
Path(sys.argv[2]).write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:result[k] for k in ['passed','total','failure']}));sys.exit(1 if failure else 0)
