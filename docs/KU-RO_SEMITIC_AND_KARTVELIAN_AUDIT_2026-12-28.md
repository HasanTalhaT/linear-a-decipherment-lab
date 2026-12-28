# Duhoux's Semitic control and Kvashilava's Common Kartvelian proposal

**Audit date:** 28 December 2026  
**Corpus snapshot:** `mwenge/lineara.xyz`, `LinearAInscriptions.js`, commit `43fe7cf1abc8e6bb1ea3228c3a1bd5938709620a`.  
**Question:** do the strongest administrative words identify Linear A as Semitic or Common Kartvelian?

## 1. Starting point: function is not etymology

The administrative function of `KU-RO` is unusually secure. In lists it introduces a total/sum, and arithmetic closures on multiple tablets support this. This can be established without knowing the language. It does **not** establish that the spoken word was exactly /kuro/, that its meaning was the unrestricted quantifier “all”, or that its language was Semitic or Kartvelian.

Yves Duhoux makes precisely this distinction in “Linéaire A ku-ro, ‘total’ vel sim.: sémitique ou langue ‘exotique’?” (*Kadmos* 50, 2012, 1–13). He notes that Linear B `to-so` has a comparable bookkeeping function but means “so much / that much”, not Greek `pas` “all”. The safe semantic starting point is therefore **total / so much / sum**, not a fully specified dictionary gloss.

Our own arithmetic work strengthens the functional reading but adds no direct evidence for a language family.

## 2. The Semitic comparison

The usual comparison is Linear A `KU-RO` with Semitic `kl/kull` (“all, total”). The semantic and formal resemblance is attractive. Duhoux does not dismiss it; he asks what kind of historical relationship it could represent.

He distinguishes three possibilities:

1. **Chance resemblance.** Bender's 1969 comparison of unrelated languages found that even a controlled list of 99 lexemes can yield a small number of accidental formal-semantic matches; looser matching increases the number. Duhoux also observes that Linear A has unknown meanings and uncertain phonetic values, which increases researcher freedom and hence the risk of false matches.
2. **Borrowing.** A language can borrow a word for “total” without belonging to the donor family. Duhoux compares the Latin-derived English words “total”, “grand total” and “deficit”: they do not make English a Romance language. He gives examples of `kull/kul` borrowed through Persian/Urdu and into Burushaski, and Arabic `kul` in Berber and other languages.
3. **Genetic relationship.** This would require a set of regular sound correspondences and a meaningful group of shared innovations across the language, not one convenient word.

Two technical cautions matter for `KU-RO`. First, even if the conventional Linear A readings are right, the syllabic script does not record every phonetic distinction: the initial velar could have differed in voicing or aspiration, `R` might represent a liquid that was not /r/, and an unwritten consonant could alter the comparison. Second, its exact lexical meaning is not known merely because its *accounting role* is known.

The compound `PO-TO-KU-RO` is the decisive internal control for the simple Semitic proposal. It introduces a general/grand total in the accounting records, but Duhoux notes that the first element `PO-TO-` has not been satisfactorily explained as Semitic. A hybrid compound is possible in principle, just as English can combine Greek and Latin components, but that possibility must be demonstrated rather than used to protect the hypothesis from a counterexample.

Duhoux's conclusion is balanced: a Semitic loan remains possible; the single `KU-RO` comparison is not enough to make Linear A a Semitic language. A genetic Semitic hypothesis would need to account for the full corpus, especially the syntactically richer votive texts, and to exclude competing explanations.

## 3. Kvashilava's Common Kartvelian proposal

Gia Kvashilava presents a more developed comparison than a one-word resemblance. His 2015 article “Interpretation of the Common Kartvelian Linear A Script Sequences ku-ro and ki-ro” (*Issues of Linguistics*, Ivane Javakhishvili Tbilisi State University, 2015, pp. 139–160) reconstructs two root-plus-suffix formations:

- `KU-RO` ← Common Kartvelian `*kṛ-oj`, associated with roots meaning bind, tie, gather, collect, bundle; interpreted as “gather/add”.
- `KI-RO` (also discussed as `KI-LO`) ← Common Kartvelian `*ḱil-oj`, associated with finding fault, defect, lack, shortage and lessening; interpreted as “defect / subtract”.

