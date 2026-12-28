# Research log

## 2026-12-28 — Baseline audit and method freeze v0.1

The machine-readable Kaphtor `translations` object held 716 document records and 2,208 token records. It is an annotated subset, not the full inscription inventory. The input contained 229 records with square-bracket restoration notation, 68 with question marks and 474 without a proposed reading field.

### Tests performed

1. Counted record IDs and `words[].linear_a` items.
2. Preserved raw spellings and created a secondary comparison key by Unicode normalization, uppercasing, dash normalization and removal of square brackets only.
3. Tracked brackets, question marks, underdots and ellipses separately.
4. Audited A301: 271 token records; 239 standalone and 32 embedded. 234 standalone instances were attached to nodule records.
5. Recorded exact and broader damaged/variant formula counts separately.
6. Distinguished an earlier broad ending scan from the stricter v0.1 filter.

### Main observations

- Haghia Triada contributes 452 of 716 records (about 63%).
- `A-TA-I-*301-WA-JA` occurs exactly in ten records across five sites in the annotated subset.
- Several libation-formula forms recur, but readings include restorations and variants.
- -TE and -TI deserve paradigm testing, but neither is established as a suffix.
- The subset does not establish KI- or I-JA paradigms.

### Safeguards

Do not select a language family from lexical resemblance; use no glosses in token-frequency calculations; do not treat formula copies as independent grammar examples; do not equate standalone A301 with /na/ without sign-role evidence; do not treat repeated final signs as morphemes.

## 2026-12-28 — A301 context/support audit

A focused pass returned 271 tokens across 269 document records: 239 standalone tokens in 237 records and 32 embedded tokens in 32 records. 234 standalone occurrences are on nodules. No embedded occurrence in this subset is on a nodule.

This supports a support-conditioned function hypothesis, but does not prove standalone A301 is a logogram or embedded A301 is phonetic. The next decisive step is to compare SigLA position-level role, certainty, face and erasure data against facsimiles and GORILA/RILA-S1 readings.
