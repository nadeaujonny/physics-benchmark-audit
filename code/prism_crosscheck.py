"""PRISM-Physics checks: line-by-line arithmetic, and answer comparison with UGPhysics and PHYSICS.

Usage: python prism_crosscheck.py PRISM_DIR UGPHYSICS_DIR PHYSICS_TEST_JSONL OUT_DIR
  PRISM_DIR: the seven *_cleaned_dag.json files from huggingface.co/datasets/open-prism/PRISM-Physics
  UGPHYSICS_DIR: the English *.jsonl files; PHYSICS_TEST_JSONL: data/test.jsonl (English half is used)
Writes arithmetic_flags.csv and cross_benchmark_pairs.csv. Pairs whose numeric answers disagree
are leads only: most are different sub-parts of a problem or different units. Every one was read by hand.
"""
import csv
import glob
import json
import math
import os
import re
import sys

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sympy.parsing.latex import parse_latex

OPS = r"\\frac|\\times|\\cdot|\\sqrt|\^|\*"


def numval(rhs):
    """Value of a right-hand side that is a pure numeric expression (units stripped), else None."""
    t = re.sub(r"\\unit\{[^}]*\}", "", rhs)
    t = re.sub(r"\\(mathrm|text)\{[^}]*\}", "", t)
    t = t.replace("\\,", "").replace("\\left", "").replace("\\right", "").strip().rstrip(".,")
    if not re.search(r"\d", t):
        return None
    if re.search(r"[a-zA-Z]", re.sub(r"\\(times|cdot|frac|dfrac|sqrt|pi|ln|log|sin|cos|tan|exp|circ)", "", t)):
        return None
    try:
        v = float(parse_latex(t.replace("^{\\circ}", "*pi/180").replace("^\\circ", "*pi/180")).evalf())
        return v if math.isfinite(v) else None
    except Exception:
        return None


def off(a, b):
    """True if a and b differ by more than 2% and not by a power of ten."""
    if not a or not b or abs(a - b) / max(abs(a), abs(b)) <= 0.02:
        return False
    r = abs(a / b)
    return abs(math.log10(r) - round(math.log10(r))) > 0.01


def arithmetic(sol):
    """Compare 'X = expr = number' within a line, and 'X = expr' followed by 'X = number' on the next line."""
    out, prev = [], None
    for f in re.findall(r"\$\$(.*?)\$\$", sol, flags=re.S):
        parts = re.split(r"(?<![<>!])=(?!=)", f.replace("\\approx", "="))
        if len(parts) < 2:
            prev = None
            continue
        lhs = parts[0].strip()
        nums = [(p, v) for p in parts[1:] for v in [numval(p)] if v is not None]
        for (p1, v1), (_, v2) in zip(nums, nums[1:]):
            if re.search(OPS, p1) and off(v1, v2):
                out.append(f.strip()[:200])
        if prev and prev[0] == lhs and nums and re.search(OPS, prev[1]) and not re.search(OPS, nums[-1][0]) and off(prev[2], nums[-1][1]):
            out.append(prev[1][:120] + " => " + nums[-1][0][:50])
        prev = (lhs, nums[-1][0], nums[-1][1]) if nums else None
    return out


def numvals(s):
    s = re.sub(r"\\unit\{[^}]*\}", " ", str(s)).replace("{,}", "").replace("\\,", "").replace("\\!", "")
    out = []
    for m in re.finditer(r"(-?\d+(?:\.\d+)?)\s*(?:\\times|×|\\cdot)\s*10\s*\^\s*\{?\s*(-?\d+)\s*\}?|(?<![\^_\d.])(?<!\^\{)(?<!_\{)(-?\d+(?:\.\d+)?)", s):
        if m.group(1):
            out.append(float(m.group(1)) * 10 ** int(m.group(2)))
        elif s[m.end():m.end() + 1] != "^":
            out.append(float(m.group(3)))
    return [v for v in out if v]


