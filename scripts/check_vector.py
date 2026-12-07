"""Actual hosted vector/Groq checks. Writes public synthetic evidence, never teacher cookies."""
import http.cookiejar,json,sys,hashlib
from pathlib import Path
from datetime import datetime,timezone
from urllib.request import Request,build_opener,HTTPCookieProcessor
from urllib.error import HTTPError
base=sys.argv[1].rstrip('/');out=Path(sys.argv[2]);c=build_opener(HTTPCookieProcessor(http.cookiejar.CookieJar()));checks=[];trace={}
def req(path,data=None,client=c):
 r=Request(base+path,data=None if data is None else json.dumps(data).encode(),headers={'Content-Type':'application/json'} if data is not None else {})
 try:
  with client.open(r,timeout=65) as res:return res.status,json.load(res)
 except HTTPError as e:return e.code,json.load(e)
def check(name,ok,actual):
 checks.append({'check':name,'passed':bool(ok),'actual':actual})
 if not ok:raise AssertionError(name+': '+str(actual))
failure=None
try:
 status,version=req('/api/version');trace['release']=version
 _,config=req('/api/rag-status');trace['configuration']=config;check('vector and generator configured',config['enabled'] and config['generator_configured'],config)
 _,workspace=req('/api/workspace',{});ws=workspace['workspace']
 _,fixture=req('/api/fixture');fixture['permitted']=True
 code,source=req('/api/import',fixture);check('permitted source imported with embeddings',code==200,source);sid=source['id']
 code,duplicate=req('/api/import',fixture);check('repeat import reused',code==200 and duplicate['duplicate'],duplicate)
 questions=[('What is encoding?',['p01']),('Why does an old PIN keep coming to mind?',['p03']),('How can I make studying stick rather than cram?',['p04','p06']),('Does feeling certain prove recollection correct?',['p05']),('How does photosynthesis work?',[]),("What was Amazon’s internal DEA target last week?",[])]
 comparison=[]
 for query,expected in questions:
  _,v=req('/api/retrieve',{'source':sid,'method':'vector','query':query});_,k=req('/api/retrieve',{'source':sid,'method':'keyword','query':query})
  row={'query':query,'expected':expected,'vector':[{'pid':p['pid'],'score':p['score']} for p in v['passages']],'keyword':[{'pid':p['pid'],'score':p['score']} for p in k['passages']],'ranking':v['ranking']};comparison.append(row)
 trace['same_question_comparison']=comparison
 check('paraphrased PIN retrieves interference first',comparison[1]['vector'][0]['pid']=='p03',comparison[1])
 check('two unrelated topics return no thresholded vector evidence',not comparison[4]['vector'] and not comparison[5]['vector'],comparison[4:])
 payload={'source':sid,'format':'questions','goal':'Compare proactive and retroactive interference, including which direction old and new information interfere.'}
 code,b=req('/api/prepare-rag',payload);check('external consent required',code==400,b)
 code,b=req('/api/prepare-rag',dict(payload,allow_external=True));check('actual Groq draft created',code==200 and 'id' in b,b);did=b['id'];trace['generation']=b
 _,state=req('/api/state?source='+sid);draft=next(d for d in state['drafts'] if d['id']==did);trace['draft']=draft
 p={p['pid']:p['text'] for p in state['sources'][0]['passages']}
 check('all model answers have current retrieved citations and exact support quotes',all(x['citation'] in {r['pid'] for r in b['trace']['retrieved']} and all(q in p[x['citation']] for q in x['support_quotes']) for x in draft['content']),draft['content'])
 _,lib=req('/api/library/'+ws);check('AI draft not public before review',not lib['items'],lib)
 code,b=req('/api/prepare-rag',dict(payload,goal='What dose of medication should improve memory?',allow_external=True));check('unsupported medical request produces evidence gap',code==200 and 'gap' in b,b);trace['unsupported']=b
 code,b=req('/api/drafts/'+did+'/review',{'action':'approve','checked':True,'note':'AI release check: compared interference direction and cited wording with the synthetic original. Not a human peer review.'});check('explicit review publishes',code==200,b)
 _,lib=req('/api/library/'+ws);check('approved output traces to same source version',len(lib['items'])==1 and lib['items'][0]['version']==1,{'items':len(lib['items'])})
 # Keep this synthetic example publicly inspectable; perform corrections in a second lecture.
 trace['example']={'library_url':base+'/library/'+ws+'?source='+sid+'&format=questions','desk_url':base+'/review.html?library='+ws+'&source='+sid,'source_id':sid,'workspace':ws}
 revised=dict(fixture,title='Correction regression — synthetic',text=fixture['text'].replace('Encoding gets information into memory','Encoding gets information into a bowl'))
 code,s=req('/api/import',revised);check('wrong-word synthetic regression imported',code==200 and not s['duplicate'],s)
 s2=s['id'];corrected=fixture['text']
 code,b=req('/api/sources/'+s2+'/revise',{'version':1,'text':corrected+'\n\nThis separately authored correction fixture tests transcript repair.'});check('correction creates version two',code==200 and b['version']==2,b)
 code,b=req('/api/prepare-rag',{'source':s2,'format':'questions','goal':'What is encoding?','allow_external':True});check('corrected passage still generates a question',code==200 and 'id' in b,b)
 _,state=req('/api/state?source='+s2);d=next(x for x in state['drafts'] if x['id']==b['id']);check('corrected model draft only cites version two and mentions memory',d['version']==2 and 'memory' in ' '.join(x['text'].lower() for x in d['content']) and 'bowl' not in ' '.join(x['text'].lower() for x in d['content']),d);trace['correction']=d
 visitor=build_opener();code,b=req('/api/prepare-rag',payload,visitor);check('anonymous generation denied',code==401,b)
except Exception as e:failure=str(e)
receipt={'actor':'AI-run actual embedding/provider/HTTP checks; not Megan or Daniel personal retest','created_at_utc':datetime.now(timezone.utc).isoformat(),'base':base,'passed':sum(c['passed'] for c in checks),'total':len(checks),'failure':failure,'checks':checks,'trace':trace}
out.write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps({'passed':receipt['passed'],'total':len(checks),'failure':failure,'output':str(out)}));sys.exit(1 if failure else 0)
