---
name: theory/models_computation/L11230_zero_slack_absolute_price/_refutation
title: "A true-root two-run counterfamily"
desc: "Binary lifting gives arbitrarily large endpoint valuation with one switch and varying positive ordinary inverse roots."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# A true-root two-run counterfamily

***

Put p=243, q=128 and W=14277=3*4759. For every K>=7 choose
m=1+44h, h>=0, with p^m W+1 divisible by 2^K.

Such a choice always exists. The initial value pW+1 is zero modulo
16, and v2(p^44-1)=v2(3^220-1)=4. If h gives a solution modulo
2^k, the two choices h and h+2^(k-4) have opposite next bits:
v2((p^44)^(2^(k-4))-1)=k. Exactly one lifts to modulus 2^(k+1).
Starting at k=4 proves existence for every K.

Set y0=q^m W. The exact congruences qW=106 modulo 115 and
q^44=1 modulo 115 put y0 in the physical chart y=115t-9,
t a positive integer. Moreover v3(y0)=1. An inverse step with
label zero would require p dividing qy0, which has three-valuation
one; an inverse step with label one would require p dividing
qy0-115, which is nonzero modulo three. Thus this is its true
positive integer inverse root.

The initial zero run has exactly length m, since W is odd. At
its end y_m=p^m W, and y_m+1 has valuation at least K. Therefore
a native one run of length n=floor(K/7)>=1 follows. All these
states come from the same positive integer y0 for this prefix.

By [[theory/models_computation/L11228_exact_switch_content_source_price/_index|the exact full-content normalization]],
the two-run prefix has primitive signed tuple

```text
(p^m W, -(p^m W+1), 1).
```

Its maximum is M=p^m W+1. Since M is prime to three, its full
outside-part product is P=4759*M/2^v, where v=v2(M)>=K. Hence

```text
M/P=2^v/4759>=2^K/4759.
```

For any proposed C and kappa, this eventually exceeds C*2^kappa,
while the switch count stays one. This refutes exactly the stated
absolute estimate.

The root grows with K. No bound with C depending on its bit length
is contradicted. The factor P^epsilon for epsilon>0 also remains
available and cannot be suppressed by this argument. The sign,
ratio and native chart are specifically those of the ternary GE
blocks; the control cycles for the other maps do not supply these
same positive coordinates and unit switch coefficients.
