---
name: research/models_computation/annular_gluing/coupled_payment/original_bank/balanced_comparisons/module_pinning
title: "Module pinning and the finite dead zone"
desc: "An exact forced-height estimate for binary reduced comparison bases, without a uniform height upper bound."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:49:55Z
---

# Module pinning and the finite dead zone

***

Let P=243,Q=128, p=log2 P, q=7, ell=p-q and Y=log2(y+1),
with y>=106 a positive native source. Suppose both primitive integral
denominators of a reduced basis at every integer window under
consideration have height at most 2^h, h>=0. Write r_0<=r_1,
r_0+r_1=N. The determinant cX^N rules out simultaneous zero
evaluation and simultaneous aligned dividends.

If the small row is aligned, localization from
[[theory/models_computation/annular_gluing/L9326_native_comparison_sign_certificates/_index|L9326]] and
the nonzero other dividend from L9322 give

```text
(Y-h-1/50+ell N)/p < r_0 < (Y+h+p+ell N)/p.       (1)
```

For the lower bound, y<P^r_0 2^h u^N/|U| and |U|>=1;
log2(y+1)-log2 y<1/50 follows from 107^50<2*106^50.
An aligned degree-zero row would have A/B equal to the first binary
digit and hence a nonpositive exceptional source. Thus alignment
forces r_0>=1 and r_1<N, so the other row's price applies.
For the upper bound use Q^N<(y+1)P^(r_1+1)2^h.

Take integer N_1>=Y+h+p. A nonaligned small row would require
Y+h+p>(q-p/2)N, impossible since q-p/2>1 and r_0<=N/2.
Thus it is aligned throughout N>=N_1. Inequality (1) puts r_0<N/2.
Until equality, the minimal vector is unique: zero discrepancy leaves
it flat; nonzero discrepancy shifts it by X and forces a rise at each
following step. Equality is excluded by (1), so within the interval
there is at most one flat phase followed by one rising phase.

The moving interval (1) has width (2h+p+1/50)/p and velocity ell/p.
The two phases have lengths at most that width divided by ell/p,
and by 1-ell/p=q/p, with the endpoint roundings. Consequently

```text
L-N_1 < (2h+p+1/50)(1/ell+1/q)+2.                (2)
```

This is the exact bound. Its approximate coefficient of h is
2.4483148044 and constant 11.7257010354; smaller rounded decimals
are not valid equalities. Setting N_1=ceil(Y+h+p), or treating the
case L<N_1 directly, gives the conservative consequence

```text
max_(N<=L) h_N >= (L-log2(y+1)-21)/3.45.
```

The exact rational brackets 79248/10000<p<79249/10000 suffice for
the constants, checked by 2^79248<243^10000<2^79249. This is a
forced lower bound. No universal upper bound on reduced heights
has been proved, and finite observed growth does not refute every
adaptive or unbounded supplier. The balanced-window route can
seek specially chosen integral rows instead of pricing these bases.
