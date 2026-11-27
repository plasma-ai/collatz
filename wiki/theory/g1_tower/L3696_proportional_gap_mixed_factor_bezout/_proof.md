---
name: theory/g1_tower/L3696_proportional_gap_mixed_factor_bezout/_proof
desc: "Adjacent and next-nearest mixed factors admit uniform scalar-seven Bezout identities with complete linear coefficient height. Proof."
tags: []
sources: []
created: 2026-10-28T08:30:00Z
updated: 2026-10-28T08:30:00Z
---

# theory/g1_tower/L3696_proportional_gap_mixed_factor_bezout/_proof

***

Work in
R=O[1/(2a)], and retain F_n=1-beta q^n. For every integer n put

```text
A_n=(q^n-1)/(q-1), B_n=(q^(2n)-1)/(q^2-1),
```

where these are the finite Laurent sums, including negative n. Direct
expansion gives the complete Bezout identities

```text
1-t^6 = [1+beta q(A_n-1)] F_n - beta(A_n-1) F_(n+1),

1-t^12 = [1+beta q^n+beta^2 q^2(B_n-1)] F_n
                   - beta^2(B_n-1) F_(n+2).           (BZ)
```

For the first identity use F_(n+1)-qF_n=1-q and beta q=t^6.
For the second use F_(n+2)-q^2F_n=1-q^2 and beta^2 q^2=t^12.
Every coefficient is in R and has logarithmic height O(|n|+1) for fixed a.
Moreover

```text
(1-t^6)^(-1)=-(1/7)sum_(j=0..9)t^(6j),
(1-t^12)^(-1)=-(1/7)sum_(j=0..4)t^(12j).
```

Consequently each ideal (F_n,F_(n+1)) and (F_n,F_(n+2)) in R contains the
scalar 7, uniformly in n. After inverting 7 each is the unit ideal.
This bounds the common local divisor itself, rather than just asserting
that distinct mixed factors ought to be coprime. In particular, the
exceptional prime cannot be silently discarded, but the local Bezout
operation pays at most one scalar factor 7. The two displayed inverses also
give |Norm_F(1-t^6)|=49 and |Norm_F(1-t^12)|=7^4.

The Laurent sums and both fixed inverses are checked exactly in the evidence suite at n=-20,...,20,50,100 and a=3,5. Localization does not make powers of2 or a free in an integer input; their full denominator costs must be restored before applying an integer norm estimate.
