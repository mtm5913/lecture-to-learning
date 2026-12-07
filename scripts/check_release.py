"""Check a local or hosted release with synthetic data; never save teacher cookies."""
import argparse
import hashlib
import http.cookiejar
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, build_opener, HTTPCookieProcessor

ROOT=Path(__file__).resolve().parents[1]

def run(base,output):
    base=base.rstrip('/')
    teacher=build_opener(HTTPCookieProcessor(http.cookiejar.CookieJar()))
    visitor=build_opener()
    checks=[]
    trace={}
    manifest=json.loads((ROOT/'app/release.json').read_text())

    def request(path,payload=None,client=teacher,raw=None,headers=None):
        data=raw if raw is not None else json.dumps(payload).encode() if payload is not None else None
        h={'Content-Type':'application/json'} if data is not None else {}
        h.update(headers or {})
        req=Request(base+path,data=data,headers=h)
        try:
            r=client.open(req,timeout=20);return r.status,json.load(r)
        except HTTPError as e:return e.code,json.load(e)

    def check(name,condition,expected,actual):
        checks.append({'check':name,'passed':bool(condition),'expected':expected,'actual':actual})
        if not condition:raise AssertionError(name)

    def reject(name,path,payload=None,expected=400,**kw):
        status,body=request(path,payload,**kw)
        check(name,status==expected,{'http':expected},{'http':status,'response':body})

    failure=None
    try:
        status,version=request('/api/version')
        check('same release and runtime fingerprint',status==200 and version.get('release_id')==manifest['release_id'] and version.get('integrity_ok') is True and version.get('runtime_fingerprint')==manifest['runtime_fingerprint'],
              {'release_id':manifest['release_id'],'runtime_fingerprint':manifest['runtime_fingerprint'],'integrity_ok':True},version)
        status,health=request('/health');check('healthy release',status==200 and health['status']=='ok',{'http':200,'status':'ok'},health)
        for asset,kind in [('/review.html','text/html'),('/reader-review.js','text/javascript'),('/reader-review.css','text/css'),('/reader-sample.json','application/json')]:
            with visitor.open(base+asset,timeout=20) as r:
                content=r.read().decode('utf-8')
                check('public evidence asset '+asset,r.status==200 and kind in r.headers.get('Content-Type',''),{'http':200,'content_type':kind},{'http':r.status,'content_type':r.headers.get('Content-Type'),'bytes':len(content.encode())})
        reject('unlisted evidence asset is not served','/reader-private.env',expected=404,client=visitor)
        _,w=request('/api/workspace',{});ws=w['workspace']
        reject('anonymous teacher state denied','/api/state',expected=401,client=visitor)
        _,f=request('/api/fixture');f['permitted']=True
        reject('permission must be attested','/api/import',dict(f,permitted=False))
        reject('empty transcript rejected','/api/import',dict(f,text=''))
        reject('missing title rejected','/api/import',dict(f,title=''))
        reject('missing permission basis rejected','/api/import',dict(f,permission=''))
        reject('oversized transcript rejected','/api/import',dict(f,text='x'*80001))
        reject('malformed JSON rejected','/api/import',raw=b'{')
        reject('non-JSON request rejected','/api/import',raw=b'hello',headers={'Content-Type':'text/plain'})
        reject('cross-origin write rejected','/api/import',f,expected=401,headers={'Origin':'https://unrelated.example'})
        _,state=request('/api/state');check('invalid imports did not write sources',len(state['sources'])==0,0,len(state['sources']))
        status,s=request('/api/import',f);sid=s['id']
        check('permitted source imported',status==200 and s['version']==1 and not s['duplicate'],{'http':200,'version':1,'duplicate':False},s)
        _,dup=request('/api/import',dict(f,text=f['text'].replace('\n','\r\n')))
        check('repeat normalized import reused source',dup['duplicate'] and dup['id']==sid,{'same_source':True,'duplicate':True},dup)
        _,state=request('/api/state');source=state['sources'][0]
        check('one source and six passages',len(state['sources'])==1 and len(source['passages'])==6,{'sources':1,'passages':6},{'sources':len(state['sources']),'passages':len(source['passages'])})
        check('source hash matches imported text',source['hash']==hashlib.sha256(f['text'].encode()).hexdigest(),hashlib.sha256(f['text'].encode()).hexdigest(),source['hash'])
        reject('unknown output format rejected','/api/prepare',{'source':sid,'format':'slides'})
        _,draft=request('/api/prepare',{'source':sid,'format':'guide'});did=draft['id']
        _,lib=request('/api/library/'+ws,client=visitor);check('draft hidden from reader',not lib['items'],0,len(lib['items']))
        reject('anonymous approval denied','/api/drafts/'+did+'/review',{'action':'approve','checked':True,'note':'visitor'},expected=401,client=visitor)
        reject('review note required','/api/drafts/'+did+'/review',{'action':'approve','checked':True,'note':''})
        reject('source inspection confirmation required','/api/drafts/'+did+'/review',{'action':'approve','checked':False,'note':'unchecked'})
        status,returned=request('/api/drafts/'+did+'/review',{'action':'return','note':'AI release check: return synthetic draft.'})
        _,lib=request('/api/library/'+ws,client=visitor)
        check('returned draft remains private',status==200 and not lib['items'],{'status':'returned','public_items':0},{'status':returned.get('status'),'public_items':len(lib['items'])})
        status,approved=request('/api/drafts/'+did+'/review',{'action':'approve','checked':True,'note':'AI release check of exact synthetic source extracts; not a human peer review.'})
        _,lib=request('/api/library/'+ws,client=visitor)
        check('teacher may approve own lecture draft',status==200 and len(lib['items'])==1,{'status':'approved','public_items':1},{'status':approved.get('status'),'public_items':len(lib['items'])})
        output_text=lib['items'][0]['content'];passage_text={p['pid']:p for p in source['passages']}
        check('concise learning points retain existing source references',all(c['citation'] in passage_text and len(c['text'])<len(passage_text[c['citation']]['text']) for c in output_text),True,[{'citation':c['citation'],'point_chars':len(c['text']),'source_chars':len(passage_text[c['citation']]['text'])} for c in output_text])
        c=next(c for c in output_text if c['citation']=='p05');p=passage_text[c['citation']]
        trace={'library_url':base+'/library/'+ws,'source_id':sid,'source_version':1,'source_origin':source['origin'],
               'permission':source['permission'],'source_hash':source['hash'],'citation':c['citation'],'output_text':c['text'],
               'source_text':p['text'],'evidence_desk_url':base+'/review.html?library='+ws,'timing_label':p['time_label'],'timing_status':source['timing'],'same_text':c['text']==p['text']}
        check('negation and confidence qualification preserved','does not guarantee' in c['text'] and 'does not mean every confident memory is false' in c['text'],True,c['text'])
        _,lib=request('/api/library/'+ws+'?source='+sid+'&version=1',client=visitor)
        check('source/version filters return approved record',len(lib['items'])==1,1,len(lib['items']))
        _,lib=request('/api/library/'+ws+'?version=9',client=visitor);check('other version excluded',not lib['items'],0,len(lib['items']))
        reject('invalid version filter rejected','/api/library/'+ws+'?version=banana',expected=400,client=visitor)
        _,lib=request('/api/library/'+ws+'?q=photosynthesis',client=visitor);check('missing topic reports a gap',lib['gap'] is True,True,lib['gap'])
        other=build_opener(HTTPCookieProcessor(http.cookiejar.CookieJar()));request('/api/workspace',{},client=other)
        reject('another workspace cannot revise source','/api/sources/'+sid+'/revise',{'text':f['text'],'version':1},expected=404,client=other)
        reject('outdated edit version rejected','/api/sources/'+sid+'/revise',{'text':f['text'],'version':0})
        _,rev=request('/api/sources/'+sid+'/revise',{'text':f['text'].replace('your old password','your previous password'),'version':1})
        check('source correction creates version two',rev['version']==2,2,rev['version'])
        _,lib=request('/api/library/'+ws,client=visitor);check('source revision withdraws old publication',not lib['items'],0,len(lib['items']))
        reject('stale draft cannot be reapproved','/api/drafts/'+did+'/review',{'action':'approve','checked':True,'note':'stale version'})
        _,d2=request('/api/prepare',{'source':sid,'format':'guide'})
        request('/api/drafts/'+d2['id']+'/review',{'action':'approve','checked':True,'note':'AI release recheck of version two synthetic extracts.'})
        _,lib=request('/api/library/'+ws,client=visitor)
        check('new reviewed version published',len(lib['items'])==1 and lib['items'][0]['version']==2,{'count':1,'version':2},{'count':len(lib['items']),'version':lib['items'][0]['version']})
        _,question=request('/api/prepare',{'source':sid,'format':'questions'})
        request('/api/drafts/'+question['id']+'/review',{'action':'approve','checked':True,'note':'AI integrated-release check of synthetic question prompts and source context.'})
        _,lib=request('/api/library/'+ws,client=visitor)
        check('guide and question set share approved-library endpoint',len(lib['items'])==2,2,len(lib['items']))
        questions=[item for item in lib['items'] if item['format']=='questions']
        check('question prompts and source context supplied to evidence desk',len(questions)==1 and all(c.get('question') and c.get('citation') and c.get('text') for c in questions[0]['content']),True,bool(questions and all(c.get('question') and c.get('citation') and c.get('text') for c in questions[0]['content'])))
        qs=questions[0]['content']
        check('psychology questions are distinct and topic specific',len({c['question'] for c in qs})==len(qs) and any(c['question']=='What is encoding?' for c in qs) and not any('Explain this passage' in c['question'] for c in qs),True,[c['question'] for c in qs])
        qid=questions[0]['id']
        reject('anonymous material edit denied','/api/drafts/'+qid+'/edit',{'content':qs},expected=401,client=visitor)
        reject('another workspace cannot edit materials','/api/drafts/'+qid+'/edit',{'content':qs},expected=404,client=other)
        invalid=[dict(c) for c in qs];invalid[0]['citation']='p99'
        reject('material edit rejects unknown passage','/api/drafts/'+qid+'/edit',{'content':invalid})
        _,edited=request('/api/drafts/'+qid+'/edit',{'content':qs})
        _,lib=request('/api/library/'+ws,client=visitor)
        check('edited publication withdrawn until fresh review',len(lib['items'])==1 and edited['status']=='draft',{'public_items':1,'status':'draft'},{'public_items':len(lib['items']),'status':edited['status']})
        reject('superseded publication cannot be approved again','/api/drafts/'+qid+'/review',{'action':'approve','checked':True,'note':'old version'})
        request('/api/drafts/'+edited['id']+'/review',{'action':'approve','checked':True,'note':'AI edit/review regression: answer points unchanged and compared with original passages.'})
        _,lib=request('/api/library/'+ws,client=visitor)
        check('edited draft published after review',len(lib['items'])==2,2,len(lib['items']))
        _,otherlecture=request('/api/import',dict(f,title='Second lecture for isolation check',text='Classical conditioning is learning an association between stimuli.'))
        request('/api/prepare',{'source':otherlecture['id'],'format':'questions'})
        _,index=request('/api/lectures')
        check('lecture chooser returns titles without transcript bodies',len(index['lectures'])==2 and all('text' not in l and 'passages' not in l for l in index['lectures']),True,index)
        _,scoped=request('/api/state?source='+sid)
        check('selected lecture state excludes other lectures and their drafts',len(scoped['sources'])==1 and scoped['sources'][0]['id']==sid and all(d['source']==sid for d in scoped['drafts']) and otherlecture['id'] not in str(scoped['events']),True,{'sources':[s['id'] for s in scoped['sources']],'draft_sources':list({d['source'] for d in scoped['drafts']}),'other_in_history':otherlecture['id'] in str(scoped['events'])})
        reject('anonymous lecture chooser denied','/api/lectures',expected=401,client=visitor)
        # User-reported negative control: wrong source wording must be reflected,
        # not silently replaced by an older prepared answer or publicly approved.
        _,current=request('/api/state?source='+sid)
        before=current['sources'][0]
        wrong=before['text'].replace('Encoding gets information into memory,','Encoding gets information into a bowl,')
        _,correction=request('/api/sources/'+sid+'/revise',{'text':wrong,'version':before['version']})
        _,corrected_questions=request('/api/prepare',{'source':sid,'format':'questions'})
        _,after=request('/api/state?source='+sid)
        corrected=next(d for d in after['drafts'] if d['id']==corrected_questions['id'])
        enc=[c for c in corrected['content'] if c['question']=='What is encoding?']
        check('reported encoding correction keeps question and reads new answer',len(enc)==1 and enc[0]['text']=='Encoding gets information into a bowl.',{'question':'What is encoding?','answer':'Encoding gets information into a bowl.'},enc)
        check('coordinated storage and retrieval questions retained',{'What is storage?','What is retrieval?'}.issubset({c['question'] for c in corrected['content']}),True,[c['question'] for c in corrected['content'] if c['citation']=='p01'])
        _,public=request('/api/library/'+ws+'?source='+sid,client=visitor)
        check('incorrect test input remains a new private draft',corrected['status']=='draft' and corrected['version']==correction['version'] and not public['items'],{'status':'draft','public_items':0},{'status':corrected['status'],'version':corrected['version'],'public_items':len(public['items'])})
        _,rebuilt=request('/api/prepare',{'source':sid,'format':'questions'})
        _,again=request('/api/state?source='+sid)
        same=next(d for d in again['drafts'] if d['id']==rebuilt['id'])
        check('unchanged corrected transcript rebuild is deterministic',same['content']==corrected['content'],True,same['content']==corrected['content'])
        restored_text=wrong.replace('Encoding gets information into a bowl,','Encoding gets information into memory,')
        _,fixed_source=request('/api/sources/'+sid+'/revise',{'text':restored_text,'version':correction['version']})
        _,fixed_questions=request('/api/prepare',{'source':sid,'format':'questions'})
        _,fixed_state=request('/api/state?source='+sid)
        fixed=next(d for d in fixed_state['drafts'] if d['id']==fixed_questions['id'])
        correct_encoding=[c for c in fixed['content'] if c['question']=='What is encoding?']
        check('transcription correction bowl to memory retains question and corrected answer',len(correct_encoding)==1 and correct_encoding[0]['text']=='Getting information into memory.' and correct_encoding[0]['citation']=='p01' and fixed['version']==fixed_source['version'],{'question':'What is encoding?','answer':'Getting information into memory.','citation':'p01'}, {'version':fixed['version'],'encoding':correct_encoding})
        check('corrected materials contain no mistaken bowl answer',not any('bowl' in c['text'] for c in fixed['content']),True,[c['text'] for c in fixed['content'] if c['citation']=='p01'])
        _,state=request('/api/state');check('audit records include import revision and approval',{'import','transcript_revision','approve'}.issubset({e['kind'] for e in state['events']}),True,sorted({e['kind'] for e in state['events']}))
    except Exception as e:
        failure=str(e)
    result={'executed_at_utc':datetime.now(timezone.utc).isoformat(),'actor':'AI-executed release integration checks, not a human teammate',
            'base_url':base,'release_id':manifest['release_id'],'expected_runtime_fingerprint':manifest['runtime_fingerprint'],
            'passed':sum(c['passed'] for c in checks),'total':len(checks),'failure':failure,'checks':checks,'trace_before_revision':trace,
            'limits':'Synthetic text only. No audio transcription, independent human verification, class presentation, load or full security audit.'}
    Path(output).write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'passed':result['passed'],'total':result['total'],'failure':failure,'output':str(output)},indent=2))
    return 1 if failure else 0

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('base_url');parser.add_argument('output')
    args=parser.parse_args();sys.exit(run(args.base_url,args.output))
