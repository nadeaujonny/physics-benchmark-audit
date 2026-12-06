# TheoremQA (Chen et al., EMNLP 2023) — answer-key check

Source: github.com/wenhuchen/TheoremQA, `theoremqa_test.json` (800 questions). The eval accepts a number within 4% of the key.

## What we ran
1. All 131 Physics and 81 Finance questions, re-solved by hand or recomputed (figure questions skipped). The 128 EECS questions without a figure were read and recomputed where quick; about a dozen long ones (TCP timing, histogram thresholds, Fourier-descriptor judgments) were not.
2. For the 67 questions whose `explanation` points to a text solution, the key was matched against the numbers in that solution.

Reported as [TheoremQA #6](https://github.com/wenhuchen/TheoremQA/issues/6) on 2026-12-05.

## Results
- **7 wrong keys** (`confirmed_key_errors.csv`): 5 Physics, 2 Finance. In 4 of them the dataset's own solution has the right value and the key does not match it.
- **6 more items** (`other_issues.csv`): 3 Physics questions that can't be scored as written, and 3 EECS keys that depend on an unstated convention (binary vs decimal prefixes for "Gbytes"/"Mbits/s"; the order of the Jacobson RTO update) and miss the other reading by more than the 4% tolerance. EECS had no clear wrong keys.
- Already reported by others in issue #5 and not counted here: the 7-element ordered-partition count (8400, not 4200) and the Fermi temperature asked in eV but keyed in kelvin.
