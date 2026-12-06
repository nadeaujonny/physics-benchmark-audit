# IndoMMLU (fajri91/IndoMMLU)

14,981 Indonesian school-exam questions scraped from quiz and exam websites (`data/indoMMLU.csv`).

## Fisika (all 495 read)

Every physics question was read and the computational ones recomputed (`fisika_issues.csv`): **24 wrong keys and 14 questions with no correct option** (8% of the subject), plus one item whose options belong to another question. Examples:

- 6852: a wire cut in half and the halves put in parallel draws 4 × 0.5 A = 2 A; keyed 6 A.
- 7127: string 80 cm, 0.016 kg, 800 N: v = 200 m/s, f1 = 125 Hz; keyed 200 Hz.
- 7093: mixing 100 g at 80 °C with 200 g at 40 °C gives 53.3 °C; keyed 72.3 °C.
- 7145: F = qvB = 2 · 3000 · 20 = 120 000 N; the options run 0.012–120 N.

Other observations: 6995–7000 are statistics questions labelled Fisika; 6906–6915 are machine-translated duplicates of 6806–6815, and two of them (6907, 6910) are keyed differently from their originals.

## Kimia (all 685 read)

Every chemistry question was read and the computational ones recomputed (`kimia_issues.csv`): **67 wrong keys and 17 questions with no correct option** (12% of the subject). The errors are concentrated in the high-school sets: 33 of the 86 grade-12 questions (38%) and 19 of the 130 grade-10 questions are affected, against 26 of the 398 university-entrance (Seleksi PTN) questions. Examples:

- 7293: CaCO3 keyed "calcium hydroxide".
- 7443 and 7467 are the same question; 7443 keys HNO3/H3PO4 as "hydrochloric and sulfuric acid", 7467 is keyed correctly.
- 7461 and 7464: a pH 4 acetate buffer needs 100 mL of 0.05 M sodium acetate; both keyed 1 mL.
- 7476: 5 A for 20 min deposits 1.43 g Na; keyed 2.35 g.
- 2483: Kc computed from moles instead of concentrations (keyed 0.05, correct 0.025).
- 2600: "the pH of pure water stays 7 when heated" keyed as true.

## IPA (all 970 read)

The primary- and junior-high science questions (`ipa_issues.csv`): **45 wrong keys, 4 questions with no correct option, and one key (4223, E) that is not among its four options** (5%). Examples:

- 3612: Earth lies between Mars and Jupiter (keyed); 3614: 2009 keyed as a leap year.
- 3772: human hearing keyed as 20–10,000 Hz.
- 3883: molten rock inside the Earth keyed "lava"; 3888: the Sun keyed as mostly hydrogen and oxygen.
- 3961: 500 N on 1000 kg keyed 1 m/s².
- 4061: a 3:1 cross with 48 offspring keyed 3 recessive instead of 12.
- Several twins disagree: 3930/4032 (keyed spermatogonium as the first haploid stage) are wrong both times, 4162 keys Saturn as having the most moons and 4181 keys Jupiter.

A dataset-wide check for keys that are not among the listed options found only two: 4223 (IPA) and 14150 (Bahasa Indonesia, key D with options A–C).

## Biologi (all 845 read)

`biologi_issues.csv`: **49 wrong keys and 3 questions with no correct option** (6%); 32 of the 52 are in the university-entrance (Seleksi PTN) set. Examples:

- 3294: beriberi keyed as riboflavin deficiency (it is thiamine).
- 3089: salivary ptyalin keyed as breaking peptone into amino acids.
- 3214: Louis Pasteur keyed as the supporter of spontaneous generation who used broth (it was Needham; 3215 keys Pasteur as the refuter).
- 3477: Nitrosomonas keyed as the nitrogen-fixing symbiont of legumes.
- 3305 and 3483 are the same question with different keys (D and B); neither is right.

## Identical questions keyed differently

