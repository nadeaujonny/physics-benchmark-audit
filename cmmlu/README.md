# CMMLU: high-school and conceptual physics

Source: github.com/haonan-li/CMMLU, `data/test/high_school_physics.csv` (110 questions) and `data/test/conceptual_physics.csv` (147 questions), four-option, Chinese. Checked 2026-12-05.

Method: all 257 questions answered by hand and compared with the key. `id` is the first (unnamed) column; `csv_line` counts the header as line 1.

Results:
- **5 wrong keys** (`confirmed_key_errors.csv`): high_school_physics 17 (a student's weight keyed as 100 N, not 500 N), 98 (a moment keyed as a time interval), 109 (a bounce's impulse keyed as m(v1 − v2), not m(v1 + v2)); conceptual_physics 48 (landing speed of two stones thrown at the same speed from the same height keyed as different), 75 (keys 'a hotter body always has more internal energy').
- **4 flawed items** (`other_issues.csv`): high_school_physics 56 (truncated stem, no correct option); conceptual_physics 51 (two incorrect statements as printed), 53 (two correct options), 76 (no incorrect option, because a clause of the source question was dropped).

5 of 257 keys are wrong (1.9%); 9 of 257 items (3.5%) cannot be scored as keyed. Existing CMMLU issues (#90, #94) cover duplicates and missing figures, not these items. Reported as https://github.com/haonan-li/CMMLU/issues/97 (2026-12-05).
