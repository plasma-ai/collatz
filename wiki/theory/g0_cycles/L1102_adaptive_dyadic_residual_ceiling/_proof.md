---
name: theory/g0_cycles/L1102_adaptive_dyadic_residual_ceiling/_proof
title: "A valuation ceiling for every dyadic residual pivot: proof"
desc: "Complete author argument with its hypotheses, controls, and remaining scope limits."
tags: []
sources: []
created: "2026-10-24T00:00:00Z"
updated: 2026-10-24T13:00:36Z
---

# A valuation ceiling for every dyadic residual pivot: proof

***

Consider an exactly divided fixed-point residual Q_a/2^M.
Fix any positive odd integer n>1, with original offset one. Write

    b=v_2(3n+1),  Q_a=(2^a-3)n-1,  e=v_2(Q_b).

No Q_a is zero: (2^a-3)n=1 would force n=1,a=2. Comparing the two terms
in Q_a=2^a n-(3n+1) gives the complete classification

    v_2(Q_a) = min(a,b),  if a != b;
    v_2(Q_b) = e >= b+1.                              (V)

The last inequality follows because Q_b=2^b(n-n_1), where
n_1=(3n+1)/2^b and both n,n_1 are odd.
Thus e is the largest possible valuation over all powers-of-two pivots,
not merely a finite searched range. After a prefix with A_P>e, no
adaptive choice c=2^a makes Q_a/2^A_P integral.

The exact loss point is visible in the actual first block. If the
initial maximal constant-valuation block is b^L and the next valuation
is b' != b, then

    e = bL + min(b,b').                               (VB)

To prove this, put d=2^b and follow the original integer orbit to n_L.
Iteration of

    (d-3)n_{j+1}-1 = (3/d)[(d-3)n_j-1]

gives v_2(Q_b(n))=bL+v_2(Q_b(n_L)); apply the unequal-valuation case
of (V) at n_L. This gives failure during or immediately after the
next block, whenever the remaining prefix has crossed that length.

For a small unit-offset finite-trajectory check, 7 has valuations
1,1,2,... through 7,11,17,13,... . Here b=1,L=2,b'=2 and e=3.
After the third odd step, A_P=4, no dyadic pivot can retain the exact
integral quotient. Similarly 13 has first valuations 3,4 and e=6;
its second odd step has A_P=7. These are local integer controls, not
assertions that 7 or 13 is a nontrivial periodic point.

**Standing:** (V)--(VB) proved. Allowing arbitrarily large dyadic pivots
does not repair exact homogeneous integral contraction.

## Arbitrary even pivots repair integrality but expose a modular orbit

An explicit repair of (V) is to drop the power-of-two condition. For
each M>=1 choose the unique odd k with

    1<=k<2^M,   kn=1 mod 2^M,
    c=k+3,      z_M=(kn-1)/2^M.

For n>1 odd, z_M is an integer with 0<z_M<n. This supplies the desired
first smaller nonzero integer, even when c is no longer dyadic.
However it is precisely

    z_M = the least positive residue of -2^(-M) mod n,
    z_(M+1) = [z_M+n*(z_M mod 2)]/2.                  (I)

The first formula follows by reducing 2^M z_M=kn-1 modulo n;
the bounds select its unique representative. The second is the
unique halving lift in (0,n). When z_M is odd it strictly increases,
and when even it halves. The sequence is periodic in M modulo the
multiplicative order of 2 modulo n. It is not a terminating order.

At n=7 the first four triples (M,k,z_M) are

    (1,1,3), (2,3,5), (3,7,6), (4,7,3).

The increase 3->5 occurs even at the first two actual shortcut-prefix
lengths of the unit-offset orbit of 7. Again this tests the asserted
local normalization; it is not a positive periodic counterexample.

One could instead exchange the modulus n for the smaller z_M using
the Bezout relation kn-2^M z_M=1. Nothing in that relation transports
the original cycle word. This missing admissibility can be located
exactly for a global affine change of coordinate. For
f_(2^a)(x)=(3x+1)/2^a, set

    H(x)=(kx-1)/2^M,
    H f_(2^a) H^(-1)(z)
       = [3z+(k+3-2^a)/2^M]/2^a.                     (AC)

The new offsets depend on a and need not even be integers; mapping
the initial point to an integer does not make all transformed points
integers. More generally, for H(x)=alpha*x+beta, the conjugated
offset is alpha+(2^a-3)beta. Retaining offset one for two distinct
valuations forces beta=0 and alpha=1. Only the identity affine
conjugacy preserves both original branches. A constant-valuation
positive integer cycle is already the trivial fixed odd point 1.
Even replacing a single conjugated branch by a whole finite odd-step
word does not avoid this functional obstruction: its slope would have
to satisfy 3^k/2^ell=3/2^a, which forces k=1,ell=a. This statement
concerns equality of branch maps, not just equality at one orbit point.

**Standing:** the non-dyadic repair produces a smaller integer but
its proposed stepwise decrease is false by (I). A nonidentity global
affine conjugacy into the original same-branch unit-offset class is
impossible by (AC). A different word, piecewise coordinate operation,
or conductor-changing construction is not excluded; none is built here.
