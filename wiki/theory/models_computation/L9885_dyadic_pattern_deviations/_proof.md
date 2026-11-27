---
name: theory/models_computation/L9885_dyadic_pattern_deviations/_proof
desc: "Author-recorded argument, with exact scope and remaining limitations."
tags: []
sources: []
created: 2026-10-28T04:00:00Z
updated: 2026-10-28T04:25:28Z
---

# theory/models_computation/L9885_dyadic_pattern_deviations/_proof

***

For d>=3 the powers
of three modulo 2^d are exactly the residues congruent to 1 or 3 modulo
eight: the group has order 2^(d-2), by v2(3^(2^j)-1)=j+2 for j>=1.
Multiplication by five supplies the other coset. A cyclic block of k
ternary digits in the expansion of a/2^d has value floor(3^k x/2^d) for
one of those remainders. The interval formula in the statement is therefore
exact, including its ceiling endpoints. Every such vector c has total
2^(d-2) and equal incoming/outgoing mass at every (k-1)-word.

The graph has 3^k edges and 3^(k-1) vertices and is strongly connected.
Its divergence equations have rank 3^(k-1)-1. The total-mass equation is
independent, so the zero-total balanced space V has dimension
3^k-3^(k-1)=2*3^(k-1).

For the finite range k=1,...,6, the checker constructs the integer matrices
from the formula and computes ranks 2,6,18,54,162,486 over the rationals.
It also verifies that the sum of the two-coset rows is exactly zero in
every coordinate. This finite exact linear algebra is the certificate
for the claimed bounded range; a floating numerical rank would not suffice.

If vectors v_1,...,v_m span V and sum to zero, each -v_i is the sum of
the others with nonnegative coefficients. Their nonnegative cone is
therefore a vector subspace containing their linear span, hence equals V.
In particular every linear functional nonzero on V is strictly positive
on at least one of these directions. This last implication is used to
test H times a signed centered-pattern readout.
