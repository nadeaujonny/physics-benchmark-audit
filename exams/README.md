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

## 4. Vietnamese physics (all 604 test questions read)

All 604 Vietnamese physics test questions were read and every computational one re-solved (`vietnamese_physics_issues.csv`). The first ~250 are mostly official national-exam items (many repeated across exam codes) and their keys are right. The rest, which look like practice-test items, contain **20 wrong keys** (3.3% of the 604), for example:

- e7e40881: a buoy rises 10 times in 27 s, so T = 27/9 = 3 s; keyed 2.7 s.
- e7e40806: amplitude drops 3% per cycle; after 10 cycles 0.97^20 = 54% of the energy remains; keyed 45.6% (the energy lost).
- e7da0a4e: U-238 → Pb-206 needs 8α and 6β−; keyed 6α + 2β−.
- e7e40877: the maximum capacitor charge at fixed ω occurs at resonance (27.9 µF); keyed the maximum-voltage value 14.46 µF.
- e7ed2886 is keyed 1.6 m/s although the identical e7ed2881 is keyed 27.1 cm/s (correct).

Also: 2 more items wrong as printed (a lost √2; a charge with no correct option), 3 with two or three correct answers, 3 whose worked solution leaked into an option, and several extraction losses.

## 5. Vietnamese chemistry (all 307 test questions read)

`vietnamese_chemistry_issues.csv`: **11 wrong keys** (3.6%), several of them on one-line recall items, e.g. sodium dichromate keyed Na2SO4, H2NCH2COOH keyed alanine, a Gly3Ala tetrapeptide keyed 4 peptide bonds, "which salt gives a gas with HCl" keyed K2SO4 instead of Na2CO3. Two more items have no correct option as printed, one has two correct options.

## 6. Identical questions keyed differently (all languages)

Grouping test (plus train/dev) questions by identical stem and option set finds 13 groups whose copies are keyed to different answers. Two are only letter-case artefacts; of the rest, **9 test keys are clearly wrong** (Bulgarian: NaCl solution carriers, a 0.44 eV photoelectron energy keyed 4.18 eV, iodine's lattice, pulsars keyed white dwarfs, Ca(OH)2's use; Italian: 0 °C keyed the ecological optimum; Arabic: Hudaybiyyah keyed Hajj, two camel items) plus one dev key; 3 conflicts need the missing map or a ruling to settle (`duplicate_key_conflicts.csv`).

## 7. Bulgarian physics and chemistry: most answer keys are wrong

