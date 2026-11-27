---
name: theory/g0_cycles/shifted_gcd/L11929_fixed_family_source_payment/_proof
title: "Proof of paid rank for a fixed adjacent-swap family"
desc: "Exact argument and scope controls."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# Proof of paid rank for a fixed adjacent-swap family

***

Let a=3^266,b=2^422. For a binary word w define its products P_w,Q_w
and full offset-one intercept S_w by composition:

    F_w(z)=(P_w*z+d*S_w)/Q_w.

Starting with (P,Q,S)=(1,1,0), appending x replaces these by
(3^(266+x)P,2^(422+x)Q,3^(266+x)S+2^(422+x)Q).
Every original input has exact valuation 422+x. In particular the
integer after any input is d modulo a.

## Full commutator and finite-context lattice

Take U=xi01sigma and V=xi10sigma, including empty prefix or suffix.
Their common products are p and q. Directly for 01 and 10,

    S_01=b(3a+2b),        S_10=2b(a+b),
    S_01-S_10=ab.

Composition with the entire prefix and suffix therefore gives

    J=S_U-S_V=ab P_sigma Q_xi.                          (1)

All coefficients of the blocks are included. J has only primes two and
three. Put D0=q-p>0; it is prime to J.

Suppose a boundary is reached through the complete past sigma from a
state congruent to d modulo a. It satisfies one ternary congruence modulo
a P_sigma. Suppose its future contains xi followed by an allowed input.
That next input is divisible by b, so it satisfies one dyadic congruence
modulo b Q_xi. Their product is J.

The rational periodic phase r=d*S_V/D0 of V satisfies both congruences.
This is a statement in the rings with denominators prime to six: a cyclic
phase has the prescribed dyadic input valuation and is d modulo a after
each row. It can also be checked by substituting r into the composed
prefix and suffix equations. Since D0 is a unit modulo J, the ordinary
boundary satisfies D0*z=d*S_V modulo J. Hence

    y=(D0*z-d*S_V)/J is an integer.                    (2)

Both the past and the next input have been used. An arbitrary finite
integer prefix without these two requirements need not satisfy (2).
If the path is cyclic, the lattice also follows without the shared finite
contexts: composing all block rows gives J|(q^h-p^h)(D0*z-d*S_V), and
q^h-p^h is prime to J. This is L10103's cyclic lattice mechanism.

## Strict finite-path payment

For e=1 on U and e=0 on V, the full affine row becomes

    q*y_next=p*y+D0*d*e.

Both endpoints have integral y. Reducing modulo q and using gcd(p,q)=1
gives an integer k with

    d*e-y=q*k,          y_next=y+D0*k.                 (3)

Assume d<q and put R_d(y)=max(-y,0,y-d). If y<0, then k>=1, and
y_next=(p/q)y+(D0/q)d e is a convex combination of y and a point of [0,d].
It moves strictly toward that interval without passing above d. If y>d,
then k<=-1 and the symmetric argument applies. Thus R_d strictly decreases
whenever positive. If 0<=y<=d, then |d e-y|<q; (3) forces k=0 and
y_next=y=d e. Any further valid block in this same family uses the same e.
This proves the stated finite-path rank. Rounded bit lengths are not the rank.

For the actual C in L11928, q>=2^845>C. The same inequality holds for
d=delta dividing C. With the sole scale g=C/delta, z_C=g*z_delta,
y_C=g*y_delta and R_C(y_C)=g*R_delta(y_delta). No scale is reselected.
At an actual boundary the full endpoint bound remains

    0<5*z_C<M,
    -C*S_V/J < y_C < (D0*M/5-C*S_V)/J.                 (4)

The rank holds before imposing (4), so it remains true on paths satisfying
these additional bounds. It does not supply a missing complete context.

A cycle with this integral rank must have rank zero and constant e. Hence
no cycle using both U and V is possible at C. If p>=q instead, each full
block strictly increases every positive z, so no positive block cycle is
possible. In the remaining constant-block case, the fixed point of the
base word is not ruled out. In particular the one-block closing case is
still in the ordinary target.

## Cyclic threshold and controls

For completeness, L10103 applies to numerators p*z+d*S_V+J*c with
c in {0,d}. It implies that a genuinely mixed ordinary cycle needs

    d>=p+q.                                           (5)

One can see the threshold directly under the contrary assumption d<p+q.
Cyclic convexity gives 0<=y<=d. Then (3) has k in {-1,0,1}. A nonconstant
maximum y_max is entered with k=1 and exited with k=-1. The corresponding
intercepts are y_max+p and y_max-q. Both lie in [0,d], forcing d>=p+q.
If all y are constant, all intercepts are constant as well. This proves
(5), including its stated strictness, without assuming any change of offset.

The general criterion is sharp: (3z+8)/4 then (3z+1)/4 has the cycle
4 -> 5 -> 4, with normalized intercept range 7=3+4. The actual-slope
changed-offset mixed controls have their ordinary-clearing d>=p+q>C.
They violate the actual-offset hypothesis, not the arithmetic identities.
All-A fixed controls occupy the constant-block case. Signed ternary and
native quinary cycles are not assigned to this fixed family by the proof.
Rational phases need not have integral y. Thus the use of one ordinary
integer source is essential and the control cycles are not excluded.
