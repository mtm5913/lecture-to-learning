"""Lecture-to-Learning: bounded extractive publishing, no AI provider required."""
import hashlib
import json
import math
import re
import secrets
import sqlite3
import learning
import semantic
from datetime import datetime, timezone


def now():
    return datetime.now(timezone.utc).isoformat()


def connect(path):
    db = sqlite3.connect(path, timeout=15)
    db.row_factory = sqlite3.Row
    db.execute('PRAGMA foreign_keys=ON')
    return db


def init(db):
    db.executescript('''
    CREATE TABLE IF NOT EXISTS workspaces(id TEXT PRIMARY KEY, token_hash TEXT NOT NULL, created TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS sources(id TEXT PRIMARY KEY, workspace TEXT NOT NULL REFERENCES workspaces(id), title TEXT NOT NULL,
      permission TEXT NOT NULL, origin TEXT NOT NULL, timing TEXT NOT NULL, hash TEXT NOT NULL, version INTEGER NOT NULL,
      text TEXT NOT NULL, created TEXT NOT NULL, UNIQUE(workspace, hash));
    CREATE TABLE IF NOT EXISTS passages(source TEXT REFERENCES sources(id), version INTEGER NOT NULL, pid TEXT NOT NULL,
      heading TEXT NOT NULL, time_label TEXT NOT NULL, text TEXT NOT NULL, PRIMARY KEY(source,version,pid));
    CREATE TABLE IF NOT EXISTS drafts(id TEXT PRIMARY KEY, source TEXT REFERENCES sources(id), version INTEGER NOT NULL,
      format TEXT NOT NULL, content TEXT NOT NULL, status TEXT NOT NULL, created TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS events(id INTEGER PRIMARY KEY, workspace TEXT REFERENCES workspaces(id), kind TEXT NOT NULL,
      target TEXT NOT NULL, detail TEXT NOT NULL, created TEXT NOT NULL);
    ''')
    db.execute('CREATE TABLE IF NOT EXISTS vector_chunks(source TEXT REFERENCES sources(id),version INTEGER,model TEXT,chunk_id TEXT,pid TEXT,start INTEGER,end INTEGER,text TEXT,hash TEXT,embedding TEXT,PRIMARY KEY(source,version,model,chunk_id))')
    if 'metadata' not in {r[1] for r in db.execute('PRAGMA table_info(drafts)')}:
        db.execute("ALTER TABLE drafts ADD COLUMN metadata TEXT NOT NULL DEFAULT '{}'")
    db.commit()


def event(db, ws, kind, target, detail):
    db.execute('INSERT INTO events(workspace,kind,target,detail,created) VALUES(?,?,?,?,?)', (ws,kind,target,detail,now()))


def new_workspace(db):
    ws, token = secrets.token_urlsafe(16), secrets.token_urlsafe(32)
    db.execute('INSERT INTO workspaces VALUES(?,?,?)', (ws, hashlib.sha256(token.encode()).hexdigest(),now()))
    db.commit()
    return ws, token


def authorize(db, ws, token):
    row = db.execute('SELECT token_hash FROM workspaces WHERE id=?', (ws,)).fetchone()
    return bool(row and secrets.compare_digest(row['token_hash'],hashlib.sha256(token.encode()).hexdigest()))


def normalize(text):
    return '\n'.join(line.rstrip() for line in text.replace('\r\n','\n').replace('\r','\n').strip().splitlines())


def split_passages(text):
    """Preserve paragraphs and qualifiers; treat headings as context, never audio evidence."""
    blocks = re.split(r'\n\s*\n', normalize(text))
    heading = 'Lecture passage'
    passages = []
    for block in blocks:
        if block.startswith('#'):
            lines = block.splitlines()
            heading = re.sub(r'^#+\s*','',lines[0]).strip()
            block = '\n'.join(lines[1:]).strip()
            if not block:
                continue
        if not block.strip():
            continue
        label = re.search(r'\d{2}:\d{2}[–-]\d{2}:\d{2}', heading)
        passages.append({'pid':f'p{len(passages)+1:02}', 'heading':heading,
                         'time_label':label.group() if label else '', 'text':block.strip()})
    if not passages:
        raise ValueError('Provide at least one transcript paragraph.')
    if len(passages)>150:
        raise ValueError('Use at most 150 paragraphs for this bounded demo.')
    return passages