def textnums(s):
    s = re.sub(r"\\unit\{[^}]*\}", " ", str(s)).replace("{,}", "").replace("\\,", "")
    out = set()
    for m in re.finditer(r"(?<![a-zA-Z_^])(\d+(?:\.\d+)?)(?:\s*\\times\s*10\^\{?(-?\d+)\}?)?", s):
        v = float(m.group(1)) * (10 ** int(m.group(2)) if m.group(2) else 1)
        if v not in (0, 1, 2, 3, 4, 10, 100):
            out.add(round(v, 6))
    return out


def norm(s):
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9. ]", " ", re.sub(r"\\[a-zA-Z]+", " ", str(s).lower())))


def main(prism_dir, ug_dir, phys_path, out):
    os.makedirs(out, exist_ok=True)
    rows = []
    for f in sorted(glob.glob(os.path.join(prism_dir, "*_cleaned_dag.json"))):
        stem = os.path.basename(f)[:-5]
        for x in json.load(open(f, encoding="utf-8")):
            sq = x.get("subquestions") or []
            rows.append(dict(key=f"{stem}:{x['id']}", context=x.get("context", ""), sq=sq,
                             text=x.get("context", "") + " " + " ".join(s.get("subproblem", "") for s in sq),
                             finals=[g["formula"] for g in (x.get("grading_standard") or []) if g.get("is_final_answer")]))
    with open(os.path.join(out, "arithmetic_flags.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(["prism_id", "subquestion", "detail"])
        for r in rows:
            for s in r["sq"]:
                for d in arithmetic(s.get("solution", "")):
                    w.writerow([r["key"], s.get("letter"), d])

    phys = [r for r in (json.loads(l) for l in open(phys_path, encoding="utf-8")) if r["language"] == "en"]
    ug = [json.loads(l) for f in sorted(glob.glob(os.path.join(ug_dir, "*.jsonl"))) for l in open(f, encoding="utf-8")]
    A = [norm(r["text"]) for r in rows]; A2 = [norm(r["context"]) for r in rows]
    B = [norm(r["question"]) for r in phys]; C = [norm(r["problem"]) for r in ug]
    vec = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True, stop_words="english").fit(A + B + C)
    XA, XA2, XB, XC = (vec.transform(v) for v in (A, A2, B, C))
    sims = {"PHYS": np.maximum(cosine_similarity(XA, XB), cosine_similarity(XA2, XB)),
            "UG": np.maximum(cosine_similarity(XA, XC), cosine_similarity(XA2, XC))}
    NP = [textnums(r["text"]) for r in rows]
    other = {"PHYS": [(r["id"], textnums(r["question"]), str(r["answer"])) for r in phys],
             "UG": [(r["index"], textnums(r["problem"]), r["answers"]) for r in ug]}
    with open(os.path.join(out, "cross_benchmark_pairs.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["other_set", "other_id", "prism_id", "text_similarity", "shared_numbers", "numeric_answers_agree", "prism_values", "other_values"])
        for name, S in sims.items():
            for i, j in zip(*np.where(S >= 0.18)):
                oid, onums, okey = other[name][j]
                sh = sum(1 for x in NP[i] if any(abs(x - y) <= 1e-9 + 1e-6 * abs(x) for y in onums))
                if sh < 2 and S[i, j] < 0.35:
                    continue
                pv = [v for f in rows[i]["finals"] for v in numvals(f)]; ov = numvals(okey)
                if not pv or not ov:
                    continue
                agree = any(abs(x - y) <= 0.03 * max(abs(x), abs(y)) for x in pv for y in ov)
                w.writerow([name, oid, rows[i]["key"], f"{S[i, j]:.2f}", sh, agree,
                            ";".join(f"{v:.4g}" for v in pv[:6]), ";".join(f"{v:.4g}" for v in ov[:6])])
    print(f"{len(rows)} PRISM problems written to {out}")


if __name__ == "__main__":
    main(*sys.argv[1:5])
