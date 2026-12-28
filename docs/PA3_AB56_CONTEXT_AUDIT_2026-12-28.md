# PA₃ / AB56 across the Linear A corpus: context and tokenization audit

**Audit date:** 28 December 2026  
**Scope:** full-corpus string scan plus source-critical review of selected tablets.  
**Status:** descriptive and contextual audit; no translation claimed.

## Executive result

PA₃ is conventionally identified with sign AB56. It must be kept distinct from PA (AB03). A pinned full-corpus scan of the 1,721-record lineara.xyz source finds 46 transliteration tokens containing PA₃: only **5 are exact PA₃ token strings**, while **41 are composite strings** in 34 records. The five exact records are HT 9b, HT 34, HT 103, HT 132 and ARKH 1b. Four are from Haghia Triada and one from Arkhanes. The same scan finds 16 exact PA tokens, held in a separate AB03 control set.

This is a word-layer count, not a fresh sign-by-sign count. It does not prove that only five AB56 graphs occur independently on the tablets. It does show that most appearances in this transcription are grouped within names, lexical sequences or complex sign/logogram labels. These must not automatically be counted as standalone transaction markers.

**Provisional result:** a generic administrative/relational or transaction-category role remains possible, but the specific meaning "incoming delivery" is not established. PA₃'s direction and function may vary by context, and several cited occurrences require a segmentation audit.

## 1. AB56 and AB03 are distinct

Montecchi (2010, pp.316–317) discusses AB56/PA₃ and AB03/PA as separate signs. HT 8a contains both:
- AB56 occurs at the end of line 1 and is grouped by the pinned word layer with KA-RA-TI as `PA₃-KA-RA-TI`.
- AB03 occurs separately in the following PA + quantity entry.

HT 10a also contains AB03/PA as a separate entry. These PA tokens are not additional examples of PA₃. The full-corpus scan therefore counts `PA₃` and `PA` separately.

## 2. Five exact PA₃ token records

| Tablet | Word-layer context | Assessment |
|---|---|---|
| HT 9b | PA₃ at the start of side b, followed by a divider and WA-JA-PI | Exact token, but Schoep argues that the mark may be separated from the body of the text by a rule line; its relation to the following list is uncertain |
| HT 34 | SA+MU+KU 100, PA₃ 70, KI-RO 37 in the raw word layer | Clear transaction-like numerical context; terminal KI-RO amount is disputed as 30⟦7⟧ versus 37, and PA₃'s direction is unproved |
| HT 103 | U-TA₂ / NI 40, then PA₃ before DA-KU-SE-NE and quantities | GORILA allows a possible interpunct after PA₃; SigLA's word layer groups `*56-DA-KU-SE-NE`, so word boundary is uncertain |
| HT 132 | *22F 27, then PA₃, divider, *305 1 | Exact token between a livestock count and another category/ideogram; fragmentary and directionally unclear |
| ARKH 1b | PA₃ isolated after damaged A…JA-RE 3; line 3 lost, later text damaged | GORILA III prefers PA₃ over NU; too fragmentary for a semantic assignment |

The complete occurrence contexts and the 41 composite tokens are preserved in `results/pa3-ab56-full-corpus-scan-2026-12-28.json`.

## 3. HT 8a and HT 93a: earlier transaction-sign examples need reclassification

Some earlier discussions cite HT 8a and HT 93a as contexts for a PA₃ transaction sign. The pinned word layer groups the relevant strings differently:

### HT 8a

The word layer contains `PA₃-KA-RA-TI` as a single token spanning the line break. The newer 3D/text presentation also treats PA₃-KA-RA-TI as a recipient entry after the JE-DI / OLE+KI 10 heading. It should not be counted as an uncontested standalone transaction marker. The AB03/PA entry with its own quantity is a separate token.

### HT 93a

The pinned word layer contains `PA₃-NI-NA` and `GRA-PA₃`. The Ariana and current Linear A Lexicon views separate GRA and PA₃ as adjacent signs, but the PA₃ following GRA is still part of a GRA/PA₃ combination whose function is unread; it is not an uncontested, standalone directional marker. The first PA₃ is part of PA₃-NI-NA.

Thus Montecchi's proposed transaction-sign contexts should be preserved as a published interpretation, but HT 8a and HT 93a are not independent, uncontroversial confirmations. Their segmentation and function need rechecking against sign boundaries and facsimiles.

## 4. HT 103 introduces a relational-marker alternative

HT 103 is the most important additional context. Its text-layer sequence is:

`U-TA₂ NI 40 / PA₃ DA-KU-SE-NE [6½] / *188 13 / DA-KU-NA 1 / DA-KU-SE-NE 1 / KI-RA 5½`

