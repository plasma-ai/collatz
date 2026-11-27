---
name: theory/models_computation/L10911_generic_compressed_source_height/_refutation
title: "Generic compressed source-height bound \u2014 refutation"
desc: "The source y0=1 under ceil(3y/2) refutes a generic grouped-height bound even with every positive integral endpoint and full nonunit prices."
tags: []
sources: []
created: 2026-10-29T05:20:00Z
updated: 2026-10-29T05:20:00Z
---

# Generic compressed source-height bound — refutation

***

Every positive integer has a strictly larger integral successor under
ceil(3y/2), and y_0=1 has no positive predecessor. A constant run of digit
e would satisfy 2^h|(y+e), so every run is finite. There are infinitely
many switches and arbitrarily large completed-run lengths B.
The first digit is 1 and the next 0, so f=1 and U=1. At a completed
last run V is odd and 3-free. Thus P=V in full, not a partial factor.

The primitive identity and grouping follow by telescoping exactly as in
the stated definitions. Coefficients alternate with decreasing magnitude,
so 0<|C_bin|<=3^(k-1), n=O(B/log B), and log2 H=O(log B).
The ungrouped tuple is nondegenerate: switch-only subsums have a unique
least 2-valuation. If L is the largest switch monomial, the sum of all
monomials of either sign is at most L/(1-(2/3)^2)=9L/5. Here A=3L and
D>=2L, so a single endpoint cannot be cancelled; take complements for
subsets with both endpoints. Grouping preserves nondegeneracy.

The recurrence gives y_B<=2(3/2)^B-1. Since
D=2^(B-1)(y_B+epsilon_(B-1))/3^l,
we have D<=3^(B-l)<=3^B; the weaker M<=(4/3)3^B also suffices.
From M>=D and P=D/2^(B-1),

```text
log2(M/P^(3/2))
 >=(3/2)(B-1)-(1/2)log2 D
 >=(3/2-log2(3)/2)B-O(1).
```

Subtracting 4n+2log2 H leaves a positive linear term minus
O(B/log B+log B), which tends to infinity. No finite constant works
on this single fixed ordinary source. The endpoint price is fully paid.

Finite checks find C=1 true at B=64 and false already at B=128.
Longer checked prefixes also satisfy M/P>=n^n and M>=H, so the
necessary compressed large-parameter cutoff and coefficient price do
not rescue the generic conclusion. This refutes only the exact generic
statement above; the native source-conditioned tool is not refuted.
