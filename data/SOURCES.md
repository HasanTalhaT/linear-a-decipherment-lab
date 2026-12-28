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


## Current hypothesis audit sources

- Tom di Mino, *Ya Diktu: Grammar of the Minoan Peak Sanctuary Libation Formula*, December 2026 preprint, DOI: https://doi.org/10.5281/zenodo.24841119 ; landing page: https://www.minoanmystery.org/linear-a
- Plasma AI / Kaphtor language-ID kernel suite, current A-M tests (repository README): https://github.com/plasma-ai/kaphtor/tree/main/models/language-id-kernel
- Kaphtor source repository and data/tooling: https://github.com/plasma-ai/kaphtor
- Kris Bennett, *A fair test of "Ya Diktu": what we checked, and what we found*, 16 September 2026: https://github.com/kbennett2000/linear-a-check/blob/main/reports/SUMMARY.md . Scope caveat: tests the August 2026 preprint, not the December 2026 revision; tests spelling/root matching, not contextual meaning.
- The Conversation, “Cracking the code: can AI help us decipher ancient languages?”, 27 July 2026, updated 24 August 2026: https://theconversation.com/cracking-the-code-can-ai-help-us-decipher-ancient-languages-288238
- Salgarella, *Writing in Bronze Age Crete*, Cambridge University Press, online 21 August 2025: https://www.cambridge.org/core/books/writing-in-bronze-age-crete/
