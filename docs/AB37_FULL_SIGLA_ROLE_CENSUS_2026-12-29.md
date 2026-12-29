# AB37/TI: full SigLA occurrence-role census

**Audit date:** 29 December 2026  
**Source:** lineara.eu AB37 sign dossier and all 61 linked document-level JSON records  
**Scope:** all 81 occurrences shown in the SigLA-tracing layer; not the separate word-list or sign-by-sign totals.

## 1. Result

The AB37 dossier lists **81 traced occurrences across 61 document records**. Checking the per-instance `signs[]` role field in the corresponding document JSONs gives:

| SigLA role | Occurrences | Share |
|---|---:|---:|
| Syllabogram | 78 | 96.3% |
| Logogram | 3 | 3.7% |
| **Total** | **81** | **100%** |

All 81 AB37 entries in this traced set are marked `certain: true` in the current JSON export. The role labels are SigLA/lineara's contextual editorial classifications; they are not 81 independent paleographic re-evaluations by this lab.

The three logogram-classified positions occur on **two physical tablets**, not three. ZA 12a and ZA 12b are the recto and verso of the same tablet (as explicitly described in the linear-a.ai tablet records). The positions are:

- **HT 119, position 12:** AB37 occurs in an accounting line after a preceding quantity and before its own quantity (`... 7 TI 7`).
- **ZA 12a, position 2, recto:** AB37 occurs before 13 in a damaged line transcribed `PA ? 64 ? TI 13 ?`.
- **ZA 12b, position 3, verso:** AB37 occurs before 13 in `TI 13 RU 26`.

The two ZA faces preserve the same three-sign sequence PA–TI–RU and the amount associated with TI is 13 on both faces. Linear-a.ai proposes that PA, TI and RU are agricultural commodity abbreviations, tentatively wheat, figs and pomegranates. This is a candidate/speculative reading, not an accepted decipherment. The paired faces give one repeated tablet-level commodity-list context, not two independent tablet attestations.

The other 78 traced AB37 instances are classified as syllabograms. The complete object-by-object record, including every position and source JSON URL, is in the [machine-readable census](../results/ab37-sigla-role-census-2026-12-29.json).

## 2. The syllabic evidence is not confined to word-final TI

Four independent Haghia Triada objects preserve a repeated AB37–AB37 sequence inside a multi-sign word group. SigLA marks all four signs as certain syllabograms:

| Object | Word-layer sequence | AB37 positions |
|---|---|---:|
| HT 35 | `TI-TI-KU` | 1–2 |
| HT 96a | `I-TI-TI-KU-NI` | 2–3 |
| HT Zd 155 | `NA-MA-MA-TI-TI-*319` | 6–7 |
| HT Zd 157 | `MA-TI-TI-*319` | 5–6 |

These are four object records, not four independent decipherments. They show that repeated `TI-TI` belongs to non-identical word-group contexts and is not restricted to standalone accounting entries. The words themselves remain unread; the sequence does not tell us whether repetition is phonological, morphological or lexical.

Other unambiguous word-group examples include HT 61 `MI-TI`, HT 63 `KA-TI`, HT 58 `QE-TI-RA-DU`, HT 84 `NU-TI`, HT 8a `*56-KA-RA-TI`, ZA 14 `QA-TI-JU` and `TU-MI-TI-ZA-SE`, KN 1a `JA-KU-TI`, KH 105 `DE-KI-TI`, and PYR 1 `TI-MA-RU-WI-TE`.

## 3. A useful same-hand control: HT Scribe 9

HT 117a and HT 119 are both assigned to **HT Scribe 9** in the current record metadata. On HT 117a, the two AB37 instances at positions 51 and 58 are classified as syllabograms within the groups `KO-SA-I-TI` and `DA-NE-KU-TI`. On HT 119, AB37 at position 12 is classified as a logogram in the accounting sequence `... 7 TI 7`.

This is the strongest control in the current sample: the same assigned hand is associated with both role labels, in different textual contexts. It argues against explaining the difference simply as a change of scribe or regional sign tradition. It still does not prove that the classification is correct; the roles are derived from editorial analysis of context.