def import_source(db, ws, payload):
    if payload.get('permitted') is not True:
        raise ValueError('Confirm permission before importing.')
    title = str(payload.get('title','')).strip()
    permission = str(payload.get('permission','')).strip()
    origin = str(payload.get('origin','')).strip()
    text = normalize(str(payload.get('text','')))
    if not title or not permission or not origin or len(text)<30:
        raise ValueError('Title, origin, permission basis and transcript text are required.')
    if len(text)>80000 or max(len(title),len(permission),len(origin))>2000:
        raise ValueError('Source exceeds this demo’s size limit.')
    digest=hashlib.sha256(text.encode()).hexdigest()
    old=db.execute('SELECT id,version FROM sources WHERE workspace=? AND hash=?',(ws,digest)).fetchone()
    if old:
        return {'id':old['id'],'version':old['version'],'duplicate':True}
    sid=secrets.token_urlsafe(12)
    timing = payload.get('timing','unverified')
    if timing not in ('illustrative','unverified','audio-verified'):
        raise ValueError('Invalid timing status.')
    parts=split_passages(text)
    vectors=semantic.prepare(parts) if semantic.enabled() else []
    with db:
        db.execute('INSERT INTO sources VALUES(?,?,?,?,?,?,?,?,?,?)',(sid,ws,title,permission,origin,timing,digest,1,text,now()))
        for p in parts:
            db.execute('INSERT INTO passages VALUES(?,?,?,?,?,?)',(sid,1,p['pid'],p['heading'],p['time_label'],p['text']))
        if vectors:semantic.store(db,sid,1,vectors)
        event(db,ws,'import',sid,'source v1; permission attested, not independently verified')
    return {'id':sid,'version':1,'duplicate':False}


def owned_source(db, ws, sid):
    row=db.execute('SELECT * FROM sources WHERE id=? AND workspace=?',(sid,ws)).fetchone()
    if not row:
        raise LookupError('Source not found in this workspace.')
    return dict(row)


def passages(db, sid, version):
    return [dict(r) for r in db.execute('SELECT pid,heading,time_label,text FROM passages WHERE source=? AND version=? ORDER BY pid',(sid,version))]


def revise(db, ws, sid, payload):
    source=owned_source(db,ws,sid)
    text=normalize(str(payload.get('text','')))
    if not text or len(text)>80000:
        raise ValueError('Transcript must contain 1–80,000 characters.')
    if payload.get('version') != source['version']:
        raise ValueError('Transcript changed. Reload before saving.')
    digest=hashlib.sha256(text.encode()).hexdigest()
    if digest==source['hash']:
        return {'id':sid,'version':source['version'],'unchanged':True}
    existing=db.execute('SELECT id FROM sources WHERE workspace=? AND hash=? AND id<>?',(ws,digest,sid)).fetchone()
    if existing:
        raise ValueError('This text already belongs to another source.')
    chunks=split_passages(text); version=source['version']+1
    vectors=semantic.prepare(chunks) if semantic.enabled() else []
    with db:
        db.execute('BEGIN IMMEDIATE')
        current=owned_source(db,ws,sid)
        if current['version']!=source['version']:raise ValueError('Transcript changed. Reload before saving.')
        db.execute('UPDATE sources SET text=?,hash=?,version=? WHERE id=?',(text,digest,version,sid))
        for p in chunks:
            db.execute('INSERT INTO passages VALUES(?,?,?,?,?,?)',(sid,version,p['pid'],p['heading'],p['time_label'],p['text']))
        if vectors:semantic.store(db,sid,version,vectors)
        db.execute("UPDATE drafts SET status='stale' WHERE source=?",(sid,))
        event(db,ws,'transcript_revision',sid,f'v{version}; all prior output withdrawn for renewed review')
    return {'id':sid,'version':version}


def make_draft(db,ws,sid,format_):
    source=owned_source(db,ws,sid)
    if format_ not in ('guide','questions'):
        raise ValueError('Choose guide or questions.')
    content=learning.build(passages(db,sid,source['version']),format_)
    did=secrets.token_urlsafe(12)
    with db:
        db.execute('INSERT INTO drafts(id,source,version,format,content,status,created) VALUES(?,?,?,?,?,?,?)',(did,sid,source['version'],format_,json.dumps(content),'draft',now()))
        event(db,ws,'prepare',did,f'{format_}; local learning draft; inspect meaning and citations before approval')
    return {'id':did}


def draft_row(db,ws,did):
    row=db.execute('SELECT d.*,s.workspace,s.version AS current_version,s.title FROM drafts d JOIN sources s ON s.id=d.source WHERE d.id=? AND s.workspace=?',(did,ws)).fetchone()
    if not row:
        raise LookupError('Draft not found.')
    return dict(row)


def edit_draft(db,ws,did,payload):
    draft=draft_row(db,ws,did)
    if draft['version']!=draft['current_version'] or draft['status'] in ('stale','superseded'):
        raise ValueError('Source changed. Prepare a new draft before editing.')
    rows=payload.get('content')
    if not isinstance(rows,list) or not 1<=len(rows)<=40:raise ValueError('Provide 1–40 learning items.')
    allowed={p['pid'] for p in passages(db,draft['source'],draft['version'])};clean=[]
    for row in rows:
        if not isinstance(row,dict):raise ValueError('Invalid learning item.')
        h=str(row.get('heading','')).strip();t=str(row.get('text','')).strip();q=str(row.get('question','')).strip();c=str(row.get('citation',''))
        if not h or not t or len(h)>200 or len(t)>4000 or len(q)>500:raise ValueError('Each item needs a short heading and answer/key point within the size limits.')
        if c not in allowed:raise ValueError('Choose an existing passage in this lecture version.')
        if draft['format']=='questions' and not q:raise ValueError('Each question needs question text.')
        clean.append({'heading':h,'text':t,'question':q if draft['format']=='questions' else '', 'citation':c,'kind':'learning-point','method':'teacher-edited'})
    new_id=secrets.token_urlsafe(12)
    with db:
        db.execute("UPDATE drafts SET status='superseded' WHERE source=? AND format=? AND status='approved'",(draft['source'],draft['format']))
        if draft['status']!='approved':db.execute("UPDATE drafts SET status='superseded' WHERE id=?",(did,))
        metadata=json.loads(draft['metadata']);metadata['teacher_edited']=True
        db.execute('INSERT INTO drafts(id,source,version,format,content,status,created,metadata) VALUES(?,?,?,?,?,?,?,?)',(new_id,draft['source'],draft['version'],draft['format'],json.dumps(clean),'draft',now(),json.dumps(metadata)))
        event(db,ws,'edit_material',new_id,'Teacher-edited learning draft; previous publication withdrawn pending renewed review')
    return {'id':new_id,'status':'draft'}


