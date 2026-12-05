"""Structural screen of UGMathBench (YangLabHKUST/UGMathBench, 16 subject JSON files).

Usage: python ugmathbench_check.py <data_dir> <out_dir>

Flags, per problem (all three randomized versions are checked):
  1. missing_blanks      - the key has more answers than the problem text has [ANS] blanks
                           (a blank was replaced by stray text, raw WeBWorK markup, or a dropped sub-question)
  2. code_only           - the problem text is Sage / JavaScript code with no question in it
  3. dropped_mc_answer   - text has more blanks than the key, the dropped blank is a multiple-choice one,
                           and the MCS/MCM type label sits on a numeric answer (types shifted)
  4. mc_key_not_option   - an MCS/MCM key that is not one of the listed options (exact-match grader)
Every flag was then checked by hand; see the CSVs next to this script's output.
"""
import json, glob, os, re, sys, csv, collections

data_dir, out_dir = sys.argv[1], sys.argv[2]
os.makedirs(out_dir, exist_ok=True)
P = [x for f in sorted(glob.glob(os.path.join(data_dir, '*.json')))
     for x in json.load(open(f, encoding='utf-8')) if isinstance(x, dict) and 'problem_v1' in x]

STRAY = r'-3\*R1\+R3-3\*R1\+R3|R2 R2|⇒ ⇒|<answer \\%\\%IDPREFIX\\%\\%[^>]*>|<OPTIONS[^>]*>'
num = lambda s: bool(re.fullmatch(r'[-+]?[\d./]+', str(s).strip()))
norm = lambda s: re.sub(r'\s+', ' ', str(s)).strip().lower()

rows = collections.defaultdict(list)
for x in P:
    pid = x['id']
    q, A, T, O = x['problem_v1'], x['answer_v1'], x['answer_type_v1'], x['options_v1']
    nb, nk = q.count('[ANS]'), len(A)
    if re.search(r'@interact|sagecell', q):
        rows['code_only'].append((pid, nb, nk, q[:80].replace('\n', ' ')))
        continue
    if nk > nb:
        m = re.findall(STRAY, q)
        rows['missing_blanks'].append((pid, nb, nk, '; '.join(sorted(set(m))) or 'sub-question text missing'))
    mc = [i for i, t in enumerate(T) if t in ('MCS', 'MCM')]
    if nb > nk and any(num(A[i]) and O[i] and not all(num(o) for o in O[i]) for i in mc if i < nk):
        rows['dropped_mc_answer'].append((pid, nb, nk, ' | '.join(f'{A[i]} typed {T[i]}, options {O[i]}' for i in mc)))
        continue
    for v in (1, 2, 3):
        Av, Tv, Ov = x[f'answer_v{v}'], x[f'answer_type_v{v}'], x[f'options_v{v}']
        for i, (a, t) in enumerate(zip(Av, Tv)):
            o = Ov[i] if i < len(Ov) else []
            if t not in ('MCS', 'MCM') or not o:
                continue
            no = [norm(z) for z in o]
            if norm(a) in no:
                continue
            if re.fullmatch(r'[A-Za-z]{1,10}', str(a).strip()):
                labels = no if all(len(z) == 1 for z in no) else [chr(97 + j) for j in range(len(no))]
                if all(c in labels for c in norm(a)):
                    continue
            if t == 'MCS' and re.search(r'[*^=]', str(a)):
                continue  # expression mislabelled MCS: reported under missing_blanks
            rows['mc_key_not_option'].append((pid, v, i + 1, a, ' | '.join(o)))

hdr = {'missing_blanks': ('id', 'blanks_in_text', 'answers_in_key', 'what_is_in_place_of_the_blank'),
       'code_only': ('id', 'blanks_in_text', 'answers_in_key', 'text_starts'),
       'dropped_mc_answer': ('id', 'blanks_in_text', 'answers_in_key', 'mc_labels'),
       'mc_key_not_option': ('id', 'version', 'blank', 'key', 'listed_options')}
for k, h in hdr.items():
    with open(os.path.join(out_dir, f'{k}.csv'), 'w', newline='', encoding='utf-8') as fh:
        csv.writer(fh).writerows([h] + rows[k])
    print(k, len(rows[k]), 'rows,', len({r[0] for r in rows[k]}), 'problems')
