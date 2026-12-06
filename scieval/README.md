# SciEval (OpenDFM): physics, validation split

Source: github.com/OpenDFM/SciEval, `scieval-valid.json` (1,441 items; the test split's answers are withheld). The physics items in this split are 164 multiple-choice questions adapted from Socratic Q&A, with four generated options each.

Method: all 164 read; every numeric item recomputed in Python (g = 9.8 m/s²).

- **9 wrong keys** (`physics_valid_key_errors.csv`), about 5.5%. In all 9 the correct value is not among the options, so the item cannot be answered as keyed. Examples: ΔKE of a 5 kg object going 5 → 10 m/s keyed 375 J (it is 187.5 J); mgh for 33 kg raised 89 m keyed 27,782.6 J (28,782.6 J); a disk's angular velocity keyed 2π times too large.
- **4 ill-posed items** (`physics_valid_other_issues.csv`): missing data (1282, 1364, 1434) or a keyed direction 180° off (1294).
- The remaining 151 keys check out.

Chemistry (643 SocraticQA items in the same split): a seeded random sample of 40 (seed 20261205) read and the numeric ones recomputed. All 40 keys right; 2 items flawed: 1074 asks about "this molecule" with no molecule given, and 1170 (2Fe + O2 → 2FeO) is both a combination reaction (keyed) and a redox reaction (option C).

Biology (254 SocraticQA items): a seeded random sample of 30 (seed 20261205). 1 wrong key: 539 keys "Genetic drift doesn't affect the Hardy-Weinberg equilibrium", but drift in a finite population is one of the forces that break it. 2 doubtful: 383 keys lysogeny ("remains dormant") as what happens in viral replication; 384 keys "by being warm-blooded" over "blubber for insulation" for how whales control temperature.

Reported as https://github.com/OpenDFM/SciEval/issues/2.