The proposed suffix is `*-oj`. The author invokes the Kartvelian “principle of monovocalism”: adding a suffixal morpheme triggers a reduced/zero grade in the root, producing the surface forms. The 2021 *Pro Georgia* article (vol. 31, pp. 83–100) repeats and expands the proposal. It reads `PO-TO-KU-RO` as a compound of `*pot-oj` (“wide/general”) plus `*kur-oj` (“gather/add”), hence “general/grand total”.

The 2021 article extends the proposal to personal names, toponyms and vessel labels: `MA-KA-RI-TE` as Macris/Euboea or a Colchian person; `PA-I-TO` as Phaistos; `KU-KU-DA-RA` as a Colchian person; and `KA-TI`, `KA-DI`, `QA-PA3` as vessel names. In its HT31 discussion it explicitly places `QA-PA3` over a vessel ideogram; our digital transcription records that sequence as part of the composite token `*815-QA-PA3`, not as a separate token. This broader ambition is important: it makes the hypothesis testable against more than two mathematical labels.

The proposal deserves to be tested on its actual claims, not waved away as a superficial `KU-RO` lookalike. But its claimed decipherment is not independently validated merely because the comparison appears in more than one publication by the same author. The 2015 and 2021 treatments are related iterations of one research programme, not independent replications by separate teams.

## 4. What the pinned corpus actually attests

The exact-string scan in `results/comparative-anchor-frequencies-2026-12-28.json` searches all 1,721 record entries from the same pinned source. It normalizes subscript numerals for matching, but does not infer missing phonemes or morpheme boundaries.

| Form proposed or used in the comparison | Tokens | Record faces | Joined objects | Corpus observation |
|---|---:|---:|---:|---|
| `KU-RO` | 37 | 34 | 29 | Mainly Haghia Triada, plus Phaistos and Zakros |
| `KI-RO` | 16 | 12 | 11 | All Haghia Triada; HT1 may be a personal-name error `KI-DA-RO` |
| `PO-TO-KU-RO` | 2 | 2 | 2 | HT122b and HT131b |
| `PA-I-TO` | 2 | 2 | 2 | HT97a and HT120, each followed by a quantity |
| `KU-KU-DA-RA` | 1 | 1 | 1 | HT117a, followed by quantity 1 in a personnel-list context |
| `MA-KA-RI-TE` | 2 | 2 | 2 | HT87 and HT117a; HT117a places it in a line with `KI-RO` and `U-MI-NA-SI` |
| `KA-TI` | 1 | 1 | 1 | HT63, followed by 1 |
| `KA-DI` | 2 | 2 | 2 | ZA4a and ZA15b; the latter also has wine (`VIN`) in the row |
| `QA-PA3` | 0 standalone | 0 | 0 | One embedded occurrence in the composite `*815-QA-PA3` on HT31, above a vessel ideogram; this matches the location discussed in Kvashilava's 2021 article |
| `A-JA` | 3 | 3 | 3 | MA4b, PEZc4 and SYZa2; readings and contexts differ |
| `KU-TA` | 1 | 1 | 1 | HT115b; the Cyt[a]ea identification belongs to Kvashilava's 2018 conference abstract, not the examined 2021 article |

The `KU-TA` = Cyt[a]ea claim is attributed to the 2018 conference abstract. The 2021 article examined here does not include it in its extended list. The “joined objects” number removes simple face suffixes such as `a`/`b`; it does not solve every object-identification problem. The scan is a transcription count, not a facsimile re-edition. It also separates standalone tokens from syllabic strings embedded inside composite labels: `KU-RO` occurs as the final component of `PO-TO-KU-RO` twice; `KI-RO` occurs inside `A-KI-RO` once; `QA-PA3` occurs inside `*815-QA-PA3` once on HT31. The latter is especially important because Kvashilava's 2021 article identifies the sequence on HT31 above a vessel ideogram. The exact standalone count is zero, but the sign-sequence is present as a component.

Three points follow.

