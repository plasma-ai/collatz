---
name: theory/models_computation/burst_compression/L12111_primitive_circuit_specialization/_proof
title: "Primitive circuit specialization and coefficient bounds — argument"
desc: "A fixed nonsingular minor gives the point basis; polynomial division and Mahler measure give its conditional height bound."
tags: []
sources: []
created: 2026-10-29T09:35:00Z
updated: 2026-10-29T09:35:00Z
---

# Primitive circuit specialization and coefficient bounds — argument

***

Use the [statement](_index.md). For each k outside J, order the n+1 columns
of S=J union {k}. The coordinate of Delta^k in position j is the determinant
obtained by deleting that column, with the alternating cofactor sign. Expanding
a determinant with a repeated row proves T Delta^k=0. Its k-coordinate is
plus or minus det T_J, hence is nonzero. Dividing the coordinates by their
common gcd in the unique factorization domain Z[Y] gives an integral vector
b^k with Tb^k=0.

Because g_k divides det T_J and det T_J(q) is nonzero, g_k(q) is nonzero.
In particular b^k_k(q) is nonzero. For another index l outside J, l != k,
the l-coordinate of b^k is zero. The restrictions of the b^k(q) to the
complement of J therefore form a diagonal matrix with nonzero diagonal.
They are independent. Rank T(q)=n makes the kernel dimension m-n, so these
vectors form its full rational basis.

This argument tolerates new dependencies on smaller supports at q. For
example, the matrix with rows (1,0,1) and (0,9Y-8,1) has rank two at
q=8/9 and point kernel spanned by the second coordinate vector. Its second
column is nonzero over Q(Y). Its cofactor vector is

    (-(9Y-8), -1, 9Y-8),

whose specialization still spans that point kernel. Thus preservation of the
rank on each point-circuit support is unnecessary.

For the height estimate, define the Mahler measure of a nonzero polynomial
P(Y)=a product_j(Y-alpha_j) by

    M(P)=|a| product_j max(1,|alpha_j|).

It is multiplicative, and M(g)>=1 for every nonzero g in Z[Y], since its
nonzero integer leading coefficient has absolute value at least one. If g
divides P in Z[Y], then M(P/g)<=M(P).

Removing the monomial Y^ord P leaves the same coefficient norm and measure.
If its degree is d=deg P-ord P, expansion of its d linear factors gives

    ||P||_1 <= |a| product_j(1+|alpha_j|) <= 2^d M(P).

The unit-circle mean of log|Y-alpha| equals log max(1,|alpha|): for a root
inside the circle, expand log(1-alpha/Y) and take real means; for a root
outside, factor out alpha and use the same expansion. The boundary case
follows by the integrable logarithmic limit. Adding over roots gives the
unit-circle mean formula for log M(P). Concavity of log, followed by
Parseval, therefore yields

    M(P) <= (mean_theta |P(exp(i theta))|^2)^(1/2) = ||P||_2.

If T has only zero or signed-monomial entries, each n by n determinant is a
sum of at most n! signed monomials, so its coefficient l1 norm is at most n!.
For a nonzero cofactor coordinate Delta^k_j,

    M(b^k_j) = M(Delta^k_j)/M(g_k)
             <= M(Delta^k_j) <= ||Delta^k_j||_2 <= n!.

The coefficient bound follows from the preceding factor estimate. A common
monomial shift changes neither that norm nor that measure. Nothing here
bounds the coordinate spans or proves that the fundamental circuits generate
the full integral polynomial kernel module.

## Scope

The proof is generic polynomial algebra and uses no positive-integer orbit.
The positive-three source and its full native denominator enter only in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/circuits|the separate application]]. The finite coefficient and specialization checks
there illustrate the construction; they do not replace this general proof or
establish its missing cofinal degree hypothesis.