17 groups of questions with the same text and options carry different keys; most are in the regional-language subjects. Clear cases are in `duplicate_conflicts.csv`.

Reported as https://github.com/fajri91/IndoMMLU/issues/1.


## Ekonomi (2026-12-06)

All 488 Ekonomi questions read. Found 24 wrong keys and 5 questions with no correct option (6%), plus 1 doubtful. See [ekonomi_issues.csv](ekonomi_issues.csv). Examples:
- 9779: excess money supply is keyed to *buying* securities.
- 9785: shares with voting rights are keyed as preferred shares.
- 9774: NNI is keyed to the NNP figure.
- 9575 and 9594 are the same question with different keys.


## Geografi (2026-12-06)

All 490 Geografi questions read, 294 of them Seleksi PTN (SBMPTN-style). Found:
- 21 wrong keys
- 1 question with no correct option
- 2 missing figures
- 2 garbled by machine translation
- 5 doubtful

Two cases are typical. In 985, 3 cm at 1:150,000 is keyed 3,000 m. Items 828 and 939 are the same assertion-reason item with different verdicts. See [geografi_issues.csv](geografi_issues.csv).


## IPS (2026-12-06)

All 599 IPS (primary and junior-high social studies) questions read. Found 19 wrong keys and 6 items with no correct option, two correct options or a false premise (4%), plus 2 doubtful. Examples:
- 1456: Sipadan and Ligitan keyed to Singapore.
- 1323: 1:350,000 keyed 1 cm = 350 km.
- 1671: the Nile keyed as passing through South Africa and Somalia.

See [ips_issues.csv](ips_issues.csv).


## Sejarah (2026-12-06)

All 498 Sejarah (senior-high and university-entrance history) questions read. Found 13 wrong keys and 19 items that cannot be scored as written (6%), plus 5 doubtful. The 19 are: no correct option, two correct options, a false premise, a flawed stem, or one of 5 pairs of identical questions keyed differently. Examples:
- 113: the Treaty of Tordesillas keyed as between Indonesia and Spain.
- 244: TAP MPRS XV/1966 keyed to the Vice-President; there was none, and the decree names the holder of Supersemar.
- 397: the reason says Apollo 13 landed on the Moon, and it is keyed true.

See [sejarah_issues.csv](sejarah_issues.csv).


## Sosiologi (2026-12-06)

All 496 Sosiologi (senior-high and university-entrance sociology) questions read. Found 21 wrong keys and 12 items that cannot be scored as written (7%), plus 11 doubtful. Examples:
- 9167: data collected over time keyed as cross-section data.
- 9304: the method that manipulates variables keyed as historical research.
- 9290: assimilation keyed as helped by "mutual suspicion".

See [sosiologi_issues.csv](sosiologi_issues.csv).


## PPKN (2026-12-06)

All 699 PPKN (civics, primary to senior-high) questions read. Found 28 wrong keys and 10 unscorable (5%), plus 3 doubtful. Many wrong keys are textbook constitutional facts. Examples:
- 14409: "Indonesia is a state based on law" keyed to Article 2(1) instead of 1(3).
- 14314: judicial review of laws keyed to the Supreme Court instead of the Constitutional Court.
- 14778: Thailand keyed as the country with no written constitution.

See [ppkn_issues.csv](ppkn_issues.csv).


## Kesenian and Penjaskes (2026-12-06)

**Kesenian (arts):** all 601 questions read. Found 30 wrong keys and 3 unscorable (5%), plus 6 doubtful. Examples:
- 4841: do to high do keyed as a second instead of an octave.
- 5162: the "goat song" keyed as satire instead of tragedy.
- 5254: the rebab keyed as struck.

**Penjaskes (PE):** all 148 questions read. Found 4 wrong keys and 8 unscorable (8%). Six of the 8 are machine-translated items that are not readable Indonesian.

See [kesenian_issues.csv](kesenian_issues.csv) and [penjaskes_issues.csv](penjaskes_issues.csv).