**First**, the core mathematical pair has materially more corpus support than most of the proposed supplementary anchors. `KU-RO` and `KI-RO` recur; `KU-KU-DA-RA`, `KA-TI` and `PA-I-TO` are very sparse. Sparse forms can still be real words or names, but one or two tokens do not provide a robust paradigm.

**Second**, several forms Kvashilava identifies as names or labels occur in administrative rows with numerals. That is not fatal to a toponymic or anthroponymic reading, but the interpretation needs a clear account of how a place name or ethnonym functions in that row. The context must independently support the proposed referent.

**Third**, the `QA-PA3` claim is not absent from the object. It is not an independent token in the export; rather, the syllabic sequence is embedded in `*815-QA-PA3` on HT31, where the sign group is written above a vessel ideogram. This gives the author's vessel-name interpretation a real epigraphic context, but the segmentation between the logogram and the syllabic sequence still requires inspection of the facsimile.

### Related strings that should not be retrofitted into the Kartvelian proof

The same scan finds `KI-RI-SI` once (TY3b), `KI-RI-TA2` twice (HT114a, HT121) and `SA-RA2` twenty times (20 record faces, 19 joined objects). These are useful comparative targets because of their visible form and accounting contexts. However, they are **not presented as additional proved members of the `*kṛ-oj / *ḱil-oj` pair in the 2015 and 2021 articles discussed above**. They must not be added to the Kartvelian argument after seeing the data unless a source supplies a specific reconstruction and independently testable sound law for each.

## 5. Strengths and weaknesses of the Kartvelian proposal

### What is worth testing

- It offers a morphological account (`root + *-oj`) rather than stopping at two similar strings.
- It attempts to explain the semantic opposition between addition/gathering and fault/lessening.
- It explicitly engages with the internal architecture of Kartvelian roots across Georgian, Svan, Laz and Megrelian.
- It tries to explain `PO-TO-KU-RO`, a form that is awkward for a simple `KU-RO approx Semitic kl` comparison.
- It makes wider predictions about names and vessel terms that can be checked against the corpus.

### What is not yet demonstrated

**The sign values are assumed more than independently established.** Kvashilava takes several Linear A values from their Linear B and Cypriot graphic/phonetic correspondences. Many such correspondences are plausible and accepted for candidate readings, but each value used in an etymology still needs its own paleographic and distributional justification. A decipherment cannot select the values that make the proposed Kartvelian word and then use that word as proof of those same values.

**The phonological rules have to be constrained.** The published account invokes reduced vowels/zero grade, `r` as a syllabic sonant, alternations involving `l/r/Ø`, vowel shifts and a suffix `*-oj`. Some of these are real processes in Kartvelian historical phonology. The question is whether their use in Linear A is regular, obligatory in defined environments, and predictive, rather than an adjustable route from each inscription to a desired form. The paper's explanation of `KU-KU-DA-RA`, for example, invokes the rarity of /o/, `o > u > i`, and omission or replacement of `l` by `r` or zero. That chain must be tested as a single fixed correspondence system on forms not used to build it.

**The comparative roots are not Kartvelian-exclusive.** Kvashilava's own 2015 discussion notes possible comparisons of the gather/bind root with Indo-European `*k’er-/*k’or-/*k’r-` and Proto-Nostratic reconstructions; the defect/lessen root is also compared in the paper with Proto-Afroasiatic, Semitic and Nostratic proposals. These comparisons do not refute Kartvelian, but they mean that semantic matching of “gather” or “defect” is not a unique Kartvelian fingerprint. The discriminating evidence must come from regular sound correspondences, morphology and a set of exclusive shared innovations.

**The name identifications are weakly replicated.** `PA-I-TO` as Phaistos is an attractive geographical proposal, but the two occurrences in this export are followed by quantities. `KU-KU-DA-RA` appears once as a unit entry on HT117a. `MA-KA-RI-TE` appears twice, including a personnel-list heading context on HT117a. These are not independent inscriptions that unambiguously spell a Kartvelian toponym or ethnonym. They remain proposals.

**The full corpus has not been shown to decode without exceptions.** The 2021 article states that the material “wholly supports” the author's reading. To establish that, the proposal would need reproducible translations of a broad, pre-specified sample, including votive formulas, religious inscriptions, names, administrative records and rare sign sequences, with damaged or undeciphered items honestly reported. A few selected parallels cannot substitute for this.

