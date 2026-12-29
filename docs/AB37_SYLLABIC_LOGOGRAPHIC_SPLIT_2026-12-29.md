# AB37/TI: instance-level syllabogram and logogram controls

**Audit date:** 29 December 2026  
**Scope:** ten selected diagnostic objects from the current lineara.eu/SigLA record JSONs. This is a targeted case matrix, not an exhaustive census or a random sample.

## 1. Main result

> **Scope note (29 December 2026):** this document is a selected ten-object diagnostic sample (12 syllabogram labels and two logogram labels), not a prevalence estimate. The subsequent full SigLA-traced census covers all 81 positions across 61 records and supersedes this sample for role-frequency reporting: 78 syllabogram labels and three logogram labels. See [full census](AB37_FULL_SIGLA_ROLE_CENSUS_2026-12-29.md) and [machine-readable data](../results/ab37-sigla-role-census-2026-12-29.json).


The per-instance role field surfaced by lineara.eu assigns AB37 both **syllabogram** and **logogram** functions in different contexts. In the selected case set, 12 AB37 positions are annotated as syllabograms and two as logograms. These figures describe only the cases chosen for this audit; they are not corpus-wide role frequencies.

This matters because the sign's global dossier labels AB37 a syllabogram, while its occurrence-level database can classify a particular instance differently. The distinction is not contradictory. SigLA's published methodology explicitly says that simple Linear A signs may behave syllabically or logographically according to context. It also says that ambiguous instances are assigned the most likely role based on context and that the assignment may be revised.

## 2. Diagnostic instance matrix

| Object | Sign positions | SigLA instance role | Word/entry context |
|---|---:|---|---|
| HT 61 | 2 | Syllabogram | `MI-TI`, followed by a divider, A579 and a damaged amount |
| HT 63 | 4 | Syllabogram | `KA-TI`, followed by 1 |
| HT 7a | 2, 11 | Syllabogram | `QE-TI` before VIR; `TA-NA-TI` before 1 |
| HT 84 | 6 | Syllabogram | `NU-TI`, followed by VIR |
| HT Zd 155 | 6, 7 | Syllabogram | `NA-MA-MA-TI-TI-*319`; two consecutive AB37 signs in one word group |
| KN 1a | 3 | Syllabogram | `JA-KU-TI` |
| HT 104 | 8, 12, 17 | Syllabogram | `DA-KU-SE-NE-TI`, `I-DU-TI`, `PA-DA-SU-TI`; all three on one tablet/hand |
| MA 1c | 1 | Syllabogram | isolated `TI`, no numeral |
| HT 119 | 12 | Logogram | standalone `TI 7` entry in the derived accounting layout |
| ZA 12b | 3 | Logogram | standalone `TI 13`, followed by `RU 26`; no word layer is supplied |

The machine-readable case matrix records the exact sign positions, per-instance role, certainty flag, word-layer forms, context and source JSON URL for every item.

## 3. Why the syllabic cases matter

Several examples place AB37 inside a multi-sign word group, not as a separate administrative label:

- **HT 61:** AB73 `mi` and AB37 `ti` form `mi-ti`; a word divider follows AB37.
- **HT 63:** AB77 `ka` and AB37 `ti` form `ka-ti`; the following numeral belongs after the group.
- **HT 7a:** the same tablet contains both `qe-ti` and `ta-na-ti`, with AB37 inside each group.
- **HT 84:** `nu-ti` is grouped as a word before the VIR sign.
- **KN 1a:** `ja-ku-ti` is a three-sign word group.
- **HT Zd 155:** the graffiti has two consecutive AB37 signs within the word group `na-ma-ma-ti-ti-*319`. Both signs are individually marked certain in the JSON.
- **HT 104:** the three terminal AB37s are individually annotated as syllabograms, and the word layer includes each one inside its respective multi-sign group.

These are meaningful controls against a **universal logogram** analysis of AB37. The HT Zd 155 sequence is especially useful because it places two AB37 signs consecutively inside a single group, with no numeral or accounting line around them. It is compatible with a `ti-ti` syllabic sequence, although the whole word remains undeciphered.

The HT 104 annotation is a new qualification of the earlier cluster audit. GORILA I, pp.170–171, allows an ideographic interpretation of TI; however, the current SigLA instance data classifies all three HT 104 examples as syllabograms. Thus the HT 104 evidence should remain a competing-reading case, not be counted automatically as three logograms. It is one tablet and one scribe, so the three signs remain a single dependent cluster.

## 4. Why logographic cases remain viable

Two accounting examples receive a different instance-level classification:

