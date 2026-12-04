---
name: theory/models_computation/L9718_integer_grouped_selector/_proof
title: "Integer normalization and the exact grouped selector"
desc: "An ordinary P/Q cut has a positive integral normalized coordinate; all grouped recovery choices reduce to prime-power homogeneous-sum divisibility."
tags: []
sources: []
created: 2026-10-29T07:50:00Z
updated: 2026-10-29T07:50:00Z
---

# Integer normalization and the exact grouped selector

***

Put P=12122,Q=1212122, with exponent words in application order.
Ordinary means one closed orbit of positive odd integers with exact native
valuations; complete height includes every production 3x+1. In a positive
mixed source all cuts exceed c=319/13: below c both returns increase, and
neither crosses from above c to below it.

## Integral normalized cuts


The source returns are

    P(x)=(243x+319)/256,
    Q(x)=(2187x+3767)/2048.

Their determinant is

    13*3767-319*(-139)=93312=2^7*3^6.

Every positive mixed P/Q cycle has x>c=319/13 at its macro cuts.
At every cut of an ordinary such cycle define

    z=(13x-319)/93312.

Direct conjugation gives

    P_z(z)=243z/256,
    Q_z(z)=(2187z+1)/2048.

The denominator of z divides 93312 because x is integral. The complete
closed transformed word has integer numerator and denominator dividing
D=2^E-3^n, which is coprime to six. Hence z is an integer, and x>c
makes z positive. Reduction of 13x=93312z+319 modulo13 gives

    z=10 modulo13,       x=(93312z+319)/13 >=71803.

Conversely, a positive integral closed orbit of these two transformed
maps with z=10 modulo13 gives an ordinary P/Q source. P preserves this
class; Q acts as z ->6z+2 modulo13 and fixes10. The recovered macro cuts
are positive odd integers. Each macro equation with odd endpoints
forces the displayed intermediate exponents to be exact. Equivalently,
forward dyadic and backward triadic denominator divisibility around
the closed original word gives all intermediate integers and oddness.

For a transformed cycle having q Q-letters, closure modulo13 gives

    (6^q-1)(z-10)=0 modulo13.

The order of6 modulo13 is12. Thus q not divisible by12 forces the
required class even if it was not assumed. When12 divides q, removing
the residue-class condition would be a stronger problem, with no
claimed implication from Collatz. The residue-constrained transformed
exclusion is exactly the ordinary P/Q exclusion and is implied by L526.

## Exact recovery within the grouped family

Write p=2187, q=2048 and K_h=(p^h-q^h)/(p-q). Suppose every Q-run
length is divisible by h>=2. The L9705 split i, 1<=i<h, uses

    H_i(x)-x = q^i*K_(h-i)*(13x-319)/(243*K_h)
             = 384*q^i*K_(h-i)*z/K_h.

Since K_h is coprime to six and
gcd(K_h,K_(h-i))=K_gcd(h,i), the reduced denominator of the
coefficient multiplying z is exactly

    J_(h,i)=K_h/K_gcd(h,i).

For an ordinary source the target is integral if and only if
J_(h,i) divides z at a grouped cut. This is an actual quotient test,
with no coprimality assumption on the complete conductor. The positive rational closure, both counts and full-height argument in
[[theory/models_computation/L9705_expansion_run_splitting/_proof|L9705]]
are independent of its sufficient coprimality gate. Once this exact
integrality test passes, its ordinary recovery and strict complete-height
decrease apply. Divisibility is invariant across P and Q^h grouped edges:
P multiplies by a unit modulo J, and the Q^h translation is divisible
by J. Checking one grouped cut is enough.

Let g be the gcd of all Q-run lengths in the mixed cyclic source.
For the selector, evaluate z at a P-letter input, for example a greatest
macro cut; this is a grouped cut for every available h.
There exists an integral target among *all* L9705 choices h|g,
1<=i<h, if and only if for some prime power ell^a dividing g,

    F_(ell,a)=K_(ell^a)/K_(ell^(a-1)) divides z.

The successful constructor can be chosen with h=ell^a and
i=ell^a-ell^(a-1). This supplies a finite exact selector for the
whole grouped family, rather than only its conductor-coprime part.

To prove necessity, put d=gcd(h,i)<h and choose a prime ell with
v_ell(d)<v_ell(h)=a. Then d divides h/ell, so
K_h/K_(h/ell) divides J_(h,i). Write h=ell^a*m with ell not
dividing m, and put A=p^(ell^(a-1)), B=q^(ell^(a-1)). Modulo
F=F_(ell,a), B is a unit, t=A/B satisfies t^ell=1 and
1+t+...+t^(ell-1)=0. Multiplication of the indices by m permutes
the residues modulo ell, so

    1+t^m+...+t^(m*(ell-1))=0 modulo F.

Consequently F divides (A^(ell*m)-B^(ell*m))/(A^m-B^m), which
is K_h/K_(h/ell). Thus F divides J_(h,i), and hence z.
Sufficiency is the displayed choice of h,i. No distribution of prime
factors of z, no conductor heuristic, and no rational surrogate is used.

What remains open is whether an ordinary globally least source outside
the boundary-profile domains must pass one of these tests or possess
another supplier. The formula does not force any factor to divide z.
Finite ordinary native segments can miss every available grouped test;
their failure is a failure of local sufficiency, not an ordinary cycle.

## A stronger ordinary peak cylinder

Let X be a greatest source macro cut and Z its normalized integer.
It follows Q and is followed by PP. The latter follows from
(243/256)*(2187/2048)>1: following a greatest cut by P,Q would
exceed that cut in centered coordinates, including the positive Q
translation. Integrality therefore gives

    Z=0 modulo2^16,
    Z=2^(-11) modulo3^7,
    Z=10 modulo13.

Chinese remaindering yields

    Z=759037952 modulo1863254016,
    X >=5448257644411.

This is an ordinary-source bound, not a binary-language parse theorem.
It cannot substitute for the missing recovery or profile condition.



## Evidence and scope

[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/evidence/_index|The executable certificate]] checks the fixed
affine identities, every displayed production comparison and the named
fixtures. The claim is author-recorded. Universal ordinary coverage and
L526 remain open.
