# GAOKAO-Bench (OpenLMLab): answer key vs. its own analysis

Source: github.com/OpenLMLab/GAOKAO-Bench, `Data/Objective_Questions/*.json` (14 files, 1,781 items), commit 6dbb24f.

Method: every item stores an `answer` list and an `analysis` (the published explanation). For the 1,548 items whose analysis states one final choice per sub-question ("故选X", "答案为X", ...), the stated choices were compared position by position with the `answer` list. 7 sub-questions disagree; each was read by hand (`key_analysis_conflicts.csv`).

- **1 wrong key:** English_Reading_Comp index 123 (2022 全国甲卷, Sydney passage), first sub-question "What is the first paragraph mainly about?" keyed D; the right answer is C ("it is the harbor that makes the city"), which the item's own analysis also gives; a published answer key (zy.21cnjy.com/12585140) also gives C.
- **6 analyses that contradict a correct key** (typos in the explanation text): English_Reading_Comp 23 (two sub-questions), Political_Science 278, Biology 9, English_Fill_in_Blanks 9, English_Cloze_Test 5. These do not change scoring but mislead anyone using the analyses as rationales.
- Earlier: Math_I Fill-in-the-Blank 2018 #16 key `3√3/2` drops the minus sign that its own analysis keeps (−3√3/2).

Duplicates, the truncated Chemistry 33 stem and the multi-select answer format are already reported in OpenLMLab/GAOKAO-Bench#43 and are not repeated here. Reported as https://github.com/OpenLMLab/GAOKAO-Bench/issues/44.
