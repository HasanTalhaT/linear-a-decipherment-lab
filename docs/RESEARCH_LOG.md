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


## 2026-12-28 — Fraction-aware accounting control: KU-RO and KI-RO

Rebuilt the fraction-aware accounting test against the pinned Linear A Explorer source. The code decodes complete Aegean integers from raw sign characters and reads conventional fraction characters as exact rational values. Tablet rows are eligible only when the text/quantity sequence is uninterrupted and unmarked; the search compares each labelled quantity with sums of 2–12 immediately preceding eligible rows within the same parsed block.

The audit returned 758 eligible rows (606 integer, 152 fractional), 97 continuous blocks of at least three rows, representing 76 inferred objects. It found 19 eligible KU-RO positions and four eligible KI-RO positions.

KU-RO closes exactly in eight distinct objects:
- HT 9b: 3+3+8+2+2+2+4 = 24
- HT 11b: 40+30+50+30+30 = 180
- HT 88: six entries of 1 = 6
- HT 89: 23+22+24+13+5 = 87
- HT 94b: five entries of 1 = 5
- HT 104: 45½+20½+29 = 95
- HT 117a: ten entries of 1 = 10
- HT 127b: 156+72+24+15+11+14 = 292

HT 104 is the fraction-aware check: 45½ + 20½ + 29 exactly equals the displayed KU-RO 95. The public reference repository's 4,999-permutation analysis (seed 20260914) reports p=.0002 and max-statistic adjusted p=.0002 for the eight-object result. Our independent run reproduced all eight exact sums and object IDs; it did not independently rerun that randomisation.

KI-RO occurs in four eligible numeric contexts (HT 15, HT 30, HT 34 and HT 123+124a), but none is an exact preceding-sum closure under this rule. This suggests a different accounting role from KU-RO in the sampled records, but does not establish "deficit", "remaining balance" or any other gloss. In HT 123+124a, KI-RO and KU-RO alternate among commodity rows and fractional values; this full object needs a separate discourse/accounting analysis.

The code and regression tests are in src/linear_a_lab/accounting.py and tests/test_accounting.py. The machine-readable outputs and interpretive limits are in results/accounting-control-2026-12-28.json and docs/ACCOUNTING_CONTROL_KU-RO_KI-RO_2026-12-28.md.


## 2026-12-28 — KI-RO contextual literature and terminal-break sensitivity

A follow-up epigraphic check found two full written terminal KI-RO amounts conservatively excluded by the strict machine filter because their raw number tokens carry a trailing break marker:
- HT 123+124a: the closing `KI-RO 6`; the visible 6 is followed by a break marker.
- HT 123+124b: `KU-RO 20 KI-RO 5`; the visible 5 is followed by a break. Corazza et al. (2021) exclude HT123b from their fraction sample because of doubtful readings and scribal errors.

**Correction concerning HT 118:** Palmer (1995, p. 141) describes the record as ending `KU-RO 30 KI-RO 15`. However, the pinned Explorer source, lineara.eu's SigLA-derived object transcription, and the Ariana Project transcribe the final sequence as `KU-RO 30 KI 15`, with the single sign KI, not the full two-sign word KI-RO. The current Plasma/Ya Diktu page also records the written token as KI and proposes that it abbreviates KI-RO (Candidate). Thus HT118 is a possible abbreviated KI-RO use or a disputed reading/word division, not a secure full written KI-RO attestation. It is excluded from the full-form KI-RO counts.

Palmer (1995, p. 137 n.16) says KI-RO resembles Linear B o-pe-ro ("owing") in some contexts and that KI-RO amounts can be added up on HT123, but she cautions that this does not explain all contexts and the exact meaning remains unknown. Cash & Cash (2012) propose a fiscal term in a proportional-accounting reconstruction of HT123a; that model depends on disputed signs and fractional values. The current Plasma/Ya Diktu lexicon's "owed/outstanding balance" gloss is compatible with Palmer's suggestion but is not independent confirmation.

HT123+124a's KI-RO entries include Linear A A711 X (U+1074E), which the Unicode chart names X without assigning a mathematical value. Therefore the proposed KI-RO 6 total cannot be independently recalculated from all subentries without assuming an unknown value. The strict audit records four clean KI-RO numeric positions and no preceding-sum closure, plus two full written terminal-break amounts (6 on HT123+124a; 5 on HT123+124b) separately. This does not disprove an outstanding/owed function; it demonstrates that the available arithmetic and damaged data do not yet yield a complete, reproducible paradigm.

Sources: Palmer 1995, pp. 137 n.16 and 141; Cash & Cash 2012, DOI 10.1515/KADMOS.2011.000; Corazza et al. 2021, DOI 10.1016/j.jas.2020.105214; Unicode Linear A block chart for A711 X; SigLA-derived lineara.eu and Ariana Project HT118 object-level transcriptions.


## 2026-12-28 — Full-corpus single-sign KI context audit

The pinned 1,721-record Explorer source contains 19 one-sign KI entries in 15 documents. Of these, 9 are immediately followed by a number; one more has an intervening sign before the number (KH7a: KI *334 4); nine have no same-row quantity. The ten numeric contexts are all tablets: HT49a (two KI 1), HT97a (KI 3), HT100 (KI 2), HT118 (KI 10, KI 4, KI 1, final KI 15), TY3a (KI 5), and KH7a (KI *334 4). Eight of the numeric rows are at Haghia Triada, one at Tylissos and one at Khania. The nine non-numeric instances include HT54b, HT81, HT154, KEZb3, THEfr.1, ZA21b, ZA26a, ARKH1a and KKHZb1.

The important HT118 pattern is exact: 10+4+1=15. The pig account's recipient quantities total 35 while KU-RO gives 30; the three KI amounts and final KI 15 form a separately balanced column. Montecchi (2008; printed 2010, pp.313–326), as summarized by the PAITO Project, argues that KI is an abbreviation of KI-RO in HT118. Ariana records the same proposal (citing Raison & Pope 1978, pp.147–148). However, Montecchi is also summarized as treating KI in HT49a/HT97a/HT100 differently, plausibly as a roster/person-category sign. TY3a is an oil/commodity context; KH7a has an intervening *334 sign. The same written KI should therefore not be universally expanded to KI-RO.

