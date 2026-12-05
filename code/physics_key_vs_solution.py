"""PHYSICS (Zheng et al.): single Expression keys compared numerically with the last formulas of their own solution (2026-12-05): 169 keys, 18 flags read by hand -> 1 key error (7711). Usage: python physics_key_vs_solution.py data/test.jsonl; needs dimcheck.py."""
import json,glob,re,random,math,sys
import sympy as sp
from sympy.parsing.latex import parse_latex
from dimcheck import unfunc, clean
import signal
class TO(Exception): pass
def h(s,f): raise TO
signal.signal(signal.SIGALRM,h)
UG={}
for l in open(sys.argv[1],encoding='utf-8'):
    r=json.loads(l)
    if r['language']!='en': continue
    flat=[a for part in r['answer'] for a in part]
    if len(flat)!=1 or r['answer_type'][0]!='Expression': continue
    UG[r['id']]={'answer_type':'EX','answers':flat[0] if '\\boxed' in flat[0] else '\\boxed{'+flat[0]+'}','solution':r['solution'] or '','subject':r.get('domain','')}
def P(s):
    s=s.strip().rstrip('.,;')
    for t in ('\\left','\\right','\\,','\\!','\;','\\mathrm','\\text','\\boldsymbol','\\mathbf','\\vec','\\displaystyle','\\quad','&'): s=s.replace(t,' ' if t in('\\,','\;','\\quad') else '')
    s=re.sub(r'\\tag\{[^}]*\}','',s)
    return unfunc(parse_latex(s))
def val(e,env):
    v=complex(e.subs(env).evalf())
    return v
def same(a,b):
    syms=list(a.free_symbols|b.free_symbols)
    if not syms: 
        try: return abs(complex(a.evalf())-complex(b.evalf()))<=1e-6*max(1,abs(complex(b.evalf())))
        except Exception: return None
    ok=0
    for _ in range(3):
        env={s:random.uniform(1.1,2.3) for s in syms}
        try: x=val(a,env); y=val(b,env)
        except Exception: return None
        if not (math.isfinite(abs(x)) and math.isfinite(abs(y))): return None
        if abs(x-y)>1e-6*max(1,abs(y)): return False
    return True
out=[];n=0
for i,r in UG.items():
    if str(r['answer_type']).strip()!='EX': continue
    boxes=re.findall(r'\\boxed\{((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)\}',r['answers'])
    if len(boxes)!=1: continue
    b=boxes[0]
    if ',' in b or b.count('=')>1: continue
    kr=b.split('=')[-1]
    sol=r['solution']
    blocks=re.findall(r'\$\$(.*?)\$\$|\\\[(.*?)\\\]|\\begin\{(?:equation|align|gathered|aligned)\*?\}(.*?)\\end\{(?:equation|align|gathered|aligned)\*?\}|\$([^$]+)\$',sol,flags=re.S)
    rhs=[]
    for bl in blocks[-6:]:
        t=next(x for x in bl if x)
        for line in re.split(r'\\\\',t):
            if '=' in line: rhs.append(line.split('=')[-1])
    rhs=rhs[-6:]
    if not rhs: continue
    signal.alarm(10)
    try:
        K=P(kr)
        if not K.free_symbols: signal.alarm(0); continue
        n+=1; res=[]; cands=[]
        for s in rhs:
            try:
                E=P(s)
                if len(E.free_symbols)==0: continue
                ov=len(E.free_symbols & K.free_symbols)/max(1,len(K.free_symbols|E.free_symbols))
                sm=same(K,E); res.append(sm); cands.append((ov,s))
            except Exception: pass
        signal.alarm(0)
    except Exception:
        signal.alarm(0); continue
    if res and not any(x for x in res if x) and cands and max(c[0] for c in cands)>=0.6:
        best=max(cands)[1]
        out.append((i,r['subject'],b[:100],best[:120]))
print(n,len(out))
import csv; csv.writer(open('phys_keysol_flags.csv','w',newline='',encoding='utf-8')).writerows(out)
