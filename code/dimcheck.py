"""Units (dimension) screen for symbolic answer keys in the PHYSICS benchmark test set.

Usage: python dimcheck.py physics_test.jsonl
Pass 1: each Expression/Equation key is parsed with sympy's LaTeX parser; every symbol gets a short
list of plausible dimensions (SI and Gaussian); the key is flagged if no assignment makes all sums,
exponents and function arguments consistent.
Pass 2: for single-answer keys, the quantity asked for (keyword in the last sentences of the question)
must be among the key's possible dimensions.
Flags are leads only: arbitrary constants, natural units and logs of dimensional quantities give many
false alarms. Every flag was checked by hand (2026-12-04: 87 + 28 flags -> 3 key errors: 1556, 1650, 2905).
"""
import json, re, sys, itertools, warnings
from fractions import Fraction as Fr
import sympy as sp
from sympy.parsing.latex import parse_latex
from sympy.core.function import AppliedUndef
warnings.filterwarnings('ignore')

def D(M=0, L=0, T=0, I=0, K=0): return tuple(Fr(x) for x in (M, L, T, I, K))
Z = D()
dims = dict(len_=D(L=1), mass=D(M=1), time=D(T=1), vel=D(L=1, T=-1), acc=D(L=1, T=-2), freq=D(T=-1),
    en=D(1, 2, -2), force=D(1, 1, -2), pow_=D(1, 2, -3), mom=D(1, 1, -1), pres=D(1, -1, -2),
    chg=D(T=1, I=1), cur=D(I=1), volt=D(1, 2, -3, -1), Ef=D(1, 1, -3, -1), Bf=D(1, 0, -2, -1),
    eps0=D(-1, -3, 4, 2), mu0=D(1, 1, -2, -2), hbar=D(1, 2, -1), temp=D(K=1), kB=D(1, 2, -2, 0, -1),
    G=D(-1, 3, -2), res=D(1, 2, -3, -2), cap=D(-1, -2, 4, 2), ind=D(1, 2, -2, -2), dens=D(1, -3),
    rhoq=D(L=-3, T=1, I=1), sigq=D(L=-2, T=1, I=1), lamq=D(L=-1, T=1, I=1), vol=D(L=3), area=D(L=2),
    MoI=D(1, 2), wnum=D(L=-1), ndens=D(L=-3), spring=D(1, 0, -2), magmom=D(L=2, I=1), jcur=D(L=-2, I=1),
    cond=D(-1, -3, 3, 2), visc=D(1, -1, -1), Hf=D(L=-1, I=1), Apot=D(1, 1, -2, -1),
    gq=D(Fr(1, 2), Fr(3, 2), -1), gE=D(Fr(1, 2), Fr(-1, 2), -1), kC=D(1, 3, -4, -2), inten=D(1, 0, -3),
    resist=D(1, 3, -3, -2), stef=D(1, 0, -3, 0, -4), diff=D(L=2, T=-1), invE=D(-1, -2, 2), dl=Z)
c = lambda *ks: [dims[k] for k in ks]
special = {'varepsilon_{0}': c('eps0'), 'epsilon_{0}': c('eps0'), 'mu_{0}': c('mu0'), 'mu_{B}': c('magmom'),
    'k_{B}': c('kB'), 'm_{e}': c('mass'), 'm_{p}': c('mass'), 'hbar': c('hbar'), 'e_{r}': c('dl'),
    'e_{theta}': c('dl'), 'e_{varphi}': c('dl'), 'i': c('dl'), 'pi': c('dl'),
    'C_{V}': c('kB'), 'C_{p}': c('kB'), 'c_{V}': c('kB'), 'c_{p}': c('kB')}