All 304 Bulgarian physics and 269 Bulgarian chemistry test questions were read. They are school-leaving exam items (charge carriers, Ohm's law, oxidation states, lattice types) whose answers are not in doubt. **At least 173 physics keys (57%) and 169 chemistry keys (63%) are wrong**, for example "Which particles make up the nucleus?" keyed "proton and electron", "smallest capacitance" keyed 2 µF out of {2 µF, 2·10⁻¹⁰ F, 2 pF, 2 nF}, "formula of quicklime" keyed NaOH, "what is in a fire extinguisher" keyed sulfur dioxide. Items I could not judge (truncated options, missing figures) are counted as correct, so these are lower bounds.

The errors come in whole exam papers (`bulgarian_blocks.csv`, blocks of consecutive ids): 3 physics papers (54 questions) are keyed correctly, while in the other 15 physics papers and all 18 chemistry papers the key matches the correct answer about as often as chance. It looks as if the answer sheets were attached to the wrong papers. The same items appear in `train_bg`, the dev split (11 of 16 sampled dev items wrong) and the multilingual split. Biology, geography and history samples (14 each) were all keyed correctly. List: `bulgarian_physics_chemistry_wrong_keys.csv`.

Reported as https://github.com/mhardalov/exams-qa/issues/4.

## Arabic (added 2026-12-06)

Found while auditing ArabicMMLU, which copies 534 Arabic EXAMS test questions with the same keys (`arabic_wrong_keys.csv`, 131 rows, 25% of the 534 read; two of them, the camel items, were already in `duplicate_key_conflicts.csv`). Biology grade 12: 18 of 24 keys wrong; grade 11: 5 of 12. Islamic Studies grade 5: 11 of 17; Islamic Studies overall 18 of 77. Social (grades 4-12): 78 of 262. Physics: 8 of 46. Science: 4 of 110.

## Other languages, spot checks (added 2026-12-06)

Random samples of 15 from Hungarian physics and chemistry, Albanian, Macedonian, Turkish, Serbian chemistry and Croatian, Macedonian, Albanian, Turkish, Serbian physics, plus all 111 Italian chemistry questions: no broken blocks like the Bulgarian or Arabic ones; 6 wrong keys and 1 item with two correct options (`other_language_spot_checks.csv`).


## Macedonian and Albanian physics/chemistry (2026-12-06)

All 260 Macedonian (102 physics, 158 chemistry) and 182 Albanian (46 physics, 136 chemistry) test questions read. Albanian items are translations of the Macedonian ones. Found 6 wrong keys (4 distinct questions, 2 of them repeated in both languages) and 8 flawed items (options garbled or stripped in extraction). Rows added to [other_language_spot_checks.csv](other_language_spot_checks.csv).

## Croatian chemistry and Serbian physics/chemistry (2026-12-06)

All 199 Croatian chemistry, 147 Serbian physics and 203 Serbian chemistry test questions read. Most Serbian chemistry items are translations of the Croatian state-matura items and carry the same keys. Found 17 wrong keys: 8 in Croatian chemistry, the same 8 in their Serbian copies, and 1 Serbian-only. Also 11 flawed items: 3 Serbian translation errors that make the key wrong as written, 4 garbled items, 2 that need a missing figure, 1 key stored as "@", and 1 stem with "2015λ". Serbian physics had no wrong keys. Rows are in [other_language_spot_checks.csv](other_language_spot_checks.csv).

All 305 Croatian physics test questions were also read: 1 wrong key and 1 garbled item. The wrong key (thermal motion keyed to the sea breeze rather than perfume diffusion) is a translation of a Hungarian item with the same error.

## Hungarian physics (2026-12-06)

All 537 Hungarian physics test questions were read. They are much cleaner than the Bulgarian set: 2 wrong keys (thermal motion keyed to the sea breeze; lever work keyed "closer to the load") and 6 items broken in extraction (two stems reduced to one letter, lost fractions, options that are now identical). Many Croatian physics items are translations of these questions.

All 286 Hungarian chemistry test questions were also read: 3 wrong keys (e.g. 2 dm³ of H2 keyed to need 2 dm³ of O2) and 1 item with two correct options.

All 66 Turkish physics and 115 Turkish chemistry test questions were also read. Most are translations of the Macedonian items. Found 2 wrong keys (the buoyancy error copied from Macedonian, and a displacement item where the translation turned "east" into "south"), 7 items broken by translation or extraction, and 2 with two correct options.

Italian (110), Spanish (211) and French (156) physics were also read in full. Italian is clean. French has 1 more wrong key (the thermal-motion item again) and 3 broken items. Spanish has 3 translation errors that make the key wrong as written.

The last two sets were then read too. German chemistry (14 test questions) has 4 wrong keys and 1 translation error. Arabic physics (47) has 10 wrong keys: 8 were already in arabic_wrong_keys.csv, and 2 are new (28a8ea2c, 28a8ea30).

## Croatian, Serbian, Macedonian and Albanian biology (2026-12-06)

All 920 test questions read (Croatian 242, Serbian 251, Macedonian 264, Albanian 163). Found 9 wrong keys: Macedonian 6 (e.g. ovulation keyed to FSH, twice; body temperature keyed as evidence of common descent with primates), Croatian 1 (starch digestion keyed to the mouth) with its Serbian copy, and 1 Albanian copy of a Macedonian item. Also 3 items with no correct option, 2 with two correct options, 1 doubtful and 5 flawed (truncated stems or options, duplicate options).

## Bulgarian, Italian and Hungarian biology (2026-12-06)

All 577 test questions read (Bulgarian 347, Italian 184, Hungarian 46). Bulgarian biology keys are almost all right (2 wrong of 347), unlike Bulgarian physics and chemistry. Italian (translated from the Croatian state matura): 5 wrong keys, 4 of them from translation (a dropped negation, oviduct rendered as ovary, a reflex-arc key and a sprain key that differ from the correct Croatian originals); one more Italian item (4c16f920) was already counted. Hungarian: no wrong keys, 2 flawed items.

## Vietnamese biology (2026-12-06)

All 336 test questions read, recomputing the genetics and count-the-true-statements items. 2 wrong keys (a lac-operon item whose statements were edited from an exam original but whose key was not, and an mRNA-from-coding-strand item keyed to the complement), 1 with two correct options, 2 doubtful.
