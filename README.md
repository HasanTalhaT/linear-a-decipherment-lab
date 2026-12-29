# Linear A Decipherment Lab

A reproducible, hypothesis-neutral research workspace for exploratory analysis of Linear A inscriptions.

**This project does not claim to have deciphered Linear A.** It separates epigraphic observations from linguistic interpretation, preserves damaged readings, and records explicit tests that could disconfirm each proposal.

## Research principles

1. Preserve source transcriptions verbatim.
2. Keep physical inscription records, object faces and catalogue records distinct.
3. Distinguish syllabograms, logograms, numerals, fractions and unknown signs.
4. Count independent documents, objects, sites and scribes separately. Formula copies are not independent grammatical observations.
5. Do not use published glosses or preferred decipherments to compute raw form frequencies.
6. A repeated ending is an ending candidate, not proof of a suffix.
7. Compare Anatolian, Semitic, Hurrian, Egyptian, contact and unknown-language hypotheses only after internal distribution has been tested.
8. Give every hypothesis alternatives, predictions and a falsification condition.

See `docs/METHOD.md`, `docs/HYPOTHESES.md`, and `docs/RESEARCH_LOG.md` for the protocol and current tests.

## Data boundary

The initial exploratory audit used 716 annotated document records and 2,208 token records from the Kaphtor `translations` object fetched on 2026-12-28. This is a subset, not the complete Linear A corpus. Third-party source data is not redistributed here; the analysis code accepts a local JSON export.

## Install and test

