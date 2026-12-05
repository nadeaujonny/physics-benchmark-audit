import json, re, math, csv, collections
from ugcheck import UNIT_CMDS, numbers_in, close
from sympy.parsing.latex import parse_latex
R=[json.loads(l) for l in open('physreason_full.jsonl',encoding='utf-8')]
def pid(r): return r['_file'].split('/')[1]
def subqs(r): return [k for k in r['question_structure'] if k.startswith('sub_question')]
def p10(a,b):
    if a==0 or b==0: return False
    x=abs(a/b); return abs(math.log10(x)-round(math.log10(x)))<=0.01
def val(t):
    t=UNIT_CMDS.sub('',t).replace('\\approx','').replace('\\,','').replace('\\!','').replace('\;','').replace('{\\cdot}','\\cdot')
    t=t.replace('\\left','').replace('\\right','').replace('~','').replace('−','-').strip().rstrip('.,;')
    t=re.sub(r'\^\{?\\circ\}?','',t)
    if not re.search(r'\d',t): return None
    if re.search(r'[a-zA-Z]', re.sub(r'\\(times|cdot|frac|dfrac|sqrt|pi)','',t)): return None
    try:
        v=float(parse_latex(t).evalf()); return v if math.isfinite(v) else None
    except Exception: return None
junk=[];arith=[];count=[];ans_vs=[]
JUNK=re.compile(r'translat|you are|sorry|cannot|as an ai|\bN/A\b|^\s*$|[一-鿿]',re.I)
for r in R:
    i=pid(r); sq=subqs(r); A=r['answer']
    for k,a in enumerate(A):
        if JUNK.search(str(a)): junk.append((i,k+1,str(a)[:120]))
    if len(A)!=len(sq): count.append((i,len(sq),len(A)))
    # arithmetic inside explanation steps
    for sub,steps in r['explanation_steps'].items():
        for st,text in steps.items():
            for seg in re.findall(r'\$([^$]+)\$',text):
                parts=re.split(r'(?<![<>!\\])=(?!=)',seg.replace('\\approx','='))
                vals=[(p,val(p)) for p in parts]
                for (p1,v1),(p2,v2) in zip(vals,vals[1:]):
                    if v1 is None or v2 is None: continue
                    if not re.search(r'\\frac|\\times|\\cdot|\\sqrt|\^|[-+*/]',UNIT_CMDS.sub('',p1).strip().lstrip('-')): continue
                    if not close(v1,v2,0.02) and not p10(v1,v2):
                        arith.append((i,sub,st,seg[:220],f'{v1:.5g}',f'{v2:.5g}'))
    # answer vs last numeric value in that sub-question's steps
    for k,sub in enumerate(sq):
        if k>=len(A): break
        av=val(str(A[k]).strip('$'))
        if av is None or av==0: continue
        steps=r['explanation_steps'].get(sub,{})
        nums=[x for t in steps.values() for x in numbers_in(t)]
        if nums and not any(close(av,x,0.02) or p10(av,x) for x in nums):
            ans_vs.append((i,sub,str(A[k])[:80],';'.join(f'{x:.4g}' for x in nums[-4:])))
for name,rows in [('junk',junk),('count',count),('arith',arith),('ans_vs',ans_vs)]:
    print(name,len(rows))
    with open(f'{name}.csv','w',newline='',encoding='utf-8') as f: csv.writer(f).writerows(rows)
