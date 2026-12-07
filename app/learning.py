"""Local, editable learning drafts. No external model or transcript upload."""
import hashlib
import json
import re
from pathlib import Path
PACK=Path(__file__).resolve().parents[1]/'fixtures/psychology-learning-materials.json'

def definitions(text):
    found=[]
    for sentence in re.split(r'(?<=[.!?])\s+',text):
        sentence=re.sub(r'^(?:Now, |So, |Remember, )','',sentence)
        m=re.match(r'([A-Z][A-Za-z-]*(?: [A-Za-z-]+){0,4}) (?:is|means|refers to) (.{8,500})[.!?]$',sentence)
        if not m:continue
        term,answer=m.groups()
        if term.lower().split()[0] in {'this','that','it','there','here','today','one','what','the','a','an'}:continue
        found.append((term,answer.rstrip('.!?')+'.'))
    return found

def useful_sentences(text):
    out=[]
    for sentence in re.split(r'(?<=[.!?])\s+',text):
        if len(sentence.split())<5 or '?' in sentence:continue
        if re.search(r"^(Good (morning|afternoon)|Hello|Hi,|Let's |Before we |One more point|So what |Now,|For your exit|Next class|Pause here|Keep that|For today|Imagine |For example,|Then tell me)",sentence,re.I):continue
        out.append(sentence)
    return out[:2]

def build(items,format_):
    pack=json.loads(PACK.read_text(encoding='utf-8'))
    matched={p['pid'] for p in items if pack['passage_hashes'].get(p['pid'])==hashlib.sha256(p['text'].encode()).hexdigest()}
    result=[dict(c) for c in pack[format_] if c['citation'] in matched]
    # The recap paragraph adds no separate learning objective to the prepared lesson.
    for p in items:
        if p['pid'] in matched:continue
        defs=definitions(p['text'])
        if format_=='questions':
            result.extend({'heading':term,'text':answer,'question':'What is '+term.lower()+'?','citation':p['pid'],'kind':'learning-point','method':'definition-rule'} for term,answer in defs)
        else:
            sentences=useful_sentences(p['text'])
            if sentences:
                result.append({'heading':defs[0][0] if defs else 'Key point '+str(len(result)+1),'text':' '.join(sentences),'question':'','citation':p['pid'],'kind':'extract','method':'selected-sentences'})
    return result[:40]
