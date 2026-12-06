# SciBench (ICML 2024) — answer-key check

Source: github.com/mandyyyyii/scibench, `dataset/original/*.json` (580 problems, 10 textbook sets). The eval scripts score against `answer_number` with a 5% relative tolerance.

## What we ran
1. `answer_latex` vs `answer_number` for every problem (parsed with sympy).
2. Every `answer_number` passed through `float()`, as the eval code does.
3. Key vs the last numbers of the worked solution, for the problems that have one (`*_sol.json`).
4. Probability-range check on `stat` (keys outside [0, 1]).
5. A seeded random sample of 16 physics/chemistry problems (seed 20261205), solved by hand.

## Results
Reported as [SciBench #10](https://github.com/mandyyyyii/scibench/issues/10) on 2026-12-05.

- **8 wrong keys** (`confirmed_key_errors.csv`). Three are cases where `answer_latex` is right and `answer_number`, the field actually scored, is wrong. stat 1.4.5 was reported earlier in arXiv 2602.20639.
- **4 keys the eval can never match** (`unparseable_answers.csv`): two numbers with thousands commas and two with a Unicode minus sign. `float(answer)` raises, so every model is marked wrong on them.
- `other_issues.csv`: fund 3.01 has unit field "m" for an answer of 4.8 km (the prompt tells the model the unit is m, so 4800 is marked wrong); fund 4.06 asks for g units but is keyed in m/s²; two display-only problems (chemmc 1-37 `answer_latex` 1.69 vs the right `answer_number` 4.59; quan 14.29 has a form-feed character in `\frac`).
- Full passes of the `fund` (71 Halliday), `class` (56 Thornton–Marion), `thermo` (66 Engel–Reid), `quan` (33 Levine; clean), `chemmc` (38 McQuarrie; clean apart from the display-only 1-37), `calculus` (42 Stewart; clean), `diff` (50 Boyce–DiPrima; clean apart from the 4 unparseable answers) and `matter` (47 Atkins) sets, re-solved except a few that depend on a figure, truncated text, tabulated data or a long numerical model: three more wrong keys (class 3.2, ν0 = 1.59 Hz keyed 0.069; thermo 18.14, ~7.4e3 decays per minute keyed 1.43e24; matter 66.5(a), ΔG = 13.5 kJ keyed 12) and four questions in `other_issues.csv` (thermo 18.37 unit typo; matter 2.1(a) g = 8.91; matter 2.7(a) non-relativistic key; matter 49.1(a) not reproducible).
- Random sample: 13 of the 16 were checked by hand (3 skipped: truncated text, CI-count, geodesic); 12 were right, 1 (matter 64.5(a)) is in the list above.
