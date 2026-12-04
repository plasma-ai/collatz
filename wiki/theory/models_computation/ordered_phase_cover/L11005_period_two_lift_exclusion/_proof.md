---
name: theory/models_computation/ordered_phase_cover/L11005_period_two_lift_exclusion/_proof
desc: "Proof with full original conductor, exact hypotheses and control scope."
tags: []
sources: []
created: 2026-10-29T01:37:55Z
updated: 2026-10-29T01:37:55Z
---

# theory/models_computation/ordered_phase_cover/L11005_period_two_lift_exclusion/_proof

***

## Ordinary slope and a positive smoothing filter

Every nonterminal ordinary odd phase x_i is at least three. Multiplying
its complete native equations gives

\[
2^A=\prod_i(3+1/x_i)\le(10/3)^r<2^{7r/4},
\]

where 10^4<2^7*3^4 proves the strict last comparison. This is the named
use of positive ordinary 3x+1 in the slope restriction.

In the exact coordinates of [[theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets/_index|L10996]], let
S=sum_(q=0)^(r-1)Y^q and P=S-(1/2)sum_(q in J)Y^q. Take
R=1+Y, so (1-Y)R=1-Y^2, and form

\[
H=2(1-Y^2)P=1+Y-\sum_{q\in J}Y^q+
                    \sum_{q\in J}Y^{q+2}.
\]

For r>=8 the slope restriction implies t+2<=r, so the lifted J does
not cross the seam. The period-two interior cancels. All remaining
coefficients are in {-1,0,1}, H_0=1, and the support is contained in
{0,1,2,t,t+1}. There are at most five terms. Their largest temporal
gap is at least ceil(r/5). Compression is nonzero modulo three by its
unique last signed unit, and |N|<10*3^(r-ceil(r/5))*2^delta.
Multiplication by 1-Y^2 need not preserve the gcd, but D|C_0 still
implies D|N after dyadic clearing. That implication is all the proof uses.

## Infinite and finite closure

The five-term estimate and the r>=402 tail from [[theory/models_computation/ordered_phase_cover/L11003_sparse_endpoint_exclusion/_index|L11003]] give
0<|N|<D in the infinite range. The same explicit published-source
qualification is inherited; Rhin's analytic proof is not re-established.
For r<402, the exact comparison

\[
10\,3^{r-\lceil r/5\rceil}2^A\le(2^A-3^r)3^r
\]

settles 8095 cells with r>=8. The remaining cells are
(3,5), (5,8), (7,12), (8,13), (10,17), (11,18), (13,21), (17,27).
Both parity patterns in each are reconstructed from their full native
words. All 16 have gcd(D,C_i)=1<D for every phase. This includes the
small periods where the displayed support argument was not applied.

The number of lift runs is unrestricted within these two patterns and can
grow linearly with r. No useful period is proved for an arbitrary lift
set. The complete native control replay preserves the 3x-1 and 5x+1
cycles, which do not satisfy this positive 3x+1 exclusion argument.
