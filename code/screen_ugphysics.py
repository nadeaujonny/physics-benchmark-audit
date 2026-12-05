"""Screen the UGPhysics English split for answer-key candidates and reused solutions.

Usage: python screen_ugphysics.py DIR_WITH_en_jsonl_FILES OUT_DIR
Writes:
  flags_key_vs_solution.csv   Check A/C: numeric key value never appears in its own solution
  flags_arithmetic.csv        Check B: "numeric expression = number" steps that don't evaluate
  reused_solutions.csv        Check D: problems sharing identical solution text (groups of 2+)
Every flag is a lead for hand review, not a verdict.
"""
import csv
import glob
import json
import os
import re
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ugcheck import arithmetic, key_vs_solution  # noqa: E402


def main(src, out):
    os.makedirs(out, exist_ok=True)
    recs = [json.loads(l) for f in sorted(glob.glob(os.path.join(src, "*.jsonl"))) for l in open(f, encoding="utf-8")]
    a_rows, b_rows = [], []
    for r in recs:
        for kind, msg in key_vs_solution(r):
            a_rows.append([r["index"], r["subject"], kind, msg])
        for kind, msg in arithmetic(r):
            b_rows.append([r["index"], r["subject"], kind, msg])
    groups = defaultdict(list)
    for r in recs:
        s = re.sub(r"\s+", " ", r["solution"]).strip()
        if len(s) > 20:
            groups[s].append(r)
    d_rows = [[r["index"], r["subject"], len(g), s[:100]] for s, g in groups.items() if len(g) > 1 for r in g]
    for name, header, rows in (
        ("flags_key_vs_solution.csv", ["index", "subject", "kind", "detail"], a_rows),
        ("flags_arithmetic.csv", ["index", "subject", "kind", "detail"], b_rows),
        ("reused_solutions.csv", ["index", "subject", "group_size", "shared_solution_start"], d_rows),
    ):
        with open(os.path.join(out, name), "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f); w.writerow(header); w.writerows(rows)
    print(f"{len(recs)} problems; {len(a_rows)} key-vs-solution flags; {len(b_rows)} arithmetic flags; "
          f"{len(d_rows)} problems in shared-solution groups")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
