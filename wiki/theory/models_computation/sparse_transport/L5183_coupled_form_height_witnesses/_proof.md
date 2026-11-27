---
name: theory/models_computation/sparse_transport/L5183_coupled_form_height_witnesses/_proof
title: "Proof: Finite height failures and content gains for coupled forms"
desc: "Exact adjacent and pre-coupled forms refute uniform positive-margin claims; free coefficients and ternary saturation give a finite improvement only."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Proof: Finite height failures and content gains for coupled forms

***

Bit height means the bit length of a positive integer, not its exact
base-two logarithm. Every valuation below is certified by a nonzero
binary residue at precision strictly above that valuation.

For the adjacent construction solve, over Q, for P0,P1,P2 of degree
at most n such that P0+P1 T_Q(X)+P2 T_Q(q^2X) vanishes through
degree3n+1. After eliminating P0, the coefficient matrix has rank
2n+1 and one free coefficient in each retained case. Normalize that
free coefficient to1. Evaluate at x and put d_n=P2_n(x)-vP1_n(x).
Combining adjacent degrees as d_(n+1)L_n-d_n L_(n+1) gives AH-B,
where

\[
A=P1_nP2_{n+1}-P2_nP1_{n+1},\qquad
B=d_nP0_{n+1}-d_{n+1}P0_n.
\tag{1}
\]

Clear rational denominators, divide by the integer gcd, and choose A>0.
The retained cases have B>=0. At n=11, the maximum of the coordinate
bit lengths is4126 and the exact remainder valuation is4079, so even
the weaker maximum-height margin is negative. The coefficients, ranks
and evaluated primitive pair are recomputed by util/hermite_pair.py.

For a construction imposing the target relation before elimination,
write P1(X)=sum a_j X^j, P2(X)=sum b_j X^j, both of degree<=n.
At t>=n, divide the coefficient of P1 T_Q+P2 T_Q(q^2X) by
Q^(t(t-1)/2) and multiply by y^(2n), y=q^(2t). It becomes

\[
R(y)=\sum_{j=0}^n a_jq^{2j(j+1)}y^{2n-2j}
 +\sum_{j=0}^n b_jq^{2j^2}y^{2n+1-2j}.
\tag{2}
\]

For m>=n choose
R(y)=(alpha y+beta) product_(r=m+1)^(m+2n)(y-q^(2r)).
Recover a_j,b_j from the even and odd coefficients and choose alpha,beta
so P2(x)=vP1(x). Let P0 cancel degrees0 through m. The resulting
form vanishes through degree m+2n and evaluates to P1(x)H+P0(x).
Primitive clearing gives the stated n=m=16 sum height6982 and
valuation6735. At n=m=24 the corresponding numbers are14096,12759.
The evidence recomputes all36 cases with m/n in {1,2,3,4} and
n in {1,2,3,4,6,8,12,16,24}. Nonvanishing and positivity are
claims only for these finite cases.

For the free-coefficient construction replace the root range in (2)
by m+1,...,m+2n-e and multiply its root polynomial by each monomial
y^r, r=0,...,e+1. This gives e+2 raw triples
(a,b,d)=(P1(x),-P0(x),P2(x)-vP1(x)). With the first triple
(a0,b0,d0), use the e+1 pairs (d0*a-d*a0,d0*b-d*b0) and clear
each primitively. These pairs have exact target coupling. Compute their
integral span in Hermite form (a,b),(0,d), a,d>0,0<=b<d.
Membership of every generator and equality ad=gcd of all two-by-two
minors certify that this is the whole integral span.

For n=m=16,e=1 the minimum generator valuation is V=6355, and
v2(ad)=V, v3(ad)=21, a odd. The finite positive candidate routine
uses the Euclidean convergents and the neighboring semiconvergents at
sign changes and balanced weighted coordinates, as implemented in
util/form_lattice.py. It checks membership and positivity explicitly;
no optimality is claimed. Its candidate has sum bit height5533.

For p-saturation, if p divides d, replace d by d/p and reduce b modulo d.
Otherwise p divides a, and replace (a,b) by
(a/p,(b+hd)/p), h=-b/d mod p, then reduce b modulo d.
Each operation enlarges the lattice by index p and accounts for the
full p-primary index. At p=3, binary precision is preserved. After
21 divisions the specified candidate has height5515, hence margin840.
The same index and membership checks are run for all12 cases
n=m in {4,8,12,16}, e in {1,2,3}.

All required inputs are the exact rational parameters and finite degree
lists above. The executable evidence rebuilds each vector and checks its
nonzero remainder; no cached success file is an input. The finite
negative margins refute only the asserted all-degree margin for these
constructions. Favorable subsequences, unequal P1/P2 degrees, and a
structural positive-vector height bound after content cancellation
remain open. A negative rational control in L5180 explains why an
index calculation alone cannot establish that bound.
