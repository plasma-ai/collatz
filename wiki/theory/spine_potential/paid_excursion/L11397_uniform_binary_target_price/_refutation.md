---
name: theory/spine_potential/paid_excursion/L11397_uniform_binary_target_price/_refutation
title: "L11397: Refutation"
desc: "A fully admitted changed cyclic target requires a 1576-bit clearing factor, despite a full-rank overlapping bank."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L11397: Refutation

***

Set h=512. Starting at s_0=987654321, define

    s_(j+1)=(1664525 s_j+1013904223) mod 2^32,
    a_j=floor(s_(j+1)/2^31), 0<=j<h.

Let f(z)=sum_(j<h)a_j z^j. The exact Euclidean algorithm over Q[z]
gives u f+v(z^h-1)=1 with deg u<h. Let C_cyc be the least common
denominator of u, and b_j=C_cyc u_j. The retained integer computation
checks all h cyclic convolution equations

    sum_(i<h)a_i b_((j-i) mod h)=C_cyc 1_(j=0),

and gcd(C_cyc,b_0,...,b_(h-1))=1. It also checks the exact inequality

    C_cyc*81^512>512^512,

and that C_cyc has 1576 binary digits. These are exact integer checks,
not a floating determinant estimate. The full inputs and verification
algorithm are in evidence/util/cyclic_lattice.py and window_prices.py
under the rational-block research owner.

Take e_0=0 and three copies of a in e_1,...,e_(3h), then flip e_(3h).
The bank A, which reads only through e_(3h-1), is [H H] with
H_(i,j)=a_((i+j) mod h). This is an invertible cyclic Hankel matrix.
The target is H times the first standard basis vector plus delta times
the last one, where delta=1-2a_(h-1) is +1 or -1. The inverse satisfies
(H^(-1))_(i,j)=u_((-i-j) mod h). Hence H^(-1)y is an integer vector
plus delta times a permutation of u's coefficients. Its least common
denominator is exactly C_cyc.

For any Ab=-Cy, adding the two h-entry blocks of b gives the unique
square-bank solution -C H^(-1)y. Thus C_cyc divides C, contradicting
the proposed upper bound. An explicit lift with C=C_cyc has first block

    b_i=-C_cyc 1_(i=0)-delta (C_cyc u)_((1-i) mod h)

and second block zero. The checker verifies the target equation and
minimality directly. At tau=1 its weighted earlier mass is already less
than C/4; omitting dominance is not the explanation of the large cost.

Finally take the least positive representative of

    v_0=-sum_(j<N)e_j 8^j 9^(-j-1) mod 8^N,

using 8^N if the representative is zero. Iteration proves every division
by 8 integral, and positivity is preserved. Here e_0=0, so v_0>=8.
The literal native source m=2v_0-5 is positive. The checker replays 110
for e=0 and 101 for e=1 and verifies each intermediate parity and the
terminal 2v_N-5. The counterexample therefore pays ordinary admission.

In contrast, if the cyclic word is continued without the flipped symbol,
its actual target at t=2h+12 is a bank column and has C=1 with one
coefficient -1. Thus an all-target denominator is not the price of every
actual target. Neither finite example decides all later targets or an
unbounded subsequence at one unchanged infinite source.
