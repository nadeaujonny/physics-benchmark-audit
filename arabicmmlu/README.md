# ArabicMMLU (mbzuai-nlp/ArabicMMLU)

14,575 questions from school and university exams in Arabic-speaking countries (`data/ArabicMMLU.csv`).

## Physics (all 258 read)

All 258 Physics questions (Palestine, high school) were read and the computational ones recomputed (`physics_issues.csv`): **17 wrong keys and 3 questions with no correct option** (8%). Many questions appear twice, once with broken text from PDF extraction; in five such pairs the two copies are keyed differently and one is wrong (4963/4975, 4964/4974, 4965/4976, 4967/4979, 4981/4988). Examples:

- 4964: doubling the force at constant mass keyed as quadrupling the acceleration.
- 4981: a dielectric keyed as *decreasing* a capacitor's capacitance (its copy 4988 says increasing).
- 5130: a voltmeter keyed as connected in series.
- 5017: doubling the kinetic energy keyed as doubling the momentum (10 to 20 kg m/s); the right value, 14.1, is not an option.

4982 and 4983 are unreadable (the Arabic text is mis-encoded).

## Identical questions keyed differently

A screen for questions with the same text and the same options (order ignored) but a different keyed option text found 7 pairs in the whole file (`duplicate_conflicts.csv`). In 4 pairs one key is plainly wrong, in 1 both are wrong, 1 is a fiqh ruling where the two keys disagree, and 1 is ambiguous because the word asked about occurs twice in the verse.

Reported as [mbzuai-nlp/ArabicMMLU#3](https://github.com/mbzuai-nlp/ArabicMMLU/issues/3).
