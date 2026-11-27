---
name: theory/g1_tower/L10555_primitive_polynomial_evaluation_kernel/_proof
desc: "Evaluation at an odd half-integer has an exact primitive polynomial kernel."
tags: []
sources: []
created: 2026-10-28T22:35:00Z
updated: 2026-10-28T22:35:00Z
---

# theory/g1_tower/L10555_primitive_polynomial_evaluation_kernel/_proof

***

If f(beta)=0, each of its sixty integer coordinate polynomials vanishes
at a/2. The primitive polynomial2X-a divides each in Z[X], by Gauss's
lemma since gcd(2,a)=1. Thus f=(2X-a)g with g in O[X]^3.
At each node the scalar2x_k-a is nonzero and cancels from the homogeneous
condition. Hence g belongs to M_{D-1}. The converse is immediate.
This proof needs no unique factorization in O and inverts no prime.

Expand the coefficient square norm of (2X-a)g. Its diagonal contribution
is(a^2+4)||g||^2 and the cross term is -4a times the adjacent-coefficient
inner product, whose absolute value is at most||g||^2. This gives both
norm inequalities. On a rank-s real span all singular values therefore
lie between a-2 and a+2, and the covolume ratio on a rank-s lattice lies
between(a-2)^s and(a+2)^s.

The kernel is saturated because the image in F^3 is torsion free. For
v in that image choose an integral preimage f and its orthogonal minimum
real preimage f0. Their difference belongs to the real kernel. Express it
in the integral basis b_i and round each coefficient to a nearest integer.
Subtracting the resulting integral kernel vector leaves an integral
preimage with kernel displacement at most kappa. Orthogonality to f0
gives the square-sum bound. This is a coefficient-norm statement; it is
not a claim about the original weighted source quotient metric.

The finite mixed-graph tests check primitive index one at a3,h6,D4 andD5,
with kernel ranks40 and100. Their exact Gram computations verify the
multiplication distortion, the rounded-kernel bound and the source lift
normal equations. No useful cofinal covering bound is asserted.
