# MMLU-ProX: problems carried over from MMLU-Pro

[MMLU-ProX](https://huggingface.co/datasets/li-lab/MMLU-ProX) (Xuan et al., EMNLP 2025) translates MMLU-Pro into 29 languages, 11,829 questions each, after "expert review". Its `question_id_src` field gives the MMLU-Pro id of every question, so each problem we found in MMLU-Pro (`../mmlu-pro/`) can be looked up directly.

Checked 2026-12-08 against the English test split (via the Hugging Face datasets-server), comparing question text, options and key with MMLU-Pro (`carried_over.csv`).

- Of the 89 MMLU-Pro items in our lists, MMLU-ProX keeps 88.
- **87 known problems are still present.** 67 items are identical to MMLU-Pro. The other 20 had only spacing, hyphenation or option-numbering touch-ups (e.g. "thesurface" → "the surface"), with the same options and key.
- Among the 87: **52 wrong keys or items with no correct option**, plus 1 doubtful key. The rest are items with two or more correct options, missing data, keys we could not reproduce, and answers given away in the question.
- **2 resolved:** the duplicate frostbite question (MMLU-Pro 6491/6492, same options, keys G and F). MMLU-ProX drops 6492 and re-keys 6491 to F (Amputation), the original MMLU key.
- The Chinese split carries the same key index as the English one for all 88 items, so the errors are in every language, not only English.
- **MMLU-ProX-Lite** (658 questions per language) contains 4 of them: 9382 (wrong key), 11958 (no correct option), 10703 (two correct options), 3463 (answer in the question).

Reasons and correct values for each item are in `../mmlu-pro/issues.csv` and `../mmlu-pro/stemez_and_duplicates.csv`.

Reported as [weihao1115/MMLU-ProX#5](https://github.com/weihao1115/MMLU-ProX/issues/5).
