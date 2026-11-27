---
name: theory/models_computation/fixed_source_rigidity/L11324_finite_alphabet_overconvergence/_proof
title: "L11324: Finite-alphabet polynomial-cleared overconvergence — proof"
desc: "A finite alphabet forces eventual periodicity whenever a nonzero polynomial clears the series to radius greater than one."
tags: []
sources: []
created: "2026-10-30T03:38:30Z"
updated: 2026-10-30T03:49:24Z
---

# L11324: Finite-alphabet polynomial-cleared overconvergence — proof

***

Write h(X)=sum_(i=0)^d h_i X^i and divide out its initial power of X,
so h_0 is nonzero. For n>=d the coefficient of h f is

    b_n=sum_(i=0)^d h_i e_(n-i).

These coefficients belong to the finite subset
{sum_i h_i a_i:a_i in A} of K. Radius greater than one implies b_n
converges to zero. A finite subset of a valued field has a positive
minimum norm among its nonzero elements, so b_n=0 for all sufficiently
large n. No integrality of h_i or b_n is needed.

If d=0, the sequence is eventually zero. If d>0, the equality b_n=0
and h_0 nonzero determine e_n from the preceding d symbols. Only
finitely many such d-tuples occur. Once the homogeneous recurrence
holds, a repeated tuple has identical future tuples, and the actual
sequence eventually cycles. This proves eventual periodicity.

Conversely, an eventually periodic sequence has a polynomial initial
part followed by a periodic block divided by 1-X^P. Multiplication by
1-X^P clears it to a polynomial, whose radius is infinite. This proves
the equivalence.

For C_2 the same argument applies with arbitrary coefficients in C_2.
If an asserted meromorphic continuation on a larger disc admits a finite
polynomial pole-clearing factor on a centered disc of radius greater
than one, it therefore satisfies the forward implication. The explicit
pole-clearing hypothesis is the exact analytic input being consumed;
no assertion about every capacity method or unrelated change of variables
is part of the theorem.

The [[research/models_computation/source_arithmetic_tools/rigidity/type_refinements/limits|positive-source analytic application]]
explains why forcing this condition on a hypothetical native survivor
would be an exclusion theorem. Its contradiction with that survivor is
not itself a refutation of a conditional continuation strategy.
