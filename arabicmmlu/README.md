# ArabicMMLU (mbzuai-nlp/ArabicMMLU)

14,575 questions from school and university exams in Arabic-speaking countries (`data/ArabicMMLU.csv`).

## Physics (all 258 read)

All 258 Physics questions (Palestine, high school) were read and the computational ones recomputed (`physics_issues.csv`): **17 wrong keys and 3 questions with no correct option** (8%). Many questions appear twice, once with broken text from PDF extraction; in five such pairs the two copies are keyed differently and one is wrong (4963/4975, 4964/4974, 4965/4976, 4967/4979, 4981/4988). Examples:

- 4964: doubling the force at constant mass keyed as quadrupling the acceleration.
- 4981: a dielectric keyed as *decreasing* a capacitor's capacitance (its copy 4988 says increasing).
- 5130: a voltmeter keyed as connected in series.
- 5017: doubling the kinetic energy keyed as doubling the momentum (10 to 20 kg m/s); the right value, 14.1, is not an option.

4982 and 4983 are unreadable (the Arabic text is mis-encoded).


## Math, Natural Science and Biology (all read)

All 412 **Math** (primary school, Jordan and Palestine), all 584 **Natural Science** (primary and middle school) and all 400 non-Egyptian **Biology** questions (Jordan, Palestine and the EXAMS-derived items) were read, and the computational ones recomputed:

| subject | read | wrong key | no correct option | two correct | file |
|---|---|---|---|---|---|
| Math | 412 | 6 | 8 | 2 (+1 garbled) | `math_issues.csv` |
| Natural Science | 584 | 17 | 4 | | `natural_science_issues.csv` |
| Biology | 400 | 33 | 3 | | `biology_issues.csv` |

**The EXAMS-derived grade-12 biology items are mostly mis-keyed.** ArabicMMLU includes 534 questions from the Arabic part of the EXAMS test set (`Source` = `exams-<id>`). Of the 24 grade-12 biology items (IDs 9612–9635), **18 have a wrong key**, e.g. 9619 keys hCG as a hypothalamic hormone (TRH is offered), 9633 keys PTH as a posterior-pituitary hormone (ADH is offered), 9634 keys an A x O child as group O, 9624 keys insulin as high after a long fast. 5 of the 12 grade-11 items are wrong too. The keys are the same in EXAMS (`mhardalov/exams-qa`, `test.jsonl`), so the error comes from there; the pattern (keys agreeing with the right answer at about chance level) is the one found for most Bulgarian physics and chemistry papers in EXAMS. The other EXAMS-derived items are much cleaner (physics 8 of 59 wrong, natural science 4 of 69, the remaining biology 0 of 31).

The Jordanian biology items (Tawjihi style) are mostly computational and mostly right; the wrong ones include 9922 (12 CO2 from aerobic respiration means 2 glucose, keyed 4), 9868 (group A- has one antigen, keyed 2) and 9847 (plants absorb red and green light best). Natural Science errors include 2166 (the ear, not the brain, keyed as recognising sounds), 2205 (metals keyed as existing as molecules in all three states) and 5001 (a falling ball keyed as having its *least* kinetic energy at the ground).

Items depending on right-to-left rendering of comparisons or equations (e.g. 9221, 9230, 9450, 9536) were not counted.


## EXAMS-derived Islamic Studies, social studies, history and geography (all 339 read)

Because the EXAMS-derived biology was so bad, I also read the other 339 EXAMS-derived questions (Islamic Studies 77; History, Geography, Social Science, Civics, Economics and General Knowledge 262; mostly Qatari school exams). **96 keys are wrong** (`exams_derived_humanities_issues.csv`): Islamic Studies 18 (11 of the 17 grade-5 items), social subjects 78 (30%). Many are plain: fasting Ramadan keyed "recommended", the Friday prayer keyed at forenoon, tayammum keyed "with flour", the Arab League headquarters keyed "Qatar", smoking keyed as a way to keep healthy, air temperature keyed as measured with a hygrometer, the Security Council's permanent members keyed as the International Court of Justice. Only clear-cut cases are counted; items depending on a particular textbook's wording were left alone.

Across all 534 EXAMS-derived questions, 131 keys (25%) are wrong; by EXAMS subject and grade the worst are Biology 12 (18/24), Islamic Studies 5 (11/17), Social 6 (18/29), Biology 11 (5/12) and Social 4 (10/25). All 131 carry the same key in EXAMS (`../exams/arabic_wrong_keys.csv`).

## Computer Science (all 554 read)

All 554 Computer Science questions (Saudi university, Jordanian and Palestinian school): **8 wrong keys** (1.4%, `computer_science_issues.csv`), e.g. 7492 (IPv6 keyed as octal) and 7732 (depth-first search keyed "horizontal search", while 7650 keys it correctly). Curriculum-specific Scratch and Minecraft items were taken at face value.

## Identical questions keyed differently

A screen for questions with the same text and the same options (order ignored) but a different keyed option text found 7 pairs in the whole file (`duplicate_conflicts.csv`). In 4 pairs one key is plainly wrong, in 1 both are wrong, 1 is a fiqh ruling where the two keys disagree, and 1 is ambiguous because the word asked about occurs twice in the verse.

Reported as [mbzuai-nlp/ArabicMMLU#3](https://github.com/mbzuai-nlp/ArabicMMLU/issues/3).
