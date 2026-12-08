# How well did the Jais 3 "verified" benchmarks catch known errors?

The Jais 3 paper (Team IFM, [arXiv 2611.10224](https://arxiv.org/abs/2611.10224), November 2026) evaluates on "audited" copies of Arabic benchmarks, published as `IFM/*_verified` on Hugging Face. A test item was removed when all three of its LLM judges (GPT-5.6 Sol, Gemini 3.8 Flash, Claude Opus 5) reported a significant defect, and only items that baseline models got wrong were audited.

Their audit was released (2026-11-11) before ours of the same benchmarks were posted, so the two are independent. Our hand-checked errors make a test set for their filter (`comparison.csv`, checked 2026-12-08 via the datasets-server).

| Benchmark | Their removals | Our known errors | Removed by their audit | Still in the verified copy |
|---|---|---|---|---|
| [ArabicMMLU_verified](https://huggingface.co/datasets/IFM/ArabicMMLU_verified) | 765 of 14,455 test items (5.3%) | 205 (179 wrong keys, 18 no correct option, 8 other) | **181 (88%)** | 24 |
| [MMLU-ProX_verified](https://huggingface.co/datasets/IFM/MMLU-ProX_verified) (Arabic) | 68 of 11,759 (0.6%) | 87 (52 wrong key or no correct option) | **2 (2%)** | 85 (51 wrong key or no correct option) |

- **ArabicMMLU: the audit works well.** It caught 167 of the 179 wrong keys (93%) but only 7 of our 18 items with **no correct option**; those 11 make up nearly half of the 24 it missed: primary-school math where the right number is not offered (9255, 80 × 4 keyed 3200), and physics where the true value is missing (5017, momentum 14.1 not offered). A model forced to choose probably picks the keyed option as "closest", so the item never reaches the judges.
- **MMLU-ProX: the audit barely touched it.** It removed only 11758 (no correct option) and 10440 (asks for two answers). Physics had no removals at all. Most of our MMLU-Pro errors are computational (wrong numeric keys from TheoremQA, SciBench and the stemez engineering items), and the filter removed 9× fewer items here than in ArabicMMLU.
- Our lists are not complete, so these numbers measure recall on known errors, not the audit's precision. Whether their other ~580 ArabicMMLU removals are real defects was not checked.

Sources of our findings: `../arabicmmlu/` (mbzuai-nlp/ArabicMMLU#3) and `../mmlu-prox/` (weihao1115/MMLU-ProX#5).

Reported as [ifm-ai/gen-eval-arabic#2](https://github.com/ifm-ai/gen-eval-arabic/issues/2) (the Jais 3 evaluation framework).
