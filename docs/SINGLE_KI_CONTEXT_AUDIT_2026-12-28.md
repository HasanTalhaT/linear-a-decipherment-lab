# Single-sign KI context audit

**Date:** 28 December 2026  
**Source:** pinned Linear A Explorer `LinearAInscriptions.js`, commit `43fe7cf1abc8e6bb1ea3228c3a1bd5938709620a`.  
**Status:** sign-role audit, not a lexical decipherment.

## 1. What the full source contains

The pinned corpus has 19 occurrences of the standalone transliteration label `KI` in 15 document records:

| Context | Occurrences |
|---|---:|
| KI followed immediately by a quantity | 9 |
| KI followed by an intervening sign, then a quantity | 1 |
| KI with no quantity in the same parsed row | 9 |
| **Total** | **19** |

All 10 numeric contexts are on tablets. Eight are at Haghia Triada, one at Tylissos and one at Khania. The nine non-numeric occurrences include two clay vessels, as well as tablets and other objects. None of the records with a standalone KI in this audit also contains a full written `KI-RO` token.

The numeric contexts are:

| Record | Written sequence | Context |
|---|---|---|
| HT 49a | `KI 1` twice | Short roster/allocation sequence; one numeral has a terminal break marker and several entries are damaged |
| HT 97a | `KI 3` | Roster after `JU 15`, before `ZU 5` |
| HT 100 | `KI 2` | Administrative list near `KU-RO 97`, with VIR+KA, TI+A, *305 and other categories |
| HT 118 | `KI 10`, `KI 4`, `KI 1`, final `KI 15` | Pig account; three recipient-specific values sum exactly to the final KI value |
| TY 3a | `KI 5` | Appears among OLE/olive-oil entries |
| KH 7a | `KI *334 4` | An intervening sign occurs between KI and the amount |

The machine-readable file preserves all 19 records, sites, support types, scribal labels, and local line sequences.

## 2. HT 118 is the strongest context-specific abbreviation case

HT 118's full sequence is:

- MA-DI 15
- KI 10
- QA-QA-RU 6
- KI 4
- A-RI-SU 4
- KI 1
- RI-RU-MA 10
- KU-RO 30
- KI 15

The three KI amounts after the first three recipients add exactly to the final KI amount:

[
10+4+1=15.
]

The number of pigs assigned to the four named recipients is 15 + 6 + 4 + 10 = 35, whereas the written `KU-RO` total is 30. This has been interpreted as an account in which the first total is wrong by five but the deficit/missing-pig column is correctly totalled at 15.

The PAITO Project summarizes Montecchi (2008; volume dated 2008, printed 2010, pp. 313–326) as arguing that AB67/KI is certainly an abbreviation of `KI-RO` in HT 118. The Ariana Project also records the proposal that KI abbreviates KI-RO in HT 118, citing Raison & Pope (1978, pp. 147–148). This is a persuasive **context-specific sign-role hypothesis** because it is supported by the internal arithmetic and an explicit prior epigraphic interpretation.

It does not imply that every written `KI` elsewhere expands to `KI-RO`.

## 3. The same expansion does not generalise automatically

Montecchi's discussion is summarized by the PAITO Project as treating KI in HT 49a, HT 97a and HT 100 differently, plausibly as a label for a group/category of people rather than an abbreviation of `KI-RO` in every occurrence. The written contexts support keeping this as an alternative:

- HT 97a and HT 100 contain roster/category-style entries.
- HT 49a has uncertain and partly damaged entries.
- TY 3a's KI 5 occurs among olive/oil labels and could have a commodity-related function.
- KH 7a places another sign between KI and 4.
- Nine further single-KI occurrences have no number in the same parsed line.

The source therefore supports at least two competing uses: a possible deficit abbreviation in HT 118, and other category/logographic or lexical uses elsewhere. This is a candidate case of context-dependent notation, not evidence for a universal morpheme.

## 4. Implications for the KI-RO hypothesis

The accounting evidence is compatible with three distinct propositions, which must not be collapsed:

1. **KU-RO** functions as a total/summation marker in multiple administrative accounts. This is strongly supported by exact arithmetic closures on eight objects.
2. **KI-RO** may mark a deficit/amount owed in some accounting contexts. Palmer (1995), Hooker (1975), Duhoux (1989), Montecchi (2008) and later authors discuss this as a contextual interpretation, with limits.
3. **KI** may abbreviate **KI-RO** in HT 118 specifically. The sum (10+4+1=15) gives this proposal strong internal support. It does not prove that the other single-KI forms share the same meaning.

The full written `KI-RO` forms on HT 123+124a/b remain a separate category from single-sign `KI`. HT 118 should not be counted as an orthographic occurrence of the full two-sign word.

## 5. Falsifiable next tests

- Compare every one-sign KI in HT 49a, HT 97a, HT 100, HT 118, TY 3a and KH 7a with the SigLA tracing and GORILA plate.
- Reconstruct HT 118's row/column layout from its facsimile and test whether KI is aligned as a secondary deficit column rather than part of the recipient's name.
- Test whether single-KI in HT 97a/HT 100 aligns with roster categories/people, as Montecchi proposes.
- Test whether TY 3a's KI 5 aligns with oil/commodity headings or a deficit column.
- Do not expand a single KI to KI-RO in any unseen text unless the accounting syntax independently predicts that expansion.

**Conclusion:** KI is a conventional sign-value transliteration, but its one-sign administrative uses may be logographic/abbreviatory in some contexts. The HT 118 expansion to KI-RO is plausible and strongly context-supported; a universal KI = KI-RO rule is not.

## Sources

- Montecchi, Barbara. “Note d'analisi testuale delle tavolette in lineare A di Haghia Triada,” *Annuario della Scuola Archeologica di Atene e delle Missioni Italiane in Oriente* 86 (2008; printed 2010), 313–326. Bibliographic record: https://linear-a.ai/bibliography/?w=src_258
- PAITO Project, [HT 118 analysis](https://www.paitoproject.it/tavolette/). Summarizes the HT 118 deficit interpretation and distinguishes the other KI contexts.
- Ariana Project, [HT 118 text](https://www.andrewklong.com/ArianaLinearAProject/texts/ht-118/). Lists KI 10, KI 4, KI 1, KI 15; records Raison & Pope's abbreviation proposal and other interpretations.
- LinearA.eu, [HT 118 sign-by-sign transcription](https://lineara.eu/documents/HT-118/). SigLA-derived count of 19 signs and final written sequence KU-RO 30, KI 15.
- Plasma/Ya Diktu, [KI lexicon entry](https://linear-a.ai/lexicon/KI/). The project's “owed/abbreviation of KI-RO” reading is Candidate and must not be treated as established.
- Schürr, “Linear A KI.KI.RA.JA,” *Kadmos* 15 (1976), 31–39, cited in the HT 94 study for an alternative interpretation of KI.KI.RA.JA.
