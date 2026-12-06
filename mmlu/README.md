# MMLU physical-science subjects

Source: the original MMLU test CSVs (hendrycks/test; same row order as `cais/mmlu` on Hugging Face). Row numbers are 0-based within each subject's test file. Read in full and answered by hand: high_school_physics (151), college_physics (102), conceptual_physics (235), astronomy (152), high_school_chemistry (203), college_chemistry (100); 943 questions. Each finding was then compared with MMLU-Redux 2.0 (`edinburgh-dawg/mmlu-redux-2.0`, 100 annotated rows per subject) and with [mmlu-redux#6](https://github.com/aryopg/mmlu-redux/issues/6).

[physical_science_issues.csv](physical_science_issues.csv) lists 19 problems that Redux 2.0 does not flag (12 of them are rows Redux labels "ok", 7 are outside its sample):

- 7 wrong keys: high_school_physics 127 and 82, conceptual_physics 71 and 34, astronomy 4, high_school_chemistry 52, college_chemistry 10.
- 3 with no correct option as printed: high_school_physics 97 (mF for µF) and 99 (32 N keyed 0.32 N; options A and B identical), college_physics 47 (450 km keyed 450 m).
- 1 with two correct answers (high_school_physics 109), 2 doubtful (high_school_physics 30, 81), 2 with the question missing (high_school_chemistry 1, 20), 4 format defects (spreadsheet time conversions in high_school_physics 133 and 145, reversed inequality notation in high_school_chemistry 135, duplicate options in 140).

As a check on the method: in college_chemistry, where Redux annotated all 100 rows, this pass independently found 22 of Redux's 25 flags. Three Redux labels in these subjects look wrong to us and the original keys right: conceptual_physics 225 (electrical forces in the nucleus push protons apart; Redux relabels to "hold particles together"), conceptual_physics 152 (interference cannot build up to more than the sum of amplitudes; Redux relabels to "both"), astronomy 10 (the ion tail is driven by the solar wind; radiation pressure drives the dust tail; Redux relabels to radiation pressure).

