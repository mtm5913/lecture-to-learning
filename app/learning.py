"""Local, editable learning drafts. No external model or transcript upload."""
import hashlib
import json
import re
from pathlib import Path
PACK=Path(__file__).resolve().parents[1]/'fixtures/psychology-learning-materials.json'

def definitions(text):
    """Read explicit definitions from current wording, including coordinated clauses.

    Action definitions keep their whole clause (e.g. 'Encoding gets ...'), so a
    correction cannot silently fall back to a memorized, older answer.
    """
    found=[];seen=set()
    copula=r'(?:is defined as|can be defined as|refers to|means|involves|describes|is)'
    action=r'(?:gets|brings|puts|takes|keeps|stores|retrieves|allows|helps|does not get|does not bring|does not keep)'
    # Split only at sentence boundaries or commas introducing a fresh subject
    # and definition verb. Commas inside an answer remain part of that answer.
    next_definition=r'(?=[A-Za-z][A-Za-z-]*(?: [A-Za-z-]+){0,4} (?:'+copula+'|'+action+r')\b)'
    clauses=re.split(r'(?<=[.!?])\s+|[,;]\s*(?:and\s+)?'+next_definition,text)
    for clause in clauses:
        clause=re.sub(r'^(?:Now, |So, |Remember, |and )','',clause,flags=re.I).strip()
        subject=r'([A-Za-z][A-Za-z-]*(?: [A-Za-z-]+){0,4}?)'
        m=re.fullmatch(subject+r' ('+copula+'|'+action+r') (.{3,1000}?)[.!?]?',clause,flags=re.I)
        colon=re.fullmatch(subject+r': (.{3,1000}?)[.!?]?',clause) if not m else None
        if not m and not colon:continue
        if m:term,verb,answer=m.groups()
        else:term,answer=colon.groups();verb='means'
        key=term.lower()
        if key.split()[0] in {'this','that','it','there','here','today','one','what','the','a','an','those','these','we','you','i'} or key in seen:continue
        # Do not strip qualifiers or invent a definition from outside the source.
        answer=(clause if re.fullmatch(action,verb,re.I) else answer).rstrip('.!?')+'.'
        found.append((term[0].upper()+term[1:],answer));seen.add(key)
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
    order={p['pid']:i for i,p in enumerate(items)}
    result.sort(key=lambda c:order[c['citation']])
    return result[:40]
