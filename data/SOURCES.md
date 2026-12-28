# Data sources and provenance

## Census layers

| Layer | Count | Meaning |
|---|---:|---|
| GORILA I–V | 1,427 documents | Published catalogue census |
| RILA-S1 | +107 documents | Supplement through 2023 |
| Published census through 2023 | 1,534 documents | GORILA + RILA-S1 |
| Kaphtor working corpus | 1,719 records / 1,603 grouped documents | Expanded working compilation |
| SigLA decoded export described in Kaphtor | 802 documents / 5,144 sign positions | Separate paleographic layer |
| Kaphtor translations object audited 2026-12-28 | 716 records / 2,208 token records | Subset behind baseline audit |

## Snapshot

- Source: https://github.com/plasma-ai/kaphtor/blob/main/data/linear-a/translations.json
- Blob SHA: `9d4d94181d9bbc94215bc0c278cd289d100e08bd`
- Access date: 2026-12-28
- No source data copied into this repository.
- Analysed fields: record ID, site, support, `words[].linear_a`.
- Excluded from inference: glosses, translations, proposed readings, roots, etymologies and language-family labels.

## Sources

- Godart & Olivier, *Recueil des inscriptions en linéaire A* (GORILA), 1976–1985.
- Del Freo & Zurbach, *RILA-S1*, 2024.
- SigLA: https://sigla.phis.me/
- Kaphtor data: https://github.com/plasma-ai/kaphtor
- Finkelberg (1990), “Minoan Inscriptions on Libation Vessels”, *Minos* 25.
- Kloekhorst (2022), “Anatolian”, in *The Indo-European Language Family*.
- Davis (2026), *Linear A Morphology*.

Third-party transcriptions, photographs, drawings and databases retain their own copyright and licence terms. MIT applies only to original code and notes here.
