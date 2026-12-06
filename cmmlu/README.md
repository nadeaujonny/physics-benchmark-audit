# CMMLU: high-school physics

Source: github.com/haonan-li/CMMLU, `data/test/high_school_physics.csv` (110 four-option questions, Chinese). Checked 2026-12-05.

Method: every one of the 110 questions answered by hand and compared with the key.

Results:
- **3 wrong keys** (`confirmed_key_errors.csv`): id 17 (a student's weight keyed as 100 N), id 98 (a moment keyed as a time interval), id 109 (impulse of a bounce keyed as m(v1 − v2)).
- **1 item with no correct option** (`other_issues.csv`): id 56, whose stem is truncated; the key is the answer to a different question.

3 of 110 (2.7%) keys are wrong; 4 of 110 (3.6%) items cannot be scored as keyed. Existing CMMLU issues (#90, #94) cover duplicates and missing figures in other files, not these items.
