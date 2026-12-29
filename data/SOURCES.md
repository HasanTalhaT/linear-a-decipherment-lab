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

## KI-RO accounting interpretations

- Ruth Palmer, “Linear A Commodities: A Comparison of Resources,” *Politeia: Society and State in the Aegean Bronze Age*, Aegaeum 12 (1995), pp. 134–144. Especially p. 137 n.16: an “owing” analogy is possible in some contexts but not all; p. 141 discusses HT 118 and leaves KI-RO unresolved. PDF: https://electronicsandbooks.com/edt/manual/Magazine/A/Aegaeum%20US/Aegaeum%2012%20%281995%29.%20Politeia.%20Society%20and%20State%20in%20the%20Aegean%20Bronze%20Age/Palmer.pdf
- Roland Cash and Evelyne Cash, “La tablette HT 123: une comptabilité en linéaire A,” *Kadmos* 50 (2012), 33–62, DOI: https://doi.org/10.1515/KADMOS.2011.000
- Michele Corazza, Silvia Ferrara, Barbara Montecchi, Fabio Tamburini and Miguel Valério, “The mathematical values of fraction signs in the Linear A script,” *Journal of Archaeological Science* 125 (2021), 105214. Explicitly excludes HT 123b from its fraction sample because of doubtful readings and scribal errors: https://doi.org/10.1016/j.jas.2020.105214
- Unicode Consortium, Linear A block, fraction/compound fraction chart: U+1074E A711 X is named but no mathematical value is assigned: https://unicode.org/Public/18.0.0/charts/nameslist/10600/
- Plasma/Ya Diktu's [HT 123+124a page](https://linear-a.ai/inscriptions/tpl-ht-123/) and [HT 123+124b page](https://linear-a.ai/texts/HT123~2B124b/) carry a project-specific “owed” gloss; treat as proposed interpretation, not an independent decipherment.

