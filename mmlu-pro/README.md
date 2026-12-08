# MMLU-Pro: items taken from TheoremQA and SciBench

MMLU-Pro (TIGER-Lab, NeurIPS 2024; 12,032 test questions) takes 598 questions from TheoremQA and 541 from SciBench and turns each into a 10-option multiple-choice item. Both sources were audited in this repository ([theoremqa/](../theoremqa/), [scibench/](../scibench/)). This folder checks what happened to those items in MMLU-Pro.

Reported as [MMLU-Pro #85](https://github.com/TIGER-AI-Lab/MMLU-Pro/issues/85) on 2026-12-06.

Data: `TIGER-Lab/MMLU-Pro`, test split, read through the Hugging Face datasets-server on 2026-12-06.

## What we ran
1. Every one of the 1,139 TheoremQA/SciBench items was matched to its source question by text overlap (1,114 matched at ≥ 70% of 15-character windows).
2. For the 1,112 matched items with a numeric source answer, the value of MMLU-Pro's keyed option was compared with the source key (2% tolerance). The 28 mismatches were read by hand: 18 are a different sub-part of the same textbook problem or a deliberately rewritten question whose key is right; 2 are source errors MMLU-Pro fixed; 1 is a source error carried over; 7 are errors introduced by MMLU-Pro (an eighth, the muonic-atom item, was found in step 3).
3. Every wrong or unusable source key we had reported for TheoremQA and SciBench was looked up in MMLU-Pro.

## Results (`issues.csv`, 47 rows)
- **Errors MMLU-Pro introduced: 8.** In 4 the source key is right and the correct value is one of the options, but another letter is keyed (Lah number 720 for 1800; CAT-scan volume 1050 for 1110; parabola arc length 198.7 for 209.1, also noted in arXiv 2605.30504; stopping times [0,1,1] for [1,1,1]). In 4 the conversion produced options that cannot answer the question (a convergence yes/no question with numeric options; a count of 9! = 362880 with options that are probabilities; a probability of 0.5768 with options 1–10; a muonic-atom energy/frequency question whose options are masses).
- **Source errors carried over: 29 of the 34 wrong keys we found in TheoremQA and SciBench appear in MMLU-Pro still wrong.** In 6 the correct value is among the options (e.g. center_of_mass1: keyed 1.0, option F is 9.0). In 23 it is not, so no option is correct. MMLU-Pro fixed 5 (TheoremQA math_algebra_6_4 and Poisson_process1 — the latter by changing the rate in the question to fit the key; SciBench stat 1.4.5, stat 5.3-3 and atkins p1.27(a)).
- **10 more inherited problems**: unanswerable or ill-posed questions (missing speed of sound, missing interval, missing y1/y2, garbled text), a unit error, a typo in g, a non-relativistic key, and two keys we could not reproduce.

Not checked: the 25 items that matched no source question well, items whose source answer is not a number (lists, booleans) beyond those listed, and the 6,810 MMLU and 4,083 STEM-website items.

## Follow-up: the 4,083 "stemez" items (2026-12-06)
These come from a STEM website and have no public source answers, so they were read by hand on random samples (`stemez_and_duplicates.csv`).
- **Random sample of 40 of the 391 stemez-Physics items** (seed 20261206): 1 wrong key (9382, capacitive reactances listed in reverse order), 1 key whose exponent lost its minus sign (10037, a dust-precipitator force keyed 3.2 × 10^10 N instead of 10^-10), 1 item with two correct options (9071, the same heating value in cal/g and Btu/lb), 1 key we could not reproduce (9964), 2 minor (a duplicate option written as an expression; gauge vs absolute pressure).
- **Random sample of 30 of the 393 Optics, Mechanics, Electromagnetics and ElectricCircuits items**: 1 item with no correct option (11849, peak energy density off by 10), 1 key wrong as printed (12223, βd printed as π/1), 2 items missing the data needed (11850 toroid cross-section; 12085 no data at all), 1 with garbled data (10082).
- So roughly **4 in 70 sampled stemez physics items have a wrong or impossible key (6%, 95% CI 2–14%)**, and about 1 in 10 has some defect.
- **Random sample of 40 of the 724 Chemistry and PhysicalChemistry items**: 1 likely wrong key (3792, I₂ dissociation constant keyed at half the value the given data produce, as if the symmetry number were dropped); the other 39 check out.
- **Random sample of 40 of the 498 Biology and Genetics items**: no wrong keys. One more question (3463) contains its own worked solution.
- **Random sample of 40 of the 560 Business items**: 1 wrong key (469, keyed total costs as NNP), 1 question cut off before its data (411), 1 ambiguous percent base (594).
- **Random sample of 40 of the 400 Economics items**: 1 key printed 1000× too large (7003; all options share the slip).
- **Random sample of 30 of the 217 ElectricalMachines and ElectronicCommunications items**: 1 key 10× too large with no correct option (11958, four aces), 1 key we could not reproduce (12157, generator efficiency 92.8% vs keyed 92.0%), 2 minor.
- **All 17 OrganicChemistry items**: 2 with no correct option (3658, Atebrin's empirical formula keyed without its nitrogen; 3917, boiling-point order with neopentane above 2,3-dimethylbutane).
- **Random sample of 30 of the 305 Psychology items**: no wrong keys (conceptual questions; one skewness calculation checks out).
- **Engineering samples (Thermodynamics 30 of 169, FluidMechanics 25 of 65, HeatTransfer 20 of 66, TransportPhenomena 20 of 148)**, steam, refrigerant and humid-air properties from CoolProp: thermodynamics had no wrong keys (one question is missing a number); 11758 keys the head loss itself when the question asks for its change (under 1 m); 11534 has every option about 10× too small; 11755's key is twice the value we get.
- **Random sample of 30 of the 70 MachineDesign items**: 21 could be recomputed from the question alone (9 need bearing, chain, rope or material tables that are not given) and 19 of those match. 12176 has no correct option (an Euler column that the same textbook's method, which reproduces 11548 exactly, puts at 2.61 in, beyond every option); 11947's key (25.8 Hz) is not reproducible (we get 23.0 Hz); 11410 refers to a table that is missing.
- **Random sample of 30 of the 60 ComputerScience items**: the worst subject. 3 keys with no correct option (10709 swaps two values; 10581 has the last hex digit wrong; 10541 is undefined behaviour and the key matches no evaluation order), 1 item with four correct options (10402: four of the FORTRAN sort routines sort correctly, checked by running them), 1 with two correct (10703), 1 that asks for two answers given in separate options (10440).

| Sample | Items read | Wrong or impossible key | Two or more correct options |
|---|---|---|---|
| Physics | 40 | 2 | 1 |
| Optics, Mechanics, Electromagnetics, Circuits | 30 | 2 | 0 |
| Chemistry, PhysicalChemistry | 40 | 1 | 0 |
| Biology, Genetics | 40 | 0 | 0 |
| Business | 40 | 1 | 0 |
| Economics | 40 | 1 | 0 |
| ComputerScience | 30 | 3 | 2 |
| ElectricalMachines, ElectronicCommunications | 30 | 1 | 0 |
| OrganicChemistry (all items) | 17 | 2 | 0 |
| Psychology | 30 | 0 | 0 |
| Thermodynamics | 30 | 0 | 0 |
| FluidMechanics | 25 | 1 | 0 |
| HeatTransfer | 20 | 1 | 0 |
| TransportPhenomena | 20 | 0 | 0 |
| MachineDesign | 30 | 1 | 0 |
| **Total** | **462** | **16 (3.5%)** | **3** |

Every stemez subject has now been sampled.
- Lost minus signs: 22 stemez questions print a minus sign as `\rule{1em}{1pt}`; in several (e.g. 9179, 10187, 10321, 10037) the options then carry exponents of the wrong sign.
- Whole-dataset screens: no item has an option identical to its keyed option. Of 357 groups of identical questions, one pair has the same options but different keys (6491 Antibiotic therapy vs 6492 Amputation).
