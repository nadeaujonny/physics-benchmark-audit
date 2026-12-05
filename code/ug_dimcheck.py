import json,glob,re,sys,csv
from dimcheck import *
def split_top(s):
    out=[];d=0;cur=''
    for ch in s:
        if ch in '([{': d+=1
        if ch in ')]}': d-=1
        if ch==',' and d==0: out.append(cur);cur=''
        else: cur+=ch
    out.append(cur); return out
rows=[json.loads(l) for f in sorted(glob.glob(''+sys.argv[1]+'/*.jsonl')) for l in open(f,encoding='utf-8')]
w=csv.writer(open('ug_dimflags.csv','w',newline='',encoding='utf-8'))
n=0;chk=0
for r in rows:
    if 'EX' not in str(r['answer_type']) and 'EQ' not in str(r['answer_type']): continue
    boxes=re.findall(r'\\boxed\{((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)\}',r['answers'])
    types=[t.strip() for t in str(r['answer_type']).split(',')]
    for j,b in enumerate(boxes):
        t=types[j] if j<len(types) else types[-1]
        if t not in ('EX','EQ'): continue
        n+=1
        try: e=unfunc(parse_latex(clean(b)))
        except Exception: continue
        if not e.free_symbols: continue
        ps=possible(e)
        if ps is None: continue
        chk+=1
        if not ps: w.writerow(['INHOMOGENEOUS',r['index'],r['subject'],j,b[:200]]); continue
        if len(boxes)==1:
            ex=expected(r['problem'])
            if ex and not any(dims[k] in ps for k in ex): w.writerow(['UNITS-MISMATCH',r['index'],r['subject'],'/'.join(ex),b[:200]])
print(n,chk)
