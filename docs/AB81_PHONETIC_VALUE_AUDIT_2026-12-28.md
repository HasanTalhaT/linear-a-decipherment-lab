# AB81 phonetic value audit: conventional KU is not a secure sound value

**Audit date:** 28 December 2026  
**Glyph audited:** Linear A AB81, Unicode U+10642 (𐙂)  
**Question:** does the sign securely represent the syllable /ku/ required by the Kartvelian `KU-RO ~ *ḳr-oj` comparison?

## 1. The distinction that must be kept

Three different claims are often compressed into one:

1. **Graphic identification:** the written sign is classified as AB81 and resembles the Linear B sign KU.
2. **Conventional transliteration:** many editions print the sign as `KU`, so the familiar word is transcribed `KU-RO`.
3. **Phonetic value:** the Linear A sign actually represented /ku/ (or the Kartvelian ejective /ḳu/ assumed by the etymology).

The first is a palaeographic classification. The second is a conventional editorial label. The third is a phonetic hypothesis. Evidence for one does not automatically prove the next.

## 2. Palmer's explicit warning (1995)

Ruth Palmer, “Linear A Commodities: A Comparison of Resources,” *Aegaeum* 12 (1995), pp.134–144, n.15 (printed p.136–137), states that `ku-ro` is a transliteration of Linear A AB81–02 using the phonetic values of their Linear B equivalents. She warns that visual similarity between Linear A and Linear B signs does not guarantee the same phonetic value.

Palmer then gives a particularly important comparison of scholarly sign-value inventories:

- Duhoux (1989, pp.74–75) lists 30 phonetic correspondences between Linear A and Linear B.
- Godart (1985, pp.182–183) accepts only 15.
- Both accept `RO` for Linear A AB02.
- Neither, in Palmer's account, accepts a valid `KU` value for AB81.

Her conclusion is unambiguous: the conventional transcription `KU-RO` is retained provisionally, **with the proviso that these may not be the actual phonetic values of the signs**. This does not question the tablet's arithmetic function; it questions the sound-value inference.

Palmer's footnote 16 makes a parallel semantic caution about `KI-RO`: its resemblance to Mycenaean `o-pe-ro` “owing” fits some contexts but not others. The editorial syllable sequence and the meaning are separate questions.

## 3. Independent confirmation of the AB81 warning (2010)

Maurizio Del Freo, Marie-Louise Nosch and Françoise Rougemont, “The Terminology of the Linear B Tablets, including Some Considerations on Linear A Logograms and Abbreviations,” in Cécile Michel and Marie-Louise Nosch (eds.), *Textile Terminologies in the Ancient Near East and Mediterranean from the Third to the First Millennia BC*, Ancient Textiles Series 8 (Oxbow, 2010), p.353, discuss Linear A ligatures involving AB81.

They note that AB81 has been compared with the Linear B syllabogram `KU`, but explicitly state that its Linear A phonetic value **cannot be ascertained with confidence** and that the transcription `KU` is “simply a hypothesis”. This is a second, independent scholarly statement fifteen years after Palmer.

The context is instructive: AB81 occurs in a Linear A ligature with a textile logogram, AB54+81 (GORILA A535). The authors consider that the added syllabogram may work acrophonically, as similar adjuncts do in Linear B, while still warning that AB81's actual phonetic value is unknown. An acrophonic or classificatory use of a sign is not proof of the full sound /ku/.

## 4. Contemporary sign-catalogue audit

The current lineara.eu AB81 page labels the sign “AB81 ku” and notes that it shares its shape with Linear B KU. But the page also carefully distinguishes its data layers and says:

- its word-list layer has 153 occurrences in 113 documents;
- its sign-by-sign layer has 307 occurrences in 265 documents;
- SigLA tracings show 177 occurrences in 134 documents;
- the three layers derive from different sources;
- proposed phonetic values come from individual sources, have not been verified against the objects by that project, and agreement among proposals is not proof.

