---
name: theory/models_computation/L11248_primitive_bm_height_bound/_refutation
title: "An exact minimum-order counterexample"
desc: "Rational BM, a full-rank smaller-order window matrix and explicit integer replacement rows isolate the failed coefficient bound."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# An exact minimum-order counterexample

***

This is an author-recorded finite refutation. Generate 119 signs from
a_0=1 by h_j=2(a_j mod2)-1 and a_(j+1)=(3a_j+(a_j mod2))/2. This is
only a specification of the sign word. Its native realization below uses
a different, fully paid source.

Apply precisely the rational recursion in the
[[theory/models_computation/L11248_primitive_bm_height_bound/_index|statement]].
The primitive forward polynomial has order L=60 and norm

    B=3239347386781075149195592111205180510471763554875990940,
    B^2 > 61^61.

All coefficients and all signs are retained in
`evidence/assets/counterexample.json`. The checker recomputes the entire
rational recursion, denominator clearing and primitive content. It verifies
all 59 length-61 window equations. The 60 by60 matrix
(h_(s+i))_(0<=s,i<60) has rank 60 over Q, so no nonzero degree-at-most-59
polynomial can annihilate all its windows. Thus the witness's minimum order
really is 60; its excessive norm is not a nonminimal-order artifact.

The native source t_0 is the positive integer in the same asset. It is
constructed from the full 193-letter sign prefix using

    E=sum_(j=0)^192 ((17-h_j)/2)243^(192-j)128^j,
    t_0=243^(-193)E mod128^193,

with the least positive representative. The exact native recurrence is
t_(j+1)=(243t_j-(17-h_j)/2)/128, and b_j=230t_j-17. The evidence checks
all 193 transitions, integrality, positivity and b_j=213 modulo230. In
particular the counterexample's first 119 signs belong to one ordinary
positive original n=36t_0-5. No infinite realization is claimed.

## What survives

The degree-60 contact matrix has 59 rows and 61 columns. Its complete integer
kernel has a reduced pair of rows, retained explicitly, with norms

    509310636989818 and 909400966472774.

Both have degree 60 and annihilate every one of the 59 windows. The checker
verifies their linear independence, primitivity and exact norms directly;
it need not repeat the lattice reduction that found them. The pair was
constructed by unimodular HNF followed by integer lattice reduction. Neither
row is claimed optimal, and no cofinal estimate follows.

The counterexample refutes only the claimed bound for the selected BM
polynomial. The existential Cramer--Hadamard bound
(L+1)L^(L/2), proved in the
[[research/models_computation/source_arithmetic_tools/logarithms/zero_rows|recurrence-order analysis]],
remains valid. A minor construction chooses its row; its bound cannot be
assigned to another chosen row without an additional argument. Native
source-conditioned selection and original affordability are still due.
