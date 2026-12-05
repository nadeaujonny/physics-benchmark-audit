"""Units screen for PRISM-Physics algebraic answers (2026-12-05): the final grading-standard equation (LHS = RHS) is flagged if no assignment of plausible dimensions to its symbols makes LHS - RHS homogeneous. Run in the folder holding the 7 *_cleaned_dag.json files; needs dimcheck.py. 409 final equations, 277 checkable, 103 flags, all read by hand: 2 key errors (01:1137, 05:2183)."""
import json,glob,re,ast,csv,sys
from dimcheck import *
out=[];n=0;chk=0
for f in sorted(glob.glob('*_cleaned_dag.json')):
    for x in json.load(open(f,encoding='utf-8')):
        if x.get('final_answer_form')!='algebraic': continue
        gs=x['grading_standard'] if isinstance(x['grading_standard'],list) else []
        fin=[g for g in gs if isinstance(g,dict) and g.get('is_final_answer')]
        gs=fin or gs
        if not gs: continue
        last=gs[-1]['formula'].strip().strip('$').strip()
        if last.count('=')!=1: continue
        n+=1
        l,r=last.split('=')
        try:
            el=unfunc(parse_latex(clean(l))); er=unfunc(parse_latex(clean(r)))
        except Exception: continue
        if not er.free_symbols: continue
        e=sp.Add(el,-er,evaluate=False)
        ps=possible(e)
        if ps is None: continue
        chk+=1
        if not ps: out.append((f[:2]+':'+str(x['id']),last[:200],str(x.get('final_answer_instructions',''))[:200]))
print(n,chk,len(out))
csv.writer(open('prism_dimflags.csv','w',newline='',encoding='utf-8')).writerows(out)
