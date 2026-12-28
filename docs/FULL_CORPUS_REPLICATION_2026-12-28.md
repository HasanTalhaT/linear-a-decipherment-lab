# Full-corpus replication: ending distributions, candidate pairs and A301

**Audit date:** 28 December 2026  
**Status:** reproducible computational replication; not a decipherment.

## 1. Frozen source and parsing

The analysis uses the exact source pinned by the public *linear-A* research repository:

- Repository: `mwenge/lineara.xyz`
- File: `LinearAInscriptions.js`
- Commit: `43fe7cf1abc8e6bb1ea3228c3a1bd5938709620a`
- SHA-256: `4da8e1f9693d30880ee505e56541fc189add70605bad88436c44a8e11a57764c`
- Git blob: `ef41c58802a3135f295072ba60fc0df39450a10c`

The JavaScript file was parsed as a JSON-like data literal. No JavaScript was evaluated. There were 1,722 Map pairs and one duplicate key, `KH101`; the final duplicate was retained, matching JavaScript Map semantics. This yielded 1,721 document records. One record had a mismatch between the lengths/boundaries of `words` and `transliteratedWords` and was excluded from the morphology scan. Ten object/token exclusions in the upstream editorial review files were checked against exact record IDs, positions and labels.

The machine-unflagged scan returned 599 distinct alphabetic multi-sign types (877 occurrences); 386 further types (430 occurrences) were flagged for source damage, editorial uncertainty, non-basic raw characters or reviewed non-independent status. “Alphabetic multi-sign type” is a structural description of the transcription, not a claim that every group is a syllabic word.

## 2. Reproducing the M2 ending test

The independent reference implementation is Ethan Mollick's `scripts/phase5.py`, particularly its M2 fixed-margin model. For each word type, the analysis preserves word length and the conventional vowel-group assigned to each non-initial sign. Within each length × vowel-group stratum it fixes:

- the pool of non-initial sign positions;
- the number of positions occupied by final signs;
- the number of appearances of the candidate sign in that pool.

The expected count and exact hypergeometric tail are combined across strata. Holm correction is applied across all sign labels within each tested scope.

The reproduced whole-corpus values match the published reference highlights exactly:

| Scope | Types | Ending | Observed | Expected | Raw p | Holm p |
|---|---:|---|---:|---:|---:|---:|
| All | 599 | JA | 29 | 19.863 | 0.000582 | 0.06285 |
| All | 599 | TI | 30 | 20.946 | 0.001180 | 0.12624 |
| All | 599 | TE | 32 | 27.280 | 0.05584 | 1.000 |
| All | 599 | NA | 31 | 23.213 | 0.01538 | 1.000 |
| Tablets | 437 | JA | 19 | 12.026 | 0.001105 | 0.11156 |
| Tablets | 437 | TI | 20 | 15.179 | 0.02763 | 1.000 |
| Tablets | 437 | TE | 20 | 15.521 | 0.02779 | 1.000 |
| Tablets | 437 | NA | 26 | 17.784 | 0.00290 | 0.29013 |

No selected ending survives the within-scope Holm threshold in these results. The raw TI excess is not a confirmed suffix.

### 2.1. HT104 sensitivity

HT104, written by HT Scribe 5, contains three distinct TI-final forms:

- `DA-KU-SE-NE-TI`
- `I-DU-TI`
- `PA-DA-SU-TI`

The same tablet has quantities 45½, 20½ and 29, followed by `KU-RO 95`; the arithmetic is exact. In the tablet-only M2 sample, TI has 20 final types, expected 15.179, raw p = 0.02763. Removing HT104 reduces the observed TI count to 17, expected 13.960, and raw p = 0.11351. The TI result is therefore sensitive to one accounting tablet and its three forms. It does not survive the original within-scope Holm correction even before the exclusion.

### 2.2. Site and support sensitivity

The same model was applied separately to Haghia Triada and non-Haghia Triada forms, tablets, stone/clay vessel forms and nodules. The raw TI tail falls below 0.05 in some separate scopes, but no selected ending survives the within-scope Holm correction. The nodule subset contains only 12 eligible types and is too small for meaningful morphological conclusions.

This is an important warning: an apparent “ending signal” changes with corpus composition. A sign-frequency test must not be mistaken for a grammatical analysis.

## 3. Candidate base/extended pairs

A second, dictionary-free scan asked whether a base multi-sign type occurs separately from a longer type formed by adding one or two final signs. It found 59 such candidate suffix pairs of all edge types. Among the endings of interest:

### -TI: three candidate pairs

| Base | Extended form | Base record | Extended record |
|---|---|---|---|
| DA-KU-SE-NE | DA-KU-SE-NE-TI | HT103 | HT104 |
| JA-KU | JA-KU-TI | MA2b | KN1a |
| RI-RU-MA | RI-RU-MA-TI | HT118 | PH(?)31b |

None of the three base/extended pairs shares a physical object or an assigned scribe. `PH(?)31b` also has uncertain provenance and requires primary-edition review.

### -TE: two candidate pairs

| Base | Extended form | Base record | Extended record |
|---|---|---|---|
| I-JA | I-JA-TE | CR(?)Zf1 | PHZb4 |
| SI-RU | SI-RU-TE | HT55a | IOZa2, KOZa1, SYZa3, VRYZa1 |

