# IndoMMLU (fajri91/IndoMMLU)

14,981 Indonesian school-exam questions scraped from quiz and exam websites (`data/indoMMLU.csv`).

## Fisika (all 495 read)

Every physics question was read and the computational ones recomputed (`fisika_issues.csv`): **24 wrong keys and 14 questions with no correct option** (8% of the subject), plus one item whose options belong to another question. Examples:

- 6852: a wire cut in half and the halves put in parallel draws 4 × 0.5 A = 2 A; keyed 6 A.
- 7127: string 80 cm, 0.016 kg, 800 N: v = 200 m/s, f1 = 125 Hz; keyed 200 Hz.
- 7093: mixing 100 g at 80 °C with 200 g at 40 °C gives 53.3 °C; keyed 72.3 °C.
- 7145: F = qvB = 2 · 3000 · 20 = 120 000 N; the options run 0.012–120 N.

Other observations: 6995–7000 are statistics questions labelled Fisika; 6906–6915 are machine-translated duplicates of 6806–6815, and two of them (6907, 6910) are keyed differently from their originals.

## Identical questions keyed differently

17 groups of questions with the same text and options carry different keys; most are in the regional-language subjects. Clear cases are in `duplicate_conflicts.csv`.

Reported as https://github.com/fajri91/IndoMMLU/issues/1.
