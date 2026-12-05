# UGPhysics <-> PHYSICS cross-benchmark check (2026-12-05). Run from a folder holding ugphysics/*.jsonl, physics-bench/physics_test.jsonl and code/prism_crosscheck.py.
# UGPhysics <-> PHYSICS (English) cross-benchmark answer comparison, reusing helpers from prism_crosscheck.py
import json, glob, csv, numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prism_crosscheck import norm, textnums, numvals
phys=[r for r in (json.loads(l) for l in open('physics-bench/physics_test.jsonl',encoding='utf-8')) if r['language']=='en']
ug=[json.loads(l) for f in sorted(glob.glob('ugphysics/*.jsonl')) for l in open(f,encoding='utf-8')]
B=[norm(r['question']) for r in phys]; C=[norm(r['problem']) for r in ug]
vec=TfidfVectorizer(ngram_range=(1,2),sublinear_tf=True,stop_words='english').fit(B+C)
S=cosine_similarity(vec.transform(B),vec.transform(C))
NB=[textnums(r['question']) for r in phys]; NC=[textnums(r['problem']) for r in ug]
out=[]
for i,j in zip(*np.where(S>=0.18)):
    sh=sum(1 for x in NB[i] if any(abs(x-y)<=1e-9+1e-6*abs(x) for y in NC[j]))
    if sh<2 and S[i,j]<0.35: continue
    pv=numvals(str(phys[i]['answer'])); ov=numvals(ug[j]['answers'])
    if not pv or not ov: continue
    agree=any(abs(x-y)<=0.03*max(abs(x),abs(y)) for x in pv for y in ov)
    out.append((phys[i]['id'],ug[j]['index'],round(float(S[i,j]),2),sh,agree,';'.join(f'{v:.4g}' for v in pv[:6]),';'.join(f'{v:.4g}' for v in ov[:6])))
print('pairs',len(out),'agree',sum(o[4] for o in out))
with open('ug_phys_pairs.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['physics_id','ug_index','sim','shared_numbers','agree','physics_values','ug_values']); w.writerows(out)
