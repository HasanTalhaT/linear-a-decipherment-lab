# Accounting control: KU-RO and KI-RO

**Audit date:** 28 December 2026  
**Source:** pinned Linear A Explorer data, commit `43fe7cf1abc8e6bb1ea3228c3a1bd5938709620a`  
**Status:** exact arithmetic replication; not a language decipherment.

## 1. Method

The pinned Explorer source was parsed as data, not executed as JavaScript. Only tablet records were used. A row was eligible when a valid text label was followed by a continuous, fully readable quantity; damaged, uncertain, approximate or interrupted quantities were excluded. Integers were decoded from the original Aegean number characters. Conventional fractional values were represented as exact rational numbers.

The search asks whether a labelled quantity equals the sum of 2–12 immediately preceding eligible rows in the same continuous accounting block. It is the same retrospective closure test implemented in the public `emollick/linear-A/scripts/fraction_accounting.py` reference.

The result does not establish units, meanings of commodities, or language affiliation. It tests the structural function of the label in accounting records.

## 2. Sample

| Measure | Count |
|---|---:|
| Document records | 1,721 |
| Eligible tablet rows | 758 |
| Integer rows | 606 |
| Fractional rows | 152 |
| Continuous blocks with at least three rows | 97 |
| Physical objects represented by those blocks | 76 |
| Eligible KU-RO numeric positions | 19 |
| Eligible KI-RO numeric positions | 4 |

## 3. KU-RO: eight exact accounting closures

The following eight records contain a `KU-RO` quantity exactly equal to the preceding eligible amounts:

| Record/object | Preceding amounts | KU-RO |
|---|---|---:|
| HT 9b / HT 9 | 3 + 3 + 8 + 2 + 2 + 2 + 4 | 24 |
| HT 11b / HT 11 | 40 + 30 + 50 + 30 + 30 | 180 |
| HT 88 | 1 + 1 + 1 + 1 + 1 + 1 | 6 |
| HT 89 | 23 + 22 + 24 + 13 + 5 | 87 |
| HT 94b / HT 94 | 1 + 1 + 1 + 1 + 1 | 5 |
| HT 104 | 45½ + 20½ + 29 | 95 |
| HT 117a / HT 117 | ten entries of 1 | 10 |
| HT 127b / HT 127 | 156 + 72 + 24 + 15 + 11 + 14 | 292 |

HT 104 is particularly useful because the equality requires exact fractional accounting:

[
45\tfrac{1}{2}+20\tfrac{1}{2}+29=95.
]

The quantities and the resulting `KU-RO` figure are all preserved in the same tablet entry sequence. This makes the interpretation of `KU-RO` as a summation/total marker very strong in this administrative context.

The external reference repository reports 4,999 within-block amount permutations, seed 20260914, with permutation (p=0.0002) and maximum-statistic adjusted (p=0.0002) for the eight-object result. Excluding HT 127, its reference analysis reports seven objects and the same rounded permutation (p=0.0002). These are the external implementation's randomisation results; our independent replication in this lab reproduced the exact sums and matching object set, but did not rerun the random permutations.

Eleven eligible `KU-RO` positions did not close against a preceding 2–12-row window. This is expected in a conservative rule that excludes damaged, incomplete, differently structured and nonmatching records. Non-matches do not erase the eight matches.

## 4. KI-RO: no matching total closure in the tested positions

Four `KI-RO` numeric positions occurred in the eligible blocks:

| Record | Quantity | Immediate context |
|---|---:|---|
| HT 15 | 400 | `*188 / KI-RO / 400` |
| HT 30 | 8 | `KI-RO / CYP / 8` |
| HT 34 | 37 | `KI-RO / 37` |
| HT 123+124a | ¾ | `KI-RO / ¾` |

None is the exact sum of the preceding eligible 2–12 rows under the same closure rule. This does not prove that `KI-RO` means “deficit”, “remaining balance” or “outstanding amount”. Those are interpretations to test, not translations established by the arithmetic.

### 4.1. Two full written KI-RO terminal amounts excluded by the strict filter

The pinned source contains two visible terminal quantities after the **full written word** `KI-RO`, both followed by a break marker in the raw numeral token:

- **HT 123+124a:** closing `KI-RO 6`; the visible numeral 6 is followed by the terminal break marker.
- **HT 123+124b:** `KU-RO 20`, followed by `KI-RO 5` at the broken end of the tablet. The epigraphic note records a visible 5 followed by a break, not 5+A701.

The strict sample excludes both because the raw quantity tokens end in a break marker. This does not mean the numerals 6 and 5 are wholly unreadable. They are listed separately in the machine-readable output and are not counted as clean rows in the automated test.

### 4.2. HT 118: a reading/abbreviation discrepancy, not a full KI-RO spelling

Ruth Palmer (1995, p. 141) describes HT 118 as ending `KU-RO 30 KI-RO 15`. However, the pinned Explorer source and two current object-level transcriptions give the sequence as `KU-RO 30 KI 15`: the last sign is the single sign KI, not the two-sign word KI-RO. The SigLA-derived text on lineara.eu lists 19 signs, with the final sign numbered 19 as KI; the Ariana Project likewise writes `ki 15`. The current Plasma/Ya Diktu HT 118 page also records the written token as KI and proposes the Candidate gloss “owed(?)”, an abbreviation of KI-RO.

