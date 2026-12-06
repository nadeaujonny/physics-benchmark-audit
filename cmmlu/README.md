# CMMLU: physics, astronomy, electrical engineering and chemistry

Source: github.com/haonan-li/CMMLU, `data/test/high_school_physics.csv` (110 questions), `data/test/conceptual_physics.csv` (147), `data/test/astronomy.csv` (165), `data/test/electrical_engineering.csv` (172) and `data/test/high_school_chemistry.csv` (132); four-option, Chinese. Checked 2026-12-05.

Method: all 726 questions answered by hand and compared with the key. `id` is the first (unnamed) column; `csv_line` counts the header as line 1. Astronomy items tied to an unstated "today" or "this year" were not judged.

Results (`confirmed_key_errors.csv`, `other_issues.csv`):
- **high_school_physics: 3 wrong keys** — 17 (a student's weight keyed as 100 N, not 500 N), 98 (a moment keyed as a time interval), 109 (a bounce's impulse keyed as m(v1 − v2), not m(v1 + v2)); 1 truncated item with no correct option (56).
- **conceptual_physics: 2 wrong keys** — 48 (landing speeds of two stones thrown at the same speed from the same height keyed as different), 75 (keys 'a hotter body always has more internal energy'); 3 flawed items (51, 53, 76: two incorrect, two correct, or no incorrect option).
- **astronomy: 9 wrong keys** — 33 (keys the annular eclipse of 26 Dec 2019 as total), 36, 72 (black-hole evaporation credited to Chandrasekhar), 84 (Cassini keyed as plunging into Jupiter), 123, 126, 131 (sidereal instead of solar interval), 148, 149 (the Sun placed in the bulge). Three of them contradict other items in the same file (20/33, 94/72, 60/84, 21/148). Also 1 probably wrong (30), 1 with two incorrect options (64), 1 with no correct option (102).
- **electrical_engineering: 2 wrong keys** — 36 (voltage keyed as a relative quantity), 69 (superposition: voltage source → short, current source → open, keyed the other way round; item 28 of the same file has it right); 2 items with no correct option (98, apparent power; 104, a 110 kV line's natural power). Questions that hinge on Chinese grid codes and operating rules were not judged.
- **high_school_chemistry: 1 wrong key** — 87 (keys 'burning large amounts of firewood is low-carbon living' as the true statement; item 130 treats it as false); 1 item with two incorrect statements (55).

Also answered by hand, with no wrong keys found: `college_mathematics.csv` (105) and `high_school_biology.csv` (169), which gives a sense of how unevenly the errors are spread.

In the five files with findings, 17 of 726 keys are wrong (2.3%); 27 of 726 items (3.7%) cannot be scored as keyed. Existing CMMLU issues (#90, #94) cover duplicates and missing figures, not these items. Reported as https://github.com/haonan-li/CMMLU/issues/97 (2026-12-05).
