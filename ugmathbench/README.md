# UGMathBench

[UGMathBench](https://github.com/YangLabHKUST/UGMathBench) (Xu et al., ICLR 2025; the same group's math sibling of UGPhysics) has 5,061 undergraduate problems converted from WeBWorK, each in three randomized versions. Its headline metric, Effective Accuracy, counts a problem only if all three versions are answered correctly.

## Summary

**The answer keys are sound. The problems are in the conversion.** In a random sample of 20 single-answer numeric problems, all 20 keys were correct when recomputed by hand (`random_sample_20.csv`). The WeBWorK engine computed the keys, so this is expected.

The conversion from WeBWorK pages to text left **42 problems (0.8%) that the rule-based grader (`judge_rule.py`, the paper's metric) cannot score as correct for a model that follows the prompt**. In almost all of them every version is affected, so the problem is lost for Effective Accuracy. The hybrid grader the README now recommends (MARJ) sends rule-based failures to an LLM judge. That judge may rescue a few of the multiple-choice cases, but it still compares against the same key and problem text.

| file | problems | what is wrong |
|---|---|---|
| `missing_blanks.csv` | 24 | The key expects more answers than the text has `[ANS]` blanks. A blank was replaced by stray text (`-3*R1+R3-3*R1+R3` in 9 problems, `R2 R2` in 4, `⇒ ⇒` in 2), by raw WeBWorK markup (`<answer %%IDPREFIX%%… text>` in 4, `<OPTIONS …>` in 1), or a whole sub-question was dropped (Linear_algebra_0120/0123/0124/0126/0127 lose part (b) but keep its key). The prompt tells the model to give N answers, and the grader requires exactly N. |
| `code_only.csv` | 2 | The problem text is a Sage/JavaScript applet with no question in it (Calculus_-_multivariable_0488, Trigonometry_0163). |
| `dropped_mc_answer.csv` | 5 | The key leaves out a multiple-choice answer, and the `MCS` type label slides onto a numeric answer. Example: Linear_algebra_0202 asks "does the inverse exist? [ANS]" and then for the 9 entries. The key is the 9 entries only, with the first one ("1") typed as a Yes/No choice. A model that answers "Yes" plus 9 entries gives 10 answers and is marked wrong. The other four are Linear_algebra_0194 (symmetric / skew-symmetric choices dropped), 0208 (choice C dropped), 0228 ("not diagonalizable" dropped) and 0500 ("unique" dropped). The numeric parts of all five keys were recomputed and are correct. |
| `mc_key_not_option.csv` | 11 | A multiple-choice key is not among the options shown to the model, and `judge_MC_single` is an exact string match. Details below. |

The multiple-choice cases:

- **Calculus_-_single_variable_0824.** Key "monotone decreasing"; the options are increasing, nonincreasing, nondecreasing, cannot be determined.
- **Differential_equations_0265.** Key "SYMBIOSIS" is correct for x' = 0.4x + 1.5y, y' = 0.5x − 0.6y (both cross terms positive). The options list only Competition and Predator-prey.
- **Differential_equations_0219 (v1) and Linear_algebra_0324.** The only option listed is "Linearly dependent", but the key includes "LINEARLY INDEPENDENT". The keys are correct: 12cos3θ = 48cos³θ − 36cosθ; t and \|t\| are independent; e^{12x} and e^{12(x−1)} are dependent.
- **Linear_algebra_0004.** Key "≠"; the options are "equals" and "is not equal to". The value 55/7 is correct.
- **Calculus_-_single_variable_0595 (v2, v3).** The keys are "converges" and "diverges"; the options are "convergence" and "divergence". The problem text itself asks for the words "converges or diverges".
- **Calculus_-_multivariable_0325.** The key is cut at the apostrophe: "The discriminant doesn".
- **Probability_0289.** The option is cut: "Biolog".
- **Calculus_-_multivariable_0079, Differential_equations_0290, Number_theory_0008.** The option text was split at commas, so the key, which contains a comma, is not one option. The 0079 key itself is correct: collision at (2,2,1) at t = −1.

What was checked and found clean: no problem has a missing or empty key in all three versions, the three versions are genuinely randomized (no hard-coded answers), and no answer type is missing. The other 146 problem versions (49 problems) where the blank count and the key count differ are mostly layout duplication (a matrix table rendered twice, or `[ANS]` tokens inside option lists). They were not hand-checked and are not counted above.

## Reproduce

`python code/ugmathbench_check.py <folder with the 16 subject .json files> <out folder>` regenerates the four CSVs. The data are on Hugging Face at [UGMathBench/ugmathbench](https://huggingface.co/datasets/UGMathBench/ugmathbench). Every flagged problem was read by hand.

## Status

Reported 2026-12-05 as [UGMathBench #1](https://github.com/YangLabHKUST/UGMathBench/issues/1).