def review(db,ws,did,payload):
    draft=draft_row(db,ws,did)
    if draft['version']!=draft['current_version'] or draft['status'] in ('stale','superseded'):
        raise ValueError('Source changed. Prepare a new draft from the current transcript.')
    if not json.loads(draft['content']):
        raise ValueError('Add at least one source-linked question or key point before review.')
    action=payload.get('action'); note=str(payload.get('note','')).strip()
    if action not in ('approve','return') or not note:
        raise ValueError('Choose approve/return and record a review note.')
    if action=='approve' and payload.get('checked') is not True:
        raise ValueError('Inspect each citation and confirm source support before approving.')
    with db:
        if action=='approve':
            db.execute("UPDATE drafts SET status='superseded' WHERE source=? AND format=? AND status='approved'",(draft['source'],draft['format']))
        db.execute('UPDATE drafts SET status=? WHERE id=?',('approved' if action=='approve' else 'returned',did))
        event(db,ws,action,did,note[:2000])
    return {'status':'approved' if action=='approve' else 'returned'}


def tokens(text):
    stop={'the','a','an','to','of','is','it','and','or','in','for','what','how','why','does','this','that','can','are','with','from','be','i','we','do','which','their','our','lecture'}
    return [w for w in re.findall(r'[a-z0-9]+',text.lower()) if w not in stop]


def retrieve(items,query,method='keyword',limit=3):
    """Real, inspectable lexical retrieval; full-context is a measured alternative."""
    if method=='full':
        return [dict(p,score=None) for p in items]
    q=set(tokens(query)); N=len(items)
    if not q: return []
    scores=[]
    for p in items:
        terms=tokens(p['text']); words=set(terms)
        matches=q & words
        score=sum(1 + math.log((N+1)/(1+sum(t in set(tokens(x['text'])) for x in items))) for t in matches)
        if score:
            scores.append(dict(p,score=round(score,5)))
    return sorted(scores,key=lambda p:(-p['score'],p['pid']))[:limit]


def lecture_index(db,ws):
    return {'workspace':ws,'lectures':[dict(r) for r in db.execute('SELECT id,title,version,created FROM sources WHERE workspace=? ORDER BY created DESC',(ws,))]}


def snapshot(db,ws,source=None):
    sources=[dict(r) for r in db.execute('SELECT * FROM sources WHERE workspace=? ORDER BY created DESC',(ws,))]
    drafts=[]
    for r in db.execute('SELECT d.*,s.title FROM drafts d JOIN sources s ON s.id=d.source WHERE s.workspace=? ORDER BY d.created DESC',(ws,)):
        d=dict(r); d['content']=json.loads(d['content']);d['metadata']=json.loads(d['metadata']);drafts.append(d)
    for s in sources: s['passages']=passages(db,s['id'],s['version'])
    events=[dict(r) for r in db.execute('SELECT kind,target,detail,created FROM events WHERE workspace=? ORDER BY id DESC LIMIT 100',(ws,))]
    if source:
        owned_source(db,ws,source)
        sources=[s for s in sources if s['id']==source];drafts=[d for d in drafts if d['source']==source]
        targets={source}|{d['id'] for d in drafts};events=[e for e in events if e['target'] in targets]
    return {'workspace':ws,'sources':sources,'drafts':drafts,'events':events}


def library(db,ws,source=None,version=None,query=''):
    sql="SELECT d.*,s.title,s.origin,s.timing FROM drafts d JOIN sources s ON s.id=d.source WHERE s.workspace=? AND d.status='approved' AND d.version=s.version"
    args=[ws]
    if source: sql+=' AND d.source=?';args.append(source)
    if version: sql+=' AND d.version=?';args.append(int(version))
    results=[]
    for row in db.execute(sql+' ORDER BY d.created DESC',args):
        d=dict(row);d['content']=json.loads(d['content']);d['metadata']=json.loads(d['metadata']);
        if query and not any(set(tokens(query)) & set(tokens(c['text']+' '+c.get('question',''))) for c in d['content']): continue
        d['passages']=passages(db,d['source'],d['version']);results.append(d)
    return {'workspace':ws,'items':results,'gap':bool(query and not results)}