Its “proposed values” list includes `ku` from the SigLA sign list and project data, `TU` from lineara.xyz, and `KU` from the GORILA volume 5 sign index's Linear B name column. This catalogue does not resolve the historical criticism; it makes the competing evidence visible.

## 5. Reproducible count in the pinned 1,721-record corpus

We counted the sign shape U+10642 in the raw `words` array, not merely occurrences of the transliteration string `KU`. Loss/erasure marks (U+1076B) were ignored only for within-token position classification.

| Measure | Result |
|---|---:|
| Source records | 1,721 |
| AB81 sign occurrences | 308 |
| Record entries containing AB81 | 265 |
| Joined physical objects | 248 |
| Token positions, after ignoring loss marks | 171 whole-token; 89 initial; 34 medial; 14 final |
| Transliteration label exactly `KU` | 170 token occurrences |
| `KU-RO` | 37 token occurrences, 34 record faces, 29 joined objects |
| `PO-TO-KU-RO` | 2 token occurrences |
| `KU-KU-DA-RA` | 1 token occurrence containing two AB81 signs |

AB81 is not confined to the Haghia Triada accounting tablets. The 308 sign occurrences by site are Haghia Triada 262, Zakros 15, Khania 8, Knossos 6, Tylissos 3, Arkhalkhori 3, Phaistos 2, and one each at Kophinas, Larani, Malia, Papourou, Petras, Palaikastro, Selakanos, Syme and Apodoulou.

The 170 tokens transcribed exactly as `KU` are mostly from nodules:

| Support for the token labelled `KU` | Occurrences |
|---|---:|
| Nodule | 152 |
| Tablet | 16 |
| 4-sided bar | 1 |
| Roundel | 1 |

Thus 152 of the 170 one-sign `KU` labels (89.4%) occur on nodules. A single sign on a nodule may serve as an administrative mark, abbreviation, identifier or other notation. The corpus count by itself does not tell us whether it is phonetic. One raw single-glyph token has no transliteration label in the pinned source; the count of raw one-glyph AB81 tokens after ignoring loss marks is 171, while the source labels 170 as `KU`.

All 37 `KU-RO` records in the pinned source are tablets: 35 from Haghia Triada, one from Phaistos and one from Zakros. The raw sign sequence for each is AB81 followed by AB02, with occasional adjacent loss marks. This is strong evidence for the repeated **written sequence** and its accounting distribution. It is not independent proof that AB81 was pronounced /ku/.

The lineara.eu sign-by-sign layer lists 307 AB81 occurrences in 265 documents. Our pinned raw-word scan finds 308 in the same 265 record entries. One unlabelled AB81 on KNZg57b is retained from the raw words array; the remaining one-token difference is recorded as a source-layer discrepancy rather than silently forced to match. The current catalogue itself warns that its word-list, sign-by-sign and SigLA layers come from different sources.

Full token-level output and provenance are in `results/ab81-phonetic-value-audit-2026-12-28.json`. The `linear-a-sign-audit` command now scans every raw word token even when a record has no transliteration labels; CI runs the full-corpus regression. The KNZg57b alignment gap is preserved as a warning rather than dropped.

## 6. Consequence for the Kartvelian hypothesis

The Kartvelian historical roots and processes discussed in the correspondence ledger remain real linguistic material:

- CK `*ḳar-/*ḳr-` “bind, tie, gather” has comparative Kartvelian support.
- CK `*ḳel-/*ḳal-/*ḳil-/*ḳl-` “lack, defect, lessen” has comparative Kartvelian support.
- Syllabic sonants, nominal ablaut/monovocalism, the `*-w-ej/*-w-aj > *-oj` route and Zan `*l > *r / C_C` are documented Kartvelian processes.

But the Linear A match now has an explicit conditional premise:

`AB81 = KU` must be established, or at least defended by evidence independent of its resemblance to Linear B, before `KU-RO` can be treated as a secure phonetic sequence `/ku-ro/` in the Kartvelian derivation.

