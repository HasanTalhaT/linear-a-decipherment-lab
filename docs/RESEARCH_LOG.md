# Research log

## 2026-12-28 — Baseline audit and method freeze v0.1

The machine-readable Kaphtor `translations` object held 716 document records and 2,208 token records. It is an annotated subset, not the full inscription inventory. The input contained 229 records with square-bracket restoration notation, 68 with question marks and 474 without a proposed reading field.

### Tests performed

1. Counted record IDs and `words[].linear_a` items.
2. Preserved raw spellings and created a secondary comparison key by Unicode normalization, uppercasing, dash normalization and removal of square brackets only.
3. Tracked brackets, question marks, underdots and ellipses separately.
4. Audited A301: 271 token records; 239 standalone and 32 embedded. 234 standalone instances were attached to nodule records.
5. Recorded exact and broader damaged/variant formula counts separately.
6. Distinguished an earlier broad ending scan from the stricter v0.1 filter.

### Main observations

- Haghia Triada contributes 452 of 716 records (about 63%).
- `A-TA-I-*301-WA-JA` occurs exactly in ten records across five sites in the annotated subset.
- Several libation-formula forms recur, but readings include restorations and variants.
- -TE and -TI deserve paradigm testing, but neither is established as a suffix.
- The subset does not establish KI- or I-JA paradigms.

### Safeguards

Do not select a language family from lexical resemblance; use no glosses in token-frequency calculations; do not treat formula copies as independent grammar examples; do not equate standalone A301 with /na/ without sign-role evidence; do not treat repeated final signs as morphemes.

## 2026-12-28 — A301 context/support audit

A focused pass returned 271 tokens across 269 document records: 239 standalone tokens in 237 records and 32 embedded tokens in 32 records. 234 standalone occurrences are on nodules. No embedded occurrence in this subset is on a nodule.

This supports a support-conditioned function hypothesis, but does not prove standalone A301 is a logogram or embedded A301 is phonetic. The next decisive step is to compare SigLA position-level role, certainty, face and erasure data against facsimiles and GORILA/RILA-S1 readings.

  
## 2026-12-28 — External audit of the Semitic/Tinitic proposal

The current December 2026 preprint and its A-M language-identification suite were reviewed alongside the earlier August 2026 version and an independent September 2026 reproducibility audit. This was a documentary/methodological review; the December A-M code was not independently rerun in this pass.

### Current December 2026 claim

Tom di Mino's December preprint classifies Linear A as "Tinitic", an independent Central Semitic branch. It proposes a full reading of the Iouktas libation formula and a large lexicon. The publication identifies itself as a preprint. Its claimed sign values, word meanings and translations remain hypotheses pending independent assessment.

### A-M test suite: what the author's own results support

- A (word shape) and B (Kober trios): Semitic ranks first, but neither passes its permutation test.
- C (liturgy cohesion), E (verbal edge frames) and I (bound-affix morphology): explicitly exploratory/inconclusive.
- D (pre-linguistic semantic anchors): strong Semitic signal on a small, curated anchor set; the reported result is notable but does not by itself establish grammatical productivity or a language branch.
- F (ligature acrophony): an auxiliary result on a small sample; requires independent paleographic and phonological replication.
- G (formula variants): reports fits to a small set of formula pairs but does not score rival languages, so it cannot identify a language family.
- H (onomastics): weakens under a frequency-safe null and does not provide robust branch identification.
- J (dictionary audit) and K (fraction audit): useful alternative checks, but their inputs overlap the same semantic anchor material used elsewhere. Do not count D, J and K as three independent confirmations.
- L (backward-projection stress test): a useful safeguard, but it is an internal model check rather than an external decipherment key.
- M (QAP / auxiliary analysis): described by the author as conditional and overlapping earlier evidence; the whole-corpus QAP result is exploratory.

The suite's positive results are meaningful enough to warrant replication. The weaker and inconclusive tests matter just as much: the current evidence does not yet establish a stable productive grammar, and the specifically Central Semitic classification is more specific than the tests securely demonstrate.

### External September audit: scope and results

Kris Bennett's public project, "A fair test of Ya Diktu", audited the August 12, 2026 preprint version. It is not an audit of the December 2026 60-page revision. Its own stated scope is spelling/root matching; it did not test contextual meaning, and its author explicitly says it cannot decide whether Linear A is Semitic.

The audit reproduced most corpus counts and many of the paper's readings, which is a positive result. It also reverse-engineered 66 spelling rules, 19 of which were used in the earlier paper without being stated explicitly. Its matcher reproduced 86 of 89 readings using the recovered rules. In a broad word-root matching exercise, real Linear A, shuffled words and synthetic words matched Hebrew roots at similar rates. For the earlier version's *301=/na/ claim, the proposed value ranked fifth among 27 candidate values in the audit's metric; the audit's own controls also showed that its metric could rank a known sign value very poorly, so this result weakens the claimed uniqueness but does not disprove /na/.

The most important circularity test concerned rules introduced only in the passage where the matching word was interpreted. Of the 31 readings that survived using only explicitly stated rules, 11 depended on at least one rule introduced in the same passage; none of those 11 survived when that rule was switched off. The three k-n-s readings and the earlier *301=/na/ reading were among these cases. This is a serious warning against counting a word-specific rule and the reading it enables as independent evidence.

The audit also identifies disputed segmentations and an inconsistent treatment of PK Za 11. These must be rechecked against the December revision and primary editions before being carried forward as current objections.