## 6. Comparison: Semitic versus Kartvelian

| Test | Semitic `KU-RO sim kl/kull` | Common Kartvelian proposal |
|---|---|---|
| Functional starting point | Total/sum is well established | Total/addition is well established |
| Main lexical bridge | `kl/kull` “all/total” | `*kṛ-oj` “bind/gather/add” |
| `KI-RO` bridge | Semitic comparisons are possible, but no consensus | `*ḱil-oj` “fault/defect/lessen” |
| `PO-TO-KU-RO` | First element `PO-TO-` unexplained by simple Semitic analysis | Interpreted as `*pot-oj + *kur-oj` |
| Broader data | No full Semitic decipherment; possible loans remain | More lexical claims, but many are rare or context-sensitive |
| Main risk | One attractive short word is mistaken for genetic proof | Flexible phonological reconstruction makes selected words appear to fit |
| What would validate it | Regular Semitic sound/morphological correspondences across independent vocabulary and syntax | Regular Kartvelian correspondences, productive morphology, predictions on unseen forms and full-text translations |

At present, **neither model wins**. The Semitic proposal has an attractive short match and a plausible borrowing route, but `PO-TO-` and the rest of the corpus remain unresolved. The Kartvelian proposal explains more forms, including `PO-TO-KU-RO`, but its expansion requires many specific sound changes and rare-name identifications that have not been independently validated.

## 7. Falsifiable tests now required

The next comparative phase should be registered before inspecting more candidate matches:

1. **Freeze the grapheme values.** Separate high-confidence Linear A values, values borrowed from Linear B, disputed values and unknown signs. Do not alter a value to rescue an etymology.
2. **Freeze the sound-change rules.** For Semitic and Kartvelian models alike, list allowed consonant/vowel correspondences, syllable deletions, liquid changes, suffixes and morphological boundaries in advance. Penalize every exception.
3. **Blind-match the vocabulary.** Give each model the same fixed corpus lexicon, without the researcher knowing which form is being evaluated. Compare the number of exact predicted matches against frequency-preserving random baselines and against other language families.
4. **Score morphology, not just roots.** Require the proposed Kartvelian `*-oj` suffix and root alternations to recur in the exact expected environments. Require any Semitic morphology to behave consistently too.
5. **Test held-out texts.** Build the system on a training subset and publish translations for unseen administrative tablets and votive inscriptions. No post-hoc resegmentation of the test set.
6. **Use the rare forms as hard controls.** The current counts for `KI-RI-SI`, `KI-RI-TA2`, `KU-KU-DA-RA`, `KA-TI`, `KA-DI` and `QA-PA3` should be tested as written. Do not treat a zero count as a variant unless an edition or facsimile confirms it.
7. **Compare against Pre-Greek and substrate alternatives.** Similarities to Semitic, Kartvelian or Indo-European must be compared with the possibility of a non-Indo-European Aegean substrate, borrowing, and chance resemblance.

A successful result would predict unseen spellings and text functions. A failed result would identify which proposed correspondences were created by flexible readings rather than by the script.

## 8. Current verdict

- `KU-RO` as an administrative total marker: **strongly supported**.
- Semitic `kl/kull` as a possible loan or cognate: **plausible comparison, not proof**.
- Linear A as a Semitic language: **not demonstrated**.
- Common Kartvelian `*kṛ-oj / *ḱil-oj` analysis: **substantive comparative hypothesis, not independently validated**.
- Full Linear A decipherment by either model: **not achieved**.

The most important outcome of this audit is methodological: the language family must explain the whole system, not just two convincing accounting words. The next research step is a blind, rule-frozen comparison across the complete corpus.

## Sources

