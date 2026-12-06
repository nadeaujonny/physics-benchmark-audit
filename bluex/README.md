# BLUEX (Brazilian university entrance exams, UNICAMP and USP/Fuvest 2018–2024)

Source: github.com/portuguese-benchmark-datasets/BLUEX, `data/bluex_dataset.zip` (1,116 questions in this release).

Scope: every question without an associated image whose subjects include mathematics, physics or chemistry — 192 questions (160 mathematics/physics, 32 chemistry) — re-solved by hand.

- **2 wrong keys:** USP_2021_5 (keyed A, `V = P + 0,06`; correct D, `V = P/0,94`, as published resolutions of Fuvest 2021 also give) and UNICAMP_2018_38 (keyed C; the Principia's wording makes it A).
- **3 extraction defects that make the item unanswerable or wrong as printed:** a lost square-root sign (UNICAMP_2018_27), a lost digit in a circle's equation (UNICAMP_2019_69), and three identical options after inequality symbols were dropped (USP_2020_79).
- 2 annulled questions are kept with `answer: null`.
- The other 185 keys check out.

Details in `issues.csv`. Reported as https://github.com/Portuguese-Benchmark-Datasets/BLUEX/issues/4.