This audit provides evidence for a context-specific abbreviated deficit marker in HT118; it does not establish a universal KI-RO equivalence. See docs/SINGLE_KI_CONTEXT_AUDIT_2026-12-28.md.

## 2026-12-28 — KI-RO cross-document reconciliation and administrative-label co-occurrence

A pinned-source scan found 16 full written KI-RO tokens in 12 record IDs: HT1, HT15, HT30, HT34, HT37, HT55a, HT88, HT93b, HT94b, HT117a, HT123+124a and HT123+124b. Uchitel (2002–2003, p.84 n.9) argues HT1 KI-RO 197 is probably a spelling error for the personal name KI-DA-RO. Excluding that one entry leaves 15 occurrences in 11 record faces; joining the HT123+124a and b faces leaves ten physical tablets. This reconciles the raw source count with the current Plasma/Ya Diktu page's 15 occurrences on ten tablets.

The cross-tab gives:
- no KI-RO tablet has a separate exact token TE;
- KI-RO co-occurs with SA-RA₂ on HT30 and HT34;
- KI-RO co-occurs with KU-RO on HT88, HT94b, HT117a, HT123+124a and HT123+124b;
- exact TE-token absence does not mean -TE is absent from words on the same tablets: HT34 has DA-JU-TE; HT94b DE-ME-TE; HT117a MA-KA-RI-TE and TE-JA-RE.

The no-TE result therefore needs a precise operational definition: TE as a separate logogram/administrative label, not TE as a word-final transliteration group. The same-document SA-RA₂ and KU-RO overlaps support an administrative contrast hypothesis, but exact syntactic/column structure must be inspected before assigning paid-in, due, deficit or total meanings. See docs/KI-RO_DEFICIT_CONTEXT_AUDIT_2026-12-28.md and results/ki-ro-context-audit-2026-12-28.json.

## 2026-12-28 — KI-RO personnel roster count closure

A separate structural test was run on the three KI-RO headings followed by KU-RO totals identified by Uchitel (2002–2003, pp.84–85). The rule was fixed in advance for this test: between a KI-RO heading and the next KU-RO row, count rows with one alphabetic multi-sign label followed by the Aegean numeral 1; compare that count with the KU-RO numeral.

All three tablet records close exactly:
- HT88: six entries (KU-PA3-PA3, KA-JU, KU-PA3-NU, PA-JA-RE, SA-MA-RO, DA-TA-RE) and KU-RO 6.
- HT94b: five entries (TU-MA, PA-TA-NE, DE-DI, KE-KI-RU, SA-RU) and KU-RO 5.
- HT117a: ten entries (U-SU, MI-TU, KU-RA-MU, MA-RU, KU-PA3-NU, TU-JU-MA, U-DI-MI, MI-RU-TA-RA-RE, TE-JA-RE, NA-DA-RE) and KU-RO 10.

This reproduces the count relation in Uchitel's paper and strengthens the personnel-list/deficit interpretation. The arithmetic establishes only that the listed one-unit entries equal the final total. Interpreting those people as absent workers depends on the separate KA-PA roster on HT94a and the wider tablet structure. It does not prove a universal meaning for KIRO in HT123 commodity accounts.


## 2026-12-28 — HT123 KI-RO competing-model sensitivity analysis

Added a separate exact-rational test module and two regression tests for HT123a. It keeps the literal GORILA/Explorer-style sum scenario distinct from Cash & Cash's Table 8 differential model.

Under the literal KI-RO amounts 1+X, X, 3/4, 3/4 and a final total of 6, the equation forces X=7/4. If the final total is corrected to 5, it forces X=5/4. If the second entry is read as 2+X and the total remains 6, X=3/4. This shows that the inferred fraction value depends on the contested second-row reading and final numeral.

