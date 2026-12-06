# Physics benchmark answer-key audit

Corrections for eight public physics and science benchmarks used to evaluate language models:
**205 wrong answer keys**, **175 problems whose worked solution belongs to a different problem**, and a list of unusable items. Every item was recomputed by hand from the problem statement; nothing was accepted on the basis of an automated flag alone.

| benchmark | wrong keys | other findings | estimated key-error rate (random sample) |
|---|---|---|---|
| [UGPhysics](https://github.com/YangLabHKUST/UGPhysics) (Xu et al. 2025), English split, 5,520 problems | 57 | 175 problems carry another problem's solution; 33 refer to a missing figure | 2 of 46 (4%, 95% CI 0.5–15%) |
| [PHYSICS](https://github.com/Zhengsh123/PHYSICS) (Zheng et al. 2025), English test set, 1,000 problems | 16 | 17 unusable questions or keys; 22 English answers still in Chinese | 5 of 40 (12.5%, 95% CI 4–27%) |
| [PRISM-Physics](https://github.com/Open-PRISM/PRISM-Physics-Code) (Zhao et al., ICLR 2026), 1,401 problems | 7 | 1 known error explained | not sampled |
| [PhysReason](https://github.com/zhang-xinyu-1204/PhysReason) (Zhang et al. 2025), 1,200 problems | 3 (in 2 problems) | 16 answers are leftovers of the translation prompt ("You are a good translator."), 13 answers still in Chinese, 1 incomplete key, ~12 slips in worked solutions that do not reach the key | 0 of 18 judged |
| [OlympiadBench](https://github.com/OpenBMB/OlympiadBench) (He et al. 2024), English open-ended physics, 236 text-only + 456 with images | 2 | 1 wrong unit field; the 14 answers not found in their own solutions were recomputed and the rest agree | not sampled |
| [SciBench](https://github.com/mandyyyyii/scibench) (Wang et al., ICML 2024), 580 college physics, chemistry and math problems | 13 | 4 keys the eval can never match (thousands commas, Unicode minus); 1 unit field wrong (km keyed as m); 3 of the 13 wrong keys have a correct `answer_latex` but a wrong `answer_number`, the scored field | 1 of 13 physics/chemistry; all 580 checked: 13 (≈2%) |
| [TheoremQA](https://github.com/wenhuchen/TheoremQA) (Chen et al., EMNLP 2023), 131 physics, 81 finance and 424 math questions (all without a figure) checked, 67 text solutions matched | 22 (5 physics, 2 finance, 15 math) | 7 questions unanswerable as written or not reproducible; 4 of the 22 contradict the dataset's own solution and in 3 more the own solution makes the same slip | 5 of 131 physics (≈4%); 15 of 424 math (≈3.5%); random 40-math sample: 1 |
| [ABench-Physics](https://github.com/inclusionAI/ABench/tree/main/Physics) (inclusionAI 2025), 400 hard problems rewritten by DeepSeek-R1; all 400 checked | 85 | 54 ill-posed; 22 probable; many errors from the rewrite changing the problem but not the answer | 85 of 390 judged (22%, 95% CI 18–26%); dynamic set (all 100 judged): 39 have a wrong or ill-posed variant |

**ABench-Physics (added 2026-12-05):** [ABench-Physics](https://github.com/inclusionAI/ABench/tree/main/Physics), 400 hard physics problems rewritten by DeepSeek-R1, best model 43%. All 400 static problems checked (390 judged): **85 keys are wrong** (22%, 95% CI 18–26%), 54 more items are ill-posed and 15 probably wrong. Many of the errors come from the rewrite changing the problem but not the answer. See [`abench-physics/`](abench-physics/); reported as [ABench #2](https://github.com/inclusionAI/ABench/issues/2).

**MMLU STEM subjects (added 2026-12-06):** all 2,606 test questions of MMLU's high-school and college physics, conceptual physics, astronomy, high-school and college chemistry, high-school and elementary mathematics, high-school statistics, electrical engineering and high-school and college biology read by hand and compared with MMLU-Redux 2.0: 46 problems Redux does not flag (17 wrong keys, 7 with no correct option, 22 other), e.g. a conceptual-physics item claiming ice slush makes water denser, an NMR item keyed to the reverse of its own statement, 14 + (−71) keyed 57, and ozone destruction keyed as a biotic factor. See [mmlu/](mmlu/); reported as [mmlu-redux#9](https://github.com/aryopg/mmlu-redux/issues/9).

**BIG-bench physics tasks (added 2026-12-06):** both physics tasks of [BIG-bench](https://github.com/google/BIG-bench) read in full. In `physics_questions`, 7 of 53 non-empty keyed answers are wrong (5 numbers, e.g. a hare's nap keyed 22.1 h when the tortoise's whole race takes 16.7 h; 2 units). In `physics` (choose the formula), 24 of 229 items have a second correct option or a keyed formula that does not fit (e.g. parallel-plate questions keyed to point-charge formulas). In `physical_intuition`, 2 of 81 keys are wrong (two protons miles apart keyed "gravitational"). The repository is archived, so these are recorded only here; see [bigbench/](bigbench/).

**BIG-Bench-Hard (added 2026-12-06):** independent re-check of BBH. We reproduced the already-reported geometric_shapes (50/250 rectangle/circle items keyed trapezoid/ellipse) and date_understanding (20/250, 13 with no correct option) problems from scratch, and confirmed them on [#20](https://github.com/suzgunmirac/BIG-Bench-Hard/issues/20). Fourteen other subtask files (3,396 items) checked clean with deterministic solvers. See [bbh/](bbh/).

**C-Eval (added 2026-12-06):** 748 of the 1,346 keyed validation questions (30 subjects) of [C-Eval](https://github.com/hkust-nlp/ceval) read (all science, math, computing, engineering, medical, economics, accounting and logic subjects): 12 problems in the current Hugging Face version, 5 wrong keys, 5 with no correct option, 1 with two correct and 1 wrong as printed (e.g. a vegetative-state item keyed "brainstem damaged", a heap-build item keyed to a heap the standard algorithm does not produce). See [ceval/](ceval/); reported as [ceval#100](https://github.com/hkust-nlp/ceval/issues/100).

**ArabicMMLU (added 2026-12-06):** all 258 Physics, 412 Math, 584 Natural Science, 554 Computer Science and 400 non-Egyptian Biology questions in [ArabicMMLU](https://github.com/mbzuai-nlp/ArabicMMLU) read and recomputed: 102 wrong or unanswerable keys (4.7%). The 534 questions copied from the Arabic EXAMS test set are much worse: 131 wrong keys (25%), including 18 of the 24 grade-12 biology items and 78 of 262 social-studies items. A whole-file screen for identical questions with different keys finds 7 more pairs. See [arabicmmlu/](arabicmmlu/); reported as [ArabicMMLU#3](https://github.com/mbzuai-nlp/ArabicMMLU/issues/3).

**ChemBench (added 2026-12-06):** a cross-model screen over the per-question results that [ChemBench](https://github.com/lamalab-org/chembench) ships in `reports/` (ten strong models; questions at most two get right while the rest agree on another answer) re-finds most of the keys already reported in chembench#866 and ten more: seven wrong keys and three keys that leave out a correct option. See [chembench/](chembench/); reported as [chembench#867](https://github.com/lamalab-org/chembench/issues/867).

**IndoMMLU (added 2026-12-06):** all 495 physics, 685 chemistry, 970 IPA and 845 biology questions of [IndoMMLU](https://github.com/fajri91/IndoMMLU) read: physics 24 wrong keys and 14 with no correct option (8%), chemistry 67 wrong keys and 17 with no correct option (12%; 38% of the grade-12 set); primary and junior-high science (IPA) 45 wrong keys, 4 with no correct option and 1 key that is not an option (5%); biology 49 wrong keys and 3 with no correct option (6%); identical questions keyed differently in other subjects. See [indommlu/](indommlu/).

**EXAMS (added 2026-12-06):** in [EXAMS](https://github.com/mhardalov/exams-qa)'s `parallel_questions.jsonl`, most physics links into the Hungarian set point to a different question (65–95% in hand-checked samples). Reading all 349 German physics questions and comparing keys across 506 translation links found 2 wrong keys (one French, one Spanish), 3 keys recorded as "@", and several items broken in extraction; all 604 Vietnamese physics and 307 Vietnamese chemistry questions read: 31 more wrong keys; identical questions keyed differently: 9 more; **Bulgarian physics and chemistry: at least 342 of 573 test keys wrong (whole exam papers keyed at chance level)**; Arabic (found through ArabicMMLU): 131 more (25% of the 534 Arabic test questions read), including 18 of the 24 grade-12 biology keys; 53 test questions fail a structural screen. 507 distinct wrong test keys in all. See [exams/](exams/).

**BLUEX (added 2026-12-06):** all 192 text-only math, physics and chemistry questions of [BLUEX](https://github.com/portuguese-benchmark-datasets/BLUEX) (UNICAMP and Fuvest 2018–2024) re-solved by hand: 2 wrong keys and 3 extraction defects that make items unanswerable as printed. See [bluex/](bluex/).

**SciEval physics (added 2026-12-05):** all 164 physics items of the [SciEval](https://github.com/OpenDFM/SciEval) validation split recomputed: **9 wrong keys** (≈5.5%), and in every one the correct value is not among the options; 4 more are ill-posed. In the generated `dynamic_phy.json` subset, of all 89 templates, 11 are keyed wrong in every item (110 items) and 23 more cannot be answered from the data given and 1 template has impossible numbers. See [scieval/](scieval/).

**GAOKAO-Bench (added 2026-12-05):** answer keys checked against each item's own published analysis for 1,548 of 1,781 objective items in [GAOKAO-Bench](https://github.com/OpenLMLab/GAOKAO-Bench): 1 wrong key (2022 全国甲卷 English reading, Sydney passage, D keyed for C) and 6 analyses that contradict a correct key; plus the earlier Math_I fill-in sign error. See [gaokao-bench/](gaokao-bench/).

**CMMLU: all 67 subsets (science, math, medical, technical, social-science, law, language, history and general knowledge) (added 2026-12-05):** all 11,582 questions read by hand in [CMMLU](https://github.com/haonan-li/CMMLU): **194 wrong keys** (1.7%; 91 in the 31 science, math, medical and general-knowledge files and 103 in the social-science, applied and humanities-adjacent files such as medicine, economics, public relations, sociology, construction management, Marxist theory, law, Chinese language, teacher qualification and the civil-service exam; e.g. Cassini keyed as plunging into Jupiter, the Yongle Encyclopedia keyed as compiled in Sichuan, Japan keyed as the home of tea, Qi Baishi's tadpole painting keyed as showing frogs, conspicuous consumption credited to Baudrillard) and 87 flawed or doubtful items (truncated stems, two or no correct options, duplicate options). Reported as [CMMLU #97](https://github.com/haonan-li/CMMLU/issues/97). Details in `cmmlu/`.

**Math (added 2026-12-05):** [UGMathBench](https://github.com/YangLabHKUST/UGMathBench) (Xu et al., ICLR 2025), the same group's math benchmark with 5,061 problems. Its keys hold up: 20 of 20 in a random sample were correct. The WeBWorK-to-text conversion, however, left 42 problems that its rule-based grader cannot mark correct. In 24, an answer blank was replaced by stray text or raw markup; 2 are code with no question; in 5, a multiple-choice answer was dropped from the key; in 11, the multiple-choice key is not among the listed options. See [`ugmathbench/`](ugmathbench/).

**AGIEval AQuA-RAT (added 2026-12-05):** the 254 math word problems in [AGIEval](https://github.com/ruixiangcui/AGIEval) (taken from DeepMind's AQuA-RAT test set) have **16 wrong labels** (≈6%; 4 of 30 in a random sample). In 12 of them the correct value is not among the five options. See [`agieval/`](agieval/); reported as [AGIEval #31](https://github.com/ruixiangcui/AGIEval/issues/31). A format screen of all AGIEval v1.1 files (`agieval/format_issues.csv`) adds 8 gaokao-english questions whose text gives away the answer letter, 5 items where the keyed option appears twice (so its twin is scored wrong), one gaokao-physics item whose keyed option is empty, and 443 items whose option labels are mixed between '(B)' and 'A.' styles.

**MathOdyssey (added 2026-12-05):** [MathOdyssey](https://github.com/protagolabs/odyssey-math) (Fang et al. 2024), 387 competition, high-school and college problems. Every problem where the shipped model answers disagree with the key (228) was read by hand and recomputed where needed: **12 wrong keys** (≈3%) and 15 other issues, mostly statements garbled in conversion (lost carets, e.g. 1991^{1992} printed as 19911992) so that the problem as written has a different answer or none. See [`odyssey/`](odyssey/); reported as [odyssey-math #6](https://github.com/protagolabs/odyssey-math/issues/6), [TAL-SCQ5K #1](https://github.com/math-eval/TAL-SCQ5K/issues/1), [ABench #2](https://github.com/inclusionAI/ABench/issues/2).

**TAL-SCQ5K (added 2026-12-05):** [TAL-SCQ5K](https://github.com/math-eval/TAL-SCQ5K), 10,000 single-choice competition problems (English and Chinese). Screening keys against each item's own analysis found **8 wrong keys**, all in the train splits; 7 contradict their own analysis. 3 more items are flawed. See [`tal-scq5k/`](tal-scq5k/); reported as [TAL-SCQ5K #1](https://github.com/math-eval/TAL-SCQ5K/issues/1), [ABench #2](https://github.com/inclusionAI/ABench/issues/2).

OlympiadBench math, text-only (674 English competition and 1,240 Chinese gaokao problems), passed the same screens almost cleanly. Every numeric key matches its own official solution, and 19 of 20 sampled keys re-solved correctly. The sample's 20th problem (2862) refers to a part (a) that the dataset doesn't include. Overall: 1 key wrong as written (zh 4659, `2^n +1 - 2` for 2^{n+1}−2), 2 questions that depend on a missing part (a) (1645, 2862), and 4 malformed keys. See `olympiadbench/math_findings.csv`.

UGPhysics' Chinese split uses the same `index` values. All 57 wrong English keys appear identically in the Chinese files, and so do the reused-solution groups, so every correction applies to both languages (checked 2026-12-05).

Each `confirmed_key_errors.csv` gives the problem id, the published key, the corrected value, and a one-line derivation.

## How the errors were found

1. **Arithmetic re-evaluation** (`code/ugcheck.py`, `code/prism_crosscheck.py`): find "numeric expression = number" steps in each worked solution, evaluate the expression with SymPy, and flag mismatches over 2% that are not powers of ten.
2. **Key vs. own solution**: a numeric key that never appears in its own solution.
3. **Duplicate solutions** (`code/screen_ugphysics.py`): group problems by identical solution text.
4. **Units** (`code/dimcheck.py`): give each symbol a few plausible dimensions and flag formula keys that cannot be made dimensionally consistent, or whose units can't match the quantity asked for.
5. **Cross-benchmark comparison** (`code/prism_crosscheck.py`): the three sets draw on the same source books (the "Major American Universities Ph.D. Qualifying Questions and Solutions" series), so matching problems across sets and comparing their answers finds errors and independently confirms corrections. 357 matched pairs, 257 agree; the disagreements were read one by one (`prism/cross_benchmark_pairs.csv`).
6. **UGPhysics vs. PHYSICS** (`code/ug_physics_crosscheck.py`, added 2026-12-05): the same comparison between the two benchmarks directly. 648 matched pairs; the disagreements that were not different sub-parts gave one more UGPhysics key error (3447) and six PHYSICS question defects.
7. **Units vs. the question** (`code/ug_dimcheck.py`, `code/ug_units_question_check.py`, added 2026-12-05): for UGPhysics formula keys, flag keys whose possible units can't match the quantity the question asks for. 182 such flags, each read by hand, gave 13 more UGPhysics key errors. Keys written as equations were checked for consistency between the two sides (`code/ug_equation_dimcheck.py`), which gave 9 more. Finally, `code/ug_key_vs_solution.py` compares each single-formula key with the last few formulas of its own solution, evaluated numerically at random points: 1,114 keys, 182 mismatches read by hand, 8 more; the same comparison for each part of multi-part keys (401 parts, 63 mismatches) gave 3 more (mostly a constant such as μ0, μB, ħ, ε or 1/V dropped between the solution and the key). The same idea applied to PRISM-Physics' final equations (`code/prism_dimcheck.py`, 103 flags read) gave 2 more. Several keys turned out to be an intermediate step of the solution rather than the answer, or to drop a factor that the solution itself keeps.
8. **Random samples** for rate estimates (`*/random_sample_*.csv`), worked by hand.

The automated checks produce leads, most of them false alarms; the CSVs here list only items that survived hand review.

CMPhysBench (Wang et al., ICLR 2026; 520 condensed-matter problems, only the first 100 with public answers): the 100 public keys passed the units and key-vs-solution screens (`code/cmphysbench_check.py`) with nothing to report. Matching them against UGPhysics found one more UGPhysics error (4400).

## Files

```
ugphysics/  confirmed_key_errors.csv  reused_solution_problems.csv  missing_figure_problems.csv  other_issues.csv  random_sample_48.csv
physics/    confirmed_key_errors.csv  other_issues.csv  untranslated_answers.csv  random_sample_40.csv
prism/      confirmed_key_errors.csv  other_issues.csv  cross_benchmark_pairs.csv
olympiadbench/ confirmed_key_errors.csv  other_issues.csv  checked_problems.csv  math_findings.csv  math_random_sample_20.csv
physreason/ confirmed_key_errors.csv  translation_artifacts.csv  untranslated_answers.csv  other_issues.csv  explanation_slips.csv  malformed_answers.csv  random_sample_30.csv
ugmathbench/ README.md  missing_blanks.csv  code_only.csv  dropped_mc_answer.csv  mc_key_not_option.csv  random_sample_20.csv
odyssey/    README.md  confirmed_key_errors.csv  other_issues.csv
tal-scq5k/  README.md  confirmed_key_errors.csv  other_issues.csv
abench-physics/ README.md  confirmed_key_errors.csv  other_issues.csv  probable_errors.csv
code/       ugcheck.py  screen_ugphysics.py  dimcheck.py  ug_dimcheck.py  ug_units_question_check.py  prism_crosscheck.py  prism_dimcheck.py  ug_equation_dimcheck.py  ug_physics_crosscheck.py  physreason_check.py  olympiadbench_check.py  olympiadbench_math_check.py  ugmathbench_check.py  odyssey_check.py  tal_scq5k_screen.py
```

Ids: UGPhysics `index` field of the English `.jsonl` files; PHYSICS `id` in `data/test.jsonl`; PRISM-Physics `file:id` (e.g. `05_cleaned_dag:1125`); PhysReason the problem folder name in `PhysReason-full.zip` (e.g. `cal_problem_00535`). The benchmark data themselves are not redistributed here; download them from the links above. Running the code needs Python 3 with sympy (and antlr4-python3-runtime 4.11), numpy and scikit-learn.

## Related work

Ansari et al., "How Good Are Frontier Models at Physics?" (arXiv 2609.13009; [github.com/Allliance/physics-benchmarks](https://github.com/Allliance/physics-benchmarks)) audited 100-problem samples of UGPhysics and PRISM-Physics, among others. Their 18 UGPhysics and 26 PRISM-Physics benchmark-error labels do not overlap the errors listed here. They did not audit Zheng et al.'s PHYSICS.

## Status

Reported to the maintainers on 2026-12-05: [UGPhysics #6](https://github.com/YangLabHKUST/UGPhysics/issues/6), [PHYSICS #3](https://github.com/Zhengsh123/PHYSICS/issues/3), [PRISM-Physics #1](https://github.com/Open-PRISM/PRISM-Physics-Code/issues/1), [PhysReason #5](https://github.com/zhang-xinyu-1204/PhysReason/issues/5), [OlympiadBench #22](https://github.com/OpenBMB/OlympiadBench/issues/22) (also 2026-12-05), [UGMathBench #1](https://github.com/YangLabHKUST/UGMathBench/issues/1), [SciBench #10](https://github.com/mandyyyyii/scibench/issues/10), [TheoremQA #6](https://github.com/wenhuchen/TheoremQA/issues/6), [AGIEval #31](https://github.com/ruixiangcui/AGIEval/issues/31), [odyssey-math #6](https://github.com/protagolabs/odyssey-math/issues/6). The missing-figure list for UGPhysics adds to its existing issue [#3](https://github.com/YangLabHKUST/UGPhysics/issues/3).

The screening code and the re-derivations were done with Claude (Anthropic); Jonny Nadeau reviewed the results. Corrections and disagreements are welcome as issues.

## License

Code: MIT. Tables: CC BY 4.0.