- Yves Duhoux, “Linéaire A ku-ro, ‘total’ vel sim.: sémitique ou langue ‘exotique’?”, *Kadmos* 50 (2012), 1–13. [De Gruyter issue record](https://www.degruyterbrill.com/journal/key/kadm/50/1/html); [full-text copy](https://www.academia.edu/26457469/Lin%C3%A9aire_A_ku_ro_total_vel_sim_s%C3%A9mitique_ou_langue_exotique_).
- Gia Kvashilava, “On Decipherment of the Inscriptions of Linear A in the Common Kartvelian Language,” 6th International Conference of Modern Approach in Humanities, Paris, 2–4 November 2018. The abstract proposes `ku-ta` = Cyt[a]ea: [conference PDF](https://www.dpublication.com/wp-content/uploads/2018/12/MAH-6-186.pdf).
- Gia Kvashilava, “Interpretation of the Common Kartvelian Linear A Script Sequences ku-ro and ki-ro,” *Issues of Linguistics*, Ivane Javakhishvili Tbilisi State University (2015), pp. 139–160. [University-hosted PDF](https://press.tsu.ge/data/file_db/elzhurnalebi/Enatmecniereba-2015.pdf), especially pp. 139–160.
- Gia Kvashilava, “On Decipherment of the Inscriptions of Linear A in the Common Kartvelian Language,” *Pro Georgia: Journal of Kartvelological Studies* 31 (2021), 83–100. [Full issue PDF](https://iverieli.nplg.gov.ge/bitstream/1234/529060/1/Pro_Georgia_2021_N31.pdf).
- Gia Kvashilava, “On The Decipherment of Linear A Words Ku-Ro and Ki-Ro in the Common Kartvelian Language,” GLOCAL COMELA 2021 conference-session abstract. [GLOCAL page](https://glocal.soas.ac.uk/comela2021-55/). This is the author's conference presentation, not an independent replication.
- Gia Kvashilava, “On the Decipherment of the Linear A Words Ku-Ro and Ki-Ro in the Common Kartvelian Language,” *Proceedings of the 2nd International Conference on Social Sciences in the 21st Century* (2020). [Conference abstract](https://www.ics21.org/abstract-of-2nd-round/12-611/).
- Robert Bender, “Chance CVC Correspondences in Unrelated Languages,” *Language* 45 (1969), 519–531, cited and discussed by Duhoux.
- Pinned Linear A transcription source: [mwenge/lineara.xyz, commit 43fe7cf](https://github.com/mwenge/lineara.xyz/tree/43fe7cf1abc8e6bb1ea3228c3a1bd5938709620a).


## 9. Standalone words versus embedded sign sequences

The frequency scanner now reports embedded component strings separately. This prevents a mistaken zero-count claim where an author's proposed sequence is present as part of a larger token:

- `KU-RO`: 37 standalone occurrences, plus two as the final component of `PO-TO-KU-RO` (HT122b, HT131b).
- `KI-RO`: 16 standalone occurrences, plus one inside `A-KI-RO` (ARKH4b).
- `QA-PA3`: zero standalone occurrences, but one as the final component of `*815-QA-PA3` (HT31).
- `A-JA`: three standalone occurrences, plus two composite occurrences (`RE-A-JA` on KH97a and a longer composite on KNZf13).
- `KU-TA`: one standalone occurrence, plus one inside `I-KU-TA` (HT35).
- `SA-RA2`: 20 standalone occurrences, plus one inside `A-SA-RA2` (HT89).

The HT31 result matters particularly: Kvashilava (2021, pp.94–95) reads the syllabic sequence `QA-PA3` on HT31 above a vessel ideogram. The digital transcription attaches it to the preceding logogram as `*815-QA-PA3`. The appropriate conclusion is not “the word is absent”; it is “the sequence occurs as a component of a composite token, and the segmentation should be checked against the facsimile”. 


## 10. Fixed-rule correspondence ledger

The word-by-word transformations, publication-specific notations and counter-tests have now been separated into [the Kartvelian correspondence ledger](KARTVELIAN_CORRESPONDENCE_LEDGER_2026-12-28.md) and [machine-readable ledger](../results/kartvelian-correspondence-ledger-2026-12-28.json). In particular, K15 (2015: `*kṛ-oj`, `*ḱil-oj`) is kept distinct from K21 (2021: `*kur-oj`, `*kir-oj/*kil-oj`). The 2018 `KU-TA` = Cyt[a]ea proposal is also separately dated. The next phase must not swap these reconstructions between training and held-out words.
