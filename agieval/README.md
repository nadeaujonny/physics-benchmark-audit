# AGIEval (Zhong et al., NAACL 2024 Findings) — AQuA-RAT subset

Source: github.com/ruixiangcui/AGIEval, `data/v1_1/aqua-rat.jsonl` (254 multiple-choice math word problems, taken from DeepMind's AQuA-RAT test set). Each item has a label and a worked rationale.

## What we ran
1. Label vs the letter named in the item's own rationale, for aqua-rat, sat-math and the SAT/LSAT/LogiQA sets: no mismatches (the two SAT-English flags were parser false positives).
2. A seeded random sample of 30 aqua-rat items (seed 20261205), then every remaining item, re-solved by hand (about 15 with truncated text or long case analysis were skipped).

Reported as [AGIEval #31](https://github.com/ruixiangcui/AGIEval/issues/31) on 2026-12-05.

## Results
- **16 wrong labels** (`aqua_rat_key_errors.csv`), about 6% of the set. In 4 a different listed option is correct; in 12 the correct value is not among the options at all, so the item cannot be answered correctly. Most come from an arithmetic slip in the rationale that the label follows.
- **5 ill-posed items** (`aqua_rat_other_issues.csv`).
- Random sample alone: 4 of 30 wrong (13%, 95% CI 4–31%).
- SAT-Math labels all agree with the College Board explanations included in the data.
