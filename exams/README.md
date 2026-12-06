# EXAMS (mhardalov/exams-qa): multilingual high-school exam questions

Source: github.com/mhardalov/exams-qa, `data/exams/cross-lingual/test.jsonl.tar.gz` (19,736 questions, 16 languages) plus the train/dev splits and `data/exams/parallel_questions.jsonl`.

## 1. Physics links to Hungarian in `parallel_questions.jsonl` mostly point to a different question

The file pairs each question with its translations. For physics, links into the Hungarian set are mostly wrong. In hand-checked random samples (`parallel_links_hungarian_physics_sample.csv`):

| pair | physics links | sampled | linked to a different question |
|---|---|---|---|
| German → Hungarian | 263 | 40 | 26 (65%) |
| Spanish → Hungarian | 137 | 20 | 19 (95%) |
| Croatian → Hungarian | 134 | 20 | 14 (70%) |

Example: the German item 78c847be (α/β/γ in an electric field) is linked to a Hungarian question about a satellite raised to a higher orbit. Links between the other languages of the same pool (German, French, Spanish, Croatian, Serbian, Italian) are consistent: comparing keyed answers across 506 German-to-other physics links found the same question every time except one German–Spanish pair (789264be ↔ 78e6bfc8). Economics and geography links to Hungarian also look right in the sample, so the problem seems confined to Hungarian physics.

## 2. Answer keys (physics, read by hand)

All 349 German physics test questions were read and re-solved, and the keyed answers of the 506 German↔French/Spanish/Croatian/Serbian/Italian physics links were compared. Key problems (`physics_key_issues.csv`):

- **French 77ac7b84** keyed α for the smallest acceleration in an electric field; it is γ (the German and Spanish versions are keyed γ).
- **Spanish 78e6f056** (ball dropped from 10 m rebounds to 5 m): the translation lost "half" from all three options, so as printed the answer is "less than before" (A), but the key is C ("the same as before").
- **3 questions keyed "@"** (German 7898e618 → h/2, German 78abdfc0 → 2R, Serbian 79256e76 → 3 m/s²).
- 2 stems lost in extraction (German 789264be is just "U"; 78cbe036 lost the isotope and decay type), 2 questions with two identical options after symbols were dropped (German 787734f0, French 722f893a), and one option that refers to "A or B" by position although option order is shuffled (786f67a2 and its translations).

The other German physics keys check out.

## 3. Structural screen of the whole test split

`test_format_issues.csv`: 53 of 19,736 test questions have a structural problem: 37 where the keyed option's text appears twice (so another letter is equally correct), 13 with other duplicate options, and 3 whose key is not one of the option labels. Most are Vietnamese (20) and Turkish (7).

Reported as https://github.com/mhardalov/exams-qa/issues/4.
