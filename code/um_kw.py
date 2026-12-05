import re
import dimcheck
kw2=[(r'angular (velocity|frequency|speed)',['freq']),(r'angular momentum',['hbar']),(r'angular acceleration',['freq']),(r'\bangle\b|phase|ratio|coefficient|efficiency|probability|fraction|refractive|index|number of',['dl'])]+dimcheck.kw
def expected2(q):
    sents=re.split(r'(?<=[.?])\s',re.sub(r'\s+',' ',q)); last=' '.join(sents[-2:]).lower()
    m=re.search(r'(find|calculate|determine|what is|what are|obtain|derive|compute|express)(.*)',last)
    if not m: return None
    hits=sorted((mm.start(),-len(mm.group(0)),ds) for pat,ds in kw2 for mm in [re.search(pat,m.group(2)[:120])] if mm)
    return hits[0][2] if hits else None
