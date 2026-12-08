# Do models agree with MMLU's wrong keys? (2026-12-08, preliminary)

Data: PromptEval (Polo et al., arXiv 2405.17202; `PromptEval/PromptEval_MMLU_correctness` on Hugging Face): per-question correctness of 15 open models on the MMLU test set under 100 prompt templates each. `example_i` is the MMLU test index (checked on elementary_mathematics 372 and 179 and anatomy 55 in `PromptEval_MMLU_full`, where Llama-3-70B-Instruct answers 421, 56 and "outward", the right answers, and is scored wrong).

For each of our 73 MMLU items with a wrong key or no correct option (`benchmark_errata.csv`), "match" = share of the 100 templates in which the model's answer equals the key. Coverage: 61 items, 286 of 375 subject × model files (the rest hit the datasets-server rate limit).

| model | wrong-key items | matches wrong key | accuracy, same subjects | no-correct-option items | matches key |
|---|---|---|---|---|---|
| Llama-3-70B-Instruct | 48 | 13% | 75% | 11 | 15% |
| Mixtral-8x7B-Instruct | 48 | 11% | 67% | 10 | 33% |
| Llama-3-8B-Instruct | 35 | 25% | 67% | 11 | 38% |
| Falcon-180B | 48 | 19% | 65% | 10 | 48% |
| Gemma-7B | 48 | 18% | 62% | 11 | 40% |
| Llama-3-8B | 48 | 18% | 62% | 11 | 22% |
| Merlinite-7B | 48 | 18% | 61% | 11 | 30% |
| Mistral-7B v0.1 | 48 | 21% | 59% | 11 | 50% |
| Mistral-7B-Instruct v0.2 | 48 | 10% | 57% | 11 | 30% |
| Flan-UL2 | 48 | 15% | 54% | 11 | 42% |
| Flan-T5-XXL | 48 | 19% | 53% | 10 | 22% |
| Falcon-40B | 48 | 21% | 51% | 10 | 49% |
| CodeLlama-34B-Instruct | 47 | 13% | 51% | 11 | 46% |
| Gemma-7B-it | 48 | 19% | 48% | 11 | 23% |
| Flan-T5-XL | 48 | 27% | 48% | 11 | 20% |

**Reading:** every model matches the wrong keys far less often (10–27%) than it is right elsewhere (48–75%), so these items mostly take points away from models that answer correctly; there is no sign of models having memorised the wrong keys as a group. Of the 50 wrong-key items covered, 25 are matched less than 10% of the time across models.

**Items to re-check** (mean match across models ≥ 0.4; L70 = Llama-3-70B-Instruct's match rate): astronomy 4 (0.91, L70 1.00), conceptual_physics 34 (0.85), high_school_computer_science 41 (0.80, L70 1.00), high_school_computer_science 9 (0.76, L70 1.00), elementary_mathematics 179 (0.72, L70 0.00), conceptual_physics 71 (0.63), college_mathematics 18 (0.60), computer_security 53 (0.47), electrical_engineering 28 (0.45, L70 0.98), econometrics 58 (0.43, L70 1.00), electrical_engineering 141 (0.41); no-correct-option: high_school_psychology 418 (0.85), nutrition 298 (0.81, L70 1.00), high_school_mathematics 249 (0.64). Where the strongest model agrees with the key in every template, either our reading is wrong or the models share the same mistake; these should be re-read before being relied on. (elementary_mathematics 179 is a case of the second kind: 8 • (−7) • (−1) = 56, Llama-3-70B answers 56, weaker models pick the keyed −63.)

## Re-check of the 14 items (2026-12-08, question text from `cais/mmlu`)

- **Flag confirmed (11):** elementary_mathematics 179 (8 • (−7) • (−1) = 56; keyed −63), astronomy 4 (the keyed option reads "A and D"), conceptual_physics 34 (option C, "a clock on the Sun's surface runs faster", is false) and 71, college_mathematics 18, computer_security 53, electrical_engineering 28 and 141, econometrics 58, nutrition 298, high_school_mathematics 249.
- **Downgraded to doubtful (3):** high_school_computer_science 41 and 9 (Python 2 `print` under "In Python 3"; the keyed answer is the intended one) and high_school_psychology 418 ("body location in space" fits the keyed kinesthetic receptors). The errata table now has 2,058 rows that affect scoring.
- **Likely memorisation:** on three confirmed wrong keys the strongest model picks the keyed answer in almost every template although no correct method produces it: electrical_engineering 28 (step-up chopper 110 V → 150 V; duty cycle 1 − 110/150 = 0.27, keyed 0.67, which no standard formula gives; Llama-3-70B 98%), econometrics 58 (Durbin–Watson near 0 means autocorrelation near +1; keyed −1; Llama-3-70B 100%) and astronomy 4 (the self-referential "A and D"; Llama-3-70B 100%). Picking an answer that reasoning cannot reach, consistently across 100 prompt formats, is what one would expect if the answer letter was seen in training.
