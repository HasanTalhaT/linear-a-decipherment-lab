# Onomastic case study: TA-NA-TE, TA-NA-TI and TA-NA-TO

**Audit date:** 28 December 2026  
**Target:** ZA 10a, HT 7a, HT 10b, HT 49a, HT 98a and the Linear B name TA-NA-TO.

## 1. The observations

The transliteration records show a small family of related-looking forms:

| Form | Record | Context | Epigraphic caution |
|---|---|---|---|
| TA-NA-TE | ZA 10a | LM IB tablet; Zakros; ZA Scribe 4; roster with numerals | Form is clearly recorded; no generally accepted translation |
| A-TA-NA-TE | ZA 10a | Same roster, separate entry | Hapax in this item; do not automatically segment A- as a prefix |
| TA-NA-TI | HT 7a | LM IB tablet; Haghia Triada; HT Scribe 11; list headed QE-TI · VIR+[?] | Plasma reading is Candidate |
| TA-NA-TI | HT 10b | LM IB tablet; Haghia Triada; allocation list | Face written over an erasure; Plasma reading is Candidate |
| TA-NA-TI | HT 49a | LM IB tablet; Haghia Triada; allocation list | GORILA I 93 note prints first sign as underdotted TẠ; not a fully secure form |
| TA-NA-TI | HT 98a | LM IB tablet; Haghia Triada; allocation list | Top of list is lost; word itself is presented without an underdot in the current transcription |

