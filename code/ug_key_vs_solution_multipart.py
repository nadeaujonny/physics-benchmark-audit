import json,glob,re,random,math,sys
import sympy as sp
from sympy.parsing.latex import parse_latex
from dimcheck import unfunc, clean
import signal
class TO(Exception): pass
def h(s,f): raise TO
signal.signal(signal.SIGALRM,h)
UG={json.loads(l)['index']:json.loads(l) for f in glob.glob(sys.argv[1]+'/*.jsonl') for l in open(f,encoding='utf-8')}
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

def split_top(bb):
    parts=[];d=0;cur=''
    for ch in bb:
        if ch in '([{': d+=1
        if ch in ')]}': d-=1
        if ch==',' and d==0: parts.append(cur);cur=''
        else: cur+=ch
    parts.append(cur); return parts
def rhs_of(sol,k=12):
    blocks=re.findall(r'\$\$(.*?)\$\$|\\\[(.*?)\\\]|\\begin\{(?:equation|align|gathered|aligned)\*?\}(.*?)\\end\{(?:equation|align|gathered|aligned)\*?\}|\$([^$]+)\$',sol,flags=re.S)
    rhs=[]
    for bl in blocks[-10:]:
        t=next(x for x in bl if x)
        for line in re.split(r'\\\\',t):
            for piece in line.split(','):
                if '=' in piece: rhs.append(piece.split('=')[-1])
    return rhs[-k:]
out=[];n=0
for i,r in UG.items():
    types=[t.strip() for t in str(r['answer_type']).split(',')]
    boxes=re.findall(r'\\boxed\{((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)\}',r['answers'])
    parts=[p for bb in boxes for p in split_top(bb)]
    if len(parts)<2 or len(parts)!=len(types): continue
    rhs=rhs_of(r['solution'])
    if not rhs: continue
    for b,t in zip(parts,types):
        if t!='EX' or b.count('=')>1: continue
        kr=b.split('=')[-1]
        signal.alarm(10)
        try:
            K=P(kr)
            if not K.free_symbols: signal.alarm(0); continue
            n+=1; res=[]; cands=[]
            for s in rhs:
                try:
                    E=P(s)
                    if not E.free_symbols: continue
                    ov=len(E.free_symbols & K.free_symbols)/max(1,len(K.free_symbols|E.free_symbols))
                    res.append(same(K,E)); cands.append((ov,s))
                except Exception: pass
            signal.alarm(0)
        except Exception:
            signal.alarm(0); continue
        if res and not any(x for x in res if x) and cands and max(c[0] for c in cands)>=0.6:
            out.append((i,r['subject'],b[:100],max(cands)[1][:120]))
print(n,len(out))
import csv; csv.writer(open('keysol_multi_flags.csv','w',newline='',encoding='utf-8')).writerows(out)
