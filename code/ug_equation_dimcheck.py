"""Equation screen for UGPhysics keys of the form LHS = RHS (2026-12-05): flags an equation if no assignment of plausible dimensions to its symbols makes LHS - RHS homogeneous. 1,164 equations, 410 flags (very noisy: Hamilton-Jacobi problems in natural units, numeric waves); flags outside Theoretical Mechanics were read by hand and the Theoretical Mechanics ones skimmed, giving 9 key errors. Usage: python ug_equation_dimcheck.py <folder with UGPhysics .en.jsonl>; needs dimcheck.py."""
import json,glob,re,csv,sys
from dimcheck import *
def split_top(s):
    out=[];d=0;cur=''
    for ch in s:
        if ch in '([{': d+=1
        if ch in ')]}': d-=1
        if ch==',' and d==0: out.append(cur);cur=''
        else: cur+=ch
    out.append(cur); return out
rows=[json.loads(l) for f in sorted(glob.glob(sys.argv[1]+'/*.jsonl')) for l in open(f,encoding='utf-8')]
out=[];n=0
for r in rows:
    for b in re.findall(r'\\boxed\{((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)\}',r['answers']):
        for part in split_top(b):
            s=part
            for t in ('\\left','\\right','\\,','\\!','\\mathrm','\\text','\\boldsymbol','\\mathbf','\\vec','\\displaystyle'): s=s.replace(t,'')
            if s.count('=')!=1 or '\\approx' in s or '\\neq' in s: continue
            l,rr=s.split('=')
            try: el=unfunc(parse_latex(l)); er=unfunc(parse_latex(rr))
            except Exception: continue
            if not er.free_symbols or not el.free_symbols: continue
            n+=1
            try: ps=possible(sp.Add(el,-er,evaluate=False))
            except Exception: continue
            if ps is None: continue
            if not ps: out.append((r['index'],r['subject'],part[:200]))
print(n,len(out))
for o in out: print(o[0],o[1][:12],'|',o[2][:150])
