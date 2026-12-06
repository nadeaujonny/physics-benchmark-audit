# MathOdyssey (Fang et al. 2024)

Source: github.com/protagolabs/odyssey-math, `final-odyssey-math-with-levels.jsonl` (387 problems: 148 high-school competition, 138 high-school math, 101 college math). Each problem has a question, an answer and a worked reasoning. The repo also ships model outputs (`jsonl/clean/*-solution-clean.jsonl`) for o1-preview, DeepSeek-V3, two GPT-4 Turbo versions and Llama-3-70B.

## What we ran
1. Flagged every problem where no model's answer matched the key after light normalization, or where o1-preview and DeepSeek-V3 both disagreed with it: 228 of 387. Most flags are format differences (a letter vs the option's text, `\frac` vs `/`, rounding).
2. Read every flagged problem by hand. Where the key was not obviously right, recomputed it: brute force or exact enumeration for the counting and number-theory problems (2, 3, 10, 18, 19, 21, 27, 28, 35, 37, 38, 41, 42, 48, 51, 68, 72, 108, 112, 114–117, 128, 138, 139, 142, 147, 148), numerical optimization or simulation for the geometry, inequality and probability problems (59, 66, 67, 75, 88, 97, 100, 103, 106, 121, 141, 357, 361, 364), and sympy/scipy for the calculus, linear-algebra and statistics problems. A handful of well-known competition results were accepted from the source (7, 25, 36, 73, 107, 113, 118, 119, 120, 125, 126, 129, 135, 136, 137).
3. `code/odyssey_check.py` reproduces the checks behind every entry below.

Problems where the models agree with the key were not re-solved.

## Results
- **12 wrong keys** (`confirmed_key_errors.csv`): 2 competition, 7 high-school math, 3 college. In 6 the dataset's own reasoning contains the slip (48 reports the modulus instead of the remainder; 108 misses the 5-10-9-13 case; 183 reverses "three times as many"; 287 integrates 1/x² for 1/x³; 361 puts the continuity correction at the wrong end; 364 adds a stray 1). Two compound-interest problems (213, 214) ask for continuous compounding but are keyed with annual compounding.
- **15 other issues** (`other_issues.csv`): garbled statements where carets or symbols were lost in conversion (2, 28, 34, 56, 72, 88, 89, 122), a key whose x₀ leaves the line missing the hyperbola entirely (59), a missing graph (197), multiple-choice items with no correct option as printed (208, 245), an ambiguous region (284) and two minor typos.
- In the garbled items the key is right for the intended problem, but a model that solves the problem as written cannot match it: for example Problem_34 as written has answer 0, not 1991, and Problem_28 as written has no solutions.

Reported as [odyssey-math #6](https://github.com/protagolabs/odyssey-math/issues/6) on 2026-12-05.
