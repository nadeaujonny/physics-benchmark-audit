# Checks 26 well-posed templates of SciEval dynamic_phy.json (run from a SciEval checkout).
# A key "fits" when option/expected is a power of ten (options use units like x10^-7 T, kJ, %).
import json,re,math
d=json.load(open('dynamic_phy.json'))
G=6.674e-11; c=3e8; Ms=1.989e30; mu0=4*math.pi*1e-7
def opts(q):
    o={}
    for L in 'ABCD':
        m=re.search(rf'\n{L}\.\s*([-\d.]+(?:e[+-]?\d+)?)',q)
        if m: o[L]=float(m.group(1))
    return o
def nums(s): return [float(x) for x in re.findall(r'\d+(?:\.\d+)?(?:e[+-]?\d+)?',s.replace(',',''))]
T={}
def tmpl(start):
    def deco(f): T[start]=f; return f
    return deco
@tmpl(60)
def _(q,n): return n[1]*Ms*c**2 if False else n[0]*Ms*c**2
@tmpl(170)
def _(q,n): return 2*G*n[0]*Ms/c**2
@tmpl(180)
def _(q,n): return 2*G*n[0]*Ms/c**2
@tmpl(850)
def _(q,n): return 2*G*n[0]*Ms/c**2
@tmpl(220)
def _(q,n): return mu0*n[1]/(2*n[0]/100)
@tmpl(230)
def _(q,n): a,b,I=n[0],n[1],n[2]; return 2*mu0*I*math.sqrt(a*a+b*b)/(math.pi*a*b)
@tmpl(240)
def _(q,n): a,I=n[0],n[1]; return 2*math.sqrt(2)*mu0*I/(math.pi*a)
@tmpl(270)
def _(q,n): return mu0*n[0]*n[1]
@tmpl(290)
def _(q,n): N,R,I=n[0],n[1]/100,n[2]; return mu0*N*I/(2*R)
@tmpl(350)
def _(q,n): R,N,I=n[0]/100,n[1],n[2]; return mu0*N*I/(2*R)
@tmpl(330)
def _(q,n): R,I,x=n[0]/100,n[1],n[2]/100; return mu0*I*R*R/(2*(R*R+x*x)**1.5)
@tmpl(340)
def _(q,n): L,I,dd=n[0],n[1],n[2]/100; return mu0*I/(2*math.pi*dd)
@tmpl(210)
def _(q,n): R,I,r=n[0]/100,n[1],n[2]/100; return mu0*I/(2*math.pi*r)
@tmpl(260)
def _(q,n): a,b,I,r=n[0]/1000,n[1]/1000,n[2],n[3]/1000; return mu0*I/(2*math.pi*r) if r<b else 0
@tmpl(360)
def _(q,n): L,I,dd=n[0]/100,n[1],n[2]/100; s=(L/2)/math.hypot(L/2,dd); return mu0*I/(4*math.pi*dd)*2*s
@tmpl(670)
def _(q,n): return n[0]/18.015*40.7e3
@tmpl(690)
def _(q,n):
    P1,V,T_,P2=map(float,re.findall(r'pressure of ([\d.]+) Pa, volume of ([\d.]+) m\^3, and temperature of ([\d.]+) K.*?decreased to ([\d.]+) Pa',q,re.S)[0])
    return P1*V*math.log(P1/P2)
@tmpl(700)
def _(q,n): return 1-n[1]/n[0]
@tmpl(710)
def _(q,n): return n[0]/n[1]
@tmpl(750)
def _(q,n): Th,Tc,eta,Qc=n[0],n[1],n[2]/100,n[3]; return Qc/(1-eta)
@tmpl(790)
def _(q,n): m,T1,T2,cc=n[0],n[1],n[2],n[3]; return m*cc*(T2-T1)
@tmpl(810)
def _(q,n): return n[3]/n[2]
@tmpl(820)
def _(q,n): m,Q,T1,T2=n[0]/1000,n[1],n[2],n[3]; return Q/(m*(T2-T1))
@tmpl(830)
def _(q,n): Q,m,T1,T2=n[0],n[1],n[2],n[3]; return Q/(m*(T2-T1))
@tmpl(840)
def _(q,n): return n[0]*n[2]
@tmpl(740)
def _(q,n): P1,T1,P2,T2=n; return (T1-T2)/(P1-P2)
starts=sorted(T)
res=[]
for s in starts:
    for i in range(s,s+10):
        q=d[i]['question']; stem=q.split('Please note')[0].split('Additionally')[0]
        n=nums(stem)
        try: v=T[s](q,n)
        except Exception as e: res.append((s,i,'ERR',str(e)));continue
        o=opts(q); key=d[i]['answer'][0]
        if not o: res.append((s,i,'NOOPT'));continue
        best=min(o,key=lambda k:abs(math.log(abs(o[k])/abs(v))) if o[k] and v else 9e9)
        rel=abs(o[key]/v-1) if v else None
        res.append((s,i,key,best,round(v,6) if abs(v)>1e-3 else v,o[key], None if rel is None else round(rel,3)))
from collections import defaultdict
bys=defaultdict(list)
for r in res: bys[r[0]].append(r)
for s in starts:
    rs=bys[s]; ok=sum(1 for r in rs if len(r)>4 and r[2]==r[3])
    print(s,'ok',ok,'/',len(rs))
    for r in rs:
        if not(len(r)>4 and r[2]==r[3]): print('   ',r)
print('=== unit-aware ===')
for s in starts:
    bad=[]
    for r in bys[s]:
        if len(r)<5: bad.append(r); continue
        _,i,key,best,v,ok_,rel=r
        q=d[i]['question']; o=opts(q); v=T[s](q,nums(q.split('Please note')[0].split('Additionally')[0]))
        def fit(x):
            if not x or not v: return 9
            L=math.log10(abs(x/v)); return abs(L-round(L))
        if fit(o[key])>0.01: bad.append((i,key,{k:o[k] for k in o},v,[k for k in o if fit(o[k])<0.01]))
    print(s,'flag',len(bad))
    for b in bad: print('   ',b)
