# SciEval (OpenDFM): physics, validation split

Source: github.com/OpenDFM/SciEval, `scieval-valid.json` (1,441 items; the test split's answers are withheld). The physics items in this split are 164 multiple-choice questions adapted from Socratic Q&A, with four generated options each.

Method: all 164 read; every numeric item recomputed in Python (g = 9.8 m/s²).

- **9 wrong keys** (`physics_valid_key_errors.csv`), about 5.5%. In all 9 the correct value is not among the options, so the item cannot be answered as keyed. Examples: ΔKE of a 5 kg object going 5 → 10 m/s keyed 375 J (it is 187.5 J); mgh for 33 kg raised 89 m keyed 27,782.6 J (28,782.6 J); a disk's angular velocity keyed 2π times too large.
- **4 ill-posed items** (`physics_valid_other_issues.csv`): missing data (1282, 1364, 1434) or a keyed direction 180° off (1294).
- The remaining 151 keys check out.

Chemistry (643 SocraticQA items in the same split): a seeded random sample of 40 (seed 20261205) read and the numeric ones recomputed. All 40 keys right; 2 items flawed: 1074 asks about "this molecule" with no molecule given, and 1170 (2Fe + O2 → 2FeO) is both a combination reaction (keyed) and a redox reaction (option C).

Biology (254 SocraticQA items): a seeded random sample of 30 (seed 20261205). 1 wrong key: 539 keys "Genetic drift doesn't affect the Hardy-Weinberg equilibrium", but drift in a finite population is one of the forces that break it. 2 doubtful: 383 keys lysogeny ("remains dormant") as what happens in viral replication; 384 keys "by being warm-blooded" over "blubber for insulation" for how whales control temperature.

## Dynamic physics subset (`dynamic_phy.json`)

890 generated items: 89 question templates × 10 numeric variants. 27 templates whose answer follows from one standard formula (270 items) were checked first with `dynamic_physics_check.py` (a key counts as right when it equals the computed value up to a power-of-ten unit factor) plus the heat-pump template by hand:

- **11 templates (110 items) are keyed wrong in every item** (`dynamic_physics_template_errors.csv`): the field at the center of a square loop (keys are exactly half), of a rectangular loop (keys about half), and of a multi-turn circular coil (keys are 1/π of μ0NI/2R); light deflection "according to General Relativity" keyed at the Newtonian half, 2GM/(c²b); and the CMB temperature from a peak frequency computed with Wien's wavelength law (and the question asks for a wavelength while the options are temperatures). Three more found in a third pass: supernova gravitational-wave energy keyed at 10% of Mc² when the question says 1%; neutron-star gravitational-wave frequency keyed 2√2 too high (half the separation used); and a Clausius–Clapeyron question repeated word for word 10 times with 10 different keys, none matching the 14.8 kJ/mol the data give. A fourth pass added the water-formation enthalpy template, keyed with the wrong sign for an exothermic reaction. A last pass over the remaining templates added two plasma templates: mass density keyed 1e19 too small (the exponent of n dropped), and electron density computed from the EM-wave frequency instead of the plasma frequency. In 107 of the 110 the correct value is not among the options.
- **23 more templates (230 items) cannot be answered from the data given** (`dynamic_physics_illposed_templates.csv`): missing quantities, undefined targets, or premises such as a present-day CMB temperature of 4.9 K.
- **1 template is physically impossible** (10 items): the heat pump exhausts less heat to the hot reservoir than it takes from the cold one.
- **Duplicate options:** 16 items list the same option text twice; in 5 of them (451, 470, 473, 474, 479) the keyed value appears under two letters, so the second letter is marked wrong.
- **Duplicates:** 102 items of `dynamic_phy.json` fall into 38 groups of word-for-word identical questions (64 extra copies; template 100–109 is one question 10 times). Only the 770 group has conflicting keys.
- The other 23 templates (230 items) are consistent; 3 items of the specific-heat template differ only by option rounding to two decimals.
- A second batch of 15 templates (two of them the deflection and CMB templates above) a third batch of 6 (three of them listed above; stored inductor energy and vortex flux are consistent; the Kepler-orbit template is ambiguous) and a fourth batch of 4 (enthalpy, listed above; plasma density from 5.7 GHz and stored field energy are consistent; the Boyle-temperature template is ill-posed) (helix and finite wires, adiabatic work, Clausius–Clapeyron, Schwarzschild radius, thruster specific impulse, thrust and power) is consistent. The argon-plasma density template (490–499) plugs the frequency in MHz straight into ω_p, without 2π, so its keys are (2π)² ≈ 39.5 times too small if "2.8 MHz" means an ordinary frequency (doubtful, not counted).

## Dynamic chemistry subset (`dynamic_chem.json`) and its scorer

2,000 generated fill-in items (molecular formula, weight, SMILES, name, atom count). Every item whose subject is a molecular formula or a SMILES string was recomputed with RDKit (791 items: 330 weights, 303 atom counts, 158 formulas):

- **1 wrong key:** 959, the molecular weight of C(CCN)CC(C(=O)O)N (lysine), keyed 151.19; it is 146.19.
- **346 items have many correct answers but one reference:** 159 ask for "the SMILES expression of" a bare molecular formula (e.g. C10H22N2S) and 187 for "the name of" one. Any isomer is a correct answer, but `eval_dynamic.py` scores against the single stored structure (exact match and BLEU).
- **Scoring bug in `eval_dynamic.py`:** the exact-match line is `f"{d['answer'][0]}".lower() in d["pred"]`. It lowercases the key but not the prediction, so a correct formula or SMILES written normally ("C12H24O") never counts as an exact match.

## Split overlap

Exact full-text matches (whitespace and case normalized): 23 validation items (all reagent-selection) appear verbatim in `scieval-test.json`, so their answers are public. Inside the test split, 204 reagent-selection items fall into duplicate groups (102 extra copies).

Reported as https://github.com/OpenDFM/SciEval/issues/2.