### Our existing A301 observation

Our separate 716-record annotated subset contained 271 *301 tokens: 239 standalone and 32 embedded; 234 of 239 standalone cases were attached to nodules, and no embedded case in this subset occurred on a nodule. This is compatible with a support-conditioned or polyvalent sign role. It does not independently demonstrate that the embedded sign is /na/ or that the standalone sign means "dwelling/temple".

### Working conclusion

The Semitic/Tinitic proposal is a serious, testable research hypothesis with publicly inspectable code and a more sophisticated validation suite than the early version. It is not yet a demonstrated decipherment. The positive semantic evidence deserves replication; the grammar and branch assignment remain underdetermined; the older external audit is a useful challenge but does not directly evaluate the December revision.

### Next experimental priorities

1. Freeze the December corpus snapshot, sign table, segmentation and every reading rule.
2. Independently reproduce tests A-M from source files, then repeat with a genuinely held-out set of documents.
3. Count overlapping source observations across tests and correct for dependence and multiple comparisons.
4. Construct null strings preserving sign frequencies, bigrams/trigrams, word length, site, genre and scribal distribution.
5. Obtain blind semantic anchors from epigraphists who do not know the proposed language family.
6. Test paradigms and syntax on non-ritual administrative material, not only repeated liturgical formulae.
7. Compare Akkadian, Amorite, Ugaritic, Hebrew, Aramaic and other branches separately before assigning Central Semitic status.
8. Re-audit *301 position by position against SigLA, facsimiles and primary editions.
9. Pre-register predictions for unseen inscriptions and publish the predictions before decoding them.


## 2026-12-28 — Direct source re-read and ending-distribution audit

Re-fetched the exact Kaphtor translations.json blob (9d4d94181d9bbc94215bc0c278cd289d100e08bd) through the GitHub source API and reran transliteration-only counts in a fresh pass. Results: 716 document records, 2,208 token records, 1,054 normalized comparison forms, 732 strict syllabic-candidate tokens and 508 strict unique forms. The earlier baseline recorded 1,052 normalized forms. Since the source SHA is unchanged, this two-form discrepancy is a normalization/reimplementation discrepancy; it is explicitly unresolved rather than silently overwritten.

A301 was reproduced exactly: 271 tokens, 239 standalone and 32 embedded; 234 standalone tokens occur on nodules. The support-conditioned distribution remains strong in this subset, but no phonetic value is inferred from that distribution.

Strict ending frequencies: -RO 65 tokens/55 documents/17 preceding strings; -TE 35/34/24; -NA 35/33/29; -TI 33/26/28; -RE 32/27/22. These are word-final syllable counts, not suffix counts.

The only exact preceding string shared by -TE and -TI in this sample is TA-NA: TA-NA-TE occurs once at ZA10a; TA-NA-TI occurs four times on Haghia Triada tablets (HT7a, HT10b, HT49a, HT98a). The December Ya Diktu preprint interprets these as Tanat/Tanati, a proposed divine-name variant, and compares Linear B ta-na-to. This makes the pair a high-priority onomastic test, not evidence yet for productive general suffixes.

The site distributions differ: -TE is spread over 16 site labels; -TI is concentrated at Haghia Triada (19 of 33 tokens) and Knossos (5 of 33). Site, genre and scribal hand must be controlled. Contexts and exact record IDs are preserved in docs/MORPHOLOGY_ENDING_AUDIT_2026-12-28.md and results/morphology-ending-audit-2026-12-28.json.


## 2026-12-28 — Onomastic comparison and paleographic correction for TA-NA forms

A focused cross-source review found a valuable alternative to the Semitic-theonym reading. Brent Davis (2010, pp. 53–54) had already listed Linear A ZA 10a TA-NA-TE beside a Linear B personal name TA-NA-TO, together with DA-I-PI-TA and PA-JA-RE / PA-JA-RO comparisons. Davis treats these as possible personal-name parallels and explicitly warns that Linear A sign values may differ from Linear B, and that such correspondences are not translations. The Ariana Linear A Project transcribes ZA 10a TA-NA-TE and A-TA-NA-TE but records no reading. This is a neutral onomastic baseline.

The December 2026 Ya Diktu proposal identifies TA-NA-TE / TA-NA-TI with the later Punic divine name TNT (Tanit/Tinnit). The historical comparison is not straightforward. Jo Ann Hackett's 2022 study records a seventh–sixth-century BCE Sarepta inscription dedicated to TNT ʿAshtart, and surveys competing explanations of the name. The Louvre epigraphic study documents later Phoenician/Punic spellings TYNT and TNYT and Greek forms ΘΙΝΙΘ / ΘΕΝΕΙΘ, while noting that the origin of the name is not settled. This later attestation does not rule out an older name, but a direct LM IB–Punic identification needs a chronological and phonological bridge.

Critical paleographic exception: the Kaphtor linear_a field exports HT 49a as TA-NA-TI without a dot. The HT 49a page's epigraphic note citing GORILA I 93 gives ]TẠ-NA-TI 1[, with the first TA underdotted. The raw token count remains four HT records, but the epigraphically unmarked count is three (HT7a, HT10b, HT98a). The -TI raw-export total drops from 33 tokens /26 documents to 32 /25 after this known manual exclusion. This shows that the source export is not always fully diplomatic. See docs/ONOMASTIC_CASE_TA-NA.md and the updated morphology audit.
