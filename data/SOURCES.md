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


## TA-NA onomastic case sources

- Brent Davis, “Introduction to the Aegean Pre-Alphabetic Scripts,” *KUBABA* 1 (2010), pp. 53–54. Compares Linear A ZA 10a ta-na-te with Linear B personal name ta-na-to, while warning that Linear A values may differ: https://projectos.fcsh.unl.pt/kubaba/Davis_2010__Introduction_to_Aegean_pre-Alphabetic_Scripts.pdf
- Andrew K. Long, Ariana Linear A Project, ZA 10a transcription; records the spellings without assigning a translation: https://www.andrewklong.com/ArianaLinearAProject/texts/za-10a/
- Plasma-associated Linear A Lexicon records HT 7a, HT 10b, HT 49a and HT 98a; candidate glosses are not independent confirmations. The HT 49a epigraphic note cites GORILA I 93 and underdots the first TA.
- Jo Ann Hackett, “The Carthaginian Deity Tinit,” in *Biblical and Ancient Near Eastern Studies in Honor of P. Kyle McCarter Jr.* (SBL Press, 2022), pp. 347–355: https://repositorio.uca.edu.ar/bitstream/123456789/14120/1/biblical-ancient-near-eastern.pdf
- Stevens Bernardin and François Bron, “Les destinataires: la déesse Tanit et le dieu Baʿal Ḥammon,” Louvre, *Les stèles puniques de Carthage*: https://livres.louvre.fr/steles-puniques-carthage/essai/4/index.html
- “The name of the Isle of Thanet,” in *Germania Semitica* (De Gruyter, 2013), discussion of the disputed vocalization and etymology of Phoenician-Punic TNT: https://doi.org/10.1515/9783110301090.391


## Linear B cult-title / A-TA-NA comparison

- Joann Gulizio, Kevin Pluta and Thomas G. Palaima, “Religion in the Room of the Chariot Tablets,” in *Potnia: Deities and Religion in the Aegean Bronze Age* (Aegaeum 22, 2001), pp. 453–461. Discusses Linear B `a-ta-na-po-ti-ni-ja`; argues `a-ta-na` is probably a genitive toponym "of Athens", not necessarily the goddess Athena: https://sites.utexas.edu/scripts/files/2020/06/2001-TGP-ReligionInTheRoomOfTheChariotTablets.pdf


## Full-corpus replication and epigraphic role sources

- Pinned Linear A Explorer corpus: https://github.com/mwenge/lineara.xyz/tree/43fe7cf1abc8e6bb1ea3228c3a1bd5938709620a
- Ethan Mollick, `linear-A` methods and code: [M2 ending test](https://github.com/emollick/linear-A/blob/main/scripts/phase5.py), [fraction-aware accounting](https://github.com/emollick/linear-A/blob/main/scripts/fraction_accounting.py), [reviewed statistical highlights](https://github.com/emollick/linear-A/blob/main/results/review_highlights.json)
- Gareth Alun Owens, *From Linear A to Linear B: A Diachronic Study of the Scripts of Late Minoan Crete*, UCL PhD thesis, 1993 (digitised by ProQuest in 2016; underlying research 1986–1991), especially pp. 36–37, 40–41, 60–61 and 114: https://discovery.ucl.ac.uk/id/eprint/10098748/ ; PDF: https://discovery.ucl.ac.uk/id/eprint/10098748/1/out.pdf
- LinearA.eu, A301 sign register. Its logogram label and proposed values are a secondary classification; the page itself cautions that source proposals have not been checked against all objects: https://lineara.eu/signs/A301/
- SigLA paleographic database: https://sigla.phis.me/
- Brent Davis, “Linear A Morphology,” in *Undeciphered Aegean Scripts*, Cambridge University Press, 2026, pp. 171–204: https://doi.org/10.1017/9781009562331.005
