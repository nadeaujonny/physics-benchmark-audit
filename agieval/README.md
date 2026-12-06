# AGIEval (Zhong et al., NAACL 2024 Findings) — AQuA-RAT subset

Source: github.com/ruixiangcui/AGIEval, `data/v1_1/aqua-rat.jsonl` (254 multiple-choice math word problems, taken from DeepMind's AQuA-RAT test set). Each item has a label and a worked rationale.

## What we ran
1. Label vs the letter named in the item's own rationale, for aqua-rat, sat-math and the SAT/LSAT/LogiQA sets: no mismatches (the two SAT-English flags were parser false positives).
2. A seeded random sample of 30 aqua-rat items (seed 20261205), then every remaining item, re-solved by hand (about 15 with truncated text or long case analysis were skipped).

Reported as [AGIEval #31](https://github.com/ruixiangcui/AGIEval/issues/31) on 2026-12-05.

## Results
- **16 wrong labels** (`aqua_rat_key_errors.csv`), about 6% of the set. In 4 a different listed option is correct; in 12 the correct value is not among the options at all, so the item cannot be answered correctly. Most come from an arithmetic slip in the rationale that the label follows.
- **6 ill-posed items** (`aqua_rat_other_issues.csv`; 165 added in a later pass: no option must be true).
- The 254 items are DeepMind's AQuA-RAT `test.json` in the same order (checked: all 254 match), so the same indices apply to github.com/google-deepmind/AQuA, which is archived and takes no issues.
- Random sample alone: 4 of 30 wrong (13%, 95% CI 4–31%).
- SAT-Math labels all agree with the College Board explanations included in the data.

## Gaokao sets (added later the same day)
- Matched AGIEval's gaokao-mathqa, gaokao-physics, gaokao-chemistry and gaokao-biology items against GAOKAO-Bench (OpenLMLab), which carries the official keys and worked analyses (162, 39, 48 and 90 matches at ≥ 0.8 text similarity).
- **6 wrong labels** (`gaokao_key_errors.csv`): 3 math (each re-solved), 1 physics (a multiple-answer key reduced to one letter), 1 chemistry, 1 biology.
- A random sample of 20 of the 188 unmatched mathqa items: all labels right, but 2 have garbled text (`gaokao_other_issues.csv`).
- GAOKAO-Bench itself: every objective key agrees with its own analysis (two analyses end with a typo'd letter, keys correct), and the math fill-in answers agree with their analyses.
- AGIEval `math.jsonl` (1,000 MATH test items): every `answer` equals the `\boxed{}` answer of its solution.
- **gaokao-mathcloze** (118 fill-in items): 54 matched to GAOKAO-Bench fill-in answers and agree; the other 64 re-solved by hand or numerically (4, 36, 47, 71, 107): all keys right. Item 45 has a second question and its answer leaked into the text (`gaokao_other_issues.csv`).
- GAOKAO-Bench `2010-2022_Math_I_Fill-in-the-Blank.json`, 2018 index 16 (min of 2 sin x + sin 2x): key `3√3/2` drops the minus sign; its own analysis says the minimum is −3√3/2 (AGIEval's copy has it right).

SAT-Math (220 items): a seeded random sample of 25 (seed 20261205; indices 3, 4, 5, 6, 19, 27, 36, 47, 66, 100, 102, 104, 113, 134, 141, 142, 145, 159, 160, 162, 167, 174, 175, 185, 210) re-solved by hand: all 25 keys correct.

**Identical items keyed differently (added 2026-12-06):** `sat-en.jsonl` lines 101 and 102 (1-based; same in `sat-en-without-passage.jsonl`) share passage, question and options but are keyed B and A; B is correct. Posted as comment 3 on AGIEval #31.