Neither pair shares a physical object or an assigned scribe. These are candidates for further comparison, not evidence of a productive affix.

## 4. A301 in the wider corpus

The pinned corpus contains 288 forms with `*301` across 288 records:

| Context | Occurrences | Objects/records |
|---|---:|---:|
| Standalone `*301` | 238 | 238 |
| Embedded in a multi-sign group | 50 | 50 |
| Total | 288 | 288 |

Standalone distribution by support:

| Support | Standalone occurrences |
|---|---:|
| Nodule | 231 |
| Tablet | 6 |
| Sealing | 1 |

Embedded distribution:

| Support | Embedded occurrences |
|---|---:|
| Stone vessel | 17 |
| Roundel | 11 |
| Tablet | 10 |
| Nodule | 5 |
| Clay vessel | 3 |
| Stone object | 2 |
| Metal object | 1 |
| Inked inscription | 1 |

The 50 embedded examples are not all in the middle of a group: 38 are medial, 6 initial and 6 final. Thirteen raw strings contain the source's loss/damage marker; 2 of these are standalone, 11 embedded. One embedded string carries an editorial bracket. Two contain fraction characters, so the presence of a non-basic raw character is not always damage.

### 4.1. A301 relative to other one-sign nodule labels

The same source contains 841 one-sign nodule entries, using 22 distinct transcription labels. `*301` is the most frequent label (231), followed by `KU` (152), `KA` (150), `SI` (92), `RO` (89), `ZE` (46), `TE` (26), `I` (25) and `TA` (12).

This is evidence that `*301` has a striking nodule-associated distribution. It is not proof that the sign is a logogram, an abbreviation, or a phonetic sign. Five embedded A301 occurrences also occur on nodules, so “standalone equals nodule, embedded equals vessel” is not a valid binary rule.

## 5. Competing accounts of A301

At least four proposals must remain separate:

1. **Logographic or non-phonetic interpretation.** The current public A301 sign page at lineara.eu classifies it as a logogram, while noting that proposed values are not confirmed.
2. **Abbreviatory/administrative notation.** Gareth Alun Owens's thesis discusses the high proportion of one-sign Haghia Triada nodules (818 of 862 in his count) as probable abbreviations for records/transactions. A301 appears among the signs used in these contexts. This is an alternative to automatically reading every one-sign item as a lexical word.
3. **Syllabic-value hypothesis.** Owens also discusses a possible missing syllabic value such as PE/WE as a hypothesis. It is not an established reading.
4. **Semitic `/na/` proposal.** Di Mino assigns A301 /na/ within the Tinitic analysis and proposes logographic meanings related to pasture/pastoral goods. This is a project-specific reading, not an accepted value or independent proof of Semitic.

The full-corpus distribution does not select among these by itself. It motivates a position-by-position epigraphic test that connects physical sign shape, object function, word/transaction structure and position within groups.

## 6. Interpretation and next tests

- The M2 computations reproduce the external reference results; they do not independently establish any language family.
- No final-sign candidate in the tested scopes survives the reported Holm correction.
- The only TI base/extended pairs are three geographically and materially separated pairs, with no same-object or same-scribe replication.
- HT104 is the major source of the raw tablet TI signal.
- A301 is disproportionately frequent as a standalone nodule mark but also occurs embedded on nodules and on multiple support types.

Next tests should therefore focus on: (a) facsimile and SigLA position-level A301 review; (b) the physical identity and scribal history of HT103/HT104 and other TI pairs; (c) an independently curated, stratified corpus with object joins and genre labels; and (d) blind held-out predictions, rather than more post-hoc suffix searches.

## 7. Reproduction

Install the project and test dependencies, then download the exact pinned source and the two editorial-review files from the external *linear-A* repository:

```bash
python -m pip install -e ".[test]"
python -m linear_a_lab.replication \
  --source data/raw/LinearAInscriptions.js \
  --editorial-reviews data/raw/editorial_reviews.json \
  --phase5-reviews data/raw/phase5_reviews.json \
  --output results/full-corpus-replication.json
pytest
```

The source checksum is enforced. A changed source fails closed and requires a reviewed version update. The raw upstream data are not redistributed here.

## Sources

- Mollick, *linear-A* repository: [phase5.py](https://github.com/emollick/linear-A/blob/main/scripts/phase5.py), [conditional_affix_controls.py](https://github.com/emollick/linear-A/blob/main/scripts/conditional_affix_controls.py), [methods](https://github.com/emollick/linear-A/blob/main/docs/methods.md), [review](https://github.com/emollick/linear-A/blob/main/docs/review.md).
- Pinned corpus: [mwenge/lineara.xyz, commit 43fe7cf](https://github.com/mwenge/lineara.xyz/tree/43fe7cf1abc8e6bb1ea3228c3a1bd5938709620a).
- [LinearA.eu A301 sign record](https://lineara.eu/signs/A301/). Its sign-role label and proposed values remain a secondary database's classification, not a decipherment.
- Gareth Alun Owens, *From Linear A to Linear B: A Diachronic Study of the Scripts of Late Minoan Crete*, UCL thesis (2016 ProQuest release; underlying study 1986–1991), especially discussion of Haghia Triada nodules and single-sign abbreviations.