The records and their word divisions are visible in the [Ariana Project's ZA 10a page](https://www.andrewklong.com/ArianaLinearAProject/texts/za-10a/), and in the Linear A Lexicon entries for [HT 7a](https://linear-a.ai/texts/HT7a/), [HT 10b](https://linear-a.ai/texts/HT10b/), [HT 49a](https://linear-a.ai/texts/HT49a/) and [HT 98a](https://linear-a.ai/texts/HT98a/). The latter project is associated with the Semitic proposal; its readings are hypotheses, not independent decipherment.

## 2. The Linear B parallel predates the current Semitic proposal

Brent Davis's 2010 introduction to Aegean pre-alphabetic scripts (pp. 53–54) explicitly compares Linear A ZA 10a `ta-na-te` with a Linear B personal name `ta-na-to`, alongside `da-i-pi-ta` and `pa-ja-re` parallels. Davis uses these as examples of shared or phonetically close sign values and possible personal-name continuity, while warning that the Linear A values may differ from their later Linear B counterparts.

This is important because it offers a non-Semantic starting point: TA-NA-TE may be an Aegean proper name with a later Linear B counterpart. It does not tell us what the name means, nor prove that it is a goddess. Davis also explicitly states that no successful Linear A decipherment or language affiliation had then been demonstrated.

## 3. The Semitic/Tinitic reading

The December 2026 *Ya Diktu* preprint proposes:
- TA-NA-TE = Tanāt, identified with the Punic/Phoenician deity TNT;
- TA-NA-TI = Tanāti, a related spelling/form;
- proposed root √t-n-n, connected in the author's analysis with a Semitic lexeme.

Kaphtor's own word entries label these readings **Candidate**. The label matters. The transliteration is observable; the vocalization Tanāt/Tanāti and the semantic identification with TNT are interpretive additions.

The HT contexts are at least compatible with personal names or recipients in administrative lists. HT 7a is introduced as a list of men, while HT 10b and HT 98a are allocation lists. That does not exclude a deity-name used as a recipient or a cultic personal name, but it does mean that "theonym" is not a direct observation.

## 4. The later history of Punic TNT is not simple

The name TNT is attested in a seventh–sixth-century BCE Sarepta inscription according to Jo Ann Hackett's 2022 study. Hackett surveys competing identifications and etymologies, including ʿAnat, ʿAshtart, ʿAsherah and a possible Libyan/Numidian adaptation. Her discussion makes clear that the name's origin is disputed.

The Louvre's current epigraphic study of Punic stelae records spellings TYNT and TNYT and Greek transcriptions ΘΙΝΙΘ / ΘΕΝΕΙΘ, concluding that the ancient pronunciation was probably closer to Tinnit. It also states that the meaning/origin of the divine name has generated multiple hypotheses and no consensus. A De Gruyter chapter surveying the issue notes that the precise first vowel of Phoenician TNT cannot be reconstructed securely from the available attestations and discusses Tanit/Tannit/Tinit alternatives.

This evidence does not disprove an earlier Aegean form. It does show that simply equating Linear A TA-NA-TE with later Punic TNT requires a chronological and phonological bridge, rather than a surface resemblance alone.

## 5. Correcting the HT 49a count

The current Kaphtor `translations.json` snapshot represents HT 49a's `linear_a` item as `TA-NA-TI`, without any underdot. However, the HT 49a page's epigraphic note, citing GORILA I 93, gives the relevant text as ` ]TẠ-NA-TI 1[ `, with an underdot under the initial TA.

Therefore:
- raw machine-readable subset count: four TA-NA-TI tokens in HT 7a, HT 10b, HT 49a and HT 98a;
- epigraphically adjusted secure count: three unmarked forms (HT 7a, HT 10b, HT 98a), with HT 49a retained separately as uncertain;
- automated filter count must be labelled a filter over the supplied transcription field, not a complete diplomatic reading audit.

This does not alter the raw transliteration-export frequency table. It changes the evidential status of one occurrence and demonstrates why paleographic review must be separate from text-string analysis.

## 6. Current assessment

There are two different questions here:

1. **Is there an Aegean onomastic relationship among TA-NA-TE, TA-NA-TI and Linear B TA-NA-TO?** Plausible and deserving of a focused dossier. It is supported by the recurring Aegean forms and Davis's published comparison, but not yet a decipherment.
2. **Do these forms name the later Punic goddess TNT/Tanit/Tinnit?** Candidate proposal only. The Punic name's etymology and original vocalization are debated; its securely attested first-millennium forms do not automatically establish the same theonym in LM IB Crete.

A productive -TE/-TI suffix is not demonstrated. The current evidence is more economically treated as an onomastic/lexical problem first. We should avoid using the same five forms both to invent the Tanit reading and then to claim that the reading independently proves Semitic.

## 7. Required next tests

- Compare the sign shapes in the SigLA facsimiles, especially TE versus TI and the underdotted TA of HT 49a.
- Compare ZA Scribe 4's ZA 10a with HT Scribe 11's HT 7a and with unassigned HT tablets.
- Check the complete Linear B TA-NA-TO attestations and the record context in the Mycenaean name databases.
- Determine whether all forms occupy a comparable list-entry/recipient slot.
- Model the competing Aegean name, Semitic theonym, contact-name and accidental-resemblance explanations with pre-registered phonological rules.

## Sources

- Brent Davis, “Introduction to the Aegean Pre-Alphabetic Scripts,” *KUBABA* 1 (2010), pp. 53–54: https://projectos.fcsh.unl.pt/kubaba/Davis_2010__Introduction_to_Aegean_pre-Alphabetic_Scripts.pdf
- Andrew K. Long, Ariana Linear A Project, ZA 10a, transcription-only data: https://www.andrewklong.com/ArianaLinearAProject/texts/za-10a/
- Linear A Lexicon: HT 7a, HT 10b, HT 49a, HT 98a (candidate interpretations; epigraphic notes cite GORILA I).
- Jo Ann Hackett, “The Carthaginian Deity Tinit,” in *Biblical and Ancient Near Eastern Studies in Honor of P. Kyle McCarter Jr.* (SBL Press, 2022), pp. 347–355: https://repositorio.uca.edu.ar/bitstream/123456789/14120/1/biblical-ancient-near-eastern.pdf
- Stevens Bernardin and François Bron, “Les destinataires: la déesse Tanit et le dieu Baʿal Ḥammon,” Louvre, *Les stèles puniques de Carthage*: https://livres.louvre.fr/steles-puniques-carthage/essai/4/index.html
- “The name of the Isle of Thanet,” in *Germania Semitica* (De Gruyter, 2013), discussion of Tnt vocalization and etymologies: https://doi.org/10.1515/9783110301090.391


## 8. A-TA-NA-TE and the Linear B phrase A-TA-NA-PO-TI-NI-JA

ZA 10a contains a second form, A-TA-NA-TE, beside TA-NA-TE. The Semitic proposal reads A-TA-NA-TE as a theonym or divine epithet and connects it with a root √y-t-n. This is a candidate reading, not a secure gloss.

A relevant Aegean comparison exists in Linear B: `a-ta-na-po-ti-ni-ja`, attested at Knossos. Gulizio, Pluta and Palaima (2001, pp. 453–461) discuss the phrase in a cult/administrative context. They accept `po-ti-ni-ja` as "mistress/queen", but argue that `a-ta-na` is most likely a genitive place name referring to Athens. Their preferred interpretation is therefore "Mistress of Athens", not necessarily "the goddess Athena". They discuss a dative reading connected directly to Athena as an alternative, but prefer the toponymic explanation because the other modifiers before `potnia` in the tablet are place names or cult aspects.

This does not establish that Linear A `A-TA-NA-TE` is related to `a-ta-na-po-ti-ni-ja`. It does establish that the Aegean sequence `a-ta-na` has an independent toponymic/cult-title comparator. It therefore weakens any argument that the Linear A form must be explained through the Semitic root √y-t-n. The two scripts are not interchangeable, and a shared sequence is not a sound correspondence until the sign values and historical relationship are independently demonstrated.

The next test is contextual rather than lexical: compare the ZA 10a pair `TA-NA-TE` / `A-TA-NA-TE` as separate roster entries with the structure of Linear B titles and place-name modifiers. Do not assume that the initial A- is a productive Semitic prefix or a detachable Aegean preposition without further evidence.

## 9. What the onomastic dossier can and cannot establish

- `TA-NA-TE` has a published Linear B personal-name parallel `TA-NA-TO` (Davis 2010). This supports investigating an Aegean name-family, not a translation.
- `A-TA-NA-TE` has a possible Aegean comparison with Linear B `a-ta-na-po-ti-ni-ja`, where `a-ta-na` is argued to be a toponym meaning Athens. This is a structural/contextual parallel, not a proven cognate.
- `TA-NA-TI` appears in the HT records as an allocation/list entry; the HT 49a first sign is underdotted in the GORILA note. These contexts may fit personal names or recipients; they do not automatically imply a goddess.
- The identification with later Punic TNT/Tanit/Tinnit is possible but unverified. The chronology, sound correspondences and etymology must be independently demonstrated.
- None of these names establishes that the entire Linear A language is Semitic. A proper name can be borrowed or shared across a multilingual contact area.

The conservative baseline is therefore: **Aegean onomastic relationship worth testing; individual meanings and language affiliation unresolved.**
