"""Screens for the 100 CMPhysBench problems with public answers (2026-12-05): key vs own solution text, equation/units consistency. 40 flags, read by hand: no key errors. Usage: run next to CMPhysBench_train.parquet (Hugging Face weidawang/CMPhysBench, parquet conversion); needs dimcheck.py and um_kw.py."""
import pandas as pd,re,sys
from dimcheck import *
from um_kw import expected2
d=pd.read_parquet('CMPhysBench_train.parquet'); d=d[d.final_answer.apply(len)>0]
def n(s):
    s=re.sub(r'\\(left|right|mathrm|boldsymbol|mathbf|displaystyle|text|,|;|!|quad)','',s)
    return re.sub(r'[\s{}]','',s.replace('\\dfrac','\\frac')).lower()
out=[]
for _,r in d.iterrows():
    fa=list(r.final_answer)[0]; sol=n(r.answer)
    rhs=fa.split('=')[-1] if fa.count('=')==1 else fa
    if n(rhs) not in sol: out.append(('NOT_IN_SOL',r.id,fa[:120]))
    s=fa
    for t in ('\\left','\\right','\\,','\\!','\\mathrm','\\text','\\boldsymbol','\\mathbf','\\vec','\\displaystyle'): s=s.replace(t,'')
    try:
        if s.count('=')==1:
            l,rr=s.split('='); el=unfunc(parse_latex(l)); er=unfunc(parse_latex(rr))
            e=sp.Add(el,-er,evaluate=False) if el.free_symbols and er.free_symbols else None
        else:
            e=unfunc(parse_latex(s))
        if e is None or not e.free_symbols: continue
        ps=possible(e)
    except Exception: continue
    if ps is None: continue
    if not ps: out.append(('INHOM',r.id,fa[:120])); continue
    if '=' not in s:
        ex=expected2(r.question)
        if ex and not any(dims[k] in ps for k in ex): out.append(('UNITS',r.id,'/'.join(ex)+' | '+fa[:120]))
for o in out: print(o)
print(len(out))