The safest reading is therefore to distinguish the visible spelling from the proposed function: **HT 118 has KI 15, possibly an abbreviated KI-RO**, not a secure full written KI-RO occurrence. Palmer's older wording may reflect an interpretive expansion or a different word division; a direct check of GORILA I p. 200 and the tablet facsimile is still required. We do not count HT 118 among the full-form KI-RO attestations in this audit.

Palmer (1995, p. 137 n.16) says that in some contexts `KI-RO` seems to function like Mycenaean Linear B `o-pe-ro` (“owing”), and that KI-RO amounts can be added up on HT 123; she also warns that this interpretation does not fit all contexts and says the exact meaning remains unknown elsewhere. Thus “owed/outstanding” is a longstanding, plausible functional hypothesis, not a universally established translation.

HT 123+124a is especially interesting: it lists four recipients, each with commodity entries and a KI-RO amount, followed by `KU-RO` totals and a closing `KI-RO 6`. Palmer notes that the KI-RO amounts appear addable. However, the first entries include the Linear A sign A711 X (U+1074E), whose mathematical value is not established in the Unicode sign chart. Our lab therefore cannot independently verify the proposed sum without assuming an unknown value. Cash and Cash (2012) propose a fiscal-term reconstruction of HT 123a, but their proportional model depends on disputed readings and fraction assignments.

Corazza et al. (2021) explicitly excluded HT 123b from their fraction-sign sample because the readings and arithmetic were doubtful. The Plasma/Ya Diktu lexicon interprets HT 123+124b as “total 20; owed 5”, but this remains that project's proposed translation, not independent confirmation.

The HT 123+124a and HT 123+124b faces must be analysed as one joined tablet pair while preserving the distinct faces, scribal hand, damaged areas and uncertainty marks. They should not be flattened into isolated word tokens.

## 5. What this result establishes

**Strongly supported:** `KU-RO` can function as a total/summation marker in Linear A accounting texts.

**Not established:** that its spoken form was /kuro/, that the word is native rather than borrowed, or that Linear A belongs to a particular language family.

**Still open:** the specific administrative function of `KI-RO`, and whether it is systematically opposed to `KU-RO` in the same accounting systems.

A strong functional interpretation of one recurrent accounting label is useful progress. It is not a decipherment of the rest of the script.

## 6. Reproduction

After installing the package, provide the exact pinned source file:

```bash
python -m pip install -e ".[test]"
python -m linear_a_lab.accounting \
  --source data/raw/LinearAInscriptions.js \
  --output results/accounting-control-2026-12-28.json
pytest
```

The source checksum is verified before processing. A changed source fails closed and requires an explicit version review.

## Sources

- Ruth Palmer, “Linear A Commodities: A Comparison of Resources,” *Politeia: Society and State in the Aegean Bronze Age*, Aegaeum 12 (1995), pp. 134–144; especially p. 137 n.16 (KI-RO contexts) and p. 141 (HT 118): [PDF](https://electronicsandbooks.com/edt/manual/Magazine/A/Aegaeum%20US/Aegaeum%2012%20%281995%29.%20Politeia.%20Society%20and%20State%20in%20the%20Aegean%20Bronze%20Age/Palmer.pdf).
- Roland Cash and Evelyne Cash, “La tablette HT 123: une comptabilité en linéaire A,” *Kadmos* 50 (2012), 33–62, DOI: https://doi.org/10.1515/KADMOS.2011.000.
- Michele Corazza, Silvia Ferrara, Barbara Montecchi, Fabio Tamburini and Miguel Valério, “The mathematical values of fraction signs in the Linear A script,” *Journal of Archaeological Science* 125 (2021), article 105214; explains why HT 123b was excluded from their fraction sample: https://doi.org/10.1016/j.jas.2020.105214.
- Plasma/Ya Diktu's [HT 118 page](https://linear-a.ai/texts/HT118/), which transcribes the final word as KI and proposes that it abbreviates KI-RO; [HT 123+124a](https://linear-a.ai/inscriptions/tpl-ht-123/) and [HT 123+124b](https://linear-a.ai/texts/HT123~2B124b/) propose an “owed” reading but record disputed readings and terminal breaks.
- lineara.eu's [HT 118 object-level transcription](https://lineara.eu/documents/HT-118/), which lists the final line as KU-RO 30, KI 15; and its [HT 118 walkthrough](https://lineara.eu/walkthrough/HT-118/).
- The Ariana Project's [HT 118 transcription](https://www.andrewklong.com/ArianaLinearAProject/texts/ht-118/), likewise showing the last sign as KI before 15.
- Mollick, `emollick/linear-A`, [fraction-accounting implementation](https://github.com/emollick/linear-A/blob/main/scripts/fraction_accounting.py), [methods](https://github.com/emollick/linear-A/blob/main/docs/methods.md), [reviewed highlights](https://github.com/emollick/linear-A/blob/main/results/review_highlights.json).
- Pinned corpus: [mwenge/lineara.xyz, commit 43fe7cf](https://github.com/mwenge/lineara.xyz/tree/43fe7cf1abc8e6bb1ea3228c3a1bd5938709620a).
