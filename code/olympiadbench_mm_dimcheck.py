"""Units screen for OlympiadBench OE_MM_physics_en_COMP formula answers (2026-12-05): 222 checkable answers, 65 flags read by hand -> 1 key error (1028). The numeric screen of code/olympiadbench_check.py was also run on this file (24 answer-vs-solution flags, all consistent). Needs dimcheck.py and um_kw.py from the UGPhysics screens."""
import pandas as pd,re
from dimcheck import *
from um_kw import expected2
d=pd.read_parquet('OE_MM_physics_en_COMP.parquet')
n=0;out=[]
for _,r in d.iterrows():
    if 'Expression' not in r['answer_type'] and 'Equation' not in r['answer_type']: continue
    fa=[str(a) for a in r['final_answer']]
    for a in fa:
        s=a.strip().strip('$')
        for t in ('\\left','\\right','\\,','\\!','\\mathrm','\\text','\\boldsymbol','\\mathbf','\\vec','\\displaystyle'): s=s.replace(t,'')
        try:
            if s.count('=')==1:
                l,rr=s.split('='); el=unfunc(parse_latex(l)); er=unfunc(parse_latex(rr))
                if not er.free_symbols: continue
                e=sp.Add(el,-er,evaluate=False) if el.free_symbols else er
            elif '=' in s: continue
            else: e=unfunc(parse_latex(s))
            if not e.free_symbols: continue
            n+=1; ps=possible(e)
        except Exception: continue
        if ps is None: continue
        if not ps: out.append(('INHOM',r['id'],a[:150])); continue
        if len(fa)==1 and s.count('=')==0:
            ex=expected2(str(r['question']))
            if ex and not any(dims[k] in ps for k in ex): out.append(('UNITS',r['id'],'/'.join(ex)+' | '+a[:150]))
print(n,len(out))
for o in out: print(o)
