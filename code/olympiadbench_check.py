import pandas as pd, re, math, csv, json
from ugcheck import UNIT_CMDS, numbers_in, close
from sympy.parsing.latex import parse_latex
def p10(a,b):
    if a==0 or b==0: return False
    x=abs(a/b); return abs(math.log10(x)-round(math.log10(x)))<=0.01
def val(t):
    t=UNIT_CMDS.sub('',t).replace('\\approx','').replace('\\,','').replace('\\!','').replace('\\;','').replace('~','')
    t=t.replace('\\left','').replace('\\right','').replace('−','-').replace('\\cdot 10','\\times 10').strip().rstrip('.,;')
    t=re.sub(r'\^\{?\\circ\}?','',t)
    if not re.search(r'\d',t): return None
    if re.search(r'[a-zA-Z]', re.sub(r'\\(times|cdot|frac|dfrac|sqrt|pi)','',t)): return None
    try:
        v=float(parse_latex(t).evalf()); return v if math.isfinite(v) else None
    except Exception: return None
out={'arith':[],'ans_vs':[],'misc':[]}
for f in ['OE_TO_physics_en_COMP','OE_TO_physics_zh_CEE']:
    d=pd.read_parquet(f+'.parquet')
    for _,r in d.iterrows():
        sol=' '.join(r['solution']) if r['solution'] is not None else ''
        fa=list(r['final_answer']) if r['final_answer'] is not None else []
        if not fa or any(not str(a).strip() for a in fa): out['misc'].append((f,r['id'],'empty final answer',str(fa)))
        segs=re.findall(r'\$\$(.*?)\$\$|\$([^$]+)\$',sol,flags=re.S)
        for a,b in segs:
            seg=a or b
            for line in re.split(r'\\\\|\n',seg):
                parts=re.split(r'(?<![<>!\\])=(?!=)',line.replace('\\approx','='))
                vals=[(p,val(p)) for p in parts]
                for (p1,v1),(p2,v2) in zip(vals,vals[1:]):
                    if v1 is None or v2 is None: continue
                    if not re.search(r'\\frac|\\times|\\cdot|\\sqrt|\^|[-+*/]',UNIT_CMDS.sub('',p1).strip().lstrip('-')): continue
                    if not close(v1,v2,0.02) and not p10(v1,v2):
                        out['arith'].append((f,r['id'],line.strip()[:200],f'{v1:.5g}',f'{v2:.5g}'))
        if r['answer_type']=='Numerical':
            nums=numbers_in(sol)
            for a in fa:
                av=val(str(a).strip('$ '))
                if av is None: out['misc'].append((f,r['id'],'unparsed numeric answer',str(a))); continue
                tol=r['error']
                if nums and not any(close(av,x,0.02) or p10(av,x) for x in nums):
                    out['ans_vs'].append((f,r['id'],str(a),str(r['unit']),tol,';'.join(f'{x:.4g}' for x in nums[-6:])))
for k,v in out.items():
    print(k,len(v))
    with open(k+'.csv','w',newline='',encoding='utf-8') as fh: csv.writer(fh).writerows(v)
