# C-Eval (hkust-nlp/ceval), validation split

C-Eval's test answers are hidden, but the 1,346 validation questions (52 subjects) have keys. I read all 748 questions of 30 subjects: middle/high/college physics and chemistry, middle/high school math, advanced mathematics, probability and statistics, discrete mathematics, high/middle school biology, computer network, operating system, computer architecture, college programming, electrical engineer, metrology engineer, logic, accountant, tax accountant, college economics, basic and clinical medicine, physician, veterinary medicine, plant protection and middle/high school geography. Every computational item was recomputed.

**12 problems** remain in the current Hugging Face version (`ceval/ceval-exam`, checked 2026-12-06 through the dataset viewer): 5 wrong keys, 5 questions with no correct option, 1 with two correct options and 1 that is wrong as printed (`val_issues.csv`). The watermelon/transpiration item reported in hkust-nlp/ceval#84 (middle_school_biology 8) has been fixed on Hugging Face (older copies, e.g. the one inside the Xiezhi repository, still key D).

Reported as [hkust-nlp/ceval#100](https://github.com/hkust-nlp/ceval/issues/100).
