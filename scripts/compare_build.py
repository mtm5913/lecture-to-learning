"""Reproducible full-context versus lexical top-three evidence experiment."""
import json
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'app'))
import core
ROOT=Path(__file__).resolve().parents[1]
text='## F01'+(ROOT/'fixtures/archive/publishing-lecture-script.md').read_text(encoding='utf-8').split('## F01',1)[1]
ps=core.split_passages(text.split('Revision note,')[0].strip())
cases=[
 ('E1','What are the publishing stages?',['p01']),
 ('E2','Why does a reference still need review?',['p02']),
 ('E3','What happens when an approved guide changes?',['p03']),
 ('E4','Who can approve publication?',['p04']),
 ('E5','Do timestamps guarantee accurate transcription?',['p05']),
 ('E6','What if the requested answer is absent?',['p06']),
 ('P1','Can a locator certify faithful speech recognition?',['p05']),
 ('M1','What is photosynthesis?',[]),
]
rows=[]
for cid,q,expected in cases:
    row={'id':cid,'query':q,'expected':expected,'approaches':{}}
    for m in ['full','keyword']:
        out=core.retrieve(ps,q,m)
        ids=[p['pid'] for p in out]
        row['approaches'][m]={'returned':ids,'recall':sum(p in ids for p in expected)/len(expected) if expected else None,
                              'characters':sum(len(p['text']) for p in out),'support_verified':False}
    rows.append(row)
summary={}
for m in ['full','keyword']:
    answers=[r['approaches'][m] for r in rows if r['expected']]
    summary[m]={'mean_recall':round(sum(r['recall'] for r in answers)/len(answers),4),
                'mean_characters':round(sum(r['characters'] for r in answers)/len(answers),1)}
result={'execution':'AI-executed local Python experiment; fixture only','methods':{'full':'all six source paragraphs','keyword':'stopword-filtered term matches, inverse-document weighting, top three; no vectors/LLM'},'cases':rows,'summary':summary,'limitations':'Small purpose-written fixture and AI-labeled expected evidence; lexical relevance is not semantic support, no latency or model-accuracy claim.'}
(ROOT/'evidence/build-comparison.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(summary,indent=2))
