# Morphological ending audit: -TE and -TI

**Date:** 28 December 2026  
**Source snapshot:** Kaphtor translations.json, blob 9d4d94181d9bbc94215bc0c278cd289d100e08bd  
**Sample:** 716 annotated document records; 2,208 token records  
**Method:** transliteration-only counts. Glosses, proposed readings, roots and confidence labels were not used.

## 1. Recalculated sample

Using the repository's current comparison normalization (NFKC, dash normalization, uppercasing, square-bracket removal and whitespace removal), the snapshot yields 1,054 comparison forms. A prior baseline notebook reported 1,052. The two-form discrepancy is unresolved and is retained in the research log rather than concealed.

The strict alphabetic multi-sign sample contains 732 tokens and 508 distinct comparison forms in the Kaphtor linear_a field. It is only a transliteration-shape filter, not proof of syllabogram/CV status, and can retain logograms. HT 49a also shows that the source field can omit epigraphic underdots: GORILA I 93 gives its first sign in TA-NA-TI as underdotted TẠ. The adjusted secure count for this precise string is therefore three, not four. It excludes editorially restored or uncertain tokens, underdots, ellipses, special signs, logogram separators and single-sign entries.

## 2. Most frequent strict final transliteration labels

| Final transliteration label | Tokens | Documents | Distinct preceding strings |
|---|---:|---:|---:|
| -RO | 65 | 55 | 17 |
| -TE | 35 | 34 | 24 |
| -NA | 35 | 33 | 29 |
| -TI | 33 | 26 | 28 |
| -RE | 32 | 27 | 22 |
| -RA | 31 | 29 | 25 |
| -RU | 29 | 23 | 16 |
| -TA | 26 | 25 | 22 |
| -SE | 26 | 24 | 18 |
| -JA | 25 | 24 | 23 |

These are final transliteration-label frequencies, not phonological syllable or morphological suffix counts. The "preceding string" is a purely mechanical split before the final hyphen. It is not a morpheme segmentation.

## 3. Distribution is not uniform

- -TE: 35 tokens in 34 documents, spread across 16 site labels. Haghia Triada contributes 9; Zakros 5; Iouktas and Khania 3 each.
- -TI: 33 tokens in 26 documents. Haghia Triada contributes 19 tokens; Knossos contributes 5; the remaining tokens are scattered across eight other site labels.
- -NA: 35 tokens in 33 documents, with 20 at Haghia Triada.
- -RO: 65 tokens in 55 documents, 54 of them at Haghia Triada.

This uneven geography and the administrative/ritual support mix create a confound. Site, genre, scribal practice and object type must be controlled before interpreting a final sign as a grammatical marker.

## 4. The only exact -TE/-TI shared base

Within the strict alphabetic multi-sign sample, the only exact preceding string attested with both terminal labels TE and TI is TA-NA:

- TA-NA-TE: once, ZA 10a, Zakros, tablet.
- TA-NA-TI: four times in the Kaphtor transliteration field (HT 7a, HT 10b, HT 49a and HT 98a), all Haghia Triada tablets. However, HT 49a's GORILA I 93 epigraphic note gives the initial sign as underdotted TẠ. Only three of these are unmarked in the epigraphic note.

ZA 10a also has A-TA-NA-TE elsewhere in the same list. The four raw-export Haghia Triada examples are concentrated in one site and may reflect one scribal or administrative tradition; after the HT 49a underdot correction, three remain unmarked. The raw export -TI total of 33 tokens in 26 documents becomes 32 tokens in 25 documents after this one known exclusion. The terminal label remains the same comparison string; the sign's paleographic certainty is what changes. The wider raw corpus includes longer or damaged TA-NA forms, but these are not automatically the same lexical item and were not merged into this strict comparison.

The December 2026 Ya Diktu preprint explicitly interprets TA-NA-TE as Tanāt and TA-NA-TI as Tanāti, variants of a proposed divine name, and compares Linear B ta-na-to. This is an important proposed onomastic explanation for the exact TE/TI alternation. If correct, the pair is evidence about the spelling of a name, not evidence that -TE and -TI are productive general-purpose suffixes.

## 5. Interpretation

The data justify retaining -TE and -TI as ending candidates, but not assigning them a person, tense, case or derivational function. There is no broad exact-stem alternation set in this sample. The single shared base, TA-NA, has a plausible named-entity interpretation in the current preprint and a strong site imbalance.

A productive morphological claim would require several stems with the same alternation in comparable syntactic slots, ideally on independent objects, sites and scribal hands, with predictable meanings or functions. Repetition of one name or one administrative formula is insufficient.

## 6. Next tests

1. Check TA-NA-TE, TA-NA-TI, TI-NI-TA and Linear B ta-na-to against primary editions and sign facsimiles.
2. Identify the scribal hands and administrative genre of the four HT records; compare them with ZA 10a.
3. Build a complete paradigm candidate table for every repeated stem with alternate final signs, retaining raw uncertainty and document identity.
4. Compare positions and co-text within the same genre. Do not pool ritual vessels, tablets, nodules and graffiti as if they were one grammatical environment.
5. Test proposed -TE/-TI functions on held-out forms not used to formulate them.

**Conclusion:** -TE/-TI remains a morphology question. The observed TA-NA alternation currently favours an onomastic/lexical test before a general suffix analysis.
