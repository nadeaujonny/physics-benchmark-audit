# BIG-bench physics tasks

Source: [google/BIG-bench](https://github.com/google/BIG-bench) at commit 092b196 (2024-01-18). The repository is archived (read-only), so these findings cannot be filed there as issues; they are recorded here. Example indices are 0-based positions in each task's `task.json`.

## physics_questions (54 free-response examples, exact-string-match scoring)

Every keyed answer was recomputed from the stated numbers (g = 9.8 m/s²). See [physics_questions_issues.csv](physics_questions_issues.csv).

- 5 wrong numbers: 29 (momentum at half mass and triple speed keyed 72 kg·m/s; it is 36), 42 (broom acceleration keyed 1.56/1.66 m/s²; 2.77), 45 (skater recoil keyed 5.01 m/s; 4.66), 50 (displacement keyed 2.4 mi; 2.50), 52 (hare's nap keyed 22.1 h, longer than the tortoise's whole 16.7 h race; 16.5 h).
- 2 wrong units in the key: 48 ("0.9 m" for a velocity) and 49 ("85 mi" for a speed). With exact string matching, a correct "0.9 m/s" scores zero.
- Example 0 is empty (already reported as [BIG-bench#982](https://github.com/google/BIG-bench/issues/982)); 51 duplicates 1; 14 asks no question.

So 7 of the 53 non-empty examples (13%) cannot be answered correctly as keyed.

## physics (229 multiple-choice examples: pick the formula most useful for a word problem)

See [physics_formula_issues.csv](physics_formula_issues.csv).

- 17 examples offer a second correct option. In 6 the "wrong" option is the keyed formula itself, rearranged or relabelled (`a = dv / dt` keyed, `dv = a * dt` a distractor; `phi = E*A*cos(θ)` keyed, `ɸ = E*A*cos(θ)` a distractor). In 11 the distractor is the formula keyed correct for the identical question text in another example (the task splits multi-step problems into one example per formula, e.g. example 135 keys `W = dE` for "how much work is done on the ball", and example 136, same text, lists `W = dE` as wrong).
- 7 keyed formulas do not fit the problem: 50 (cart stopping distance keyed `v = dx/dt` while `v^2 = v_0^2 + 2ad`, the one that solves it, is a distractor), 186 (friction loss keyed `Q = m c dT` with no temperature given), and 198, 199, 202, 210, 211 (parallel-plate questions keyed to point-charge formulas `E = kq/r^2` and `V = kq/r`).
- 39 examples (21 distinct questions) refer to a diagram ("as shown") that is not in the task.

24 of 229 examples (10%) have a second correct option or a keyed formula that does not fit.


## physical_intuition (81 multiple-choice examples)

See [physical_intuition_issues.csv](physical_intuition_issues.csv). 2 wrong keys with the right answer offered: 42 (train seen from a ball thrown 100 km/h backwards keyed 200 km/h east; the ball is at rest relative to the ground, so 100 km/h east, as example 33 itself keys) and 63 (two protons miles apart keyed gravitational; Coulomb repulsion is 1.2e36 times stronger at any distance, and example 64 keys the same pair at 1 micron electromagnetic). 1 doubtful (61, neutrons in different nuclei keyed gravitational; their magnetic dipole force exceeds gravity below about 400 m) and 1 with three correct options (75).
