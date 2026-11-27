---
name: theory/models_computation/weak_proper_interpretations/L5343_infinite_family_rate_boundary/_proof
desc: "Author argument with exact hypotheses, positive-integer comparisons, and explicit scope."
tags: []
sources: []
created: 2026-10-27T03:07:43Z
updated: 2026-10-27T03:07:43Z
---

# theory/models_computation/weak_proper_interpretations/L5343_infinite_family_rate_boundary/_proof

***

## Infinite family with uniform defect zero

For j>=1 set U_j(w)=j+|w|/j. Every suffix increment is exactly |v|/j,
so the entire family has increment defect zero. Its fair rate and its
minimum asymptotic rate are both 1/j. However

    inf_j U_j(w) >= 2 sqrt(|w|).

The inequality follows from (sqrt(j)-sqrt(|w|/j))^2>=0. The infimum is
finite (take j=1), is attained since j+|w|/j tends to infinity with j,
and is uniformly proper. Nonetheless inf_j(1/j)=0.

The baseline values U_j(empty)=j are not uniformly bounded. A common
defect bound supplies neither a uniform bound on them nor all constants
in a simultaneous active-index block estimate. Thus the positive-rate
inference valid for a finite lattice expression cannot be extended on
the strength of a uniform defect bound alone.

This value is not weak: b(3)=1 and b(5)=01, and direct minimization gives
W(3)=2<W(5)=3. It therefore does not disprove an exclusion theorem for
infinite infima satisfying *both* weak inequalities. That question is open.

## Sublinear defect is also insufficient for positive rate

The value V(w)=sqrt(|w|) is uniformly proper and has fair rate zero.
For |u|+|v|=N its defect has magnitude
sqrt(|u|)+sqrt(|v|)-sqrt(N)<=sqrt(N). The defect is unbounded, as
seen at equal lengths. This is another failure of the positive-linear-rate
inference, not a Collatz certificate: again the value increases at 3->5.
