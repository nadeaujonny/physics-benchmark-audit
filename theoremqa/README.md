# TheoremQA (Chen et al., EMNLP 2023) — answer-key check

Source: github.com/wenhuchen/TheoremQA, `theoremqa_test.json` (800 questions). The eval accepts a number within 4% of the key.

## What we ran
1. All 131 Physics and all 81 Finance questions re-solved by hand or recomputed (questions that need a figure were skipped).
2. For the 67 questions whose `explanation` points to a text solution, the key was matched against the numbers in that solution.

Reported as [TheoremQA #6](https://github.com/wenhuchen/TheoremQA/issues/6) on 2026-12-05.

## Results
- **7 wrong keys** (`confirmed_key_errors.csv`): 5 Physics, 2 Finance. In 4 of them the dataset's own solution has the right value and the key does not match it.
- **3 more Physics items** that can't be scored as written (`other_issues.csv`).
- Already reported by others in issue #5 and not counted here: the 7-element ordered-partition count (8400, not 4200) and the Fermi temperature asked in eV but keyed in kelvin.
