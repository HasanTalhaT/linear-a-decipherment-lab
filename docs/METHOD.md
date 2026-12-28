# İZ-8: A reproducible protocol for Linear A analysis

## Purpose

İZ-8 (İşaret Temelli, İç Dağılımı Önceleyen Sekiz Katmanlı Çözümleme) is a hypothesis-neutral protocol for describing the Linear A corpus before assigning meanings or language-family affiliations. It is exploratory and does not claim to decipher Linear A.

## The eight layers

1. **Corpus identity.** Record inscription ID, object, face, join status, findspot, date, support and edition. Count physical documents separately from catalogue records.
2. **Diplomatic transcription.** Preserve the published transcription exactly. Store restorations, uncertain signs, underdots, erasures, line breaks and word dividers as independent metadata.
3. **Sign role.** Distinguish syllabograms, logograms, fractions, numerals, transaction marks and unknown signs. Never infer a phonetic value from a role label or a proposed gloss.
4. **Word segmentation.** Keep the edition's segmentation, alternate segmentations and damage boundaries. A line break is not automatically a word boundary.
5. **Internal distribution.** Count tokens, distinct documents, distinct objects, sites and support types separately. Formula copies are not independent grammatical attestations.
6. **Morphological paradigms.** Compare repeated forms, stem alternations and controlled environments. A frequent final sign is a suffix candidate, not a suffix proof.
7. **Syntax and genre.** Model word order and co-occurrence separately by genre (administrative, ritual, ownership, short graffiti, etc.).
8. **Historical comparison.** Only after internal structure is established, test Anatolian, Semitic, Hurrian, Egyptian, contact and unknown-language hypotheses against regular sound correspondences and independent morphology.

## Data fields and normalization

- `raw`: exact input form; never overwritten.
- `comparison_form`: Unicode-normalized, uppercased form with square brackets removed for matching only.
- `has_editorial_brackets`, `has_question_mark`, `has_underdot`, `has_ellipsis`: independent uncertainty flags.
- `has_special_sign`, `has_logogram_separator`: markers for groups that must not enter the strict alphabetic multi-sign sample.
- `is_strict_alphabetic_multisign_string`: at least two alphabetic hyphen-separated groups, no editorial uncertainty, no special-sign notation, no logogram separator and no numeral.

The comparison key is not a new reading. It is a convenience index. Question marks, ellipses, special signs and uncertainty metadata are retained.

**Important limitation:** the strict multi-sign filter is only a structural filter over transliteration strings. The transcription alphabet is not a phonological analysis. This filter does not prove that any group is a syllabogram or a CV syllable, and it may retain logographic or otherwise non-phonetic forms. Its counts must not be described as counts of syllabic words.

## Counting rules

1. A token count is not a document count.
2. Multiple faces, joined fragments and duplicate catalogue records must be reconciled before document-level inference.
3. Repeated ritual formulae are evidence for formula structure; they are not independent examples of productive morphology.
4. Counts must be stratified by site, object/support, chronology and genre whenever the source permits.
5. The absence of a form in a subset is not evidence of absence from Linear A as a whole.
6. Do not compute p-values from small, dependent, formula-heavy samples. Permutation tests are reserved for a pre-registered analysis with defensible independent units and a stated null model.

## Hypothesis card template

Every linguistic proposal must state observed forms and exact source IDs; physical reading certainty and editorial restoration status; proposed segmentation and function; alternative explanations; cross-document and cross-site evidence; predicted new forms or contexts; an explicit falsification condition; and a confidence tier.

## Current safeguards

- No gloss, translation, root, language-family label or decipherment proposal is used to compute raw frequency statistics.
- The scripts do not infer that a sign is phonetic because it appears in a word list.
- A sign such as A301 is analyzed separately when standalone and when embedded in a multi-sign group.
- A candidate suffix is described by token, document, site and distinct-stem counts. No grammatical function is assigned by frequency alone.