The HT 117a result also matters for Patria's proposed logogram reading. The neutral SigLA word layer keeps `KO-SA-I-TI` and `DA-NE-KU-TI` as complete groups and labels the final AB37s syllabograms. Patria's separation of TI as an independent logogram depends on re-segmenting those groups; for the second she also proposes AB24 = *jo* rather than the conventional `ne`. That proposal needs independent validation of the boundary and sign value before the HT 117a examples can count as evidence for logographic TI.

## 4. Isolation and adjacency do not decide the role

Two controls prevent an overly simple positional rule:

- **MA 1c** contains a single isolated AB37 and no numeral, but SigLA labels it a syllabogram.
- **MA 2b** contains three AB37 instances. The current word layer has `[?]-RE-TI`, a standalone `TI`, `JA-KU`, and another standalone `TI`; all three AB37s are classified as syllabograms, including the two single-sign entries associated with quantities.

Thus 'isolated sign' or 'sign before a number' is not sufficient by itself to identify a logogram. Conversely, ZA 12a and ZA 12b are classified as logographic within damaged accounting-style lines. Their surrounding sign sequences are also classed as logograms, suggesting that TI's role is assigned as part of a broader administrative layout rather than from the phonetic label `ti` alone.

HT 104 deserves special care. GORILA I, pp. 170–171, leaves open an ideographic interpretation of TI. The current instance-level SigLA data, however, labels all three HT 104 AB37 positions (8, 12, 17) as syllabograms inside the groups `DA-KU-SE-NE-TI`, `I-DU-TI`, and `PA-DA-SU-TI`. This records an explicit editorial disagreement. HT 104 remains one tablet and one hand, not three independent observations.

## 5. Interpretation

The full traced sample supports a **context-sensitive role model** more strongly than either a universal syllabogram or universal logogram model, according to SigLA's own classifications: 78 syllabogram positions and three logogram positions. Those three logogram positions belong to only two physical tablets: HT 119 and the ZA 12 tablet (recto/verso). The syllabogram examples recur widely in multi-sign groups, including four separate `TI-TI` sequences.

This does **not** establish the spoken value `/ti/` in every syllabic case, nor does it establish a semantic value for the three logographic cases. In particular, the three logogram labels do not validate the proposed gloss 'paid'. HT 119 and the two ZA 12 entries do not independently identify the item or transaction represented by TI.

The full traced census also must not be mixed with the other AB37 datasets: the dossier separately reports 103 word-list occurrences across 80 documents and 108 sign-by-sign occurrences across 86 documents. Their coverage differs, and their totals do not share one denominator.

## 6. Consequence for the -TI ending test

The AB37 role census and the lexical `-TI` scan answer different questions. The lexical scan counted complete word-layer token strings literally ending in `-TI`; it did not count standalone logographic TI entries when the word layer omitted them. The three logogram-classified occurrences in HT 119, ZA 12a and ZA 12b therefore must not be retroactively added to the 49 final-`-TI` token strings. Nor should a syllabogram label be treated as proof that final `-TI` is a suffix. The base/ending question remains unresolved.

## 7. Next falsifiable tests

1. Independently inspect the physical spacing, line layout and quantity associations in HT 119 and both faces of ZA 12; determine whether SigLA's three logogram labels are warranted.
2. Preserve the same-hand contrast between HT 117a and HT 119; inspect both tablets and verify the HT Scribe 9 assignment independently.
3. Test Patria's 'paid' proposal on held-out accounting texts, with predictions stated before examining the records.
4. Re-run the lexical ending tests only on word-layer tokens, with explicit tablet/hand clustering; do not merge standalone logograms into the lexical sample.
5. Maintain a disagreement ledger between GORILA, SigLA and lineara.eu for HT 104 and HT 117a rather than silently choosing one segmentation.

## Sources and reproducibility

