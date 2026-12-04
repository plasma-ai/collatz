---
name: research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/family_bounds
desc: "One-block finite coverage and conditional external corollaries of the two-block bound."
tags: []
sources: []
created: 2026-10-28T13:33:53Z
updated: 2026-10-28T13:33:53Z
---

# research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/family_bounds

***

## One-block certificate

For w=(1^(K-1),e), K>=2, e>=2, A=K+e-1 and D>0, the original block
numerator is Dq=2^(e-1)-1. If D>=2^(A-K), then 0<q<1 and u-e_q gives
an even literal residual of mass at most six. For fixed K,
D/2^(A-K)=2^K-3^K 2^(K-A) increases with A. The evidence checks the
least positive-D weight for each 2<=K<=4000. That is finite coverage.

## Explicit external input, retained conditionally

The first Theorem 3 on printed page 12-05 of Ellison's *On a Theorem of
S. Sivasankaranarayana Pillai* states

    |2^a-3^b|>2^a exp(-a/10),
    a not in {1,2,3,4,5,6,7,8,9,10,11,13,14,16,19,27}.

The [[../library/ellison_1971_theorem_pillai/_index|source record]] identifies
the statement and its unresolved proof-reading qualification. The bound
is not re-derived here and is not an unconditional premise of any of
L9651--L9656.

Conditionally on that bound, for K>=18 the least positive-D weight is
A>=29 and A<2K. Hence delta=D/2^A>exp(-K/5)>2^-K, giving the one-block
inequality. Larger A follows by monotonicity; K<=17 is checked exactly.
For a thin two-block word K>=18, A<7K/4 gives

    delta>exp(-7K/40)>2^(1-K/3).

For the last comparison, 2/3<log 2<3/4 gives
K(log(2)/3-7/40)>17K/360>log 2 for K>=18. L9656 then gives the
mass-six literal residual. The finite K<=17 cases are certified separately.
This proves the implication from the stated external estimate, not an
unqualified all-length cycle exclusion. Arbitrary interleavings have
additional forcing terms and partial products; adjacent blocks in a
longer source do not satisfy the two-block closing equations.
