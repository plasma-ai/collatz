---
name: theory/models_computation/growing_burst_arithmetic/L8219_binary_nonjump_skew_family/_proof
title: "Proof of L8219"
desc: "A rank-three algebraic tail forces an exponentially short dual vector."
tags: []
sources: []
created: "2026-10-29T01:20:00Z"
updated: "2026-10-29T01:20:00Z"
---

# Proof of L8219

***

All logarithms are natural. Let N>=20, L=floor(3N/4), d=N+1-L, and

    Q=1-X+X^2-X^3=(1-X)(1+X^2),
    H=1-X+2X^2-X^3=Q+X^2,
    F_N=X^L H/Q=X^L+X^(L+2)(1+X)/(1-X^4).

Its coefficients e_j are binary. Use them on the whole window.
The universal inverse assertion here quantifies over every binary word
at each sufficiently large N, with a threshold uniform over the words.
This N-dependent family can refute that assertion; it is not one ordinary
infinite source. It does not refute a threshold depending on one fixed
infinite word.

### No weak jump

If deg U,deg V<=delta<=L+2, V(0)!=0, and
F_N=U/V mod X^(delta+L+4), then UQ-V X^L H has degree at most
delta+L+3 and vanishes to higher order. It is identically zero.
But gcd(H,Q)=1 because H-Q=X^2 and Q(0)=1. The reduced numerator
of F_N has degree L+3, a contradiction. There is no weak jump for every N>=20.

### Rank-three tail

For A=sum_(i=0)^N a_i X^i in Lambda=ker_Z T, coefficients c_s of
AH/Q vanish for d<=s<=N. Therefore

    a_s-a_(s-1)+2a_(s-2)-a_(s-3)=0, d+3<=s<=N.

The tail (a_d,...,a_N), of length L, satisfies an order-three recurrence.
The tail-zero subspace is exactly A=QB with deg B<=d-4: if deg A<d,
the three zeros c_d,c_(d+1),c_(d+2) propagate forever by Q; thus Q|AH,
hence Q|A. The converse is immediate by degree.

The kernel has dimension at least d and its tail-zero subspace dimension
d-3. The tail image has rank at least3 and at most3. Thus T has full row
rank, dim Lambda=d, and its integer tail image is a rank-three lattice.
It need not be primitive.

### Every nonzero integer tail is long

The characteristic polynomial is f(Z)=Z^3-Z^2+2Z-1. It is irreducible:
neither possible rational root1 nor-1 is a root. Its derivative is positive,
so it has one real root lambda. Its reciprocal beta0=1/lambda satisfies

    beta0^3-2 beta0^2+beta0-1=0,
    7/4<beta0<9/5.

The complex roots gamma,conjugate(gamma) of f have modulus sqrt(beta0).
For a recurrence state s_j=(a_j,a_(j+1),a_(j+2)), set

    ell_z(s_j)=a_j+(z^2-z)a_(j+1)+z a_(j+2).

Then ell_z(s_(j+1))=z ell_z(s_j). For a nonzero integer state,
ell_lambda is a nonzero algebraic integer, since its polynomial in lambda
has degree at most2. Its norm is a nonzero integer.

Let H_a be the tail's largest absolute coordinate and t=L-3. Bound the
contracting embedding at the initial state and both expanding embeddings
at the terminal state. The coefficient absolute sums are<3 at lambda
and<6 at gamma, giving

    1 <= |Norm ell_lambda(s_d)| < 108 H_a^3 beta0^(-t).

Consequently every nonzero tail has Euclidean length greater than

    rho_L=(7/4)^((L-3)/3)/6.

### A short dual vector

Disjoint radius-rho_L/2 balls give tail-lattice covolume at least
pi*rho_L^3/6. Its dual covolume is at most6/(pi*rho_L^3).
The elementary Minkowski ball bound (pigeonhole a half-radius ball modulo
the lattice) gives a nonzero dual vector of length at most
(36/pi^2)^(1/3)/rho_L<3/rho_L.
Pad it with zeros outside the tail and orthogonally project onto span Lambda.
Its pairings with Lambda remain integers, it is nonzero because the tail
image has rank3, and its norm cannot increase. Hence

    skew_N >= (7/4)^((L-3)/3)/18.                 (CF)

Thus that uniform eventual binary inverse assertion is false for every
0<c0<(1/4)log(7/4)=0.13990394698...
This exceeds the proposed alphabet calibration
cap(2)=(3/4)log2-log(3/2)=0.11439527731...
That calibration is refuted by an unbounded proved family,
not by extrapolating a finite table. Using beta0 instead of7/4 sharpens
the bound, but is unnecessary.

A useful uniform inverse assertion remains open: this does not exclude a useful
c0 between0.139904 and1.441798.