- lineara.eu, [AB37 dossier](https://lineara.eu/signs/AB37/): 81 traced instances across 61 records; separate word-list and sign-by-sign counts; all record links and contextual neighbours.
- Salgarella, Ester & Simon Castellan. 2020. [SigLA: The Signs of Linear A. A Palaeographical Database](https://sigla.phis.me/paper.html): context-sensitive role assignment and the possibility of revising ambiguous classifications.
- All 61 object-level JSON URLs and all 81 position-level role records are preserved in [the machine-readable census](../results/ab37-sigla-role-census-2026-12-29.json).

The census reproduces the current database's `signs[].role` and `certain` fields. It is not an independent re-classification and should be updated if the source dataset changes. The current source JSON export shows `generated: 2026-12-20`; the AB37 dossier was accessed on 29 December 2026.


## Additional object-level qualification (29 December 2026)

The ZA 12a and ZA 12b records are the recto and verso of the same physical tablet, not two independent tablets. Both faces preserve the same PA–TI–RU commodity sequence and the amount 13 after TI. The alternative linear-a.ai reading proposes wheat / figs / pomegranates; TI = figs is only a candidate identification. This repeated two-face pattern is more coherent evidence for a logographic commodity label than HT119 alone, but remains one tablet-level observation. See [ZA 12a](https://linear-a.ai/texts/ZA12a/) and [ZA 12b](https://linear-a.ai/texts/ZA12b/).

HT119 requires a separate caution. Its derived accounting rows sum to 159 (34 + 68 + 13 + 10 + 7 + 7 + 10 + 2 + 8), while the closing KU-RO is 160. The one-unit difference means the TI 7 line cannot be presented as an exact arithmetic closure or as semantic proof. The sign's SigLA role label remains logogram; what it denotes remains unknown.


## Additional lexical control: AB30/NI is already the fig logogram

The candidate gloss “TI = figs” in the linear-a.ai ZA 12 interpretation needs an independent control. Ruth Palmer's 1995 commodity survey lists AB 30 / NI as the Linear A fig ideogram among the nine commodities with close Linear B parallels. Her list also does not include AB37/TI among those nine identified commodity signs. Ester Salgarella's 2026 chapter, “Designing Signs: Processes of Sign Creation in Bronze Age Aegean Scripts”, goes further: AB 30/NI is both a syllabogram (conventionally /ni/) and the logogram for figs in Linear A and Linear B; its shape is interpreted as a fig-tree branch and the phonetic value as acrophonic from the Minoan word for fig, *nikyleon*.

This does not logically exclude another fig-related sign or a distinct processed-fig category at ZA 12. But the current TI = figs proposal is not independently established and conflicts with an already recognised fig logogram. It also derives TI's proposed reading from Semitic *tiʾin*, within the Tinitic analysis, so it cannot be used as independent evidence for either a Semitic decipherment or the semantic identification of AB37.

**Working treatment:** retain SigLA's logogram classification for AB37 in the ZA 12 commodity-list context; leave its commodity meaning unknown. Record TI = figs as a low-confidence external candidate that must explain the existing AB30/NI identification and predict an independently observable distinction between the two signs.

Sources:
- Palmer, Ruth. 1995. “Linear A Commodities: A Comparison of Resources”, in *Politeia: Society and State in the Aegean Bronze Age*, Aegaeum 12, pp. 133–144, especially pp. 134–135 ([PDF](https://electronicsandbooks.com/edt/manual/Magazine/A/Aegaeum%20US/Aegaeum%2012%20%281995%29.%20Politeia.%20Society%20and%20State%20in%20the%20Aegean%20Bronze%20Age/Palmer.pdf)).
- Salgarella, Ester. 2026. “Designing Signs: Processes of Sign Creation in Bronze Age Aegean Scripts”, in *La voce, il segno e il mezzo*, especially pp. 44–47 ([open-access PDF](https://www.insegnadelgiglio.it/wp-content/uploads/2026/10/MONOATTI-76_9788892854833.pdf)).
- The TI = figs candidate appears in the [linear-a.ai ZA 12a](https://linear-a.ai/texts/ZA12a/) and [ZA 12b](https://linear-a.ai/texts/ZA12b/) commentary; both pages classify the reading as Candidate and the overall translation as Speculative.
