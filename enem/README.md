# ENEM 2022 and 2024 (piresramon/gpt-4-enem): day-2 spot audit

Source: github.com/piresramon/gpt-4-enem, `data/enem/2022.json` (keys in the `label` field; the `answer` field is empty for all 179 items) and `data/enem/2024.jsonl`.

Scope: all 92 day-2 questions (natural sciences 91–135, mathematics 136–180) with no image, re-solved by hand.

Result: all 92 keys are right (one 2024 item is keyed "Anulado", as in the official key). The one key that looks wrong on a first read, 2022 Q169 (keyed E, 400,000 coins), matches the official key: "inserir" is read as the coins added over one basic package. Nothing to report.