- **HT 119:** AB37 occurs after the preceding quantity 7 and before another 7. The derived accounting layout treats `TI 7` as a separate entry; the word layer does not include a `ti` word. SigLA marks this AB37 instance as a logogram.
- **ZA 12b:** the third line reads `TI 13 RU 26`. There is no supplied word layer; the upper lines are damaged. SigLA marks AB37 and the following AB26 as logograms in the instance data.

Both positions fit the general pattern described in the SigLA paper: a logogram may occupy the end of an entry, after a sign sequence or by itself, and before its numeral. These contexts support an administrative/logographic role for AB37 in these specific entries. They do **not** identify what TI denotes.

**MA 1c is a useful caution:** it contains only one AB37 and no numeral, yet SigLA assigns it the syllabogram role. Being isolated is not, by itself, enough to decide that a sign is a logogram.

## 5. Consequences for the -TI hypothesis

The sign-level distinction and the morphology question must not be collapsed.

1. The fact that AB37 can function logographically in HT 119 or ZA 12b does not mean every written word ending in `-TI` contains a logogram.
2. The current SigLA data treats the three HT 104 final AB37s as syllabograms and retains them inside three word groups. This supports the possibility that `-TI` is a phonetic final sequence in those entries, but it does not establish a productive suffix or a particular grammatical meaning.
3. The repeated `TI-TI` in HT Zd 155 is a direct reminder that AB37 can occur in a non-accounting, multi-sign sequence.
4. The proposed “paid” meaning is not established by the logogram classifications. HT 119 and ZA 12b do not supply an independent semantic translation, and Patria's HT 117a argument depends on a disputed re-segmentation and a disputed AB24 value.

## 6. Assessment

The best current working model is **context-sensitive function for the simple sign AB37**: syllabic in multi-sign word groups, and potentially logographic in certain isolated accounting entries. This is consistent with the established typological description of Linear A as a logo-syllabic script. It is not a decipherment of AB37, and the occurrence-level role labels remain editorial judgments based on context.

No phonetic value beyond the conventional transliteration `ti`, no semantic gloss for the logographic uses, and no suffix function are accepted by this audit.

## 7. Next falsifiable tests

1. Export all 81 SigLA-traced AB37 occurrences with their per-instance role, object, face, line, position, damage, divider evidence and scribe. The ten objects above are a diagnostic subset only.
2. Compare the original tracings and photographs for HT 119 and ZA 12b to determine whether the standalone entries have spacing or divider evidence distinguishing them from word sequences.
3. Re-audit every AB37 occurrence in HT 104 against GORILA's facsimile and SigLA's tracing, retaining the disputed possibility of an ideogram but recording the current SigLA syllabogram classification.
4. Re-run the -TI morphology tests after excluding logogram-classified AB37 occurrences, and separately with HT 104 excluded or clustered by tablet/hand.
5. Test the proposed “paid” logogram on held-out accounting documents. Predictions must specify its expected placement and independent accounting role before inspecting the held-out records.

## Sources and data

- lineara.eu, [AB37 sign dossier](https://lineara.eu/signs/AB37/), including all 81 SigLA-traced occurrences and neighbouring-sign counts.
- Salgarella, Ester & Simon Castellan. 2020. [“SigLA: The Signs of Linear A. A Palaeographical Database”](https://sigla.phis.me/paper.html), especially sections 2, 3.2 and 4.1. The authors describe context-sensitive syllabogram/logogram use and explain that instance-level functional labels can be uncertain and revised.
- [HT 61 data](https://lineara.eu/documents/HT-61/data.json); [HT 63 data](https://lineara.eu/documents/HT-63/data.json); [HT 7a data](https://lineara.eu/documents/HT-7a/data.json); [HT 84 data](https://lineara.eu/documents/HT-84/data.json); [HT Zd 155 data](https://lineara.eu/documents/HT-Zd-155/data.json); [KN 1a data](https://lineara.eu/documents/KN-1a/data.json); [HT 104 data](https://lineara.eu/documents/HT-104/data.json); [MA 1c data](https://lineara.eu/documents/MA-1c/data.json); [HT 119 data](https://lineara.eu/documents/HT-119/data.json); [ZA 12b data](https://lineara.eu/documents/ZA-12b/data.json).
- The full selected case matrix is [machine-readable](../results/ab37-instance-role-matrix-2026-12-29.json).

## Reproducibility and limitations

The JSON matrix was manually transcribed from the per-document JSON records on 29 December 2026. It deliberately stores the source's own role labels rather than recalculating them. A future full export should be automated and should preserve disagreements between SigLA, GORILA and other editions. The matrix is an audit trail for a selected argument, not a substitute for that full export.
