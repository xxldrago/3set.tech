"""Exact primary passages for QA; complete immutable captures stay in the snapshot."""
import hashlib
import re
from . import fact_limits


def _ranges(text, quotes):
    spans=sorted((max(0,m.start()-350),min(len(text),m.end()+350))
                 for quote in set(quotes) for m in re.finditer(re.escape(quote),text))
    merged=[]
    for start,end in spans:
        if merged and start<=merged[-1][1]:
            merged[-1][1]=max(merged[-1][1],end)
        else:
            merged.append([start,end])
    return merged


def primary_passages(sources,facts):
    result=[]
    for source in sources:
        quotes=[quote for f in facts if f['source']==source['id'] for quote in fact_limits.quotes(f)]
        if not quotes:continue
        text=source['text']
        if len(text)<=3000:
            result.append(source)
            continue
        spans=_ranges(text,quotes)
        result.append({**{k:v for k,v in source.items() if k!='text'},
                       'sha256':hashlib.sha256(text.encode('utf-8')).hexdigest(),
                       'full_bytes':len(text.encode('utf-8')),
                       'passages':[{'start':a,'end':b,'text':text[a:b]} for a,b in spans]})
    return result


def _stems(text):
    return {w[:5] for w in re.findall(r'[\w]+',text.casefold().replace('ё','е')) if len(w)>=3}


def planning_context(sources,semantics):
    """Rank exact saved passages, never invent a fact or fetch a new source."""
    terms=set().union(*(_stems(row['text']) for row in semantics)) if semantics else set()
    result=[]
    for source in sources:
        text=source['text'];matches=[]
        for line in re.finditer(r'[^\n]+',text):
            score=len(terms & _stems(line[0]))
            if score:matches.append((score,line.start(),line.end()))
        spans=[]
        for _,start,end in sorted(matches,key=lambda r:(-r[0],r[1]))[:3]:
            spans.append((max(0,start-250),min(len(text),end+250)))
        result.append({**{k:v for k,v in source.items() if k!='text'},
            'sha256':hashlib.sha256(text.encode('utf-8')).hexdigest(),'full_bytes':len(text.encode('utf-8')),
            'selection':'ranked_saved_passages_not_complete_source','omitted_matches':max(0,len(matches)-3),
            'passages':[{'start':a,'end':b,'text':text[a:b]} for a,b in sorted(spans)]})
    return result