Python 3.10 or later. The analysis core has no runtime dependencies.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[test]"
pytest
```

## Analyze

```bash
linear-a-lab analyze data/raw/translations.json --out results/latest
```

The tool reports descriptive distributions and does not infer meanings. It never uses gloss, translation, root or language-family fields in frequency computations.

## Sources

See `data/SOURCES.md`. Important references include GORILA, RILA-S1, SigLA, Finkelberg (1990), Kloekhorst (2022), and Davis (2026). Kaphtor is used as a machine-readable comparison source only; its Semitic proposals are not adopted as established facts.

## License

MIT applies to original code and notes in this repository only. Third-party transcriptions, photographs, drawings and databases retain their own terms.


## Current external hypothesis audit

The Semitic/Tinitic proposal by Tom di Mino is tracked as hypothesis H-006. The December 2026 preprint and its A-M test suite have been reviewed, but have not yet been independently rerun. The earlier September adversarial audit applies to the August 2026 version only.

- [Detailed external hypothesis audit](docs/EXTERNAL_HYPOTHESIS_AUDIT_2026-12-28.md)
- [H-006 hypothesis register](docs/HYPOTHESES.md)
- [Structured audit results](results/dimino-hypothesis-audit-2026-12-28.json)

Current lab position: serious testable hypothesis; Semitic identification provisional; Central Semitic/Tinitic assignment unverified; Linear A decipherment not established.


- [Strict -TE/-TI distribution audit](docs/MORPHOLOGY_ENDING_AUDIT_2026-12-28.md)
- [Machine-readable ending audit](results/morphology-ending-audit-2026-12-28.json)
- [TA-NA onomastic case study](docs/ONOMASTIC_CASE_TA-NA.md)

- [Full-corpus M2/A301 replication](docs/FULL_CORPUS_REPLICATION_2026-12-28.md)
- [A301 epigraphic role audit](docs/A301_FULL_CORPUS_AUDIT_2026-12-28.md)
- [KU-RO/KI-RO accounting control](docs/ACCOUNTING_CONTROL_KU-RO_KI-RO_2026-12-28.md)
- [Accounting control data](results/accounting-control-2026-12-28.json)
- [Full-corpus replication data](results/full-corpus-replication-2026-12-28.json)

- [Single-sign KI context audit](docs/SINGLE_KI_CONTEXT_AUDIT_2026-12-28.md)
- [Machine-readable KI audit](results/single-KI-context-audit-2026-12-28.json)
- [KI-RO deficit and missing-personnel context audit](docs/KI-RO_DEFICIT_CONTEXT_AUDIT_2026-12-28.md)
- [KI-RO context data](results/ki-ro-context-audit-2026-12-28.json)

- [KI-RO deficit/missing and cross-document audit](docs/KI-RO_DEFICIT_CONTEXT_AUDIT_2026-12-28.md)

- [KI-RO deficit/missing-personnel and headcount test](docs/KI-RO_DEFICIT_CONTEXT_AUDIT_2026-12-28.md)
- [HT123 competing KI-RO accounting models](docs/HT123_COMPETING_KI-RO_MODELS_2026-12-28.md)
- [HT123 exact scenario results](results/ht123-competing-models-2026-12-28.json)

- [KU-RO Semitic and Common Kartvelian comparison audit](docs/KU-RO_SEMITIC_AND_KARTVELIAN_AUDIT_2026-12-28.md)
- [Comparative anchor frequencies, full Kartvelian claim set](results/comparative-anchor-frequencies-2026-12-28.json)
- Reproduce the exact-string and embedded-component scan from the pinned upstream snapshot:
```bash
curl -L --fail https://raw.githubusercontent.com/mwenge/lineara.xyz/43fe7cf1abc8e6bb1ea3228c3a1bd5938709620a/LinearAInscriptions.js -o data/raw/LinearAInscriptions.js
sha256sum data/raw/LinearAInscriptions.js
linear-a-lexical-audit --source data/raw/LinearAInscriptions.js --output results/comparative-anchor-frequencies.json
```
Expected SHA-256: `4da8e1f9693d30880ee505e56541fc189add70605bad88436c44a8e11a57764c`. The scanner separately counts exact tokens and components embedded in compound labels (for example, QA-PA3 within `*815-QA-PA3` on HT31). CI downloads the pinned input, verifies its checksum and runs this full-corpus scan on Python 3.10, 3.11 and 3.12. The upstream corpus file is not redistributed here; the command downloads the pinned input for reproducibility.
- [Kartvelian correspondence ledger and falsifiable sound-change tests](docs/KARTVELIAN_CORRESPONDENCE_LEDGER_2026-12-28.md)
- [Machine-readable Kartvelian correspondence ledger](results/kartvelian-correspondence-ledger-2026-12-28.json)
- [Independent Kartvelian phonology audit: sonants, ablaut and Zan l/r](docs/KARTVELIAN_PHONOLOGICAL_EVIDENCE_AUDIT_2026-12-28.md)

- [Kartvelian KU/KI CV-spelling bridge and sign-value tests](docs/KARTVELIAN_PHONOLOGICAL_EVIDENCE_AUDIT_2026-12-28.md)


- [HT34 PA₃/KI-RO epigraphic and 30/37 audit](docs/HT34_PA3_KI-RO_EPIGRAPHIC_AUDIT_2026-12-28.md)
- [HT34 machine-readable scenario results](results/ht34-pa3-ki-ro-audit-2026-12-28.json)

- [PA₃/AB56 transaction-sign context audit](docs/PA3_AB56_CONTEXT_AUDIT_2026-12-28.md)
- [PA₃/AB56 structured occurrence matrix](results/pa3-ab56-context-audit-2026-12-28.json)

- [Full-corpus PA₃/AB56 standalone-versus-composite scan](docs/PA3_AB56_FULL_CORPUS_SCAN_2026-12-28.md)
- [PA₃ full-corpus scan results](results/pa3-ab56-full-corpus-scan-2026-12-28.json)
- [Reproducible PA₃ scan module](src/linear_a_lab/pa3_audit.py)
- [AB81 / conventional KU phonetic-value audit](docs/AB81_PHONETIC_VALUE_AUDIT_2026-12-28.md)
- [AB81 corpus sign-shape data](results/ab81-phonetic-value-audit-2026-12-28.json)

- AB81 source-layer audit: of 152 single-sign KU-labelled nodules, 150 have blank source transcription, one is a group listing and one is directly transcribed.

- [HT103 DA-KU-SE-NE repetition and PA₃ boundary test](docs/HT103_DA-KU-SE-NE_REPETITION_AUDIT_2026-12-28.md)
- [HT103 DA-KU-SE-NE corpus scan](results/ht103-da-ku-se-ne-corpus-scan-2026-12-28.json)

- [HT103–HT104 final -TI cluster audit](docs/HT103_HT104_TI_CLUSTER_AUDIT_2026-12-29.md)
- [Full-corpus final -TI token scan](results/ti-final-token-scan-2026-12-29.json)
- [Reproducible final -TI scan module](src/linear_a_lab/ti_cluster.py)

- [AB37/TI syllabogram, logogram and context audit](docs/AB37_FUNCTION_AUDIT_2026-12-29.md)
- [H-014: AB37 context-sensitive function hypothesis](docs/HYPOTHESES.md#h-014--ab37-ti-may-be-context-sensitive)

- [AB37 selected syllabogram/logogram instance audit](docs/AB37_SYLLABIC_LOGOGRAPHIC_SPLIT_2026-12-29.md)
- [AB37 instance-role matrix](results/ab37-instance-role-matrix-2026-12-29.json)

- [AB37 full 81-occurrence SigLA role census](docs/AB37_FULL_SIGLA_ROLE_CENSUS_2026-12-29.md)
- [AB37 full role data](results/ab37-sigla-role-census-2026-12-29.json)

- [Hurrian onomastic audit: DA-KU-SE-NE, HT103 and HT104](docs/HURRIAN_DA-KU-SE-NE_ONOMASTIC_AUDIT_2026-12-29.md)
- [H-015: DA-KU-SE-NE Hurrian personal-name hypothesis](docs/HYPOTHESES.md#h-015--da-ku-se-ne-may-be-a-hurrian-personal-name)

- [HT104 Hurrian -tti model and Greek rival audit](docs/HT104_HURRIAN_TTI_MODEL_AUDIT_2026-12-29.md)
- [H-016: HT104 Hurrian 1sg enclitic -tti hypothesis](docs/HYPOTHESES.md#h-016--ht104-final--ti-may-encode-hurrian-1sg-enclitic--tti-in-one-word-names)
