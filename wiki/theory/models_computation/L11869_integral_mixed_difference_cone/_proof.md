---
name: theory/models_computation/L11869_integral_mixed_difference_cone/_proof
desc: "The finite mixed-difference cone has a unimodular canonical basis, so integer polynomials in its real cone have nonnegative integer canonical coordinates; proof."
tags: []
sources: []
created: 2026-10-29T14:06:49Z
updated: 2026-10-29T14:06:49Z
---

# theory/models_computation/L11869_integral_mixed_difference_cone/_proof

***

**Standing.** Author-recorded, with no independent verification.

For Q=0 the basis is 1,x,...,x^D. For Q>0 consider a generator
x^j(x-1)^q with q<Q and put k=Q-q. Finite Taylor division gives

    x^j(x-1)^q
      =sum_(h=0)^(k-1) binom(j,h)(x-1)^(q+h)
       +(x-1)^Q sum_(a=0)^(j-k) binom(j-1-a,k-1)x^a.

Here binom(j,h)=0 for h>j and an empty sum is zero. The identity
follows by induction on j from x=1+(x-1), or by multiplying the
Taylor remainder by (x-1)^k and telescoping. Every coefficient on
the right is a nonnegative integer. Every term has degree at most
j+q, so it belongs to the stated finite basis. Generators of order
Q are already basis elements.

Consequently the original cone is contained in the cone of this basis;
the reverse containment holds because every basis element was an
original generator. In order of increasing degree the basis has one
monic polynomial at each degree 0,...,D. Its coefficient matrix is
integral triangular with diagonal one, hence has an integral inverse.
An integer polynomial has integer basis coordinates. If it lies in the
real cone, uniqueness of these coordinates makes them nonnegative.

At r=9/8 every basis element evaluates to r^j 8^(-q)>=8^(-Q).
A nonzero integer member has at least one coordinate at least one,
giving the evaluation lower bound.

This integrality statement does not bound the coordinates of a primitive
kernel ray. A numerically small normalized real ray still owes its full
integer coefficient height when used as a source certificate.
