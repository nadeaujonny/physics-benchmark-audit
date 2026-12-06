# TheoremQA (Chen et al., EMNLP 2023) — answer-key check

Source: github.com/wenhuchen/TheoremQA, `theoremqa_test.json` (800 questions). The eval accepts a number within 4% of the key.

## What we ran
1. All 131 Physics and 81 Finance questions, re-solved by hand or recomputed (figure questions skipped). The 128 EECS questions without a figure were read and recomputed where quick; about a dozen long ones (TCP timing, histogram thresholds, Fourier-descriptor judgments) were not.
2. A random sample of 40 of the 424 Math questions without a figure (seed 20261205, `math_random_sample_40.csv`): 39 correct, 1 wrong. Then all remaining 384 were read and recomputed where needed (about a dozen long numerical-method items were not): 14 more wrong keys.
3. The 35 Physics and Math questions that need a figure (17 + 18), solved from the figures in `images/`: all keys correct (basic-electronics-A1-1 has P1 = 51.2 mW where 25/480 W = 52.1 mW, inside the 4% tolerance). The 18 EECS figure questions were then checked the same way: the routing, subnet, spectrum-period, chain-code (4-directional), GOP and motion-vector keys reproduce; ipnetwork19-tcp cannot be answered from its figure (no sequence numbers), and three judgment items (DCT ordering, HSI saturation, noise-shaper period) were accepted as stated.
4. For the 67 questions whose `explanation` points to a text solution, the key was matched against the numbers in that solution.

Reported as [TheoremQA #6](https://github.com/wenhuchen/TheoremQA/issues/6) on 2026-12-05.

## Results
- **22 wrong keys** (`confirmed_key_errors.csv`): 5 Physics, 2 Finance, 15 Math. In 4 the dataset's own solution has the right value and the key does not match it; in 3 (Stirling_number_first_kind_2, divisibility4, divisibility6) the own solution makes the same slip.
- **11 more items** (`other_issues.csv`): 3 Physics and 4 Math questions that can't be scored as written or whose key we could not reproduce, and 3 EECS keys that depend on an unstated convention (binary vs decimal prefixes for "Gbytes"/"Mbits/s"; the order of the Jacobson RTO update) and miss the other reading by more than the 4% tolerance. EECS had no clear wrong keys.
- Already reported by others in issue #5 and not counted here: the 7-element ordered-partition count (the reporter reads it as 4!·S(7,4) = 8400; under the Lah-number reading the dataset intends, 4200 is right) and the Fermi temperature asked in eV but keyed in kelvin.
