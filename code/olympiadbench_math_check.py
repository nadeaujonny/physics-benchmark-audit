import pandas as pd, re, math, csv, sys, collections
from sympy.parsing.latex import parse_latex
def norm(s):
    s=str(s)
    s=re.sub(r'\\(left|right|displaystyle|mathbf|boldsymbol|mathrm|textbf|,|;|!|quad|qquad)','',s)
    s=re.sub(r'(?<=\d),(?=\d{3})','',s)
    s=s.replace('\\dfrac','\\frac').replace('\\tfrac','\\frac').replace('$','').replace(' ','').replace('\\text','').replace('{','').replace('}','')
    return s.rstrip('.').lower()
def val(t):
    t=str(t).replace('$','').replace('\\left','').replace('\\right','').replace('\\dfrac','\\frac').strip().rstrip('.')
    if not re.search(r'\d',t) or re.search(r'[a-zA-Z]',re.sub(r'\\(frac|sqrt|pi|cdot|times)','',t)): return None
    try:
        v=complex(parse_latex(t).evalf()); 
        return v.real if abs(v.imag)<1e-12 and math.isfinite(v.real) else None
    except Exception: return None
def nums(sol):
    out=[]
    for seg in re.findall(r'\$\$(.*?)\$\$|\$([^$]+)\$',sol,flags=re.S):
        seg=seg[0] or seg[1]
        for part in re.split(r'=|<|>|\\leq|\\geq|\\approx|,|\\\\|\\text\{[^}]*\}|\\quad',seg):
            v=val(part)
            if v is not None: out.append(v)
    out+= [float(x) for x in re.findall(r'(?<![\w.])-?\d+(?:\.\d+)?',sol)]
    return out
rows=collections.defaultdict(list)
for f in sys.argv[1:]:
    d=pd.read_parquet(f)
    for _,r in d.iterrows():
        sols=[str(s) for s in (r['solution'] if r['solution'] is not None else [])]
        sol=' '.join(sols); fa=[str(a) for a in (r['final_answer'] if r['final_answer'] is not None else [])]
        if not fa or any(not a.strip() for a in fa): rows['empty'].append((f,r['id'],str(fa))); continue
        if not r['is_multiple_answer'] and len(fa)==1 and re.search(r'^\$?[^,]+,[^,]+\$?$',fa[0]) and r['answer_type'] in ('Numerical','Expression'):
            rows['comma_single'].append((f,r['id'],r['answer_type'],fa[0]))
        if r['is_multiple_answer'] and len(fa)==1 and ',' not in fa[0]:
            rows['multi_flag_one_answer'].append((f,r['id'],fa[0]))
        ns=sol.replace(' ','')
        for a in fa:
            na=norm(a)
            if na and na in norm(sol): continue
            av=val(a)
            if av is not None:
                N=nums(sol)
                if any(abs(av-x)<=1e-6*max(1,abs(av)) for x in N): continue
                N2=nums(re.sub(r'\\(mathbf|boldsymbol|textbf)\{([^}]*)\}',lambda m:m.group(2).replace(' ',''),re.sub(r'(?<=\d),(?=\d{3})','',sol)))
                if any(abs(av-x)<=1e-6*max(1,abs(av)) for x in N2): continue
                rows['numeric_not_in_solution'].append((f,r['id'],r['answer_type'],a,';'.join(f'{x:.6g}' for x in N[-5:])))
            else:
                rows['text_not_in_solution'].append((f,r['id'],r['answer_type'],a[:120]))
for k,v in rows.items():
    print(k,len(v))
    with open('flag_'+k+'.csv','w',newline='',encoding='utf-8') as fh: csv.writer(fh).writerows(v)
