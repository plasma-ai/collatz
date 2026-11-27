---
name: theory/g2_divergence/L4380_charged_rational_small_sum/_proof
title: "Argument: A rational small-sum bound with the full exterior prime charge"
desc: "Fixed-dimensional Subspace-Theorem induction controls every nonzero rational linear sum using the minimum coordinate, projective height and the full outside-prime product."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:30:00Z
---

# Argument: A rational small-sum bound with the full exterior prime charge

***

## Product identity and published input

Work over Q with the places infinity,2,p. Each chosen list of q
linear forms is independent; the archimedean determinant is c_j!=0.
For the primitive integer tuple Y, the finite sup norms are one and
|Y_i|_infinity |Y_i|_2 |Y_i|_p=f_p(Y_i). Replacing the jth
archimedean coordinate by L supplies the factor |L(Y)|/|Y_j|.
The archimedean denominator is H^q. Common rational scaling leaves the
normalized product unchanged, proving the identity.

The published Theorem E in
[[../library/adamczewski_bugeaud_2007_digit_complexity/_index|Adamczewski--Bugeaud's normalized-height section]]
says that for fixed independent algebraic forms at finitely many places,
the rational tuples whose normalized product is at most
H^(-q-delta), delta>0, lie in finitely many proper rational subspaces.
Its Euclidean archimedean convention differs here by dimension constants;
shrinking the positive exponent absorbs those constants. This theorem
is an imported published premise, not proved by the finite evidence.

## Every exceptional subspace is discharged

Suppose the asserted lower bound fails. A sequence then has
F(x) H^epsilon tending to zero, where F=|L| C_p/R.
At bounded projective height there are finitely many rational projective
points, and F is a positive scale-invariant number at each point with
L!=0. Hence a violating subsequence has H tending to infinity.

Since |x_j|>=R, the product identity implies the Subspace-Theorem
inequality for this subsequence, with any sufficiently smaller positive
exponent. Pass to one fixed proper rational subspace and a nonzero
relation sum a_i x_i=0 there. Eliminate a coordinate with a_i!=0
from L and discard any remaining zero coefficients. At least one term
remains because L!=0.

For the resulting subtuple x', one has R(x')>=R(x) and H(x')<=H(x).
Also C_p(x')<=C_p(x): delete coordinates from Y and divide the new
gcd, both of which can only decrease the product of the outside-prime
parts. The new linear sum is the same L with a fixed rational coefficient
list. Therefore F(x') H(x')^epsilon also tends to zero. Induction on
q reduces to q=1, where H=C_p=1 and F=|c_1|>0. This contradiction
proves the assertion even on subspaces with exact partial cancellation.

## Normalization and controls

For dyadic coordinates let g_i be the outside-{2,p} part of each reduced
numerator and g_0 their gcd. Then C_p=product g_i/g_0^q.
In particular C_p(1,gamma_i p^k_i/2^l_i)=product_i f_p(gamma_i).
For target division by J, first form the tuple (1,gamma_i p^k_i/(J2^l_i)),
clear every denominator and divide its full gcd; J's other primes cannot
be silently omitted.

Replacing R by the maximum coordinate is false: (p^h,-p^h,1), with
all coefficients one, has L=1,C_p=1,H=p^h. For epsilon<1 the
purported maximum-coordinate bound fails. The theorem applies also with
p=5. It is an arithmetic consumer, not a map-specific orbit theorem.
There is no application to growing support without a new uniform theorem.
