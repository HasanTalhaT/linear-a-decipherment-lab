# External hypothesis audit: the Semitic/Tinitic proposal

**Audit date:** 28 December 2026  
**Target:** Tom di Mino, *Ya Diktu: Grammar of the Minoan Peak Sanctuary Libation Formula*  
**Current version:** December 2026 preprint, DOI [10.5281/zenodo.24841119](https://doi.org/10.5281/zenodo.24841119)  
**Status of this audit:** documentary and methodological review. The current A-M software suite has not yet been independently rerun from source in this repository.

## Executive assessment

Di Mino's proposal is now a serious, testable hypothesis supported by a public corpus, a proposed lexicon, a grammar and a thirteen-test language-identification suite. Its strongest evidence is the reported alignment of a small set of semantically anchored Linear A forms with Semitic lexical material. The public suite includes null models and a Linear B calibration, which are real methodological improvements over unconstrained resemblance.

This is not yet a demonstrated decipherment. The author's own report marks several morphology and formula tests as exploratory or inconclusive; two general sign-pattern tests fail permutation significance; and the strongest language-identification tests reuse overlapping semantic anchors. The evidence does not yet establish a productive grammar or the specific Central Semitic/Tinitic branch assignment.

## 1. What the current version claims

The December 2026 preprint identifies the proposed language as Tinitic, an independent Central Semitic branch. It offers a full interpretation of the Iouktas libation formula and a large lexicon. The project landing page reports 1,719 corpus records, 804 lexicon entries, 591 translations and 43 proposed sign values. These are the project's own counts and proposals, not independently accepted corpus or decipherment facts.

The paper proposes, among other things:
- `A-TA-I-*301-WA-JA` as a first-person verbal form from Semitic √n-w-y, with `*301` = /na/.
- `JA-SA-SA-RA-ME` as a Semitic expression involving √y-š-r, gemination and an accusative-like ending.
- `U-NA-KA-NA-SI` as a phrase involving the root k-n-s, "gather".
- `I-PI-NA-MA` as a prepositional/construct-state expression.

Each is a proposed reading. The transliteration records written signs; it does not itself establish the phonetic values or meanings.

## 2. The A-M test suite: separate signal from independent confirmation

The latest public suite reports thirteen tests, A through M. The most important distinction is not the number of tests but whether their data and assumptions are independent.

| Test | Topic | Reported result | Audit reading |
|---|---|---|---|
| A | Word-shape distribution | Semitic ranks first; permutation test not significant | Does not independently discriminate Semitic |
| B | Kober trios | Semitic ranks first; permutation test not significant | Does not independently discriminate Semitic |
| C | Liturgy cohesion | Exploratory/inconclusive | Formula pattern does not establish language |
| D | Pre-linguistic semantic anchors | Strong Semitic signal; small anchor set | Promising, but small and selected; needs blind replication |
| E | Verbal edge frames | Exploratory/inconclusive | No secure verbal paradigm yet |
| F | Ligature acrophony | Auxiliary significant result on a small sample | Needs independent paleographic replication |
| G | Formula variants | Formula-pair fit reported; no rival-language scoring | Cannot identify a language family |
| H | Onomastics | Weak under frequency-safe null | Not robust branch evidence |
| I | Bound-affix morphology | Exploratory/inconclusive | Grammar not yet established |
| J | Dictionary audit | Semitic/Akkadian signal reported | Useful audit, but overlaps anchor material and depends on dictionary/concept design |
| K | Fraction audit and blind accounting | Semitic signal reported | Mathematical/accounting checks are useful; language-identification phase overlaps D/J anchors |
| L | Backward-projection stress test | Internal stress-test | Useful safeguard, not external proof |
| M | QAP/auxiliary analysis | Conditional and overlapping; QAP exploratory | Must not be counted as independent confirmation |

D, J and K are not three independent replications simply because they use different procedures: the suite README itself calls them nested/alternative audits over overlapping pre-linguistic anchors. Test K does contain a genuinely language-free accounting stage: it independently ranks KU-RO as the best candidate for "total" from arithmetic sums. Its later language-identification stage, however, scores KU-RO/KI-RO against dictionaries and therefore overlaps the semantic-anchor evidence used in D and J. That distinction matters: the accounting result can support the contextual gloss "total" without independently proving a Semitic language.

Test J is the strongest dictionary-side signal in the current suite. It uses fixed concept extraction from open dictionaries and reports Akkadian as the sole single-language arm passing both nulls across the hardened tiers. But its own report records hardening decisions around the concept DEFICIT and the VESSEL category. That is a strength in transparency, not a reason to ignore researcher degrees of freedom: readers need to see how the result changes under each reasonable concept definition. The optional Bronze Age Semitic comparison arm is heavily Akkadian-weighted, so it cannot by itself demonstrate a specifically Central Semitic branch. Test I's own README reports a 97.3% Akkadian-weighted Semitic arm and low power for the morphology analysis.

A and B do not pass their permutation tests. C, E and I are explicitly inconclusive. G lacks rival-language scoring, and M is conditional/overlapping; the whole-corpus QAP result is not significant in the published table. The suite is therefore mixed, not a thirteen-to-zero vote.

The positive result remains worth investigating. In particular, the use of agreed Linear B sign values, null models, held-out checks and calibration is a methodological strength. But an internal calibration that can classify Linear B as Greek does not, by itself, prove that the same model has uniquely identified the language of Linear A. The December suite is an author-maintained analysis with public code, not yet an independent end-to-end replication by a separate research team.

## 3. The earlier independent audit: useful, but version-limited

Kris Bennett's public project, [A fair test of "Ya Diktu"](https://github.com/kbennett2000/linear-a-check/blob/main/reports/SUMMARY.md), is a reproducible September 2026 audit of the **August 2026 preprint**, not the December 2026 revision. Its own stated scope is spelling/root matching. It explicitly does not judge contextual meaning and does not claim to decide whether Linear A is Semitic.

The audit confirmed much of the earlier paper's corpus accounting and found that most listed readings were present in the cited inscriptions. It reconstructed 66 spelling rules, 19 of which were used without being stated explicitly, and reproduced 86 of 89 readings with the reconstructed rules.

It also identified a high degree of matching flexibility. In the earlier version's test, 26 of 27 candidate values for `*301` fit 19 of the same 20 tested words; `/na/` ranked fifth by the audit's metric. Importantly, the audit's controls also ranked a known sign value poorly, so the result weakens the claim that /na/ is uniquely selected but does not disprove /na/.

The audit's circularity check is particularly important. Of 31 earlier readings that survived under explicitly stated rules, 11 depended on a rule introduced only in the passage where that very word was interpreted. None of those 11 survived when the word-specific rule was disabled. The three k-n-s readings and the earlier `*301 = /na/` assignment were among them. A rule and the reading it enables cannot be counted as two independent pieces of evidence.

These findings must not be transferred automatically to the December revision. They are a checklist of problems that the new version needs to address explicitly.

## 4. A301 and the proposed /na/ value

The December paper says that /na/ was selected after searching Semitic roots with W and Y as second and third radicals, then choosing the value that fitted the proposed verbal form and the wider A301 distribution. This is a hypothesis-driven assignment. It is not an independently established sound value.

Our separate 716-record annotated subset audit found 271 `*301` tokens: 239 standalone and 32 embedded. 234 of the 239 standalone tokens were on nodules; no embedded example in this subset occurred on a nodule. This supports a support-conditioned or polyvalent-role hypothesis. It does not demonstrate that embedded `*301` is /na/, or that standalone `*301` means "dwelling" or "temple".

A proper next test must inspect sign-position data, physical support, face, layout, damage, palaeographic certainty and facsimiles independently of the proposed meaning.

## 5. What would establish a decipherment?

A convincing case needs more than plausible lexical matches. It should demonstrate that a fixed system of sound correspondences and morphology predicts unseen material.

The next decisive experiments are:

1. **Freeze the target.** Version the December transcription corpus, word divisions, restorations, sign table and every sound/morphology rule.
2. **Pre-register predictions.** Select held-out inscriptions by site and genre. Publish predicted readings before checking their glosses or proposed translations.
3. **Use blind anchors.** Have epigraphists independently select semantic anchors without being told which language family is being tested.
4. **Construct close nulls.** Preserve sign frequency, word length, bigrams and trigrams, genre, site, support and scribal distribution. Compare true corpus forms against these matched synthetic controls.
5. **Test grammar productively.** Show recurring paradigms, agreement, argument structure, function words and syntax on independent administrative texts, not only on repeated ritual formulae.
6. **Separate Semitic branches.** Test Akkadian, Amorite, Ugaritic, Hebrew, Aramaic and other branches separately. An Akkadian-heavy dictionary signal cannot by itself establish Central Semitic classification.
7. **Replicate the software.** Independently rerun A-M, inspect every input and exclusion, count overlapping observations, and apply appropriate multiple-testing and dependence corrections.
8. **Audit the script.** Test all proposed Linear A values against complete sign distributions and competing readings; preserve uncertain signs and editorial restorations.

## 6. Provisional conclusion

The Semitic/Tinitic proposal should not be dismissed. Its open data, explicit software and newer null-model tests make it a serious hypothesis worth replicating. Equally, it should not be described as a solved decipherment. The reported language signal is promising but concentrated in overlapping semantic anchors; the productive grammar and Central Semitic subgroup assignment remain underdetermined.

**Working classification in this lab:** serious external hypothesis; Semitic identification provisional; Central Semitic/Tinitic classification unverified; Linear A decipherment not established.

## Sources

- Tom di Mino, [Ya Diktu landing page and December 2026 preprint](https://www.minoanmystery.org/linear-a), DOI [10.5281/zenodo.24841119](https://doi.org/10.5281/zenodo.24841119).
- Plasma AI / Kaphtor, [A-M language-identification suite](https://github.com/plasma-ai/kaphtor/tree/main/models/language-id-kernel).
- Kris Bennett, [A fair test of "Ya Diktu": report and reproducible cycles](https://github.com/kbennett2000/linear-a-check/blob/main/reports/SUMMARY.md).
- [Kaphtor source repository](https://github.com/plasma-ai/kaphtor).
