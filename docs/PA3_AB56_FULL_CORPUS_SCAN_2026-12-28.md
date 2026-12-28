# Full-corpus PA₃ token scan: standalone versus composite forms

**Audit date:** 28 December 2026  
**Input:** lineara.xyz `LinearAInscriptions.js`, pinned at commit `43fe7cf1abc8e6bb1ea3228c3a1bd5938709620a`; SHA-256 `4da8e1f9693d30880ee505e56541fc189add70605bad88436c44a8e11a57764c`.  
**Scope:** string-level scan of the `transliteratedWords` field in 1,721 corpus records. This is not a new paleographic reading of every AB56 sign.

## Result

The full source has **1,721 document records** and the word-layer scan returns:

| Pattern | Tokens | Document records |
|---|---:|---:|
| Any token containing `PA₃` | 46 | 39 |
| Exact token `PA₃` | **5** | **5** |
| Composite token containing `PA₃` | **41** | **34** |
| Exact token `PA` (AB03 control) | 16 | 16 |

The five exact `PA₃` token records are **HT 9b, HT 34, HT 103, HT 132 and ARKH 1b**. Four are from Haghia Triada; one is from Arkhanes. The 41 other PA₃-containing strings include names, lexical sequences and mixed logogram/sign combinations.

The important result is not that there are only five physical AB56 signs. It is that, in this pinned word-segmented transcription layer, only five token strings are exactly PA₃. Most appearances are grouped inside other forms. It is therefore unsafe to count every AB56 graph or every substring PA₃ as an independent transaction marker.

## The five exact-token cases

| Record | Immediate context in the pinned word layer | Caution |
|---|---|---|
| HT 9b | PA₃ at the start of side b, followed by a divider and WA-JA-PI | Schoep's objection: the sign may be separated from the body of the text by a rule line; connection to the following list is not certain |
| HT 34 | SA+MU+KU 100, then PA₃ 70, then KI-RO 37 in the raw word layer | GORILA reads 30 with erased 7; PA₃ direction is also disputed |
| HT 103 | U-TA₂ / NI 40, then PA₃ before DA-KU-SE-NE and quantities | GORILA permits a possible interpunct after PA₃; SigLA's word list groups `*56-DA-KU-SE-NE`; separation is uncertain |
| HT 132 | *22F 27, then PA₃, divider, *305 1 | Fragmentary record; may be a category/transaction relation, but no direction is known |
| ARKH 1b | PA₃ isolated after a damaged A…JA-RE 3 entry; line 3 lost and later text damaged | GORILA prefers PA₃ over NU, but the context is too fragmentary for semantics |

## Why HT 8a and HT 93a need special treatment

Some earlier discussions cite HT 8a and HT 93a as contexts for a PA₃ transaction sign. The pinned word layer groups the relevant strings differently:

- HT 8a: `PA₃-KA-RA-TI` is one word-layer token spanning a line break. The newer 3D/text view also treats PA₃-KA-RA-TI as a recipient entry after the JE-DI / OLE+KI 10 heading. PA₃ is not a secure isolated transaction marker here.
- HT 93a: the word layer has `PA₃-NI-NA` and `GRA-PA₃`. Other sign-by-sign views separate GRA and PA₃, but they still do not assign PA₃ a secure directional meaning. The first occurrence is part of PA₃-NI-NA; the second is a GRA/PA₃ combination, not an uncontested standalone marker.

The source segmentation is therefore itself a variable to audit. Montecchi's proposed transaction-sign contexts should be preserved as a published interpretation, but they should not be treated as independent, uncontroversial token-level confirmations.

## PA₃ versus PA

PA₃ is conventionally identified with sign AB56; PA is AB03. The pinned corpus produces 5 exact PA₃ tokens and 16 exact PA tokens, and the two classes are kept separate. HT 8a contains both: PA₃ within PA₃-KA-RA-TI and PA as a separate recipient/quantity entry. Merging them on a transliteration-only search would introduce false PA₃ observations.

## Interpretation

The five exact contexts do not define one direction of movement:

- HT 34 is compatible with a transaction balance, but hinges on the disputed 30/37 reading and the proposed incoming-delivery value of PA₃.
- HT 103 may put PA₃ before a personal name and a counted allocation. A separate-proclitic reading has been proposed, with Linear B `pa-ro` and Semitic `b-` comparisons; those readings remain hypotheses, not accepted translations.
- HT 132 places PA₃ between a livestock quantity and another category/ideogram.
- HT 9b and ARKH 1b have insufficient contextual control.

The current best description is **a rare, context-sensitive administrative/relational marker whose exact function is unresolved**. A generic transaction/category role remains possible, but "incoming delivery" is too narrow to adopt, and the HT 34 equation cannot establish it by itself.

## Reproducibility

The repository now contains `src/linear_a_lab/pa3_audit.py`, a CLI command `linear-a-pa3-audit`, unit tests, and a CI step. The parser uses the existing non-executing pinned-source parser and validates the source checksum before scanning. CI asserts the counts above on Python 3.10, 3.11 and 3.12.

Run locally after fetching the pinned source:

```bash
python -m pip install -e ".[test]"
linear-a-pa3-audit --source data/raw/LinearAInscriptions.js --output results/pa3-ab56-full-corpus-scan.json --assert-expected
```

## Sources and controls

- Pinned upstream corpus: [lineara.xyz at commit 43fe7cf](https://github.com/mwenge/lineara.xyz/blob/43fe7cf1abc8e6bb1ea3228c3a1bd5938709620a/LinearAInscriptions.js).
- HT 8a: [object page and transcription](https://linear-a.ai/texts/HT8a/); [3D text segmentation](https://linear-a.ai/inscriptions/tpl-ht-8a/).
- HT 9b: [object-level sign sequence](https://lineara.eu/documents/HT-9b/).
- HT 34: [source comparison](https://lineara.eu/documents/HT-34/).
- HT 93a: [Ariana transcription](https://www.andrewklong.com/ArianaLinearAProject/texts/ht-93a/); [Linear A Lexicon](https://linear-a.ai/texts/HT93a/).
- HT 103: [object page and epigraphic note](https://linear-a.ai/texts/HT103/); [source comparison](https://lineara.eu/documents/HT-103/).
- HT 132: [object-level sign sequence](https://lineara.eu/documents/HT-132/).
- ARKH 1b: [object page and GORILA epigraphic note](https://linear-a.ai/texts/ARKH1b/).
- Montecchi 2010, pp.316–317; Schrijver 2014, §2.2.2 n.7; Schoep 2002, pp.138–139.
