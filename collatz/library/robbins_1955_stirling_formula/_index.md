---
name: library/robbins_1955_stirling_formula
desc: |
  Robbins (1955), A Remark on Stirling's Formula: primary factorial
  remainder bounds used to certify explicit survival constants.
tags: []
sources: []
license: unstated
created: 2026-09-15T07:45:00Z
updated: 2026-09-17T09:26:49Z
---

# library/robbins_1955_stirling_formula

[[library/_index|..]]

[[library/robbins_1955_stirling_formula/robbins_1955_stirling_formula.pdf|robbins_1955_stirling_formula.pdf]]: ...

***

Herbert Robbins, *A Remark on Stirling's Formula*, **The American
Mathematical Monthly** 62(1), 26–29 (1955),
[DOI 10.2307/2308012](https://doi.org/10.2307/2308012).
The inspected copy is the
[USC-hosted journal scan](https://dornsife.usc.edu/sergey-lototsky/wp-content/uploads/sites/211/2024/02/Stirling-Robbins.pdf).
Held as [robbins_1955_stirling_formula.pdf](robbins_1955_stirling_formula.pdf):
347,321 bytes, SHA-256
`b4bb1e9209a800c5fc71318a3f27bd1bda000f43348e29e5446a524a85656a5a`. The
publisher's edition prints no notice, the Crossref record carries no
license field, and the publisher's page could not be read on 2026-10-02
(DOI 10.2307/2308012); the term is unstated. Its five PDF pages include
a cover sheet.

**Read status: claims checked, selected scope.** Equations (1)–(2),
printed page 26, give for every integer $n\ge1$

$$
n!=\sqrt{2\pi}\,n^{n+1/2}e^{-n+d_n},\qquad
\frac1{12n+1}<d_n<\frac1{12n}.
$$

The statement and the remainder derivation on pages 26–28 were read
against page images. Page 28 also bounds the normalization constant by
$e^{11/12}<C<e^{12/13}$ before identifying it with $\sqrt{2\pi}$.
The full proof is not recorded as independently verified.

The
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/effective_bounds|effective survival argument]]
uses the remainder bounds and $C>5/2$ to bound weighted binomial tails.
That specialization and its finite certificates are author derivations.
