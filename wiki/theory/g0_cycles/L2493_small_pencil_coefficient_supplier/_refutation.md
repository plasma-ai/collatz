---
name: theory/g0_cycles/L2493_small_pencil_coefficient_supplier/_refutation
desc: >-
  Argument for L2493, with its hypotheses and limitations explicit.
tags: []
sources: []
created: 2026-10-27T12:01:00Z
updated: 2026-10-27T12:01:00Z
---

# theory/g0_cycles/L2493_small_pencil_coefficient_supplier/_refutation

***

Use the positive word

```text
(1,1,1,1,1,2,1,1,2,1,2,3,2,1,1,1,5).
K=17, E=27, D=5077565, N=189900931.
```

Its unit source has reduced denominator five and minimum 187/5.
Both pencil contents are 1015513. Nevertheless the least odd part
among all their nonzero nonleading coefficients is 34406595953,
strictly larger than D. The exact checker evaluates each resultant
pencil at degree-plus-one integers, interpolates in Q[s], checks
integrality of every coefficient and agreement at two extra points,
and inspects every coefficient except the leading one. The exact
polynomial degree bound makes this a finite certificate, not a sample
of coefficients.

The raw-size variant already fails on (1,1,1,4), D=47, for the earlier
coprime crossed pencils: their smallest nonzero nonleading magnitude is
70. Stripping powers of two repairs that example (70 becomes 35) but
not this seventeen-state example. A twenty-two-state retained witness
also has minimum nonleading odd coefficient 16906793196359>D.
