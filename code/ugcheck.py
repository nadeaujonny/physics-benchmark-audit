"""Consistency checks for UGPhysics answer keys (English split).

Two automated checks, both meant only to produce candidates for hand review:

A. key_vs_solution: every number in a numeric-answer key ("NV" parts of `answers`) should appear
   in the worked `solution` (within 1%). Flags keys whose value never appears, and keys whose value
   appears only with the opposite sign.
B. arithmetic: inside the solution, find "numeric expression = number" steps (no letters left once
   units are stripped), evaluate the left side and compare with the right side (2% tolerance).

Nothing here decides that a key is wrong; every flag is checked by hand.
"""
import re
import math

from sympy.parsing.latex import parse_latex

UNIT_CMDS = re.compile(r"\\(?:mathrm|text|textrm|operatorname|mathit|rm)\s*\{[^{}]*\}")
NUM = re.compile(r"[-−]?\d+(?:\.\d+)?(?:\s*(?:\\times|\\cdot|×)\s*10\s*\^\s*\{?\s*[-−]?\d+\s*\}?)?")


def boxed_parts(ans):
    """Return the contents of each \\boxed{...} in an answers string (brace-matched)."""
    out, i = [], 0
    while True:
        j = ans.find("\\boxed{", i)
        if j < 0:
            return out
        k = j + 7; depth = 1
        while k < len(ans) and depth:
            depth += {"{": 1, "}": -1}.get(ans[k], 0); k += 1
        out.append(ans[j + 7:k - 1]); i = k


def to_float(s):
    """Parse one numeric answer written in LaTeX; return None if it is not a plain number."""
    t = UNIT_CMDS.sub("", s)
    t = t.replace("\\approx", "").replace("\\,", "").replace("\\;", "").replace("\\!", "")
    t = t.replace("−", "-").replace("\\left", "").replace("\\right", "").replace("~", "")
    t = t.replace("{,}", "").strip().rstrip(".")
    if not t or re.search(r"[a-zA-Z]", re.sub(r"\\(times|cdot|frac|sqrt|pi|dfrac)", "", t)):
        return None
    try:
        v = float(parse_latex(t).evalf())
        return v if math.isfinite(v) else None
    except Exception:
        return None


def numbers_in(text):
    vals = []
    for m in NUM.finditer(text.replace("−", "-")):
        s = m.group(0)
        mm = re.match(r"([-]?\d+(?:\.\d+)?)\s*(?:\\times|\\cdot|×)\s*10\s*\^\s*\{?\s*([-]?\d+)\s*\}?", s)
        try:
            vals.append(float(mm.group(1)) * 10 ** int(mm.group(2)) if mm else float(s))
        except ValueError:
            pass
    return vals


def close(a, b, rel):
    return abs(a - b) <= rel * max(abs(a), abs(b), 1e-300)


def key_vs_solution(rec):
    flags = []
    types = [t.strip() for t in str(rec["answer_type"]).split(",")]
    parts = boxed_parts(rec["answers"])
    sol_nums = numbers_in(rec["solution"])
    for t, p in zip(types, parts):
        if t != "NV":
            continue
        v = to_float(p)
        if v is None or v == 0:
            continue
        same = any(close(v, s, 0.01) for s in sol_nums)
        opposite = any(close(-v, s, 0.01) for s in sol_nums)
        if not same and opposite:
            flags.append(("sign_differs_from_solution", p))
        elif not same:
            flags.append(("key_value_not_in_solution", p))
    return flags


EQ_STEP = re.compile(r"([^=\n$]{3,200})=\s*([-−]?\d+(?:\.\d+)?(?:\s*\\times\s*10\^\{?[-−]?\d+\}?)?)")


def arithmetic(rec):
    flags = []
    sol = rec["solution"].replace("\\[", "\n").replace("\\]", "\n").replace("$$", "\n")
    for m in EQ_STEP.finditer(sol):
        lhs = m.group(1).split("=")[-1]
        lhs = lhs.split("\\approx")[-1]
        lhs_clean = UNIT_CMDS.sub("", lhs).replace("\\,", "").replace("\\left", "").replace("\\right", "").strip()
        if not re.search(r"\d", lhs_clean) or not re.search(r"\\frac|\\times|\*|/|\^|\+|-|\\sqrt|\\cdot", lhs_clean):
            continue
        if re.search(r"[a-zA-Z]", re.sub(r"\\(times|cdot|frac|dfrac|sqrt|pi|left|right)", "", lhs_clean)):
            continue
        try:
            a = float(parse_latex(lhs_clean).evalf())
        except Exception:
            continue
        b = numbers_in(m.group(2))
        if not b or not math.isfinite(a):
            continue
        if not close(a, b[0], 0.02):
            flags.append(("arithmetic", f"{lhs_clean.strip()} = {m.group(2).strip()} (evaluates to {a:.6g})"))
    return flags