This point is more fundamental than the later question of whether the sign's K value neutralizes the Kartvelian ejective `*ḳ`. Palmer and Del Freo et al. question whether the first sign has the value `KU` at all. If the sound is unknown, the first consonant and the reduced-vowel correspondence proposed for `*ḳr-` cannot be confirmed from the conventional spelling alone.

The correct status of the Kartvelian argument is therefore:

- **Kartvelian root families and historical phonology:** independently supported.
- **Linear A AB81 as a written sign shape:** secure.
- **AB81 conventionally transliterated `KU`:** widespread editorial practice.
- **AB81 actually pronounced /ku/:** disputed / not securely established in the cited sign-value literature.
- **`KU-RO` as a functional total marker:** strongly supported by tablet contexts and arithmetic.
- **`KU-RO` as a phonetic Kartvelian cognate:** conditional on AB81's value; not established.

This does not refute the Kartvelian hypothesis. It identifies the first sign-value test that must be passed before the etymology can count as a phonetic match.

## 7. Next falsifiable sign-value tests

1. **Object-level AB81 collation:** classify every SigLA AB81 tracing by hand, site, support, position, damage and adjacent sign. Compare the shape distribution with Linear B KU without importing its sound value.
2. **Independent internal constraints:** test AB81 in every recurrent sequence, including `KU-RO`, `KU-KU-DA-RA`, `KU-PA₃-NU`, `KU-NI-SU`, `KU-RE-JU`, `DA-KU-SE-NE`, and single-sign nodule marks. Keep sign classification separate from phonetic interpretation.
3. **Linear A minimal contrasts:** search for repeated sequences where AB81 alternates with a different K-series sign in an otherwise stable formula or word. A true /ku/ value should make predictions about those alternations.
4. **Blind sign-value scoring:** compare proposed values KU, TU and unknown/unassigned against the same held-out inscriptions. Do not award the Kartvelian proposal a phonetic match just because the conventional transliteration already says KU.
5. **Only then retest K15/K21:** run the Kartvelian reduced-vowel and sonorant-spelling mechanism using the independently supported value set. If AB81 remains unknown, treat the lexical comparison as unscored rather than as a hit.

## Sources

