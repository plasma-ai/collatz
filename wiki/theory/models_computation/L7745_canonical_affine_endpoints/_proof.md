---
name: theory/models_computation/L7745_canonical_affine_endpoints/_proof
title: "Canonical affine endpoints do not pay renewal: proof"
desc: "Exact forward and inverse guards give the rectangle and the canonical-prefix counterexample."
tags: []
sources: []
created: "2026-10-28T09:30:00Z"
updated: "2026-10-28T09:30:00Z"
---

# Canonical affine endpoints do not pay renewal: proof

***

For any finite g/h word W write

    W(A)=(P A+C)/D,  P=81^G, D=2^(6G+H).

**Canonical rectangle.** There is one pair (r,R) with
0<r<=D, 0<R<=P such that every positive integral path along W is

    A=r+jD,  W(A)=R+jP,  j>=0.                          (5)

With at least one g both upper inequalities are strict. The same
statement holds for (81,-65) and (625,203).

For positive offsets, take the positive residue R=C D^(-1) modP and
work backwards. A fractional intermediate has negative 3-adic (or
5-adic) valuation, which cannot be repaired by subsequent inverse h
or g moves; final integrality therefore forces every intermediate
integer. Every integral inverse g from a positive integer is positive:
(64y-c)/a>-1 for c=65,a=81 or c=203,a=625, and its numerator cannot
be zero. Inverse h is multiplication by two. Hence r=(DR-C)/P>0,
and C>0 gives r<D. For the signed offset start with the least positive
forward source residue; forward integrality similarly forces the
dyadic guards, positivity is preserved, and C<0 gives R<P. When a g occurs, C is not divisible by the multiplier prime, so R<P.
The source r=D cannot execute its first g after its initial halvings;
thus r<D also in the signed case. Uniqueness
and (5) follow from gcd(P,D)=1. Pure h words have (r,R)=(D,1).

This is an exact guard statement about one source, not a relaxed
word language. It shows why the proposed least-residue test cannot
charge renewal. Once 0<A<D, the endpoint is automatically R. For example 12126966479 follows g^6 to 49840506434; both canonical
smallness inequalities hold.

**Stronger repair attempted.** Track the ternary residue quotient
floor(A_t/81^G) and, on a tie, use the old checkpoint rank. The quotient
alone stalls already at 15->g20->h10, with quotient zero on the last
edge. The checkpoint repair also fails, with the entire prefix retained.

Every positive B coprime to three has a legal incoming word with
P=81^G>B and canonical positive source r<D. To construct it choose G
large enough and repeatedly choose 0<=k<162 such that

    64*2^k B-65 = 81 mod243.

Then B'=(64*2^k B-65)/81 is positive and 1 mod3, and the forward
block g h^k takes B' to B. The choices exist because 2 has order
162 modulo 243: v3(4^m-1)=1+v3(m) proves the order, which equals
the number of units. For completeness, cubing 1+3^e u with e>=1
and 3 not dividing u increases the valuation of its difference from
one by exactly one; raising to an exponent coprime to three leaves
that valuation unchanged. Starting from 4=1+3 proves the identity.
An exponent giving 2^k=1 mod243 is even, k=2m, and therefore has
81 dividing m; the least such k is 162.
Repeating the inverse construction gives the full word. Its positive
carry and P>B give r/D<B/P<1. No source is changed midway.

For B=33884033962703, the retained unpaid H^2 source, the retained constructor
constructs one 782-bit source and a 787-native-step prefix with G=8.
At B and its next g target the new quotient is already zero, but
the combined ranks are

    (0,0,0) -> (0,34346322809551,3).

The exact exit repair supplies clocks 9,8,7 at 2B,B,g(B), and all
21 tested incoming halving prefixes retain that source's actual exit.
Increasing G to 9,12,24 puts the same bad B after 12,31,107 bits
past the original source's highest bit. The general construction gives
arbitrarily long such zero-tail margins.

Every infinite subsystem path eventually has a ternary-unit top, since
one g step creates a unit and halvings preserve it. Therefore termination
from *all* canonical exhausted-prefix endpoints would already establish
SubC(U). The locus is not a reduced set of future states. Full prefix
information may still support a better rank; this lemma does not exclude
it, nor all finite comparisons.


The code for the positive source construction and the exact failed rank is
`research/models_computation/automatic_order_compatibility/hull_compatibility/evidence/util/quotient_lift.py`.
Its inputs retain every source, endpoint and word. Since r/D<B/P,
log2(D)-bit_length(r)>log2(P/B)-1. Increasing G therefore gives arbitrarily
many zero source bits before this same endpoint, with a different initial
positive source for each chosen finite prefix. No infinite integer execution
is inferred from this family.
