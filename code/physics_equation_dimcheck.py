"""Equation screen for PHYSICS (Zheng et al.) keys of the form LHS = RHS (2026-12-05). 269 equations, 100 flags, read by hand: 1 key error (5120). Usage: python physics_equation_dimcheck.py data/test.jsonl; needs dimcheck.py."""
import json,re
from dimcheck import *
rows=[json.loads(l) for l in open(__import__('sys').argv[1],encoding='utf-8')]
n=0;out=[]
for r in (x for x in rows if x['language']=='en'):
    for a in [a for part in r['answer'] for a in part]:
        s=re.sub(r'^\\boxed\{(.*)\}$',r'\1',a.strip(),flags=re.S)
        for t in ('\\left','\\right','\\,','\\!','\\mathrm','\\text','\\boldsymbol','\\mathbf','\\vec','\\displaystyle'): s=s.replace(t,'')
        if s.count('=')!=1 or '\\approx' in s: continue
        l,rr=s.split('=')
        try:
            el=unfunc(parse_latex(l)); er=unfunc(parse_latex(rr))
            if not el.free_symbols or not er.free_symbols: continue
            n+=1; ps=possible(sp.Add(el,-er,evaluate=False))
        except Exception: continue
        if ps is not None and not ps: out.append((r['id'],a[:160]))
print(n,len(out))
for o in out: print(o)
