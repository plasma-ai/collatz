---
name: research/models_computation/nonlinear_divisibility_reserves/inverse_history/hankel_estimates
title: "Integer Hankel elimination and its source-height limit"
desc: "An exact column identity exposes the determinant estimate needed; native carry minors refute a source-free exponential repair."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T21:45:32Z
---

# Integer Hankel elimination and its source-height limit

***

For the actual edge integers of the [joint arithmetic](joint_arithmetic.md),
qM_(j+1)-pM_j=delta_j=epsilon_(j+1)-epsilon_j. Let
H_m=(M_(i+j)) for 0<=i,j<m. In descending column order replace
C_j by qC_j-pC_(j-1). Each previous column is still its original value,
so exactly

```text
q^(m-1)det H_m=det[M_i | delta_i | ... | delta_(i+m-2)].
```

The recurrence bounds M_i<=lambda^i(M_0+1/115). The additive term is
necessary when delta=1. Hadamard's inequality gives

```text
|det H_m|<=sqrt(m)(M_0+1/115)(lambda*sqrt(m)/128)^(m-1).
```

The factor after M_0+1/115 has square
f_m^2=m^m p^(2m-2)/q^(4m-4). Its consecutive ratio is
((m+1)^(m+1)/m^m)*p^2/q^4, increasing by convexity of x log x.
Exact integer comparisons give the minimum at m=1672 and
2^2402 f_1672^2>=1. Hence for M_0>=2^1201 this estimate cannot
force a zero determinant at any order. This limits the estimate, not
the true determinants. Even at smaller heights, a few zero determinants
do not prove a finite-rank recurrence for a whole future word.

A hoped-for exponential bound on the difference-column minors is false.
[[theory/models_computation/L9911_native_hankel_minors/_index|L9911 constructs size N-1 minors of magnitude ((N+1)/4)^((N-1)/2)]]
for N=2^k-1. These preserve the alternating signs of nonzero carries and
are realized by positive native finite words. The exact examples at
k=2,3,4,5,7 include order 126 with a 316-bit determinant on a
254-block word with a 1777-bit source.

The counterfamily does not refute an estimate for an unusually long
compatible prefix from a small actual root. Such a source-conditioned
estimate, plus a rank-propagation or word-complexity consequence strong
enough to imply the root-credit floor, remains unproved. Discarding the
source size would repeat the refuted repair. Increasing a finite census
does not supply this missing uniform input.
