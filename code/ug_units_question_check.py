"""Second-pass units screen for UGPhysics (2026-12-05): keeps flags from ug_dimcheck.py where the key's possible units cannot match the quantity the question asks for (better keyword list: angular velocity, angular momentum, dimensionless words). Run after ug_dimcheck.py, which writes ug_dimflags.csv. Usage: python ug_units_question_check.py <folder with UGPhysics .en.jsonl files>"""
import csv,json,glob,re,sys
from dimcheck import *
import dimcheck
P={json.loads(l)['index']:json.loads(l) for f in glob.glob(sys.argv[1]+'/*.jsonl') for l in open(f,encoding='utf-8')}
kw2=[(r'angular (velocity|frequency|speed)',['freq']),(r'angular momentum',['hbar']),(r'angular acceleration',['freq']),(r'\bangle\b|phase|ratio|coefficient|efficiency|probability|fraction|refractive|index|number of',['dl'])]+dimcheck.kw
def expected2(q):
    sents=re.split(r'(?<=[.?])\s',re.sub(r'\s+',' ',q)); last=' '.join(sents[-2:]).lower()
    m=re.search(r'(find|calculate|determine|what is|what are|obtain|derive|compute|express)(.*)',last)
    if not m: return None
    hits=sorted((mm.start(),-len(mm.group(0)),ds) for pat,ds in kw2 for mm in [re.search(pat,m.group(2)[:120])] if mm)
    return hits[0][2] if hits else None
R=[x for x in csv.reader(open('ug_dimflags.csv',encoding='utf-8')) if x[0]=='UNITS-MISMATCH']
out=[]
for row in R:
    i=int(row[1]); r=P[i]; b=re.findall(r'\\boxed\{((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)\}',r['answers'])[0]
    if '=' in b: continue   # equation keys like U = ..., skip (lhs typing)
    ex=expected2(r['problem'])
    if not ex: continue
    e=unfunc(parse_latex(clean(b))); ps=possible(e)
    if ps and any(dims[k] in ps for k in ex): continue
    out.append((i,r['subject'],'/'.join(ex),b))
print(len(out))
csv.writer(open('um2.csv','w',newline='',encoding='utf-8')).writerows(out)
