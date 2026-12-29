# AB37 (TI): syllabogram, logogram, or context-sensitive sign?

**Audit date:** 29 December 2026  
**Scope:** published sign-register counts and visible SigLA-traced contexts exposed by lineara.eu. This is a source-layer comparison, not a new raw-corpus extraction or a full autopsy of every object.

## 1. Why this audit follows HT104

HT104 ends three consecutive list entries with AB37, conventionally read *ti*. The three occurrences form one tablet/hand cluster. A logographic reading has been explicitly allowed by GORILA I, pp. 170–171, while other modern sign registers classify AB37 as a syllabogram. The question is therefore not whether AB37 exists at the ends of the three HT104 groups, but whether its wider distribution supports a single function.

## 2. Sign-register counts (keep the layers separate)

The current lineara.eu AB37 page, opened 29 December 2026, reports:

- 90 of 1,806 documents with any sign contain AB37.
- Word-list layer: 103 occurrences in 80 of 692 documents with a word list.
- Sign-by-sign layer: 108 occurrences in 86 of 1,709 documents with a sign-by-sign text.
- SigLA tracings: 81 occurrences in 61 of 788 traced documents.

These are three different editorial layers with different coverage. They must not be added together or treated as one denominator. The page labels AB37 a **syllabogram**, but also warns that proposed values have not been checked against the objects. The counts establish broad distribution, not phonetic value or function.

## 3. Contexts that complicate a simple “TI always follows a term” rule

The displayed SigLA contexts include:

- **HT104, lines 2–4:** the three disputed list entries, each ending in AB37 before a quantity.
- **MA1c, line 1:** the word-list entry is simply “ti”, with no preceding written term in that entry.
- **ZA12b, line 3:** “ti 13 ru 26”; AB37 occurs at the beginning of the displayed line before the quantity 13.
- **HT27a, line 1:** “ti ni/FIC ta | A307 | VIR 90”; the displayed sequence begins with AB37.
- **HT119, line 3:** “ku AB56 na tu 7 ti 7”; AB37 follows a preceding quantity in the displayed sequence.
- **HT26a, line 2:** “ta ti 21 mi ki”; AB37 is internal to the displayed sequence and precedes 21.

These are not all equivalent contexts. Some may be line-initial because the preceding material is absent, on another line, or editorially divided. MA1c is especially important because the token is isolated, but an isolated sign can still be a logogram whose referent is supplied by context. Thus these examples do **not** falsify every logographic model. They do falsify any unqualified claim that all observed AB37 instances visibly follow an overt written lexical term.

## 4. Competing models

1. **Syllabogram /ti/:** the conventional sign-list classification. This predicts AB37 inside recurring sign groups and phonotactically plausible positions. It does not by itself explain isolated administrative uses.
2. **Logogram TI:** Patria proposes a logographic reading “paid” and argues that TI follows the term to which it refers; she uses HT117a, KN1 and MA1 as comparisons. This is a published hypothesis, not an established reading. At HT117a, however, the conventional word layer gives KO-SA-I-TI and DA-NE-KU-TI as sign groups. Patria's analysis separates TI from both groups and, for DA-NE-KU-TI, assigns AB24 the non-conventional value *jo* rather than the conventional *ne*. The proposed logogram position therefore depends on a disputed re-segmentation and sign-value change; it is not an independent observation supplied by the tablet. The neutral Ariana transcription preserves the conventional groups. MA1c’s isolated “ti” is compatible with an elliptical/status-logogram analysis, but that interpretation needs independent contextual confirmation.
3. **Context-sensitive polyvalence:** simple Linear A signs may behave syllabically or logographically depending on context. Salgarella’s typological account explicitly allows simple signs to have both behaviours. This is a viable general model, but it must be demonstrated for AB37 specifically rather than used as a universal escape clause.
4. **Editorial segmentation effect:** some apparent word-final or standalone occurrences may reflect the word layer’s segmentation rather than physical spacing or an ancient word boundary. The sign-level facsimiles and dividers must decide this.

## 5. What can and cannot be concluded

The wider distribution makes it unsafe to infer from HT104 alone that AB37 is a productive suffix. Conversely, the existence of standalone “ti” and line-initial contexts does not prove that AB37 is a logogram. The conventional *ti* value is a transcriptional convention, not an independently demonstrated phonetic value in every context.

Salgarella’s account of Linear A as a logo-syllabary is relevant: simple signs tend to behave syllabically but can also function logographically according to context. This supplies a typological possibility, not a specific decipherment of AB37.

**Current assessment:** AB37’s function remains unresolved; a context-sensitive model deserves explicit testing. No “paid” gloss, suffix function, or phonetic value is accepted by this audit.

## 6. Falsifiable next tests

1. Export every AB37 occurrence from SigLA with object, face, line, sign position, neighbouring signs, divider/word-boundary evidence, damage and scribe.
2. Separate occurrences embedded in multi-sign strings from isolated AB37 entries and from AB37 adjacent to numerals or commodity signs.
3. Compare sign spacing and divider marks in HT104, HT117a, MA1c, KN1a/b, ZA12b and HT119 directly against photographs/facsimiles.
4. Test Patria’s “paid” proposal on held-out administrative records: predict where AB37 should occur and what independent accounting relation should accompany it before inspecting the results.
5. Test the syllabogram model on recurring internal sequences and possible alternations, without using the conventional *ti* label as proof.
6. Keep HT104 as one tablet/hand cluster in all statistical tests.

## Sources

- lineara.eu, [AB37 sign dossier](https://lineara.eu/signs/AB37/), accessed 29 December 2026. It distinguishes word-list, sign-by-sign and SigLA layers and displays the contexts listed above.
- Salgarella, Ester. 2023. *Linear A*, Cambridge repository version, section “The Linear A sign repertory”. Describes Linear A as a logo-syllabary and notes that simple signs tend to be syllabic but can also behave logographically according to context.
- Patria, Enrica. *Reading Linear A before translating it*, pp. 2, 12; *Linear A between sound and meaning*, p. 6. Her AB37/TI logogram and “paid” proposal is recorded as a competing hypothesis, not adopted.
- Godart, Louis & Jean-Pierre Olivier. 1976. *Recueil des inscriptions en linéaire A*, vol. I, pp. 170–171, for the HT104 discussion of an ideographic TI.
- [HT104 lineara.eu dossier](https://www.lineara.eu/documents/HT-104/); [HT117a Patria dossier](https://patriapugliese.com/en/tablets/ht117a).


## Follow-up: instance-level role control

A selected check of ten records using the per-instance `signs[].role` field in lineara.eu's SigLA-derived JSON finds both syllabogram and logogram classifications for AB37. The selected set has 12 syllabogram positions and two logogram positions; these are diagnostic cases, not corpus prevalence. Syllabic contexts include HT61 MI-TI, HT63 KA-TI, HT7a QE-TI and TA-NA-TI, HT84 NU-TI, KN1a JA-KU-TI, HT Zd155 TI-TI, and all three HT104 examples. Logographic contexts include HT119 TI 7 and ZA12b TI 13. MA1c shows that an isolated TI without a numeral can still be classified by SigLA as a syllabogram.

SigLA's own methodological paper says that simple signs may behave syllabically or logographically according to context; it also states that per-instance function assignments can be uncertain and revised. Accordingly, this audit records the database's classifications rather than treating them as final independent readings. See [the full selected instance-role audit](AB37_SYLLABIC_LOGOGRAPHIC_SPLIT_2026-12-29.md) and [machine-readable matrix](../results/ab37-instance-role-matrix-2026-12-29.json).
