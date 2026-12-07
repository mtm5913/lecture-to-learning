"""Pinned ONNX embeddings and persisted, source/version-scoped cosine retrieval."""
import hashlib,json,math,os,threading
from pathlib import Path
SPEC=json.loads((Path(__file__).parent/'embedding-model.json').read_text())
MODEL_ID=SPEC['model']+'@'+SPEC['revision']
_model=None
_load_lock=threading.Lock();_inference_lock=threading.Lock()

def enabled():return os.environ.get('LTL_VECTOR_ENABLED','0')=='1'

def model():
    global _model
    with _load_lock:
        if _model is None:
            directory=Path(os.environ.get('LTL_EMBED_MODEL_PATH','/opt/embedding-model'))
            for name,digest in SPEC['files'].items():
                file=directory/name
                if not file.is_file() or hashlib.sha256(file.read_bytes()).hexdigest()!=digest:
                    raise RuntimeError('Pinned embedding assets are missing or changed. Run the model setup before vector preparation.')
            from fastembed import TextEmbedding
            import onnxruntime
            onnxruntime.disable_telemetry_events()
            _model=TextEmbedding(model_name=SPEC['model'],threads=1,providers=['CPUExecutionProvider'],specific_model_path=str(directory),local_files_only=True,cuda=False)
    return _model

def embed(texts,query=False):
    if not _inference_lock.acquire(timeout=20):raise RuntimeError('Embedding service is busy. Please retry.')
    try:
        m=model();rows=list(m.query_embed(texts[0]) if query else m.passage_embed(texts,batch_size=8))
        out=[]
        for row in rows:
            values=[float(v) for v in row]
            if len(values)!=SPEC['dimensions'] or not all(math.isfinite(v) for v in values):raise RuntimeError('Invalid embedding shape.')
            norm=math.sqrt(sum(v*v for v in values))
            if not norm:raise RuntimeError('Invalid zero embedding.')
            out.append([v/norm for v in values])
        return out
    finally:_inference_lock.release()

def chunks(passages):
    result=[]
    for p in passages:
        text=p['text'];start=0;index=0
        while start<len(text):
            end=min(start+1200,len(text))
            if end<len(text):
                boundary=text.rfind(' ',start+600,end)
                if boundary>start:end=boundary
            chunk=text[start:end];index+=1
            result.append({'pid':p['pid'],'chunk_id':p['pid']+'-c%02d'%index,'start':start,'end':end,'text':chunk,'hash':hashlib.sha256(chunk.encode()).hexdigest()})
            if end==len(text):break
            start=max(start+1,end-150)
    return result

def prepare(passages):
    parts=chunks(passages)
    vectors=embed([p['text'] for p in parts])
    return [dict(p,embedding=v) for p,v in zip(parts,vectors)]

def store(db,sid,version,prepared):
    db.executemany('INSERT OR REPLACE INTO vector_chunks(source,version,model,chunk_id,pid,start,end,text,hash,embedding) VALUES(?,?,?,?,?,?,?,?,?,?)',[(sid,version,MODEL_ID,p['chunk_id'],p['pid'],p['start'],p['end'],p['text'],p['hash'],json.dumps(p['embedding'])) for p in prepared])

def retrieve(db,source,passages,query,limit=3,min_score=0.58):
    current=chunks(passages)
    cached=[dict(r) for r in db.execute('SELECT * FROM vector_chunks WHERE source=? AND version=? AND model=? ORDER BY chunk_id',(source['id'],source['version'],MODEL_ID))]
    if {p['chunk_id']:p['hash'] for p in current}!={p['chunk_id']:p['hash'] for p in cached}:
        prepared=prepare(passages)
        with db:store(db,source['id'],source['version'],prepared)
        cached=[dict(p,source=source['id'],version=source['version'],model=MODEL_ID) for p in prepared]
    q=embed([query],query=True)[0];ranked=[]
    parents={p['pid']:p for p in passages}
    for row in cached:
        v=json.loads(row['embedding']) if isinstance(row['embedding'],str) else row['embedding']
        score=sum(a*b for a,b in zip(q,v))
        ranked.append(dict(parents[row['pid']],score=round(score,6),chunk_id=row['chunk_id'],chunk_text=row['text'],chunk_start=row['start'],chunk_end=row['end']))
    ranked.sort(key=lambda p:(-p['score'],p['chunk_id']))
    unique=[];seen=set()
    for row in ranked:
        if row['score']<min_score:continue
        if row['pid'] not in seen:unique.append(row);seen.add(row['pid'])
        if len(unique)>=limit:break
    return {'passages':unique,'ranking':[{k:p[k] for k in ['pid','chunk_id','score']} for p in ranked], 'indexed_chunks':len(cached),'model':MODEL_ID,'dimensions':SPEC['dimensions'],'threshold':min_score}
