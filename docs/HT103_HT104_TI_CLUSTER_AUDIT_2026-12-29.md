# HT 103–104: DA-KU-SE-NE and the three -TI forms

**Audit date:** 29 December 2026  
**Pinned source:** lineara.xyz `LinearAInscriptions.js`, commit `43fe7cf1abc8e6bb1ea3228c3a1bd5938709620a`; SHA-256 `4da8e1f9693d30880ee505e56541fc189add70605bad88436c44a8e11a57764c`.  
**Method:** literal string scan of the `transliteratedWords` field. Subscript numerals are normalized; a token is counted if its string ends in `-TI`. No proposed glosses or translations are used.

## Corpus-wide result

The 1,721-record source contains **49 token strings ending in -TI**, representing **42 distinct forms** across **40 document records**. HT 104 contains three of these 49 tokens:

- `DA-KU-SE-NE-TI` — 45½
- `I-DU-TI` — 20½
- `PA-DA-SU-TI` — 29

HT 103 contains two exact `DA-KU-SE-NE` tokens and no `-TI` token. The same base string therefore appears twice without `-TI` on HT 103 and once with `-TI` on HT 104. The other two HT 104 forms also end in `-TI`, making a shared suffix/classifier hypothesis worth testing. HT 104's three examples are, however, one tablet by one scribe, not three independent attestations.

The full occurrence-level output is in [the machine-readable scan](../results/ti-final-token-scan-2026-12-29.json).

## Why HT 104 matters

The sign-level transcription records the same final sign AB37 (`ti`) after all three preceding groups. The tablet's arithmetic is independently secure at the level of written quantities: 45½ + 20½ + 29 = 95, matching `KU-RO 95`. The forms precede separate quantities in a list, and the repeated `-TI` is not a one-off attached to DA-KU-SE-NE.

This yields three competing analyses:

1. **Suffix or name-extension:** `DA-KU-SE-NE-TI`, `I-DU-TI`, and `PA-RO-SU-TI` may be names with a shared final element. The recurrence of `DA-KU-SE-NE` without `-TI` on HT 103 is a useful base/extended pair.
2. **Classifier or administrative marker:** `-TI` may mark a class of entities, accounting role, status, or type of allocation. The three parallel list entries support testing this possibility.
3. **Ideogram or logographic sign:** GORILA I, pp. 170–171, allows an ideographic interpretation of TI. If so, the word-layer segmentation into three compounds may not represent suffixation at all. The commodity or category represented by TI is not identified.

No one of these readings is established by the current data. The source word layer treats each sequence as one token, but tokenization is not a proof of morphology.

## Paleographic and editorial cautions

The first HT 104 form is securely transcribed `DA-KU-SE-NE-TI` in the current sign-level view. The third is disputed: GORILA prints `PA-DA-SU-TI` with every sign dotted and does not exclude `PA-RO`; Schoep (2002, p.47) reads `PA-RO-SU-TI`. The Ariana Project preserves the source division but records no reading for the form. Thus the safe observation is three sign sequences ending in AB37, not three securely understood lexical stems.

The HT 104 commentary on linear-a.ai proposes Hurrian-style `Takušenni` for `DA-KU-SE-NE` and several Semitic name readings for the other forms. Those are candidate interpretations, not independent evidence for either a Hurrian or Semitic language. The present audit deliberately does not adopt them.

## A Hurrian -tti analysis of all three HT104 endings

Van Soesbergen's revised 2022 proposal reads the three final TI signs as Hurrian -tti, a proposed onomastic allomorph of the standard 1sg enclitic -tta in one-word sentence-names. His parses are DA-KU-SE-NE-TI `{dag=u-šen(a)=ne-tti}`, I-DU-TI `{id=u=tti}`, and PA-DA-SU-TI `{pand=aš=u=tti}`. This is a unified local explanation for the repeated final sign and is compatible with SigLA's current classification of the three AB37 signs as syllabograms.