base = {'m': c('mass', 'dl'), 'M': c('mass', 'dl'), 'c': c('vel', 'dl', 'kB'), 'k': c('kB', 'wnum', 'spring', 'dl', 'kC'),
    'a': c('len_', 'acc', 'dl'), 'e': c('chg', 'gq', 'dl'), 'T': c('temp', 'time', 'en', 'force'),
    'V': c('volt', 'vol', 'vel', 'en'), 'R': c('len_', 'res', 'kB', 'wnum'), 'r': c('len_'), 'n': c('dl', 'ndens'),
    'b': c('len_', 'dl'), 't': c('time'), 'g': c('acc', 'dl'), 'A': c('area', 'len_', 'dl', 'Apot'),
    'h': c('hbar', 'len_'), 'omega': c('freq', 'dl'), 'l': c('len_', 'dl'), 'L': c('len_', 'dl', 'ind', 'hbar'),
    'C': c('cap', 'dl', 'kB'), 'x': c('len_'), 'y': c('len_'), 'z': c('len_'), 's': c('len_', 'dl'), 'd': c('len_'),
    'D': c('len_', 'diff', 'sigq'), 'J': c('hbar', 'jcur', 'dl', 'MoI'), 'B': c('Bf', 'gE', 'dl'),
    'mu': c('dl', 'mass', 'mu0', 'magmom', 'en'), 'lambda': c('len_', 'dl', 'lamq', 'freq'), 'alpha': c('dl'),
    'beta': c('dl', 'invE', 'vel'), 'gamma': c('dl'), 'theta': c('dl'), 'varphi': c('dl'), 'phi': c('dl', 'volt'),
    'psi': c('dl'), 'v': c('vel'), 'u': c('vel', 'pres'), 'K': c('en', 'dl', 'spring', 'pres'), 'N': c('dl'),
    'H': c('len_', 'Hf', 'en'), 'E': c('en', 'Ef', 'gE', 'pres'), 'Q': c('chg', 'gq', 'en'), 'q': c('chg', 'gq', 'len_'),
    'f': c('freq', 'len_', 'force', 'dl'), 'p': c('mom', 'pres', 'dl'), 'I': c('cur', 'MoI', 'inten', 'dl'),
    'sigma': c('sigq', 'cond', 'area', 'pres', 'dl', 'stef'), 'rho': c('dens', 'rhoq', 'len_', 'resist'),
    'F': c('force', 'dl'), 'G': c('G', 'pres'), 'W': c('en'), 'U': c('en', 'volt'), 'S': c('area', 'kB', 'hbar', 'dl'),
    'P': c('pow_', 'pres', 'mom', 'dl', 'sigq'), 'nu': c('freq', 'dl'), 'Omega': c('freq', 'dl'), 'tau': c('time'),
    'w': c('len_', 'pres', 'freq'), 'j': c('jcur', 'dl'), 'varepsilon': c('dl', 'en', 'eps0'),
    'epsilon': c('dl', 'en', 'eps0'), 'eta': c('dl', 'visc'), 'kappa': c('dl', 'cond'), 'delta': c('dl', 'len_'),
    'chi': c('dl'), 'Phi': c('volt', 'dl'), 'xi': c('dl', 'len_'), 'zeta': c('dl')}
bad = {'circ', 'prime', 'propto', 'pm', 'bar', 'dot', 'Big', 'big', 'mathfrak', 'mathring', 'AA', 'Delta', 'o',
       'operatorname', 'hat', 'tilde', 'cdot', 'times', 'mp', 'quad', 'infty'}

def cands(name):
    b = re.sub(r'_.*$', '', name)
    if b == 'p' and re.search(r'_\{?(x|y|z|r|theta|varphi|phi|psi)', name): return c('mom', 'hbar')
    if name in special: return special[name]
    return base.get(b)

class Bad(Exception): pass
add = lambda a, b: tuple(x + y for x, y in zip(a, b))
mul = lambda a, k: tuple(x * k for x in a)

