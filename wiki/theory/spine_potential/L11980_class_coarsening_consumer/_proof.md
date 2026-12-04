---
name: theory/spine_potential/L11980_class_coarsening_consumer/_proof
desc: "Author argument for L11980 at its stated scope."
tags: []
sources: []
created: 2026-10-29T13:45:00Z
updated: 2026-10-29T13:45:00Z
---

# theory/spine_potential/L11980_class_coarsening_consumer/_proof

***

[[theory/spine_potential/L11980_class_coarsening_consumer/_index|L11980]] states the precise claim.


Assume the precise weighted supplier
[[theory/spine_potential/L11981_weighted_class_coarsening_supplier/_index|L11981]].
Induct on n simultaneously for all real N>=1 and all four classes.
The assertion is trivial at n=0. All N<=512 are paid at every clock
by L11986's full finite Green base. For N>512 the first three transfers
of L11979 use earlier clocks and N_E,N_C>=1. The residual row uses
m=max(n-2,0)<n. If m=0 its continuation is zero. Otherwise the supplier
gives sum_M q_M xi_M^m<=27/20; the earlier-time bounds give
(F_C+F_R)^m(N_M)<=95+129 for every M. The finite charges and rational
supersolution of L11986 close every row. This proves the induction
without taking a limit inside a ratio or assuming a future norm.

For K>=9, B_K is a subset of J_(2^K+1), so positivity gives
G^n(K)<=389(1+2^-K)<400. For K<=8 the pointwise finite base g(x)<256
already gives G^n(K)<256. Hence the full Green means are uniformly
bounded. In particular each individual multiplier row has mean below
400. L11956 at q=1/4 then gives L529 and exponent
6(1+q)/(5q)=6 for repetition and largest orbit value.

This last implication uses one positive integer orbit and distinct
positive odd inputs, as in L11956. It is not a density or 2-adic
conclusion. There is no converse from L529 to this uniform estimate,
and no estimate for the original factor 2^v3(x+1) is recovered.
