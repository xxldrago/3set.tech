"""Resolve only explicit same-store captured links next to an exact fact quote."""
import re
from . import storage as s


def _target(quote,text):
    label=re.escape(quote)
    for pattern in (label+r'\s*\[(https?://[^\]\s]+)\]',r'\['+label+r'\]\((https?://[^\)\s]+)\)'):
        match=re.search(pattern,text)
        if match:
            return match.group(1)
    return None


def collect(facts,sources,store_url):
    sources={row['id']:row for row in sources}
    links=[]
    for fact in facts:
        text=sources[fact['source']]['text']
        for label,url in _targets(fact['quote'],text):
            try:
                same_store=s.store_key(url)==s.store_key(store_url)
            except ValueError:
                continue
            if same_store:
                owned=[x for x in links if x['fact_id']==fact['id']]
                key=fact['id'] if not owned else fact['id']+':link:'+s.digest([label,url])[:12]
                row={'id':key,'fact_id':fact['id'],'label':label,'url':url}
                if not any(x['label']==label and x['url']==url for x in owned):links.append(row)
    return links


def _targets(quote,text):
    if quote not in text:
        return []
    inline=re.findall(r'([^\n\[\]]+?)\s*\[(https?://[^\]\s]+)\]',quote)
    markdown=re.findall(r'\[([^\]\n]+)\]\((https?://[^\)\s]+)\)',quote)
    if inline or markdown:
        return [(label.strip(),url) for label,url in inline+markdown]
    url=_target(quote,text)
    return [(quote,url)] if url else []
