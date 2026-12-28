# HT 123: competing KI-RO accounting models and reading sensitivity

**Audit date:** 28 December 2026  
**Purpose:** test whether the HT 123 account independently establishes the meaning of KI-RO.  
**Verdict:** it does not yet establish a unique direction ("deficit", "owed", or "surplus"). It does support treating KI-RO as a candidate accounting-difference/balance marker in this document, conditional on readings and a model.

## 1. What is secure in HT 123+124a

The olive column is an exact control:

[
31 + 31\tfrac12 + 16 + 15 = 93\tfrac12.
]

This equals the written `KU-RO OLIV 93½` total. The four recipient/heading rows are therefore arithmetically coherent in the olive column, subject to the normal caveat that transliterations and physical lineation must be checked against GORILA.

The other two columns are not equally secure. The *308 column contains an uncertain fraction sign and a damaged/restored total. The KI-RO column contains an uncertain row reading and a terminally damaged total. A parser that simply sums the current website transcription is not entitled to promote those into fixed fraction values.

## 2. Literal reading of the KI-RO column

The commonly reproduced GORILA/Younger-style table is represented as:

| Entry | KI-RO amount |
|---|---:|
| KI-TA-I | (1+X) |
| PU-VINa | (X) (uncertain reading in the line 4 lacuna) |
| SA-RU | (¾) |
| DA-TU | (¾) |
| Closing total | (6[ ) |

If every one of those readings is accepted literally and the visible total is exactly 6, then:

[
1+X+X+\tfrac34+\tfrac34=6
]

[
\therefore X=\tfrac74.
]

That is greater than 1. It conflicts with the usual treatment of X as a single proper fraction. If the closing total were 5 instead, the same rows would require (X=5/4), which is still greater than 1.

If the second KI-RO amount were instead read as (2+X), the equation becomes:

[
1+X+2+X+\tfrac34+\tfrac34=6
]

and (X=¾). That is arithmetically possible, but it depends on a different paleographic reading. Cash and Cash discuss alternatives for the uncertain second entry; Montecchi's later autopsy is also reported to alter the KI-RO row readings. The equation therefore demonstrates reading sensitivity, not a newly established value for X.

## 3. Cash & Cash's differential model

Cash and Cash (2012) propose a fiscal/settlement model. Their preferred Table 8 expresses each KI-RO value as a weighted difference between the recorded olives and *308 amount and fixed expected baselines:

[
K = \frac{O-V}{5} + (T-W).
]

The four rows use expected olive baselines (V=(30,30,15,15)), and *308 baselines (W=(7,7,3.5,3.5)). Their reconstructed row values are:

| Row | Olives (O) | *308 (T) | Differential (K) |
|---|---:|---:|---:|
| 1 | 31 | 8.25 | 1.45 |
| 2 | 31.5 | 8.75 | 2.05 |
| 3 | 16 | 4.05 | 0.75 |
| 4 | 15 | 4.25 | 0.75 |
| **Total** | **93.5** | **25.3** | **5.00** |

Every row and the total close exactly under this formula. The values are reproduced in the machine-readable output using exact rational arithmetic, not floating-point rounding.

But this is a **conditional model**, not a decipherment. It requires several linked assumptions:

1. The second KI-RO row is read as (2+A), with (A=1/20), rather than simply X.
2. The final HT123a KI-RO total is treated as 5, not the visible GORILA reading `6[`; Cash and Cash explicitly discuss a possible extra/miswritten unit stroke.
3. The expected baselines 30/7 and half-baselines 15/3.5 are inferred from the repeated row magnitudes.
4. The selected fraction values include (J=1/2), (E=1/4), (A=1/20), (H=3/10), and (X=9/20).

The model thus supplies a coherent account if its readings and bookkeeping assumptions are accepted. It cannot be used as independent confirmation of those same readings or of the English word "tax".

## 4. Why "deficit" is not a safe universal translation

Monti (2012, *Kadmos* 51, 33–49) explicitly challenges the deficit interpretation on the basis of Cash and Cash's Table 8: each HT123a KI-RO amount is the sum of two **positive differences**, so in that model they are surpluses rather than shortages. Monti's point does not prove that KI-RO means "surplus"; it shows that the direction of the balance depends on the accounting model and its sign convention.

Cash and Cash likewise discuss alternatives: a tax due, a remainder still payable, an overpayment, a fixed assessment, a production differential, an allocation, or an exchange balance. They reject several simple proportional models, but their chosen explanation still rests on uncertain readings and assumptions.

There is no need to force HT123 into the same narrow English gloss as personnel lists. Uchitel's HT88, HT94b and HT117a interpretation remains a strong context-specific case for a missing-personnel list: 6, 5 and 10 one-unit entries respectively close against the KU-RO totals. In HT123, however, the KI-RO figures may be a financial balance/differential whose direction depends on what was expected and what was received.

The most conservative working label is therefore **administrative variance / balance / differential**. "Deficit", "amount owed" and "surplus" are possible context-dependent realizations, not universal translations.

## 5. HT 123+124b does not settle the issue

The other face ends with `KU-RO 20; KI-RO 5[`. Cash and Cash use 5 as a matching KI-RO amount for their reconstruction, but they also acknowledge uncertainty in the line divisions, fractions, possible subtractions and readings of the damaged entries. This is suggestive, not an independent clean proof.

## 6. Source-data and paleographic warning

The pinned Explorer transcription used in this lab is useful for corpus search and exact sign-string extraction, but its HT123 fractional fields are not a safe paleographic authority. In particular, the *308/SA-RU fraction is encoded differently from the X reading reported from GORILA/Montecchi's autopsy in the independent 2026 computational audit. The raw digital data also preserve terminal damage markers in the KI-RO and total lines.

Accordingly, our code tests the arithmetic of explicit, published reading scenarios. It does **not** silently overwrite the source transcription or turn one scenario into the canonical reading. A direct image-level re-edition of GORILA I, p. 211, and Montecchi's 2019 discussion (pp. 147–149) remains necessary before claiming a new paleographic result.

## 7. Current conclusion

- **KU-RO:** summation/total function is strongly supported in several independent administrative contexts.
- **KI-RO in personnel lists:** missing/absent personnel is a plausible, context-specific interpretation; the exact one-unit list closures are reproducible.
- **KI-RO in HT123:** a financial variance/balance function is plausible; deficit versus surplus is not resolved.
- **HT123 fraction X and final KI-RO total:** reading-sensitive and not settled by the website transcription.
- **Language family:** no conclusion about Semitic, Anatolian or any other linguistic affiliation follows from this accounting analysis.

The newly added regression tests guarantee that the lab keeps the literal sum scenario separate from the Cash & Cash differential scenario.

## Sources

- Roland Cash and Evelyne Cash, “La tablette HT 123: une comptabilité en linéaire A. Objet de la tablette, conséquences sur les valeurs des fractions et la signification du terme 67-02,” *Kadmos* 50 (2012), 33–62, DOI [10.1515/KADMOS.2011.000](https://doi.org/10.1515/KADMOS.2011.000). Full text: [Academia.edu](https://www.academia.edu/1926359/La_tablette_HT_123_une_comptabilit%C3%A9_en_linaire_A).
- Orazio Monti, “Ku-ro, ki-ro et l’administration de Haghia Triada,” *Kadmos* 50 (2012), 15–31. Bibliographic record: [De Gruyter, volume 50](https://www.degruyterbrill.com/journal/key/kadm/50/1/html); introduction excerpt: [Aegeus Society](https://www.aegeussociety.org/en/new_article/ku-ro-ki-ro-et-ladministration-de-haghia-triada/).
- Orazio Monti, “Observations sur Quelques Tablettes en Linéaire A,” *Kadmos* 51 (2012), 33–49, DOI [10.1515/kadmos-2012-0003](https://doi.org/10.1515/kadmos-2012-0003). Introduction excerpt: [Aegeus Society](https://www.aegeussociety.org/en/new_article/observations-sur-quelques-tablettes-en-lineaire-a/).
- Alexander Uchitel, “HT 94,” *Minos* 37–38 (2002–2003), 81–88: [PDF](https://gredos.usal.es/bitstream/handle/10366/133929/HT_94.pdf?isAllowed=y&sequence=1).
- Barbara Montecchi, *Contare a Haghia Triada* (2019), bibliographic record: [CNR IRIS](https://iris.cnr.it/handle/20.500.14243/362416).
- Michele Corazza et al., “The mathematical values of fraction signs in the Linear A script,” *Journal of Archaeological Science* 125 (2021), 105214, DOI [10.1016/j.jas.2020.105214](https://doi.org/10.1016/j.jas.2020.105214).
- Independent computational audit of the public corpus and GORILA apparatus: [deemkeen/linear-a-arithmetic](https://github.com/deemkeen/linear-a-arithmetic), especially `LITERATUR.md`, `test_kiro_columns.py` and `kiro_columns_results.txt`. This is a research implementation, not a peer-reviewed edition.
