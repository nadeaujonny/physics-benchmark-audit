# ABench-Physics (inclusionAI, 2025)

Source: github.com/inclusionAI/ABench, `Physics/data/Phy_A_fixed_400.csv` (400 hard physics problems rewritten by DeepSeek-R1, with numeric answers graded at 1% tolerance) and `Phy_B_dynamic_100.csv` (100 different problems, each in 4 number variants; a model must get all 4 right). The README says every problem was solved by physicists. The best model in the paper scores 43%.

## What we ran
1. **Dynamic set:** compared variants whose answers did not change (21 pairs): each is legitimate, since the changed numbers cancel (e.g. m and k scaled together). We also solved all 4 variants of 8 problems (15, 28, 58, 62, 63, 79, 80, 94). **3 of the 8 have wrong or impossible variants** (`dynamic_set_issues.csv`): 62's base key is μ_r where the question asks for μ, and its variants scale the wrong way (4979, 49699, 496999 instead of 49.7, 4.97, 0.497); 63's variants miss by 1–3%; 80's variants 2–3 need a converging 'diverging' eyepiece. Under the all-4-correct rule these problems cannot be solved.
2. **Static set:** a seeded random sample of 376 problems (pandas `sample(400, random_state=20261205)`, first 376; the first k rows of a larger seeded sample are the same rows, so the sample was extended in batches of 70 and then 20 at a time), each solved by hand or numerically. 325 were judged; 51 needed more time than we had, are truncated, or hinge on an unstated convention (394, 33, 18, 183, 298, 285, 276, 90, 108, 134, 182, 287, 138, 99, 314, 253, 55, 76, 154, 239, 321, 19, 38, 209, 23, 303, 175, 261, 286, 105, 224, 230, 305, 282, 236, 342, 201, 232, 184, 95, 393, 26, 191, 210, 122, 88, 277, 310, 39, 395, 248).

## Results on the sample
- **73 wrong keys out of 325 judged (22%; 95% CI 18–28%)** (`confirmed_key_errors.csv`). Several come from the R1 rewrite changing the problem but not the answer: 141 tilts the gauge instead of slanting the rain, 309 says "below" instead of "above", 289 reads 10×10^10 V for 1×10^10 V, 28 drops the doping, 80 keeps the answer to the other sub-question, and 390 keeps the 440 Hz tension for a 528 Hz question.
- **44 ill-posed items**, plus duplicate groups with consistent keys (`other_issues.csv`): missing or garbled data (376 distance, 135 γ, 386 undefined Q, 131 'van der Waals' dropped, 167 exponent), a negative distance, no unit, and two duplicated problems, one pair with different keys.
- **15 probable errors** (`probable_errors.csv`): estimation-style or convention-dependent problems where the key does not follow from the stated data.
- Taken together, about a third of the sampled problems cannot be answered as keyed. Some of the gap between models (best 43%) and full marks is in the key, not the models.

Reported as [ABench #2](https://github.com/inclusionAI/ABench/issues/2) on 2026-12-05.
