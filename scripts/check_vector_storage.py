"""Actual ONNX persistence/version/isolation checks; no provider calls."""
import os,sys,json,tempfile,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'app'))
import core,semantic
os.environ['LTL_VECTOR_ENABLED']='1'
checks=[]
def check(name,condition):
 checks.append({'check':name,'passed':bool(condition)})
 if not condition:raise AssertionError(name)
with tempfile.TemporaryDirectory() as folder:
 path=Path(folder)/'test.sqlite3';db=core.connect(path);core.init(db);ws,_=core.new_workspace(db)
 body='Encoding gets information into a bowl. Storage keeps it available over time. Retrieval brings it back when we need it.'
 p={'title':'Synthetic correction','origin':'Original synthetic test','permission':'Project-authored','permitted':True,'text':body}
 s=core.import_source(db,ws,p);sid=s['id'];rows=list(db.execute('SELECT * FROM vector_chunks WHERE source=?',(sid,)))
 check('import persisted actual 384-dimensional normalized vector',len(rows)==1 and len(json.loads(rows[0]['embedding']))==384 and abs(sum(x*x for x in json.loads(rows[0]['embedding']))-1)<1e-5)
 core.import_source(db,ws,p);check('repeat import does not duplicate vector chunks',db.execute('SELECT COUNT(*) FROM vector_chunks').fetchone()[0]==1)
 db.close();db=core.connect(path)
 check('vectors survive connection restart',db.execute('SELECT COUNT(*) FROM vector_chunks').fetchone()[0]==1)
 core.revise(db,ws,sid,{'version':1,'text':body.replace('a bowl','memory')})
 check('new and historical version vectors retained separately',db.execute('SELECT COUNT(DISTINCT version) FROM vector_chunks').fetchone()[0]==2)
 other=core.import_source(db,ws,dict(p,title='Other lecture',text='Photosynthesis converts light energy into chemical energy in plants. Chlorophyll absorbs light.'))
 source=core.owned_source(db,ws,sid);r=semantic.retrieve(db,source,core.passages(db,sid,2),'What is encoding?')
 check('retrieval only uses corrected current-version passage',r['passages'] and all('bowl' not in p['text'] and 'Photosynthesis' not in p['text'] for p in r['passages']))
 check('only current model revision retrieved',r['model']==semantic.MODEL_ID)
 # Simulate missing cache, not fake embeddings; retrieval must recompute real vectors.
 db.execute('DELETE FROM vector_chunks WHERE source=? AND version=2',(sid,));db.commit()
 r=semantic.retrieve(db,source,core.passages(db,sid,2),'What is encoding?')
 check('missing index rebuilt using actual model',r['indexed_chunks']==1 and db.execute('SELECT COUNT(*) FROM vector_chunks WHERE source=? AND version=2',(sid,)).fetchone()[0]==1)
receipt={'actor':'AI-run actual local ONNX model; no mock embeddings','model':semantic.MODEL_ID,'passed':len(checks),'checks':checks}
Path(sys.argv[1]).write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt))
