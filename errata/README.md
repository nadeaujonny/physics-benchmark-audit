---
license: cc-by-4.0
pretty_name: Benchmark Errata (hand-checked answer-key errors in 24 LLM benchmarks)
language:
- en
- zh
- ar
- id
- bg
- vi
- pt
tags:
- benchmark
- evaluation
- data-quality
- errata
- mmlu
size_categories:
- 1K<n<10K
configs:
- config_name: default
  data_files:
  - split: errata
    path: benchmark_errata.csv
---

# Benchmark Errata

**2,928 problems in 24 public LLM evaluation benchmarks, each found and checked by hand**: wrong answer keys, questions with no correct option or more than one, and questions that cannot be answered as written. **2,061 of them change how a model is scored** (1,716 wrong keys, 239 with no correct option, 106 with two or more correct options).

Every row says what the benchmark keys, what the answer should be where there is one, and why (a worked calculation or the fact that settles it). The findings for 23 of the 24 benchmarks were reported to their maintainers; the `reported_at` column links the issue.

## How the items were found
Questions were read and answered by hand. Calculation questions were recomputed in code. Automated screens (arithmetic re-checks, unit checks, duplicate-question comparisons, cross-benchmark answer matching) only produced candidates, and every candidate was then checked by hand. Random samples were drawn for subjects too large to read in full. The audit notes, samples and scripts are at https://github.com/nadeaujonny/physics-benchmark-audit.

## Columns
- `benchmark`, `item_id` (the benchmark's own id, row index or file:line), `subject`
- `category`: `wrong_key`, `no_correct_option`, `multiple_correct`, `unanswerable_or_flawed`, `doubtful`, `other_defect` (garbled or untranslated text, leaked answers, duplicate options, solutions attached to the wrong problem, and other defects). Assigned by keyword rules from each audit file's own label; `issue_type` keeps the original label.
- `affects_scoring`: true for `wrong_key`, `no_correct_option` and `multiple_correct`.
- `keyed`, `correct`, `reason`
- `reported_at`: the GitHub issue where the item was reported
- `source_file`: the file in the audit repository with full detail

## Counts by benchmark

| benchmark | total | affects scoring | wrong key | no correct option | multiple correct | unanswerable/flawed | doubtful | other |
|---|---|---|---|---|---|---|---|---|
| EXAMS | 729 | 602 | 579 | 9 | 14 | 54 | 6 | 67 |
| IndoMMLU | 486 | 427 | 351 | 61 | 15 | 24 | 33 | 2 |
| CMMLU | 288 | 233 | 196 | 14 | 23 | 1 | 1 | 53 |
| UGPhysics | 288 | 57 | 57 | 0 | 0 | 34 | 0 | 197 |
| ABench-Physics | 220 | 136 | 132 | 0 | 4 | 3 | 23 | 58 |
| ArabicMMLU | 207 | 206 | 186 | 18 | 2 | 0 | 0 | 1 |
| MMLU | 141 | 85 | 58 | 15 | 12 | 21 | 19 | 16 |
| MMLU-Pro | 88 | 57 | 15 | 37 | 5 | 10 | 8 | 13 |
| UGMathBench | 86 | 60 | 0 | 55 | 5 | 24 | 0 | 2 |
| PHYSICS | 57 | 17 | 16 | 0 | 1 | 3 | 0 | 37 |
| PhysReason | 56 | 3 | 3 | 0 | 0 | 0 | 0 | 53 |
| AGIEval | 50 | 24 | 10 | 12 | 2 | 0 | 0 | 26 |
| SciEval | 48 | 21 | 13 | 8 | 0 | 23 | 1 | 3 |
| BIG-bench | 38 | 37 | 19 | 0 | 18 | 0 | 1 | 0 |
| TheoremQA | 33 | 22 | 22 | 0 | 0 | 1 | 1 | 9 |
| MathOdyssey | 27 | 15 | 12 | 0 | 3 | 1 | 0 | 11 |
| SciBench | 27 | 13 | 13 | 0 | 0 | 0 | 0 | 14 |
| C-Eval | 12 | 12 | 6 | 5 | 1 | 0 | 0 | 0 |
| TAL-SCQ5K | 11 | 9 | 8 | 0 | 1 | 1 | 0 | 1 |
| ChemBench | 10 | 10 | 7 | 3 | 0 | 0 | 0 | 0 |
| PRISM-Physics | 9 | 7 | 7 | 0 | 0 | 0 | 0 | 2 |
| OlympiadBench | 9 | 3 | 3 | 0 | 0 | 2 | 0 | 4 |
| BLUEX | 7 | 4 | 2 | 2 | 0 | 0 | 0 | 3 |
| GAOKAO-Bench | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |

## Error rates

Where a section was read in full or sampled at random, the rate of scoring errors can be estimated (`error_rates_by_unit.csv`, Wilson 95% intervals). Of 26 sections read in full, 22 have 1–9% and three exceed 20%; pooled over all 30,754 questions read in full, 4.7% score wrongly.

![Scoring-error rate by benchmark section](error_rates.png)

## Using it
To score a model on a benchmark without its known errors, drop or re-key the rows with `affects_scoring` true. These are lower bounds: most benchmarks were sampled, not read in full, so absence from this table does not mean an item is correct. Questions that other benchmarks copy (MMLU into MMLU-Pro, MMMLU and Global-MMLU; MMLU-Pro into MMLU-ProX; EXAMS into ArabicMMLU) carry the same errors there; see `mmlu-multilingual/`, `mmlu-prox/` and `jais3-verified/` in the audit repository.

Compiled by Jonny Nadeau (https://nadeaujonny.github.io), December 2026.
