# MMLU's errors in its multilingual versions (Global-MMLU, MMMLU)

Two widely used multilingual versions of MMLU translate its test set question by question:

- [Global-MMLU](https://huggingface.co/datasets/CohereLabs/Global-MMLU) (Cohere Labs; 42 languages, about 660K downloads), with `sample_id` = `subject/test/index`, and its 400-question [Global-MMLU-Lite](https://huggingface.co/datasets/CohereLabs/Global-MMLU-Lite).
- [MMMLU](https://huggingface.co/datasets/openai/MMMLU) (OpenAI; 14 languages, professional human translators), where `Subject` + `Unnamed: 0` is the MMLU subject and test index.

We looked up the 141 MMLU test problems in `../mmlu/all_issues_by_subject.csv` (70 wrong keys or questions with no correct option, plus missing text, two correct options, garbled options and doubtful keys) on 2026-12-08, via the Hugging Face datasets-server:

- **Global-MMLU keeps all 141 with the same key** in English, French and Swahili (`answer` checked by `sample_id`).
- **MMMLU keeps all 141 with the same key** in French and Chinese (rows fetched at the Global-MMLU row position; `Subject` and `Unnamed: 0` matched the MMLU subject and index for every item, and spot checks of the question text agree. For example, French elementary_mathematics 179 asks to simplify 8 • (−7) • (−1), keyed −63, and 365 + 56 is keyed 309).
- 33 of the 141 are in Global-MMLU's human-annotated subset. Annotators labelled them culturally sensitive or agnostic and left the key unchanged; that review was about cultural sensitivity, not correctness.
- **5 are in Global-MMLU-Lite** (400 questions per language): 4 wrong keys (high_school_psychology 309, miscellaneous 647, virology 91, virology 135) and one with two correct options (nutrition 88). They are in all of its languages.

So each translation multiplies the known MMLU errors by its number of languages. Fixing the English key once and propagating the index would fix them everywhere. Reasons and correct answers are in `../mmlu/` (reported at aryopg/mmlu-redux#9).

`carried_over.csv`: one row per problem with the key in each copy, the Global-MMLU annotation flag and Lite membership.

Reported for MMMLU at [openai/simple-evals#143](https://github.com/openai/simple-evals/issues/143). Global-MMLU has no public GitHub repository, and its Hugging Face discussions need a CAPTCHA, so it is not reported separately.
