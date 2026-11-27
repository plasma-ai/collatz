---
name: theory/models_computation/fixed_source_rigidity/L11280_periodic_defect_rank_obstruction/_proof
title: "L11280: proof"
desc: "Author proof of an initial defect can make a second source direction expensive."
tags: []
sources: []
created: 2026-10-29T04:26:09Z
updated: 2026-10-29T04:26:09Z
---

# L11280: proof

***

The (L+1) by (L+1) leading Hankel determinant of the changed word is
delta det(C): subtract the first row from the last and expand in column
zero, observing the cyclic permutation of the remaining L columns. Any
recurrence of length <=L would make that determinant zero. The recurrence
X^(L+1)-X holds at every starting index, so the prefix complexity is L+1.

For an integral row A write z_r=sum_(i congruent r mod L) a_i. Its kernel
equations are C z+delta a0 e0=0, since the sole changed entry is at k=i=0.
Therefore z=-delta a0 C^(-1)e0 and d divides a0. If ||A||_lambda<d, then
|a0|<d and a0=0, hence z=0.

The periodic rational orbit pi has initial value given in the statement.
The orbit starting at sigma=pi0-delta/p joins pi at time 1. If a0=0 and
z=0, grouping all subsequent evaluations by residue modulo L proves
f_sigma(A)=0. Alternatively sigma is the convergent negative sum

    sigma=-sum_(j>=0) c_j q^j/p^(j+1)<0.

The tail is nonzero because C is invertible. For G=X^(L+1)-X,
G(lambda)>0 and f_sigma(G)=0. Consequently f_s(G)=(s-sigma)G(lambda)>0
for s>=0, with weight lambda^(L+1)+lambda.

To certify d, invert F(X)=sum b_j X^j modulo X^L-1 over Q[X]. Reversing
the inverse coefficients gives C^(-1)e0, so the least common denominator
is unchanged. The evidence checks the inverse equation, the gcd of its
cleared coefficients with the denominator, and the retained denominator.
At L=512 it has 1545 bits; at L=1024 it has 3690 bits. Both exceed 8^L.
All rows below those radii therefore lie in one source hyperplane. The
argument makes no claim about arbitrarily large L.
