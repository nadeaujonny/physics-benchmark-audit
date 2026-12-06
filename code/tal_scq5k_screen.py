import json,re,sys
def norm(s): 
    s=re.sub(r'\\text\{([^}]*)\}',r'\1',s or ''); s=re.sub(r'\$|\\\(|\\\)|\s|~|\\,|\\!|\\left|\\right|\\dfrac|\\tfrac','',s).replace('\\frac','frac')
    return s.strip('. ')
def nums(s): return re.findall(r'-?\d+(?:\.\d+)?(?:/\d+)?',s.replace(',',''))
out=[]
for f in sys.argv[1:]:
    for i,l in enumerate(open(f)):
        r=json.loads(l)
        opts={o[0]['aoVal']:o[0]['content'] for o in r['answer_option_list']}
        k=r['answer_value']
        tag=f.split('/')[-1][:5]+':'+r['qid']
        if k not in opts: out.append((tag,'KEY_NOT_OPTION',k,list(opts))); continue
        an=' '.join(r.get('answer_analysis') or [])
        if not an: continue
        # explicit letter in analysis
        m=re.findall(r'(?:answer is|choose|选|故选|答案为|答案是|answer:?|Answer:?)\s*\$?\(?\\?(?:text\{)?([A-H])\b',an)
        if m and m[-1]!=k and m[-1] in opts: out.append((tag,'LETTER',k,m[-1])); continue
        # numeric: options that are pure numbers
        on={a:norm(c) for a,c in opts.items()}
        pure={a:v for a,v in on.items() if re.fullmatch(r'-?\d+(\.\d+)?',v.replace(',',''))}
        if len(pure)==len(opts) and len(set(pure.values()))==len(pure):
            ns=nums(norm(an))
            if not ns: continue
            last=ns[-1].replace(',','')
            hit=[a for a,v in pure.items() if v.replace(',','')==last]
            if hit and hit[0]!=k and last not in nums(norm(an))[-1:]==False: pass
            if hit and hit[0]!=k:
                # does key value appear anywhere in analysis?
                kv=pure[k].replace(',','')
                out.append((tag,'NUM_LAST',k+'='+pure[k],hit[0]+'='+last,'keyval_in_analysis' if kv in ns else 'keyval_absent'))
for o in out: print(*o,sep=' | ')
print(len(out),file=sys.stderr)