The proposal is not established. Wegner and Bomhard's standard Hurrian paradigm lists -tta/-t, while Van Soesbergen's -tti relies on personal-name variants such as Ullutti and Akitti/Akitte. The third HT104 form is disputed (PA-DA-SU-TI / PA-RO-SU-TI); the proposed Hurrian root for the third item depends on PA-DA. AB09=SE must be justified as Hurrian /š/ independently. In addition, the cuneiform spelling A-ki-it-ti uses doubled -tt-, whereas Linear A records one CV sign TI; the orthographic treatment of gemination requires a separate control.

Van Soesbergen also proposes that the first damaged HT103 DA-KU-SE-NE may have included TI across the line break. The pinned word layer has no such token, so the proposed restoration must remain separate from the two literal DA-KU-SE-NE tokens. His model therefore potentially treats the damaged first form as DA-KU-SE-NE-TI and the later occurrence as a distinct bare name, rather than as a simple base/extended pair.

A rival Greek proposal by Mosenkis (2018) reads the three HT104 entries as Greek participial forms in -οντι, within a carpet-working interpretation of the heading. It also treats the final element as recurring inflection but requires non-standard sign correspondences; it deserves a fixed-rule test, not uncritical acceptance. See [full Hurrian -tti and Greek rival audit](HT104_HURRIAN_TTI_MODEL_AUDIT_2026-12-29.md) and [H-016](HYPOTHESES.md#h-016--ht104-final--ti-may-encode-hurrian-1sg-enclitic--tti-in-one-word-names).

## What the wider distribution says

Across the full token-string scan, repeated final forms include `TA-NA-TI` (four records), and `I-TI`, `TA-TI`, `NU-TI`, and `RE-TI` (two each). The other forms are mostly singletons. This is compatible with a productive ending, but also with a recurring independent sign, a small number of formulaic names, or inherited word segmentation. The scan does not test whether the preceding material forms a stable stem, nor does it compare the sign's physical spacing and divider marks.

The earlier morphology audit's fixed-margin test found -TI enriched before correction but not significant after Holm correction in any tested scope. It also noted that removing HT 104 weakens the tablet-only signal. This new descriptive scan does not replace that statistical result; it explains why HT 104 must be treated as a single dependent cluster in future models.

## Next falsifiable tests

1. Compare the physical spacing and word dividers before AB37 on all three HT 104 entries.
2. Determine whether AB37 occurs independently as an ideogram in comparable accounting lists and whether its quantity/category role can be identified.
3. Test whether other same-tablet clusters of final -TI forms occur in the corpus; model tablet and scribe as dependence units.
4. Compare HT 103's bare `DA-KU-SE-NE` with HT 104's extended form without assuming either is a personal name.
5. Re-run the -TI morphology test with HT 104 excluded, then with HT 104 treated as one cluster rather than three independent tokens.
6. Keep the uncertain `PA-DA-SU-TI / PA-RO-SU-TI` reading as a sensitivity analysis, not a fixed lexical form.

## Sources

- [HT 103, lineara.eu: sign sequence, word layer, and quantities](https://lineara.eu/documents/HT-103/).
- [HT 104, linear-a.ai: text, sign-by-sign sequence, quantities, and epigraphic note](https://linear-a.ai/texts/HT104/).
- [HT 104, Ariana Project: facsimile and word divisions](https://www.andrewklong.com/ArianaLinearAProject/texts/ht-104/).
- Godart, Louis & Jean-Pierre Olivier. 1976. *Recueil des inscriptions en linéaire A*, vol. I, pp. 170–171.
- Schoep, Ilse. 2002. *The Administration of Neopalatial Crete*, p. 47.

## Reproducibility

```bash
python -m pip install -e ".[test]"
linear-a-ti-scan --source data/raw/LinearAInscriptions.js --output results/ti-final-token-scan.json --assert-expected
pytest
```

The script counts string endings only. It does not assert that `-TI` is a suffix, classifier, or ideogram.