- lineara.eu, [HT 118 object-level transcription](https://lineara.eu/documents/HT-118/) and [walkthrough](https://lineara.eu/walkthrough/HT-118/): last sign is KI before 15, with a damage marker; not a full written KI-RO.
- Ariana Linear A Project, [HT 118 transcription](https://www.andrewklong.com/ArianaLinearAProject/texts/ht-118/): same final sequence KU-RO 30, KI 15. Contrasts with Palmer's 1995 interpretation and with the current Plasma lexicon's proposed abbreviation.
- Plasma/Ya Diktu, [HT 118 page](https://linear-a.ai/texts/HT118/): labels written token KI; gloss “owed(?)” and “abbreviation of KI-RO” are Candidate, not a confirmed word reading.

## Single KI sign and abbreviation proposals

- Barbara Montecchi, “Note d'analisi testuale delle tavolette in lineare A di Haghia Triada,” *Annuario della Scuola Archeologica di Atene e delle Missioni Italiane in Oriente* 86 (2008; printed 2010), 313–326. Bibliographic entry: https://linear-a.ai/bibliography/?w=src_258
- PAITO Project, HT 118 analysis: distinguishes a context-specific KI = KI-RO abbreviation in the pig-account from other KI roster uses: https://www.paitoproject.it/tavolette/
- Ariana Project, HT 118 transcription and bibliography of the abbreviation proposal (Raison & Pope 1978, pp.147–148): https://www.andrewklong.com/ArianaLinearAProject/texts/ht-118/
- Linear A Lexicon, KI entry: written sign KI, proposed owed/abbreviation function is Candidate: https://linear-a.ai/lexicon/KI/
- Linear A Lexicon, KI sign page (conventional AB67 sign identification): https://linear-a.ai/signs/KI/
- Schürr, “Linear A KI.KI.RA.JA,” *Kadmos* 15 (1976), 31–39; alternative analysis is cited in the HT 94 accounting study.

- Alexander Uchitel, “HT 94,” *Minos* 37–38 (2002–2003), 81–88. Proposes KI-RO as deficit opposite KU-RO; analyses missing-personnel lists in HT88/HT94b, HT117 wording, HT30 commodity contrast and HT100 personnel list: https://gredos.usal.es/bitstream/handle/10366/133929/HT_94.pdf?isAllowed=y&sequence=1

## HT123 and competing KI-RO interpretations

- Roland Cash and Evelyne Cash, “La tablette HT 123: une comptabilité en linéaire A. Objet de la tablette, conséquences sur les valeurs des fractions et la signification du terme 67-02,” *Kadmos* 50 (2012), 33–62, DOI: https://doi.org/10.1515/KADMOS.2011.000. The article tests fiscal, settlement, production and exchange models; Table 8 proposes a differential model.
- Orazio Monti, “Ku-ro, ki-ro et l’administration de Haghia Triada,” *Kadmos* 50 (2012), 15–31. Bibliographic record: https://www.degruyterbrill.com/journal/key/kadm/50/1/html
- Orazio Monti, “Observations sur Quelques Tablettes en Linéaire A,” *Kadmos* 51 (2012), 33–49, DOI: https://doi.org/10.1515/kadmos-2012-0003. Challenges a universal deficit reading of KI-RO on the basis of the positive residuals in Cash & Cash's HT123a model.
- Barbara Montecchi, *Contare a Haghia Triada. Le tavolette in lineare A, i documenti sigillati e il sistema economico-amministrativo nel TM IB* (2019), pp.147–149 on HT123/fractions; institutional record: https://iris.cnr.it/handle/20.500.14243/362416
- Independent 2026 computational audit and its explicit prior-art review: https://github.com/deemkeen/linear-a-arithmetic/blob/main/LITERATUR.md and https://github.com/deemkeen/linear-a-arithmetic/blob/main/test_kiro_columns.py

## Semitic and Common Kartvelian comparisons

- Yves Duhoux, “Linéaire A ku-ro, ‘total’ vel sim.: sémitique ou langue ‘exotique’?”, *Kadmos* 50 (2012), 1–13. [De Gruyter issue record](https://www.degruyterbrill.com/journal/key/kadm/50/1/html); [full-text copy](https://www.academia.edu/26457469/Lin%C3%A9aire_A_ku_ro_total_vel_sim_s%C3%A9mitique_ou_langue_exotique_).
- Gia Kvashilava, “Interpretation of the Common Kartvelian Linear A Script Sequences ku-ro and ki-ro,” *Issues of Linguistics*, Ivane Javakhishvili Tbilisi State University (2015), pp.139–160: https://press.tsu.ge/data/file_db/elzhurnalebi/Enatmecniereba-2015.pdf
- Gia Kvashilava, “On Decipherment of the Inscriptions of Linear A in the Common Kartvelian Language,” *Pro Georgia: Journal of Kartvelological Studies* 31 (2021), 83–100: https://iverieli.nplg.gov.ge/bitstream/1234/529060/1/Pro_Georgia_2021_N31.pdf
- Gia Kvashilava, “On The Decipherment of Linear A Words Ku-Ro and Ki-Ro in the Common Kartvelian Language,” GLOCAL COMELA 2021 conference-session abstract: https://glocal.soas.ac.uk/comela2021-55/
- Gia Kvashilava, “On the Decipherment of the Linear A Words Ku-Ro and Ki-Ro in the Common Kartvelian Language,” *Proceedings of the 2nd International Conference on Social Sciences in the 21st Century* (2020): https://www.ics21.org/abstract-of-2nd-round/12-611/
- Robert Bender, “Chance CVC Correspondences in Unrelated Languages,” *Language* 45 (1969), 519–531. Cited by Duhoux for chance-match baselines.

- Gia Kvashilava, “On Decipherment of the Inscriptions of Linear A in the Common Kartvelian Language,” 6th International Conference of Modern Approach in Humanities, Paris, 2–4 November 2018. The abstract lists `ku-ta` as Cyt[a]ea: https://www.dpublication.com/wp-content/uploads/2018/12/MAH-6-186.pdf

## Independent Kartvelian phonology controls

- Thomas V. Gamkrelidze, “Kartvelian and Indo-European: A Typological Comparison of Reconstructed Linguistic Systems,” *Bulletin of the Georgian National Academy of Sciences* 2.2 (2008), pp.155–160. Establishes the Proto-Kartvelian sonant class and syllabic/nonsyllabic allophones: https://www.science.org.ge/old/2-2/Gamkrelidze.pdf
- Marika Butskhrikidze, *The Consonant Phonotactics of Georgian* (LOT 63, Utrecht, 2002), pp.89–91. Reviews the historical/comparative evidence for syllabic Georgian sonants and Proto-Kartvelian correspondences: https://pure.mpg.de/rest/items/item_375564/component/file_375563/content
- Gia Kvashilava, “On Reading the Vessel Name – KA-TI of Linear A Inscription on Tablet HT 63,” *Issues of Linguistics* (2016), pp.108–113. Summarizes the two CK nominal ablaut states, monovocalism, and the origin of many Later CK *o vowels from *we/*wa: https://press.tsu.edu.ge/data/image_db_innova/Enatmecniereba%202016.pdf

## AB81 / KU sign-value dispute

- Ruth Palmer, “Linear A Commodities: A Comparison of Resources,” *Aegaeum* 12 (1995), 134–144, especially n.15, pp.136–137. Records that Duhoux and Godart accept RO for AB02 but do not acknowledge a valid KU value for AB81; the usual KU-RO transcription is retained provisionally: https://electronicsandbooks.com/edt/manual/Magazine/A/Aegaeum%20US/Aegaeum%2012%20%281995%29.%20Politeia.%20Society%20and%20State%20in%20the%20Aegean%20Bronze%20Age/Palmer.pdf
- Maurizio Del Freo, Marie-Louise Nosch and Françoise Rougemont, “The Terminology of the Linear B Tablets, including Some Considerations on Linear A Logograms and Abbreviations,” in Cécile Michel and Marie-Louise Nosch (eds.), *Textile Terminologies in the Ancient Near East and Mediterranean from the Third to the First Millennia BC*, Ancient Textiles Series 8 (Oxbow, 2010), ch.17, p.353. States that AB81's value cannot be ascertained with confidence and KU is a hypothesis: https://hal-hprints.archives-ouvertes.fr/hprints-01056228
- [lineara.eu AB81 sign dossier](https://www.lineara.eu/signs/AB81/), which documents the conventional Linear B KU shape match, source-specific competing values and separate word-list/sign-by-sign/SigLA counts.


- Palaima, Thomas G. 2000. "The Transactional Vocabulary of Mycenaean Sealings and the Mycenaean Administrative Process." In M. Perna (ed.), *Administrative Documents in the Aegean and Their Near Eastern Counterparts*, pp. 261–276, especially p. 264 (discussion of `pa-ro + personal/institutional name` and goods under possession/control). PDF: https://sites.utexas.edu/scripts/files/2020/06/2000-TGP-TheTransactionalVocabularyofMycenaeanSealingsAndTheMycenaeanAdministrativeProcess.pdf

- HT 103 sign-level transcription and quantities: https://lineara.eu/documents/HT-103/ (SigLA-derived tracing, word layer and accounting entries).
- HT 104 sign-level transcription and epigraphic discussion: https://linear-a.ai/texts/HT104/ (AB37 TI sequence, three repeated forms, GORILA ideogram alternative, Schoep reading).
- HT 104 facsimile and neutral word division: https://www.andrewklong.com/ArianaLinearAProject/texts/ht-104/ (records no reading for the three lexical strings).