- Ruth Palmer, “Linear A Commodities: A Comparison of Resources,” *Aegaeum* 12 (1995), 134–144, especially n.15 on p.136–137 and n.16 on KI-RO, pp.136–137. The article states that Duhoux and Godart accept RO for AB02 but do not acknowledge a valid KU value for AB81, and that KU-RO is retained with the proviso that this may not be the signs' actual phonetic value. [PDF](https://electronicsandbooks.com/edt/manual/Magazine/A/Aegaeum%20US/Aegaeum%2012%20%281995%29.%20Politeia.%20Society%20and%20State%20in%20the%20Aegean%20Bronze%20Age/Palmer.pdf).
- Maurizio Del Freo, Marie-Louise Nosch and Françoise Rougemont, “The Terminology of the Linear B Tablets, including Some Considerations on Linear A Logograms and Abbreviations,” in Cécile Michel and Marie-Louise Nosch (eds.), *Textile Terminologies in the Ancient Near East and Mediterranean from the Third to the First Millennia BC*, Ancient Textiles Series 8 (Oxbow Books, 2010), chapter 17, especially p.353. They state that AB81's phonetic value cannot be ascertained with confidence and that the transcription KU is a hypothesis. [HAL record](https://hal-hprints.archives-ouvertes.fr/hprints-01056228); [chapter text](https://paperzz.com/doc/8175528/textile-terminologies-in-the-ancient-near-east-and).
- [Linear A Lexicon / lineara.eu, AB81 sign page](https://www.lineara.eu/signs/AB81/). It records the conventional KU value and its Linear B graphic comparison, distinguishes the word-list, sign-by-sign and SigLA occurrence layers, and explicitly says proposed values have not been checked against objects by that project.
- Ester Salgarella and Simon Castellan, [SigLA: The Signs of Linear A](https://sigla.phis.me/), sign tracings and object-level database.


## 8. Raw-source versus derived-transcription audit of one-sign KU nodules

A second pass examined the source record's `transcription` field separately from its derived `words` and `transliteratedWords` arrays. This is essential because a record can have an AB81 glyph in the derived sign layer even when the source transcription field is empty.

Among the 152 nodule records whose derived transliteration is exactly `KU`:

| Source `transcription` status | Records |
|---|---:|
| Empty | 150 |
| Nonempty, containing superscript record markers | 1 |
| Nonempty, no superscript markers | 1 |
| **Total** | **152** |

The two nonempty cases are not equivalent:

- **HT Wa 1471** has a source transcription containing AB81 followed by superscript record references (1490, 1518, 1547 and 1582). The lineara.eu object page explicitly identifies this as a group listing of record numbers, not an independent ordinary transcription of each referenced nodule. Its derived text layer assigns `ku`, but that layer also includes signs of other records.
- **HT Wd 1617** has a source transcription consisting of the AB81 glyph itself. This is the one nodule in the 152 whose source transcription directly supplies the isolated sign.

The remaining 150 records have an empty source `transcription` field. Their one-sign `KU` comes from the derived transcription layer in this pinned digital source. An empty field does **not** mean the physical object lacks a mark; it means the digital record does not provide a nonempty source transcription string. The distinction is about the provenance of the transliteration, not the physical presence of the glyph.

This matters for the phonetic-value debate: the 152 one-sign nodule labels are not 152 independent raw attestations of a phonetic syllable /ku/. Only one in this subgroup has a direct, nonempty single-glyph transcription; one is a group-listing record, and 150 are represented through the derived layer.

### 8.1 The tablet evidence is different

The 16 one-sign `KU` tokens on tablets all have nonempty source transcription fields. More importantly, all 37 `KU-RO` occurrences are on tablets and all 37 records have nonempty source transcriptions. The raw sign sequence in these records is AB81 followed by AB02. Thus the written sequence `AB81-AB02` and its accounting distribution are strongly evidenced on primary tablet transcriptions, even though the phonetic value of AB81 remains disputed.

The sign also appears in longer sequences in tablets rather than only as a one-sign nodule mark. For example:
- HT 117a has AB81 in `KU-RA-MU`, `KU-RO`, `KU-KU-DA-RA` (twice), `DA-NE-KU-TI` and elsewhere in the sign sequence. The source page records six AB81 positions in the tracing and presents its nine sign-lines and 18 word-list units.
- ZA 10a has AB81 within `A-KU-MI-NA` and `A-DU-KU-MI-NA`, with two AB81 occurrences in the 29-sign tablet. The word segmentation and the conventional syllabic value remain editorial readings, but these are useful contexts for an independent sign-value analysis.

The contrast is therefore not “AB81 only occurs on nodules”. It does not. The sharper conclusion is that **isolated one-sign KU tokens are dominated by nodule records whose raw source transcription is missing or group-derived, whereas multisyllabic and KU-RO sequences are attested on tablets with nonempty source transcription**. This makes the tablet occurrences the appropriate core sample for future phonetic testing.

### 8.2 Full-corpus counts now preserve provenance

The AB81 scanner now reports:
- AB81 sign occurrences by source-transcription status: 150 in records with empty source transcription; 1 in a transcription with superscript group markers; 157 in nonempty transcriptions without superscript markers.
- Exact one-sign `KU` labels: 150 empty; 1 group-listing; 19 nonempty without superscripts.
- `KU-RO`: 37, all in nonempty source transcription records.

The test suite pins these numbers. The machine-readable result includes the support-by-transcription-status cross-tab, and CI verifies the pinned raw source before running the scanner.
