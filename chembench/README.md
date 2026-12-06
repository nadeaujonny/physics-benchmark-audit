# ChemBench (lamalab-org/chembench, jablonkagroup/ChemBench)

## Cross-model screen

The repository's `reports/` folder holds per-question results (prompt, target, score) for about 45 models on all 2,788 questions. I took ten strong models (o1-preview, Claude 3.5 Sonnet, GPT-4o, Llama 3.1 405B, Mistral Large 2, GPT-4, Claude 3, Llama 3.1 70B, Gemini Pro, Llama 3 70B) and listed the questions that at most two of them answer correctly while most of the rest agree on the same other answer. Leaving out the subjective chemical-preference task, the CAMEO reactivity chart, materials-compatibility tables, PubChem lookups and the NMR peak counts (which count diastereotopic protons by convention), I read the remaining candidates by hand.

The screen independently finds most of the items already reported in [chembench#866](https://github.com/lamalab-org/chembench/issues/866) (the Cd(NCS)2 balancing, the Pt oxidation state, the 0.0097 mol titration, the B2H6 sign, the degree-of-polymerization key and the dimethylpyridine NMR item). `key_issues.csv` lists ten further items, all still present in the Hugging Face dataset (checked 2026-12-06 through the dataset viewer):

- Wrong key (7): parallel reactions of different order (key states the reverse of the rule), cationic polymerisation of styrene keyed fastest in water, GC retention keyed to decrease with boiling point and with analyte polarity, N-vinylcarbazole keyed as anionically polymerisable, "ethyl nitrite" keyed as more acidic than malononitrile (the key fits nitroethane), and an assertion/reason item where the reason does explain the assertion.
- Key leaves out a correct option (3): sodium chlorate as the oxidiser in sugar/chlorate mixtures, LDPE transparency from its amorphous structure, and peak area in GC quantitation. A model that gives the full answer scores 0 on these.

Reported as https://github.com/lamalab-org/chembench/issues/ (see the top-level README for the link).