GORILA reads the line as PA₃-DA-KU-SE-NE, but allows a possible interpunct after PA₃. The SigLA word list groups the sign with the following name as `*56-DA-KU-SE-NE`. The newer Linear A Lexicon argues that, if PA₃ is separate, it could be a proclitic relational marker ("by/with/in the charge of"), comparing Semitic `b-` or `bād(i)` and Linear B `pa-ro` + personal name. These are proposals, not accepted readings. In particular, the Semitic spelling and the loss of final /d/ need independent explanation.

The contextual point is narrower and useful: if the divider is real, PA₃ precedes a probable personal name and a counted allocation. This is not naturally reducible to "goods delivered"; it may mark agency, responsibility, assignment or another relation. If it is not separate, it may simply be the first sign of a compound name/word.

## 5. Competing interpretations

### A. Incoming-delivery marker

Peruzzi interpreted AB56/PA₃ as an incoming-goods sign by analogy with Mycenaean `a-pu-do-si`. HT 34.6 is the main example. This remains possible, but it depends on the disputed 30/37 reading and an unproved direction for PA₃.

### B. Generic transaction/category marker

Montecchi and Schrijver discuss PA₃ as a possible transaction marker in a number of administrative contexts. A broader category such as "transaction status / movement / assignment" is more defensible than the specific "received delivery", but still remains a functional hypothesis.

### C. Relational or participant marker

HT 103 permits a separate PA₃ before a probable personal name and quantity. A relational particle or assignment marker is possible. The Semitic `b-` and Linear B `pa-ro` comparisons are not proved, but they make clear that alternatives to a delivery sign must be tested.

### D. More than one use

PA₃ can occur in phonetic-looking compounds, complex logogram labels and exact standalone tokens. It may be polyvalent, or modern transcription layers may segment a compound differently. Both possibilities must remain open.

## 6. Required next tests

1. Audit every AB56 graph in the pinned corpus by sign position, not only by word-layer transliteration.
2. Compare facsimiles for HT 8a, HT 9b, HT 34, HT 93a, HT 103, HT 132 and ARKH 1b; record punctuation/dividers independently.
3. Keep AB03/PA as a separate control.
4. Compare PA₃ and TE in documents containing both, without assigning incoming/outgoing direction in advance.
5. Test whether the five exact-token contexts share a consistent syntactic/administrative position.
6. Revisit the KI-RO semantics of HT 34 only after the PA₃ direction and 30/37 reading have been independently assessed.

## Reproducibility

The repository contains `src/linear_a_lab/pa3_audit.py`, command `linear-a-pa3-audit`, unit tests, and a CI step that verifies the pinned source and asserts the expected counts on Python 3.10–3.12.

Run locally after fetching the pinned source:

```bash
python -m pip install -e ".[test]"
linear-a-pa3-audit --source data/raw/LinearAInscriptions.js --output results/pa3-ab56-full-corpus-scan.json --assert-expected
```

## Sources

- Montecchi, Barbara, "Note d'analisi testuale delle tavolette in lineare A di Haghia Triada," *Annuario della Scuola Archeologica di Atene e delle Missioni Italiane in Oriente* 86 (2010), pp.313–326, especially pp.316–317. [Full-text copy](https://www.academia.edu/426326/Note_danalisi_testuale_delle_tavolette_in_lineare_A_di_Haghia_Triada).
- Schrijver, Peter, "Fractions and food rations in Linear A," *Kadmos* 53 (2014), pp.1–44, §2.2.2 and note 7. [Full-text copy](https://www.academia.edu/38399897/Fractions_and_food_rations_in_Linear_A).
- Schoep, Ilse, *The Administration of Neopalatial Crete* (2002), pp.138–139.
- [Pinned lineara.xyz corpus](https://github.com/mwenge/lineara.xyz/blob/43fe7cf1abc8e6bb1ea3228c3a1bd5938709620a/LinearAInscriptions.js).
- [HT 8a word segmentation](https://linear-a.ai/texts/HT8a/); [HT 8a 3D text](https://linear-a.ai/inscriptions/tpl-ht-8a/).
- [HT 9b](https://lineara.eu/documents/HT-9b/), [HT 34](https://lineara.eu/documents/HT-34/), [HT 93a](https://linear-a.ai/texts/HT93a/), [Ariana HT 93a](https://www.andrewklong.com/ArianaLinearAProject/texts/ht-93a/).
- [HT 103 epigraphic note](https://linear-a.ai/texts/HT103/); [HT 103 source comparison](https://lineara.eu/documents/HT-103/).
- [HT 132](https://lineara.eu/documents/HT-132/); [ARKH 1b](https://linear-a.ai/texts/ARKH1b/).
