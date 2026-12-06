# CMMLU: science and mathematics subsets

Source: github.com/haonan-li/CMMLU, `data/test/high_school_physics.csv` (110 questions), `data/test/conceptual_physics.csv` (147), `data/test/astronomy.csv` (165), `data/test/electrical_engineering.csv` (172) `data/test/high_school_chemistry.csv` (132) `data/test/elementary_mathematics.csv` (230) and `data/test/high_school_mathematics.csv` (164); four-option, Chinese. Checked 2026-12-05.

Method: all 1,120 questions answered by hand and compared with the key. `id` is the first (unnamed) column; `csv_line` counts the header as line 1. Astronomy items tied to an unstated "today" or "this year" were not judged.

Results (`confirmed_key_errors.csv`, `other_issues.csv`):
- **high_school_physics: 3 wrong keys** — 17 (a student's weight keyed as 100 N, not 500 N), 98 (a moment keyed as a time interval), 109 (a bounce's impulse keyed as m(v1 − v2), not m(v1 + v2)); 1 truncated item with no correct option (56).
- **conceptual_physics: 2 wrong keys** — 48 (landing speeds of two stones thrown at the same speed from the same height keyed as different), 75 (keys 'a hotter body always has more internal energy'); 3 flawed items (51, 53, 76: two incorrect, two correct, or no incorrect option).
- **astronomy: 9 wrong keys** — 33 (keys the annular eclipse of 26 Dec 2019 as total), 36, 72 (black-hole evaporation credited to Chandrasekhar), 84 (Cassini keyed as plunging into Jupiter), 123, 126, 131 (sidereal instead of solar interval), 148, 149 (the Sun placed in the bulge). Three of them contradict other items in the same file (20/33, 94/72, 60/84, 21/148). Also 1 probably wrong (30), 1 with two incorrect options (64), 1 with no correct option (102).
- **electrical_engineering: 2 wrong keys** — 36 (voltage keyed as a relative quantity), 69 (superposition: voltage source → short, current source → open, keyed the other way round; item 28 of the same file has it right); 2 items with no correct option (98, apparent power; 104, a 110 kV line's natural power). Questions that hinge on Chinese grid codes and operating rules were not judged.
- **high_school_chemistry: 1 wrong key** — 87 (keys 'burning large amounts of firewood is low-carbon living' as the true statement; item 130 treats it as false); 1 item with two incorrect statements (55).
- **elementary_mathematics: 11 wrong keys** — 58, 75, 125 (alcohol strength keyed as a mass percentage), 136, 146, 183, 184, 186 (0.8亿 keyed as 80000万), 188 (a cube's surface keyed as growing 8-fold), 196, 201 (keys the equilateral triangle as having only one axis of symmetry); 10 items garbled or with no correct option (5, 21, 39, 48, 100, 103, 122, 149, 182, 226), including fractions turned into dates (122: '11/02/2023') and lost exponents (21).
- **high_school_mathematics: 3 new wrong keys** — 7 (stratified sample keyed as 120, not 40), 76 (sufficient vs necessary swapped), 110; id 128 (proper subsets) is also wrong but was already reported in #94/#95. 10 items with typos that leave no or two correct options (0, 17, 38, 43, 92, 96, 100, 119, 157) or a doubtful key (153).

Also answered by hand, with no wrong keys found: `college_mathematics.csv` (105) and `high_school_biology.csv` (169), which gives a sense of how unevenly the errors are spread.

In the seven files with findings, 31 of 1,120 keys are newly found wrong (2.8%); 58 of 1,120 items (5.2%) cannot be scored as keyed. Existing CMMLU issues (#90, #94) cover duplicates and missing figures, not these items. Reported as https://github.com/haonan-li/CMMLU/issues/97 (2026-12-05).
