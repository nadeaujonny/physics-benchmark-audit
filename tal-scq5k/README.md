# TAL-SCQ5K (TAL Education, 2023)

Source: github.com/math-eval/TAL-SCQ5K (MIT). 10,000 single-choice competition math problems: English and Chinese, each with 3,000 train and 2,000 test items. Every train item and 973 English test items carry a worked analysis; the Chinese test set has analyses for all 2,000.

## What we ran (`code/tal_scq5k_screen.py` plus a letter screen)
1. Where every option is a plain number: flag items whose analysis ends on a different option's value (126 flags; 57 where the keyed value never appears in the analysis). All read.
2. Where the analysis names a letter ("故选 C", "the answer is B"): flag letters that differ from the key (13 of 2,090). All read.

## Results
- **8 wrong keys** (`confirmed_key_errors.csv`), all in the train splits. In 7 the item's own analysis already has the right answer.
- **3 other issues** (`other_issues.csv`), including the known flawed 2005 Fujian gaokao item (662), whose true answer, 7, is not among the options.
- Most flags were sloppy analyses with a correct key: an analysis copied from a different problem (ch test 110, 481, 3438; train 3049) or an arithmetic slip in the analysis only.
- The test splits turned up no wrong keys on these screens. The English test set has analyses for only about half its items, so it was screened less.

Reported as [TAL-SCQ5K #1](https://github.com/math-eval/TAL-SCQ5K/issues/1) on 2026-12-05.