def dimof(e, asg):
    if e.is_Number or e in (sp.pi, sp.E, sp.I): return Z
    if e.is_Symbol: return asg[e]
    if e.is_Add:
        ds = [dimof(a, asg) for a in e.args]
        if any(d != ds[0] for d in ds): raise Bad
        return ds[0]
    if e.is_Mul:
        d = Z
        for a in e.args: d = add(d, dimof(a, asg))
        return d
    if e.is_Pow:
        bd = dimof(e.base, asg)
        if e.exp.is_Number: return mul(bd, Fr(str(sp.Rational(e.exp))))
        if dimof(e.exp, asg) != Z or bd != Z: raise Bad
        return Z
    if isinstance(e, sp.Function):
        for a in e.args:
            if dimof(a, asg) != Z: raise Bad
        return Z
    raise Bad

def possible(e, limit=300000):
    syms = sorted(e.free_symbols, key=str); cl = []
    for s in syms:
        if str(s) in bad: return None
        cs = cands(str(s))
        if cs is None: return None
        cl.append(list(dict.fromkeys(cs)))
    n = 1
    for x in cl: n *= len(x)
    if n > limit: return None
    out = set()
    for combo in itertools.product(*cl):
        try: out.add(dimof(e, dict(zip(syms, combo))))
        except Bad: pass
        except Exception: return None
    return out

def clean(s):
    s = re.sub(r'^\\boxed\{(.*)\}$', r'\1', s.strip(), flags=re.S)
    for t in ('\\left', '\\right', '\\,', '\\!', '\\mathrm', '\\text', '\\boldsymbol', '\\mathbf', '\\vec', '\\displaystyle'):
        s = s.replace(t, ' ' if t == '\\,' else '')
    return s.split('=')[-1] if '=' in s else s

def unfunc(e):  # the parser reads "eps0(R^2+x^2)" as a function call
    return e.replace(lambda x: isinstance(x, AppliedUndef), lambda x: sp.Symbol(x.func.__name__) * sp.Mul(*x.args))

kw = [(r'magnetic (induction|field|flux density)', ['Bf', 'gE']), (r'electric field|field (strength|intensity)', ['Ef', 'gE']),
      (r'\benergy\b|\bwork\b|\bheat\b(?! capacity)', ['en']), (r'\bforce\b', ['force']), (r'velocity|speed', ['vel']),
      (r'acceleration', ['acc']), (r'\bperiod\b|\btime\b', ['time']), (r'frequency', ['freq']), (r'\bpower\b', ['pow_']),
      (r'pressure', ['pres']), (r'capacitance', ['cap']), (r'resistance', ['res']), (r'inductance', ['ind']),
      (r'\bcurrent\b(?! density)', ['cur']), (r'momentum', ['mom']), (r'moment of inertia', ['MoI']),
      (r'wavelength|distance|radius|height|\blength\b|amplitude|displacement', ['len_']), (r'temperature', ['temp']),
      (r'torque', ['en']), (r'entropy|heat capacity', ['kB']), (r'\bpotential\b', ['volt', 'en', 'gE'])]

def expected(q):
    sents = re.split(r'(?<=[.?])\s', re.sub(r'\s+', ' ', q)); last = ' '.join(sents[-2:]).lower()
    m = re.search(r'(find|calculate|determine|what is|obtain|derive|compute|express)(.*)', last)
    if not m: return None
    hits = sorted((mm.start(), ds) for pat, ds in kw for mm in [re.search(pat, m.group(2)[:120])] if mm)
    return hits[0][1] if hits else None

if __name__ == '__main__':
    rows = [json.loads(l) for l in open(sys.argv[1], encoding='utf-8')]
    for r in (x for x in rows if x['language'] == 'en'):
        flat = [a for part in r['answer'] for a in part]
        for j, a in enumerate(flat):
            if j >= len(r['answer_type']) or r['answer_type'][j] not in ('Expression', 'Equation'): continue
            try: e = unfunc(parse_latex(clean(a)))
            except Exception: continue
            if not e.free_symbols: continue
            ps = possible(e)
            if ps is None: continue
            if not ps: print('INHOMOGENEOUS', r['id'], j, a[:120]); continue
            if len(flat) == 1:
                ex = expected(r['question'])
                if ex and not any(dims[k] in ps for k in ex): print('UNITS-MISMATCH', r['id'], ex, a[:120])