Reported as [mmlu-redux#9](https://github.com/aryopg/mmlu-redux/issues/9).

## Follow-up: high_school_mathematics (270) and elementary_mathematics (378)

Both read in full. [math_issues.csv](math_issues.csv): 4 wrong keys in elementary_mathematics (signed-number and addition items: 179, 266, 333, 372), 2 items with no correct option (elementary 163, high-school 249), 1 with three correct options (high-school 43), 2 with the question missing (elementary 222, high-school 181), and spreadsheet date/time conversions of fractions and ratios. None is flagged in Redux 2.0. One miss on our side: Redux's flag on elementary_mathematics 342 (12/18 = ?/9 keyed 4, should be 6) is right and this pass had passed it.

## Follow-up 2: high_school_statistics (216) and electrical_engineering (145)

Also in [math_issues.csv](math_issues.csv): statistics 178 (key D, should be A), 131 (two correct), 23 (correlation with a constant variable keyed 0; it is undefined), 119 (question text missing); electrical engineering 28 (boost-chopper duty cycle keyed 0.67, it is 0.27), 141 (Wien-bridge feedback factor keyed 1/2, it is 1/3), 21 (duplicate options). Redux 2.0's flags in these subjects that this pass also found: statistics 38 and 181, electrical engineering 85.

## Follow-up 3: high_school_biology (310) and college_biology (144)

[biology_issues.csv](biology_issues.csv): 3 wrong keys in high_school_biology (49: ozone destruction keyed as a biotic factor; 63 and 282: permafrost keyed Taiga and pine forests keyed Deciduous, apparently shifted by one), 3 items with more than one correct option (high-school 133 and 271, college 45), a stem that asks about glycolysis but is keyed to fermentation (264), a missing pedigree (111) and a lipid item with no correct statement (16). Redux flags in these subjects that this pass also found: high-school 51, 114, 292; college 39.


Follow-up 4 (2026-12-06): read all of college_mathematics (100), college_computer_science (100) and high_school_computer_science (100), the full test sets for these subjects, all of which Redux 2.0 covers. Findings Redux 2.0 marks ok:
- college_mathematics 18: keyed I, II and III; the answer is III only.
- college_mathematics 54: two correct options (n = 4 and n = 12).
- [cs_issues.csv](cs_issues.csv): high_school_computer_science 66 is a wrong key (the AP CSP max-value item; the answer is C). 9 and 41 are Python 2 print statements, keyed to their output, but the stem says Python 3, where they raise SyntaxError. 10 and 64 refer to an 'upgraded system' scenario that is missing.

In college_computer_science, the keys checked out apart from 36, which is debatable: selection sort is as order-independent as merge sort.

Also read in full: medical_genetics (100), computer_security (100) and formal_logic (126); the 35 truth-table, validity and consistency items were checked by brute force. In formal_logic, all 5 problems found are already in Redux 2.0 (13, 51, 60, 103, 112). New items are in [other_issues.csv](other_issues.csv):
- computer_security 53: DES round subkey keyed 56 bits; it is 48.
- computer_security 0: missing program.
- computer_security 95: duplicate correct options.
- medical_genetics 18: HLA item flawed as worded.
- One Redux label looks wrong: computer_security 69 (one-time pad key = m xor c).

Follow-up 5 (2026-12-06):
- Read all of econometrics (114).
- For anatomy, virology and college_medicine, read every item that Redux 2.0 did not sample: 34, 66 and 71 items. This matters because Redux annotated only 100 per subject, so these items have never been checked.
- Virology: 13 clear wrong keys among its 66 unsampled items (20%), in line with Redux's own high error rate for that subject. Examples: acyclovir vs AZT for herpes, rabies keyed 'pleomorphic' instead of bullet-shaped, rotavirus keyed 'RNA virus with RT'.
- Also wrong: econometrics 6 (parsimonious keyed 'too many variables') and 58 (DW near 0 keyed rho near -1), anatomy 55 (foot abduction keyed downward), and college_medicine 88 and 97.
- No correct option: econometrics 19 and college_medicine 26.
- Rows are in [other_issues.csv](other_issues.csv).

Follow-up 7 (2026-12-06):
- Read every item outside the Redux 2.0 sample in professional_medicine (172), high_school_macroeconomics (290) and professional_accounting (182). All computational accounting items were recomputed.
- professional_accounting: no problems found in the 182 unsampled items.
- professional_medicine: 48 is broken. The stem is cut after "Rho", and its end has become option A, so the key C ("polycythemia") no longer points at the intended answer (anti-D antibody formation, now D). 118 is internally inconsistent (PTH 200 pg/mL with hypocalcemia). 215 (bupropion + nicotine patch: the label warns of hypertension) and 233 (exertional heat illness: cold-water immersion) are doubtful. 227 has a typo ('3629 kg').
- high_school_macroeconomics: 3 wrong keys (13, 94, 256) all say expansionary monetary policy lowers net exports, which contradicts the standard open-economy model and item 166 in the same file. 2 items have no correct option (272, 325), and 2 have self-referential options (42, 57). One Redux label looks wrong: 84 (an imported good lowers net exports but leaves GDP unchanged; keyed "both fall").
- Rows are in [social_professional_issues.csv](social_professional_issues.csv).

[all_issues_by_subject.csv](all_issues_by_subject.csv) merges every row from the CSVs in this folder, sorted by subject and row, with the Redux annotator each subject was assigned to in mmlu-redux#9.

Follow-up 8 (2026-12-06): every item outside the Redux 2.0 sample in high_school_geography (98), prehistory (224), high_school_psychology (445) and professional_psychology (512), 1,279 questions. Rows are in [humanities_psychology_issues.csv](humanities_psychology_issues.csv).
- Wrong keys (8): prehistory 108 (earliest bronze keyed China); high_school_psychology 309 (stages = continuity vs discontinuity, keyed nature vs nurture), 346 (love, not surprise, is the non-primary expression), 533 (systematic desensitization keyed "existential therapy"), 147 (keys the firing itself as what follows firing); professional_psychology 288 (self-control easiest early in a response chain), 383 (stimulus control keyed "self-monitoring"), 60 (norm group does not affect reliability).
- No or two correct options (5): geography 116 (France and China are both unitary), psychology 362 (median = mode = $60), 418 (gravity receptors are vestibular), professional_psychology 346 and 378 (every option is a correct statement).
- Broken text: professional_psychology 80, 137, 397, 419 (the stem's start is missing), 356 (keyed option is "#NAME?"); psychology 132 and 516 (statements I–III missing); geography 178 (= and + printed as 5 and 1); prehistory 40 and 83 (refer to a missing image).
- Doubtful: geography 80, prehistory 275, psychology 240, professional_psychology 104, 214, 291.
- Professional psychology is an EPPP-prep question bank with many conversion defects, unlike professional medicine and accounting (see follow-up 7).

Follow-up 9 (2026-12-06, not posted separately): every item outside the Redux 2.0 sample in high_school_government_and_politics (93), sociology (101), marketing (134) and management (3), 331 questions. No clear errors. Two doubtful sociology keys: 148 (Weber's ideal-type bureaucracy does include written files, keyed as "extensive paperwork" being absent) and 151 (19th-century race theories could not have used genetics, yet "height" is keyed as the idea not considered). Running total read: 6,142.

Follow-up 10 (2026-12-06): every item outside the Redux 2.0 sample in miscellaneous (683 questions). [miscellaneous_issues.csv](miscellaneous_issues.csv): 5 wrong keys (59 oldest settlement keyed Plymouth, 83 subjunctive, 647 international dialing code keyed 101 with '011' printed as '11', 653 Saavik keyed Helen Hunt, 678 Fannie Mae keyed FEMA), 2 doubtful (483, 779), 1 spreadsheet date conversion (98). The two doubtful sociology rows of follow-up 9 are in the same file. Running total read: 6,825.
