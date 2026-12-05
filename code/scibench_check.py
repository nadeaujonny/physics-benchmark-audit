"""SciBench answer-key screens: answer_latex vs answer_number, float() parse, stat probability range.
Usage: python scibench_check.py /path/to/scibench/dataset/original"""
import json, re, sys
from sympy.parsing.latex import parse_latex
B = sys.argv[1].rstrip('/') + '/'
SETS = ['fund','class','thermo','quan','matter','chemmc','atkins','stat','calculus','diff']
def val(s):
    s = str(s).strip().strip('$').strip().replace('−','-')
    s = re.sub(r'\\mathrm\{[^}]*\}', '', s).replace('\\times','*').replace('\\cdot','*')
    try: return float(s)
    except ValueError: pass
    try: return float(parse_latex(s).evalf())
    except Exception: return None
for f in SETS:
    for x in json.load(open(B + f + '.json')):
        pid = x['problemid'].strip()
        try: b = float(str(x['answer_number']))
        except ValueError:
            print('UNPARSEABLE', f, pid, repr(x['answer_number'])); continue
        a = val(x['answer_latex'])
        if a is not None and abs(a-b) > 0.02*max(abs(a), abs(b), 1e-30):
            print('LATEX_VS_NUMBER', f, pid, x['answer_latex'].strip(), b)
        if f == 'stat' and 'probab' in x['problem_text'].lower() and not 0 <= b <= 1:
            print('STAT_RANGE', f, pid, b)
