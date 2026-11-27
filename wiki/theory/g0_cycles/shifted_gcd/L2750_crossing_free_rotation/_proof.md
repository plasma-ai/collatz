---
name: theory/g0_cycles/shifted_gcd/L2750_crossing_free_rotation/_proof
title: "Crossing-free cycles have coprime rotation count"
desc: "Author-recorded argument for L2750."
tags: []
sources: []
created: "2026-10-27T14:30:00Z"
updated: 2026-10-27T14:38:35Z
---

# Crossing-free cycles have coprime rotation count

***

Author-recorded, without independent review. Circle order supplies a
coprime rotation count and the exact height-dependent forcing, rather
than the shifted-gcd bound.

Let delta>=2, M=2^delta-1, d be a positive odd integer, and 0<r=d/M<1.
Let a primitive closed sequence of ordinary positive integers satisfy

    2 B^k_i U_(i+1)=3U_i+r(B^k_i-1),
    B=2^delta, delta>=2, 0<r<1.

Write K for its period and m=sum k_i. The physical numerators are
n_i=2M U_i-d, M=B-1, r=d/M, with d odd, so n_i are odd. Assume that
there is no strict two-centering crossing at any relative level:

    U_i=B^l U_j-a,
    (r/3)(B^l-1)<a<(r/2)(B^l-1),       l>=1.

## The valid consequence

Then gcd(K,m)=1. Moreover a height change makes the exponent word a
balanced rotation word, but changes the forcing at every phase.

Proof. For c between r/3 and r/2, consider the circular positions
log_B(U_i-c) modulo one. At c=r/2 two positions cannot coincide: such
a coincidence would say n_i=B^l n_j, contrary to oddness. At c=r/3,
a coincidence says 3n_i+d=B^l(3n_j+d). The exact valuations then give
the same next physical numerator. Distinct phases of a primitive cycle
cannot merge. Coincidences at the endpoints are therefore excluded too.
Absence of strict crossings shows that the circular order is constant
throughout this interval of c.

The identity

    B^k_i(U_(i+1)-r/2)=(3/2)(U_i-r/3)

therefore makes phase advance an order-preserving permutation of these
K circular positions. It is rotation by some rank p. The phase permutation
is a single K-cycle, so gcd(K,p)=1.

Set

    z_i=log_B(U_i-r/2), h_i=floor z_i, theta_i=z_i-h_i,
    alpha_i=log_B((3/2)(U_i-r/3)/(U_i-r/2)).

Since U_i>=1 and 0<r<1,

    0<alpha_i<log_B 2<=1/2.

The exact row gives z_(i+1)=z_i+alpha_i-k_i. Thus alpha_i is precisely
the positively oriented arc traversed by phase i. A rank-p rotation
counts every elementary circular gap p times, so sum alpha_i=p. Summing
the exact row also gives sum alpha_i=sum k_i=m. Hence p=m and
gcd(K,m)=1.

Put b_i=floor(theta_i+alpha_i), so b_i is zero or one. Then

    k_i=b_i+h_i-h_(i+1).

In the circular rank order b records the wrap of a step by m positions;
it is a balanced rotation word of slope m/K, with the appropriate initial
rank. This conclusion concerns b, not the original k.

To retain the exact equation, define V_i=B^(-h_i)(U_i-r/2). Then

    B^b_i V_(i+1)=(3/2)V_i+r/(4 B^h_i).

The forcing depends on the integer height h_i. Neither the V_i nor the
forcing is the ordinary literal sequence to which the unit-cancellation
lemma for a balanced word applies. Dropping these factors remains invalid.

## Exact control

The existing no-crossing word

    e=(1,1,1,1,1,3,1,3,1,3),
    U=(1184,1776,2664,3996,5994,8991,3434,5151,1994,2991),
    r=499/3, tau=13

also satisfies the small-arc inequality, since min U>r. Its heights at
B=4 are

    h=(5,5,5,5,6,6,5,6,5,5),

and its balanced word is

    b=(0,0,0,1,0,0,1,0,0,1).

Thus gcd(K,m)=gcd(10,3)=1 holds, yet tau is not one. This verifies why
the valid rotation consequence cannot be silently strengthened to a
cancellation statement. The control is outside r<1 and does not refute
a further theorem genuinely using that extra hypothesis.

The shared replay reconstructs this exact closed control, checks absence
of crossings at every possible relative level, and verifies the heights
and balanced word. Its r>1 places it outside the small-r theorem; it
refutes only the unrestricted implication from no crossing to tau=1.

The remaining bridge must control the displayed nonconstant forcing
while preserving the shared ordinary U_i and full cyclic closure.