Cash & Cash (2012) instead model each KI-RO figure as K=(O-V)/5+(T-W), with row baselines (30,7) and (15,3.5), and Table 8 values J=1/2, E=1/4, A=1/20, H=3/10, X=9/20. Exact-rational verification reproduces their rows: 1.45, 2.05, 0.75 and 0.75, total 5. Their preferred solution requires the second KI-RO row to read 2+A rather than the simpler X-only form, and requires the visible final 6[ to be corrected to 5. Monti (2012, Kadmos 51) argues these positive residuals are surpluses, not deficits.

The personnel-list interpretation from Uchitel and the HT88/HT94b/HT117a count closures remains contextually plausible. HT123 does not independently establish a universal "deficit" meaning. The current working functional category for KI-RO is "administrative variance/balance/differential", with direction determined by transaction context.

See docs/HT123_COMPETING_KI-RO_MODELS_2026-12-28.md and results/ht123-competing-models-2026-12-28.json.


## 2026-12-28 — Duhoux Semitic control and Kvashilava Kartvelian proposal audit

Read Duhoux (2012) against the primary 2015 and 2021 Kvashilava publications. Duhoux separates chance resemblance, borrowing and genetic relationship for KU-RO ~ Semitic kl/kull. He notes phonetic uncertainty (possible velar voicing/aspiration, liquid r/l, unwritten consonants), semantic uncertainty (KU-RO introduces a total but may mean “so much” rather than “all”), and the unresolved PO-TO- element in PO-TO-KU-RO. He argues that a genetic Semitic proposal needs additional isoglosses across the full corpus, especially votive texts; a single match could be a loanword.

Kvashilava's 2015 and 2021 works offer a stronger, morphological alternative: CK *kṛ-oj (bind/gather/collect/add) for KU-RO and *ḱil-oj (fault/defect/lessen/subtract) for KI-RO, with suffix *-oj and the principle of monovocalism. The 2021 article extends this to PO-TO-KU-RO, MA-KA-RI-TE, PA-I-TO, KU-KU-DA-RA, KA-TI, KA-DI and QA-PA3. The 2015 discussion itself also compares the gather/defect roots with Indo-European, Afroasiatic/Semitic and Nostratic roots, so the semantic parallels are not uniquely Kartvelian by themselves.

A new fixed-list scan over all 1,721 pinned records gives:
- KU-RO 37 tokens / 34 record faces / 29 joined objects;
- KI-RO 16 / 12 / 11 (15 / 11 / 10 if HT1 is excluded as Uchitel's probable KI-DA-RO name error);
- PO-TO-KU-RO 2 / 2 / 2;
- PA-I-TO 2 / 2 / 2;
- KU-KU-DA-RA 1 / 1 / 1;
- MA-KA-RI-TE 2 / 2 / 2;
- KA-TI 1 / 1 / 1;
- KA-DI 2 / 2 / 2;
- QA-PA3 0;
- A-JA 3 / 3 / 3;
- KU-TA 1 / 1 / 1.
The other strings KI-RI-SI (1), KI-RI-TA2 (2) and SA-RA2 (20) remain separate exploratory comparanda; the 2015/2021 core papers do not establish them as members of the *kṛ-oj / *ḱil-oj derivation.

The exact-string scanner has been extended with source grouping so the published Kartvelian forms are distinguished from additional unassigned strings. It preserves zeros and contexts. The result is not a phonological or semantic test yet. Next step: freeze sign values and sound-change rules, test the full candidate set on facsimiles, then run blind held-out predictions and frequency-preserving nulls.

See docs/KU-RO_SEMITIC_AND_KARTVELIAN_AUDIT_2026-12-28.md and results/comparative-anchor-frequencies-2026-12-28.json.


## 2026-12-28 — Full-corpus lexical scanner: live pinned-source CI and embedded-component audit

The exact-string scanner was strengthened in two ways. First, it now separates independent tokens from syllabic sequences embedded in composite labels. This matters for HT31: `QA-PA3` is not an independent token, but appears in the written transcription as `*815-QA-PA3` above a vessel ideogram. Kvashilava 2021, pp.94–95, discusses this as the HT31 vessel-name sequence. It is not valid to report QA-PA3 simply absent. The same component audit detects `KU-RO` in `PO-TO-KU-RO` (HT122b/HT131b), `KI-RO` in `A-KI-RO` (ARKH4b), `A-JA` in `RE-A-JA` (KH97a) and a long composite on KNZf13, `KU-TA` in `I-KU-TA` (HT35), and `SA-RA2` in `A-SA-RA2` (HT89).

Second, the scanner's row-boundary handling was corrected. The exact token counts had not changed, but the earlier escaped newline comparison could merge a document's rows in the context output. A full-corpus regression now asserts the HT31 row is exactly `*815-QA-PA3 10` and that the embedded KU-RO matches are on HT122b and HT131b.

The GitHub Actions workflow now downloads the pinned upstream file at commit `43fe7cf1abc8e6bb1ea3228c3a1bd5938709620a`, verifies SHA-256 `4da8e1f9693d30880ee505e56541fc189add70605bad88436c44a8e11a57764c`, runs the full 1,721-record regression test, and executes the `linear-a-lexical-audit` CLI. The first end-to-end run passed on Python 3.10, 3.11 and 3.12. This validates the real pinned input rather than synthetic fixtures alone.

Source data remain external and are fetched ephemerally in CI; the repository does not redistribute the full GORILA-derived transcription.


## 2026-12-28 — Publication-specific Kartvelian correspondence models frozen

A close read of the 2015 and 2021 primary publications shows that the central root notations are not identical:
- 2015 KU-RO: `*ḳr-oj / *kṛ-oj`, derived from a full-grade `*ḳer-/*ḳar-` root by monovocalism/zero grade, with syllabic `*r̥`; suffixal `*-w-ej/*-w-aj` > `*-oj`.
- 2015 KI-RO/KI-LO: `*ḱil-oj`, from a `*ḱel-/*ḱal-` family via zero/reduced grade; the Linear A sign is allowed as RO/LO.
- 2021 KU-RO: `*kur-oj`; KI-RO: `*kir-oj/*kil-oj`, both described as CVS roots plus `*-oj`.

This notation shift may be a normalization or a revised reconstruction, but the papers need an explicit bridge before the two models can be pooled. We have therefore frozen two distinct model versions, K15 and K21, in the correspondence ledger.

The 2021 extension is also made explicit word by word:
- PO-TO-KU-RO = *pot-oj + *kur-oj, with compound segmentation needing explanation;
- PA-I-TO = *pa-j-toj from *pas1t-oj, with *s1>j, j>Ø and *a>o; the result is associated with Phasis/Poti, competing with the existing Phaistos reading;
- KU-KU-DA-RA = *kulkhud-ar-aj / *kolkhod-ar-aj / *kolkhid-ar-aj; /l/ may be omitted or become /r/, *o can become /u/ or /i/, and -ar/-aj are suffixes;
- MA-KA-RI-TE = *ma-ka-ri-tej, with m- prefix, -akr-/-agr- root, -it/-et toponym suffix and -ej nominative;
- KA-TI / KA-DI = *kat-/*kwat-i and *kad-/*kwad-i, while Pre-Greek/Greek comparisons already exist;
- QA-PA3 = *kwap-aj; the author himself notes qap- “vessel” is reconstructed across different families and the sequence is embedded above a vessel ideogram on HT31;
- A-JA = Aea.

A source-date correction: KU-TA = Cyt[a]ea is in Kvashilava's 2018 conference abstract, not in the examined 2021 article's extended list. The scanner grouping now separates `Kvashilava_2018_extended_claims` from `Kvashilava_2021_extended_claims`.

The correspondence ledger is not a conclusion that the proposal is wrong. It is a constraint set. A fair next test is a blind held-out evaluation under fixed rules; if the model needs new optional changes for each unseen word, it fails its own predictive standard.

See docs/KARTVELIAN_CORRESPONDENCE_LEDGER_2026-12-28.md and results/kartvelian-correspondence-ledger-2026-12-28.json.


## 2026-12-28 — Corrected Kartvelian sound-law assessment

A source-level check against Gamkrelidze (2008), Butskhrikidze (2002) and Kvashilava's 2016 exposition corrected the preliminary description of the Kartvelian proposal. The central historical processes are not arbitrary:
- Proto-Kartvelian sonants have syllabic and nonsyllabic allophones, including *r̥ and *l̥ in defined phonetic positions (Gamkrelidze 2008, pp.155–156; Butskhrikidze 2002, pp.89–91).
- The principle of monovocalism is an established but conditioned nominal ablaut system. State 1 has full-grade root + zero/reduced suffix; State 2 has zero/reduced root + full-vowel suffix; alternations are associated with nominal case paradigms (Gamkrelidze & Machavariani 1965, pp.259, 279, 283, 309; Kvashilava 2016, pp.111–113).
- Zan *l > *r is explicitly conditioned to the C_C environment and illustrated by CK *ḳl-d-aw > Zan *ḳr-d-ow (Gamkrelidze & Machavariani 1965, p.95; Kvashilava 2015, p.152 n.23).
- Later CK *o is rare; much of it is attributed to *we/*wa sequences (Gamkrelidze & Machavariani 1965, pp.366–368; Kvashilava 2016, p.111 n.4).

The root families *ḳar-/*ḳr- “bind/gather” and *ḳel-/*ḳal-/*ḳil-/*ḳl- “lack/defect/lessen” are themselves supported by Georgian, Svan, Megrelian and Laz forms in the comparative literature. The proposal therefore has stronger internal Kartvelian linguistics than an initial “flexible sound changes” summary allowed.

What remains unproved is the Linear A application: how the conventional LA syllabograms KU/KI represent CK syllabic sonants; how an LA K-series value maps to a glottalized/ejective CK *ḳ; whether the shared sign traditionally read RO can instead be LO in a specific, independently justified environment; and whether each application satisfies the relevant phonological and nominal-morphological conditions. The semantic roots also have Indo-European/Pre-Greek or Afroasiatic/Semitic/Nostratic parallels cited in Kvashilava's own 2015 paper, so they are not family-exclusive matches.

See docs/KARTVELIAN_PHONOLOGICAL_EVIDENCE_AUDIT_2026-12-28.md and results/kartvelian-correspondence-ledger-2026-12-28.json.


## 2026-12-28 — Explicit K15 grapheme bridge found; K15/K21 are linked stages, not competing readings

A closer reading of Kvashilava 2015 pp.147–148 materially improves the analysis. The author states that in CK *ḳr-oj the syllabic quality of *r occurs at the expense of a reduced, originally non-phonemic vocalic element between *ḳ and *r. In western Kartvelian dialects this element can later become a full narrow ə/u/i vowel; the article cites Laz and Megrelian kor- > kur- > kir- reflexes for the bind/tie family. Thus the proposal does not say “the Linear A sign KU is itself syllabic r”. It treats KU-RO as a two-CV spelling of K plus the reduced/vocalized element, followed by the liquid plus suffixal vowel; final *j in *-oj is not separately written.

The corresponding KI derivation is CK *ḳel-/*ḳal- > reduced *ḳl-/*ḳil- plus *-w-ej/*-w-aj, yielding *ḳil-oj. In a *ḳ-l-w sequence, *l is between consonantal elements and the documented Zan *l > *r / C_C change can yield the R variant; a lateral value can yield the L alternative. The final Linear A sign is not unambiguously fixed because the Linear B comparison gives RO and Cypriot comparison gives LO.

This means K15 (2015 intermediate zero-grade/reduced-root derivation) and K21 (2021 canonical vocalized *kur-oj/*kir-oj forms) should be treated as linked representational stages, not as separate hypotheses that necessarily disagree. The bridge is plausible and stated, but the vowel reflex conditioning, final *j orthography, Linear A K-series neutralization of ejectivity, and RO/LO value need independent controls beyond the selected pair.


## 2026-12-28 — HT34.6 PA₃ / KI-RO 30-versus-37 audit

Compared GORILA I p.65, lineara.xyz's raw transcription, the Ariana Project, SigLA as reproduced by lineara.eu, and the current Plasma/Ya Diktu transcription. GORILA reads KI-RO 30 with an erased/cancelled 7; lineara.xyz and Ariana preserve 37; SigLA's terminal quantity is uncertain; Plasma/Ya Diktu follows 30⟦7⟧. The digit sequence cannot be settled from the online low-resolution image alone.

Read Montecchi (2010, pp.316–317) and Schrijver (2014, §2.2.2, note 7). Peruzzi's interpretation treats PA₃ as incoming delivery and reads 100 expected, 70 delivered, 30 missing. Killen questioned the 30/37 reading. Montecchi notes mixed uses of PA₃ and cautions that its function may not be univocal; Schoep rejects a direct identification with Mycenaean a-pu-do-si on HT9b grounds, while Schrijver considers the objection too strong but does not establish direction. Schrijver also discusses possible correction stages in the numeral sequence.

The arithmetic identity 100 - 70 = 30 is therefore conditional on both the GORILA cancellation reading and the assumption that PA₃ marks received delivery. If the quantity is 37, the simple shortfall equation is off by 7; if PA₃ is direction-neutral, the numerals alone do not determine "delivered" versus "sent out". HT34 is retained as suggestive contextual support for an administrative balance/shortfall function, not proof that KI-RO universally means "owed".

See docs/HT34_PA3_KI-RO_EPIGRAPHIC_AUDIT_2026-12-28.md and results/ht34-pa3-ki-ro-audit-2026-12-28.json.


## 2026-12-28 — PA₃/AB56 context matrix and PA/AB03 sign control

Compared Montecchi's transaction-sign discussion with object-level transcription layouts for HT 8a, HT 9b, HT 34, HT 93a and HT 132. A necessary graphemic control emerged: PA₃ is AB56, while PA is AB03; both occur on HT 8a. Treating all Latin "PA" transliterations as one group would merge distinct signs.

The selected AB56 contexts are heterogeneous: HT8a.1 after OLE+KI 10; HT9b.1 isolated at the opening of side b; HT34.6 between SA+MU+KU 100 and 70; HT93a.1 both within PA₃-NI-NA and separately after GRA; HT132.2 between a livestock quantity and *305 1. The uses are compatible with a transaction/category marker, but no common incoming/outgoing direction is established. AB03 controls in HT8a.2 and HT10a.3 are excluded from the PA₃ sample.

The next reproducible test is an exhaustive AB56-only corpus scan with positional classes, retaining compound-internal occurrences separately from standalone tokens, then comparing the distribution with AB03 and TE. See docs/PA3_AB56_CONTEXT_AUDIT_2026-12-28.md and results/pa3-ab56-context-audit-2026-12-28.json.


## 2026-12-28 — Full-corpus PA₃ scan: standalone versus composite token strings

Parsed the pinned lineara.xyz source (1,721 records; commit 43fe7cf1abc8e6bb1ea3228c3a1bd5938709620a; SHA-256 4da8e1f9693d30880ee505e56541fc189add70605bad88436c44a8e11a57764c). A source-field scan of `transliteratedWords`, normalizing subscript ₃ to 3 and not using glosses, found 46 tokens containing PA₃: five exact PA₃ tokens in five records, and 41 composite strings across 34 records. Exact PA₃ records: HT9b, HT34, HT103, HT132 and ARKH1b (four Haghia Triada, one Arkhanes). Exact PA (AB03) control: 16 tokens in 16 records. This is a word-layer string count, not a count of physical AB56 graphs or an epigraphic re-segmentation.

This scan materially qualifies the earlier PA₃ transaction-sign discussion:
- HT8a is segmented as PA₃-KA-RA-TI in the pinned word layer and the newer 3D view treats it as a recipient entry, not a standalone transaction marker.
- HT93a is segmented as PA₃-NI-NA and GRA-PA₃; the latter is presented as GRA followed by PA₃ in other sign-level views, but remains a composite/adjacent-sign sequence with unread function, not a secure directional transaction token.
- HT103 has an exact PA₃ token in the word layer, but GORILA permits an interpunct after PA₃ while SigLA groups it with DA-KU-SE-NE. If separate, a relational/assignment marker is possible; the Semitic b- and Linear B pa-ro proposals remain speculative.
- HT9b, HT34 and HT132 preserve exact PA₃ tokens in the source layer; ARKH1b is too fragmentary for semantic assignment.

Added `src/linear_a_lab/pa3_audit.py`, unit tests, a `linear-a-pa3-audit` command and a CI full-corpus count assertion. Updated the PA₃ context audit and its machine-readable JSON to distinguish exact token strings from compound labels. See docs/PA3_AB56_FULL_CORPUS_SCAN_2026-12-28.md and results/pa3-ab56-full-corpus-scan-2026-12-28.json.


## 2026-12-28 — AB81 phonetic-value audit: KU is a conventional label, not a secure value

Palmer (1995, n.15, pp.136–137) reports that Duhoux and Godart accept RO for AB02 but do not acknowledge a valid KU value for AB81. Palmer retains the familiar KU-RO transcription with the proviso that the phonetic values may not be actual. Del Freo, Nosch and Rougemont (2010, p.353) independently say AB81's phonetic value cannot be ascertained with confidence and that KU is simply a hypothesis. The lineara.eu sign dossier notes that AB81 shares the graphic form of Linear B KU, but says the listed values are proposals not verified against objects by that project.

A raw-glyph scan of the pinned 1,721-record source, counting U+10642 without relying on its transliteration, returns 308 occurrences in 265 record entries and 248 joined objects. Positions after ignoring loss marks: 171 whole-token, 91 initial, 33 medial, 13 final. Of 170 entries labelled exactly KU, 152 are nodules, 16 tablets, one roundel and one four-sided bar. This is 89.4% nodules. The 37 KU-RO tokens are all tablets, distributed as 35 Haghia Triada, one Phaistos and one Zakros. Thus its written accounting sequence and its phonetic value are separate evidential questions.

The current lineara.eu sign-by-sign layer reports 307 occurrences in the same 265 documents; its word-list and SigLA layers report 153/113 and 177/134. The project itself warns that the layers have different sources. The one-token difference between the pinned raw-word array and sign-by-sign layer is preserved for reconciliation.

Added `src/linear_a_lab/sign_values.py`, a sign-value-neutral scanner, `linear-a-sign-audit` command and full-corpus regression tests. CI now runs this alongside the lexical scanner, checking AB81 count, contexts, support distribution and the 37 KU-RO records. The new machine output is results/ab81-phonetic-value-audit-2026-12-28.json.

The consequence for H-012 is substantial but narrow: the CK roots and morphophonology remain real, and KU-RO's total function remains strong. However, the Kartvelian phonetic match requires AB81=KU, which is not independently secure. The etymology is now explicitly conditional on that sign-value gate.


## 2026-12-28 — AB81 one-sign nodules: derived KU labels versus raw source transcription

A further audit of the source record's `transcription` field, separate from `words` and `transliteratedWords`, found a major provenance asymmetry. Of the 152 nodule records labelled exactly `KU`:
- 150 have an empty source `transcription` field;
- HTWa1471 has a superscript group listing (AB81 followed by references to other nodule record IDs), not a direct transcription of each referenced object;
- only HTWd1617 has a nonempty source transcription consisting of the AB81 glyph itself.

Thus the 152 nodule `KU` labels are not 152 independent raw phonetic attestations. Most come from a derived transcription layer. The physical objects may still bear AB81; the empty field means only that the pinned digital source does not supply a nonempty raw transcription for that record.

The contrast with tablets is important: all 37 `KU-RO` records have nonempty source transcriptions, and all 16 standalone single-token `KU` tablet entries do too. HT117a and ZA10a also show AB81 inside longer word sequences. Therefore AB81 does have tablet contexts suitable for phonetic investigation; the nodules' derived one-sign `KU` labels should not be used as decisive phonetic evidence.

Added a source-transcription status cross-tab to `sign_values.py`, regression assertions for 150/1/1 nodule categories, and machine output in `results/ab81-phonetic-value-audit-2026-12-28.json`. This provenance control preserves the distinction between an archaeological sign occurrence and an editor-supplied phonetic label.


## 2026-12-28 — HT103: repeated DA-KU-SE-NE as an internal segmentation control

Ran a corpus-wide exact/substring scan for DA-KU-SE-NE and the broader DA-KU- family in the pinned 1,721-record word layer. HT103 itself repeats DA-KU-SE-NE after an initial PA₃-marked occurrence: first `PA₃ DA-KU-SE-NE 6½`, later `DA-KU-SE-NE 1`. This is a useful within-tablet contrast. If the possible interpunct after PA₃ is real, the marker may be a separate relational/assignment/custody marker; if not, PA₃ may be part of the first compound label. The exact and composite corpus distribution is stored in results/ht103-da-ku-se-ne-corpus-scan-2026-12-28.json, with interpretation in docs/HT103_DA-KU-SE-NE_REPETITION_AUDIT_2026-12-28.md.

Palaima (2000, p.264) supplies a functional Mycenaean control: `pa-ro + personal/institutional name` may mark goods under a person's or institution's possession/control. This remains a functional analogy, not a phonetic or cognate equation. H-008 is kept low confidence pending direct resolution of the HT103 word boundary.


## 2026-12-29 — HT103/HT104: a three-token -TI cluster

Scanned the pinned 1,721-record `transliteratedWords` field for literal token strings ending in `-TI`, without using glosses or imposing morphological segmentation. Found 49 occurrences, 42 distinct forms, in 40 document records. HT104 alone contributes three forms: `DA-KU-SE-NE-TI`, `I-DU-TI`, and `PA-DA-SU-TI`; HT103 contains two bare `DA-KU-SE-NE` tokens and no final-`-TI` tokens. HT104 is one tablet by HT Scribe 5, so its three entries are a dependent cluster rather than three independent attestations.

This is a new descriptive observation relevant to H-003. The sign-level sequence has AB37 `ti` after each of the three forms, but GORILA allows an ideographic reading of TI. The third form is disputed: GORILA dots PA-DA-SU-TI and does not exclude PA-RO-SU-TI; Schoep (2002, p.47) reads PA-RO-SU-TI. HT104 arithmetic is exact (45½ + 20½ + 29 = 95), but arithmetic does not decide suffix vs classifier vs ideogram. Added `ti_cluster.py`, unit tests, CLI command, occurrence-level JSON and the focused dossier. Statistical follow-up must treat HT104 as one document/hand cluster and compare results with HT104 excluded.


## 2026-12-29 — AB37/TI: corpus contexts and competing sign functions

Reviewed the current lineara.eu AB37 sign dossier and the displayed SigLA-traced contexts. The page labels AB37 a syllabogram and reports separate layer counts: 103 word-list occurrences in 80 documents, 108 sign-by-sign occurrences in 86 documents, and 81 SigLA tracings in 61 documents. These layers have different coverage and are not pooled.

The displayed contexts include HT104's three final TI entries, isolated MA1c TI, line-initial ZA12b TI before 13 and HT27a TI, and occurrences after a quantity or within longer strings. These contexts make an unqualified “TI always follows an overt term” claim too strong, but do not by themselves refute a logogram: an isolated sign may be elliptical or contextually supplied. Patria's proposed logogram “paid” is retained as a competing hypothesis; Salgarella's logo-syllabary account makes context-sensitive function typologically possible but does not prove it for AB37.

Added docs/AB37_FUNCTION_AUDIT_2026-12-29.md and H-010 to the hypothesis register. The audit keeps syllabogram, logogram/status-marker, polyvalent and editorial-segmentation models distinct. The next decisive step is an object-level export of every AB37 occurrence with face, line, physical spacing, divider marks, damage and scribe. No new phonetic value or decipherment is claimed.


## 2026-12-29 — HT117a control: Patria's TI segmentation is not neutral

Compared the Ariana Project's conventional transcription of HT117a with Patria's published reading. The neutral sequence records KO-SA-I-TI and DA-NE-KU-TI as sign groups. Patria separates the final AB37 as a TI logogram in both entries; for DA-NE-KU-TI she also assigns AB24 the disputed value *jo* rather than the conventional *ne*. Her “TI follows the term” observation at HT117a therefore depends on a re-segmentation and sign-value proposal. It cannot be counted as independent evidence for the logogram without first validating those two steps.

This does not refute the logogram proposal. It identifies its evidential dependency and a direct test: establish the physical word boundary and AB24 value independently of the proposed translation. Updated docs/AB37_FUNCTION_AUDIT_2026-12-29.md and H-010 accordingly.


## 2026-12-29 — AB37 instance-role split: syllabogram and logogram contexts

A targeted review of lineara.eu's per-document JSON, which carries SigLA instance-role labels, shows both function classes for AB37. The selected diagnostic matrix covers ten records: 12 AB37 positions are labelled syllabograms and two logograms. This is not a random sample or a corpus-wide role-frequency estimate.

Syllabogram contexts include HT61 MI-TI, HT63 KA-TI, HT7a QE-TI and TA-NA-TI, HT84 NU-TI, KN1a JA-KU-TI, HT Zd155 TI-TI inside a single graffiti word group, and all three HT104 AB37 instances. MA1c is an isolated AB37 without a numeral but is still assigned the syllabogram role. Logogram contexts include HT119 TI 7 and ZA12b TI 13, both standalone accounting entries before quantities. These two positions have no word-layer segmentation in the current data.

This is not independent proof of the reading: Salgarella and Castellan's SigLA paper explains that per-instance roles are context-based judgments, and that ambiguous assignments can be revised. The result nevertheless sharpens H-014: a context-sensitive role model is the best working explanation, while a universal syllabogram or universal logogram account is too simple. For HT104 specifically, SigLA classifies all three final AB37s as syllabograms, although GORILA allows an ideographic interpretation. The conflict is preserved; the three tokens remain one dependent tablet/hand cluster.

Added docs/AB37_SYLLABIC_LOGOGRAPHIC_SPLIT_2026-12-29.md and results/ab37-instance-role-matrix-2026-12-29.json; updated H-014, H-003 and the README. Next test: obtain the full 81-occurrence role export and check the physical spacing/dividers in HT119 and ZA12b. No phonetic value, logogram gloss or suffix is established.


## 2026-12-29 — Full 81-occurrence AB37 SigLA role census

Extracted the occurrence-level `signs[].role` fields from all 61 document JSON records linked by the lineara.eu AB37 dossier. The dossier lists 81 SigLA-traced AB37 instances. The full role census classifies 78 as syllabograms and three as logograms (HT119 position 12, ZA12a position 2, ZA12b position 3). All 81 are marked `certain: true` in the current data export. These are SigLA's per-instance editorial classifications, not independent role judgments by this lab and not proof of phonetic or semantic values.

The syllabic examples include four independent Haghia Triada objects with a TI-TI sequence inside a multi-sign group: HT35 TI-TI-KU, HT96a I-TI-TI-KU-NI, HT Zd155 NA-MA-MA-TI-TI-*319, and HT Zd157 MA-TI-TI-*319. A same-hand contrast is especially useful: HT117a and HT119 are both assigned to HT Scribe 9; HT117a's two AB37s are classified as syllabograms inside KO-SA-I-TI and DA-NE-KU-TI, while HT119's AB37 is classified as a logogram in an accounting entry. MA1c's isolated TI and MA2b's two isolated TI entries are nevertheless classified as syllabograms, so isolation or adjacency to a number is not sufficient by itself.

The three logogram labels cluster in accounting-style contexts, but do not establish the proposed gloss "paid". In ZA12a/ZA12b, AB37 occurs among other signs classified as logograms before quantities. HT119 has a different placement, between two quantities. Physical spacing and line divisions still need direct inspection. The 78/3 split is a census of the current traced role labels, not a new epigraphic decipherment.

Added docs/AB37_FULL_SIGLA_ROLE_CENSUS_2026-12-29.md and results/ab37-sigla-role-census-2026-12-29.json; upgraded H-014. The earlier 12-syllabogram/2-logogram matrix remains only a selected diagnostic subset and is superseded for prevalence by the complete 81-instance census. The lexical -TI token scan remains separate: standalone logographic entries are not to be added to its 49 token strings.


## 2026-12-29 — ZA12 recto/verso control and HT119 arithmetic discrepancy

The three AB37 positions classified by SigLA as logograms occur on only two physical tablets. linear-a.ai explicitly identifies ZA12a as the recto and ZA12b as the verso of the same Zakros tablet. Both sides preserve the same PA–TI–RU commodity sequence, and the sign TI is followed by 13 on both faces. The proposed readings PA = wheat, TI = figs and RU = pomegranates are candidate/speculative, not established translations. The paired faces therefore provide a repeated commodity-list context for logographic TI, but only one tablet-level observation.

HT119 is a separate tablet by HT Scribe 9. Its sign sequence has `... TU 7 TI 7`, and SigLA classifies AB37 as a logogram. However, the derived accounting rows sum to 159 (34 + 68 + 13 + 10 + 7 + 7 + 10 + 2 + 8), while the final KU-RO is 160. The one-unit mismatch means HT119 cannot be used as an exact arithmetic validation of the TI entry or its semantic interpretation.

Updated the full census JSON with `physical_object_group` and `surface` fields for ZA12a/ZA12b, recorded two physical object clusters for the three logogram positions, and revised the full census report and H-014. The 78/3 result remains a count of SigLA-traced instances, not an independence-adjusted frequency.


## 2026-12-29 — AB30/NI control weakens the proposed TI = figs gloss

The ZA12 recto/verso logogram context prompted a lexical cross-check. Palmer (1995, pp.134–135) lists AB30/NI as the Linear A fig ideogram among the commodities with close Linear B parallels. Salgarella (2026, pp.44–47), in “Designing Signs: Processes of Sign Creation in Bronze Age Aegean Scripts”, states that AB30/NI is both a syllabogram /ni/ and the logogram for figs in Linear A and Linear B; she relates the sign's shape to a fig-tree branch and its phonetic value to acrophony from Minoan *nikyleon*.

This does not logically exclude a second sign for a different kind of fig product, but no such distinction is independently demonstrated here. The linear-a.ai reading of TI as Semitic *tiʾin* (“figs”) is labelled Candidate within its Tinitic proposal, while the overall ZA12 translations are labelled Speculative. It therefore cannot be treated as an independent semantic confirmation of AB37's role or of a Semitic decipherment. The safest result remains: AB37 is classified as a logogram in the ZA12 commodity-list context; the commodity is unknown. H-014 and the full census report now record the AB30/NI counter-control.


Palmer's 1995 list of nine ideograms with secure or close Linear B commodity parallels includes AB30/NI (figs), AB120 (barley), AB131 (wine), AB122 (olives), AB21/22/23 (livestock), AB85 (pigs) and AB100/102 (humans); AB37/TI is not among those identified commodity signs. This strengthens the requirement that a separate TI = figs reading explain why the established AB30 fig logogram coexists with it and what distinct commodity category the second sign would represent. The ZA12 interpretation does not currently provide that distinction.


## 2026-12-29 — Hurrian onomastic alternative for DA-KU-SE-NE

Read Alexander Uchitel's 2016 article “Ships and shipment in Minoan Linear A”, especially Table 7 (pp.13–14). Uchitel places HT103 and HT104 in one comparative frame, noting NI 40 on HT103 and the DA-KU-SE-NE / DA-KU-NA list entries alongside *188 and the HT104 list of three names/labels ending in TI. He proposes DA-KU-SE-NE as Hurrian Daku-šeni “dear brother”, possibly a Hurrian merchant's name. His commodity/shipment reconstruction is a published hypothesis, not an established translation of the tablets.

The Hurrian onomastic element -šeni “brother” has independent parallels in Sasson's survey of Hurrian names at Mari: Adal-šeni, Kipu-šeni and Turip-šeni (1974, p.385). Wegner and Bomhard record Hurrian šena “brother” and šenni < šen(a)+ne. Van Soesbergen (2022) offers a different morphology, Dagu-šen(n)e, connecting the first element to “make beautiful” and also comparing DA-KU-NA. These alternative normalizations must not be silently merged.

The analysis has important limits. Linear A AB09 is conventionally labelled SE; its correspondence to Hurrian /š/ must be independently justified. The first element's form and meaning remain disputed. A Hurrian personal name would not establish that Linear A as a whole records Hurrian. Nor does Hurrian 1sg enclitic -tta directly explain Linear A -TI without an explicit phonological and morphological bridge. The first HT103 DA-KU-SE-NE occurrence is damaged in two sign positions, so its proposed exact form needs facsimile-level checking.

Added docs/HURRIAN_DA-KU-SE-NE_ONOMASTIC_AUDIT_2026-12-29.md and H-015. Updated H-003 to track a Hurrian personal-name alternative alongside suffix, classifier, and logogram analyses. This raises the priority of Hurrian as an onomastic/contact hypothesis for the DA-KU family, not as a proven archive language.


## 2026-12-29 — HT104 Hurrian -tti model: a unified but narrowly based explanation

A close reading of Van Soesbergen's 2022 revised work identified a specific Hurrian analysis for all three HT104 final TI signs. He proposes -tti as an optional onomastic allomorph of standard 1sg enclitic -tta in one-word sentence-names, citing Ullutta/Ullutti (Šuššarrā, Mari, Tigunāni) and Akitta/Akitte/Akitti (Nuzi). He applies it to DA-KU-SE-NE-TI {dag=u-šen(a)=ne-tti}, I-DU-TI {id=u=tti}, and PA-DA-SU-TI {pand=aš=u=tti}. He interprets these as sentence-names ending in “me”, including “Make me, the brother, beautiful”, “Hit me”, and “Make me right/good”.

This strengthens the local Hurrian hypothesis because the same morphological element explains three parallel endings on HT104, and the current SigLA data classifies all three AB37 signs as syllabograms. However, Wegner and Bomhard's standard Hurrian paradigm lists 1sg -tta (long) and -t (short), not -tti. Van Soesbergen's -tti depends on special onomastic variants, not the basic paradigm. Cuneiform forms show doubled -tt-, while Linear A writes a single CV sign TI; the orthographic representation of gemination is a separate unproven step.

A further Linear A comparator in Van Soesbergen is KH10 A-KI-PI-E-TE, which he offers as a possible one-word name in -tte ({ag=i=b=tte}, “He/she (a numen) brought me”), alongside an alternative theophoric -Tešub explanation. This is a useful prediction to test with fixed rules, but not an independent replication because the same author proposes both interpretations.

The HT103 connection is also revised: Van Soesbergen suggests that the first damaged DA-KU-SE-NE on HT103 may have had TI written at the beginning of the next line, so that it is another DA-KU-SE-NE-TI sentence-name; the later HT103 DA-KU-SE-NE would then be a distinct bare name. The pinned corpus word layer still records two bare DA-KU-SE-NE tokens and no -TI token on HT103. This restoration must remain separate from the transcription until the tablet edge is re-inspected.

A rival Greek analysis by Iurii Mosenkis (2018) treats the HT104 entries as dative participles in -οντι under a carpet-production heading: “to the carder”, “to the wool-stretcher”, “to the primary processor”. It uses non-standard Linear A sign equivalences and disputed NE/NO readings, so it is speculative; nonetheless, it offers an explicit competitor to score under fixed rules.

Added docs/HT104_HURRIAN_TTI_MODEL_AUDIT_2026-12-29.md, H-016 and a section in the HT103–HT104 cluster audit. The earlier research-log statement that Hurrian -tta does not explain Linear A -TI is now qualified: the normal paradigm is -tta/-t, but a specific, contested -tti allomorph is proposed for one-word personal names. This does not establish that Linear A as a whole is Hurrian.

## 2026-12-29 — A stricter Hurrian control for HT104 -u- and the pand- stem

A closer comparison with the corrected 2020/2023 Wegner–Bomhard grammar exposed a more serious dependency in Van Soesbergen's parses. The root **id-** is independently secure: the glossary gives “to strike, to hit, to beat” and lists id=i=Ø, id=i=a, id=i+l=anni, and id=i=e(n). But the HT104 proposal is id=u=tti, not one of the listed forms. Wegner–Bomhard discuss some Old Hurrian =u forms as unclear and note that they lack an absolutive object, making them “in a sense” intransitive. Elsewhere they report a Khačikjan analysis of -u- as a transitive-perfect marker in Tiš-atal (pa=ašt=u=m, “he built”). Fournet–Bomhard offer a separate passive-transitive interpretation. These are competing analyses, not one settled general paradigm.

Consequently, the id- root match is a real positive result, but the proposed translation “Hit me” depends on a separate grammatical bridge: -u- must function as the relevant active/transitive Old Hurrian marker, and -tti must occupy the patient/object slot in the sentence-name construction. The model must also explain the omitted agent and the imperative/past-indicative alternatives. This is now recorded as a central dependency gate in H-016 and the dedicated HT104 audit.

The third root also received a more balanced control. Wegner–Bomhard independently list pand-/fand- as an adverb “to the right; rightly” and fandari-nni (“cook”). This is a Hurrian lexical/semantic neighbour for Van Soesbergen's proposed pand- “to make right/good”, but the standard glossary does not list the exact transitive verb and morphology used in {pand=aš=u=tti}. The lexical resemblance is therefore partially supported, while the full verb parse remains Van Soesbergen's proposal.

Updated docs/HT104_HURRIAN_TTI_MODEL_AUDIT_2026-12-29.md and H-016. The revised conclusion is more exact: one lexical root (id-) is independently attested; the proposed ending -tti has a specific personal-name parallel; but the -u- verbal construction and the third pand- parse remain disputed or only partially supported. This is a testable local Hurrian hypothesis, not a confirmed translation.

## 2026-12-29 — Campbell's Old Hurrian -o/u evidence: possible parallel, disputed mood

An important further control comes from Dennis Campbell's *Mood and Modality in Hurrian* (2007 dissertation; 2015 monograph). Campbell predicts that an Old Hurrian transitive imperative in -o could exist, based on the Old Hurrian transitive valence marker, but says there are no secure examples. In the Song of Release he discusses pí-in-du-un as a possible pind-o-n construction with -o and an enclitic -n, yet calls the example extremely problematic and weighs passive/jussive readings against an active imperative. Elsewhere he analyses kēl-u/o forms as stative-like; some can occur with an ergative agent and a patient (for example “the good water makes well my gifts”).

This is an important, nuanced comparison for Van Soesbergen's id=u=tti and pand=aš=u=tti. It confirms that Hurrian -o/u formations with enclitic material are a real part of the grammar and that some can have transitive readings. It does not confirm the exact HT104 forms: Campbell does not accept the pindu-n form as a secure transitive imperative, and the other -u/o constructions may be passive-like or stative. Thus the translations “Hit me” and “Make me right/good” need a specific Old Hurrian sentence-name parallel, not just the existence of -u/o.

Updated the dedicated HT104 audit and H-016 to add Campbell's evidence and preserve both possibilities. The key uncertainty is now stated precisely: not whether Hurrian ever has -u/o formations, but whether HT104's `-u=tti` sequence belongs to an active transitive imperative/past sentence-name or to a different patient-focused/stative construction.
