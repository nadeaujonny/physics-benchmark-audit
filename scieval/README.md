# SciEval (OpenDFM): physics, validation split

Source: github.com/OpenDFM/SciEval, `scieval-valid.json` (1,441 items; the test split's answers are withheld). The physics items in this split are 164 multiple-choice questions adapted from Socratic Q&A, with four generated options each.

Method: all 164 read; every numeric item recomputed in Python (g = 9.8 m/s²).

- **9 wrong keys** (`physics_valid_key_errors.csv`), about 5.5%. In all 9 the correct value is not among the options, so the item cannot be answered as keyed. Examples: ΔKE of a 5 kg object going 5 → 10 m/s keyed 375 J (it is 187.5 J); mgh for 33 kg raised 89 m keyed 27,782.6 J (28,782.6 J); a disk's angular velocity keyed 2π times too large.
- **4 ill-posed items** (`physics_valid_other_issues.csv`): missing data (1282, 1364, 1434) or a keyed direction 180° off (1294).
- The remaining 151 keys check out.

Reported as https://github.com/OpenDFM/SciEval/issues/2.
