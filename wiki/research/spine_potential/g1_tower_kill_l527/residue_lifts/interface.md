---
name: research/spine_potential/g1_tower_kill_l527/residue_lifts/interface
title: "The exact integer lift interface"
desc: "Nested dyadic residues, ternary quotients, finite pd horizons, and the distinction between a prefix and one infinite integer realization."
tags: []
sources: []
created: 2026-10-26T11:02:09Z
updated: 2026-10-26T11:02:09Z
---

# The exact integer lift interface

***

For positive reset depths d_j and even gaps g_j, put

    S_0=T_0=E_0=0,
    S_(j+1)=S_j+d_j,
    T_(j+1)=T_j+g_j+d_(j+1),
    E_(j+1)=3^d_j E_j+(2^g_j-1)2^T_j.

The reset identity is

    2^(g_j+d_(j+1)) m_(j+1)=3^d_j m_j+(2^g_j-1),
    m_j(M)=(3^S_j M+E_j)/2^T_j.

These are the reset coordinates also used in
[[theory/g1_tower/L3162_convex_tail_normalization/_index|L3162's original-bank normalization]];
no Hankel conclusion from that claim is consumed here. Define

    r_j=(-E_j*3^(-S_j)) mod 2^T_j,
    q_j=(3^S_j r_j+E_j)/2^T_j,
    r_(j+1)=r_j+c_j 2^T_j.

Direct substitution proves

    q_(j+1)=[3^d_j(q_j+3^S_j c_j)+(2^g_j-1)]/2^(g_j+d_(j+1)).

The affine map sends r_j+h2^T_j to q_j+h3^S_j. Thus retaining both r_j
and q_j, together with their exact integer intervals, does not create two
independent congruences. They describe one affine lattice. In particular
q_j is not an indicator which vanishes exactly when c_j is nonzero.
No stronger same-seed theorem follows merely from rewriting the coordinates.

## Infinite realization and its quantifier

The compatible 2-adic bank is

    rho=-sum_(j>=0)(2^g_j-1)2^T_j/3^S_(j+1).

It is odd. The least residues are nested and nondecreasing, so boundedness
is equivalent to eventual constancy, and to rho being a nonnegative
rational integer. Such a value is positive because it is odd. Conversely
one fixed positive integer M realizes the entire reset word exactly when
M=rho in Q_2; then r_j=M for all cuts with 2^T_j>M. To check exactness,
integrality at the next reset forces the preceding bank odd, hence the
preceding depth and gap exact. Positivity follows by the actual branch
maps. Every finite prefix of the infinite integral chain therefore agrees
with the deterministic orbit of 2^d_0 M-1.

On H1 tapes, excluding bounded residues is exactly the whole L527 target.
It does not become a strictly weaker problem by using q_j instead of r_j.
The real sum, when it converges, cannot be identified with the Q_2 value.

## What a finite cut knows

For a fixed prefix through cut K, its positive integer banks form the
appropriate residue class. Any consequence of that prefix alone must hold
at its least positive member. Integrality at K gives final depth at least
d_K, not necessarily exactly d_K; final oddness needs one more bit.
At every earlier cut the next reset forces exact depth and gap.

This does not say that a least lift preserves annotations depending on the
infinite future. For d_0=1, g_0=1, d_1=2 the least bank is M=5, since
3M+1=16 is divisible by 8. Its seed has orbit 9,14,7,...; the second
anchor's actual depth is 3. Its score is 9-4=5, larger than the initial
score 3. The initial point is not pd, whereas the initial anchor of the
formal h=3 word is pd. This explicitly refutes the stronger annotation claim.

There is nevertheless a genuine window obstruction:
[[theory/g1_tower/residue_lifts/L3230_stabilized_pd_windows/_index|L3230 constructs terminating lifts preserving every observed depth, pd flag, and D3 value]],
then prepends enough inverse blocks that the original bank has already
stabilized before the observed window. For depths (1,2), (1,2,2), and
(2,3,3), with internal gaps 1, the retained exact tests use terminal
halving lengths 15,105,3195 and inverse-prefix lengths of 25,81,2029
blocks. The first terminating seed is 19417. The corresponding excesses
T-bitlen(M) are 26,25,25. These are separate actual integers, not one
integer realizing an infinite H1 word.

## A finite pd horizon with an integer interval

Set y_t=x_t+1 and write y_0=2^d M. Both shortcut branches satisfy
y_(t+1)<=(3/2)y_t. Therefore, with beta=5-3 log2(3)>0,

    3a_t-2t <= 3d+3 log2(M)-beta*t.

A future score at least the initial score 3d requires
(32/27)^t<=M^3. For M<=B, an integer H with 32^H>27^H B^3 is a finite
decision horizon for the initial pd predicate. At a later anchor this
uses its current bank, not the original M. No uniform later horizon or
depletion of the original bank follows.

## Controls and exact integrality

For odd multiplier p and sign c, use z=(p-2)x+c. The reset identity is

    2^(g+d')m'=p^d m+c(2^g-1),
    2^d_0 M=c modulo p-2.

For p=5 the latter state congruence must accompany dyadic lifting. Exact
tests retain stabilized banks on the 3x+1 cycle with (d,g,M)=(1,1,1),
the 3x-1 cycle 5,7,10 with (2,1,1), and the 5x+1 cycles with
(2,3,1) and (3,4,5). The zero-clock 3x-1 fixed point is outside this
positive-bank chart, not excluded by it. Seeds 7 and 27 are tested in
the original M coordinates as well.

The favorable horizon uses 27<32. The packet argument uses the same
multiplier-three inequality for a positive surplus. Sign -1 reverses
the toll, so a positive-sum height argument cannot be transferred without
checking its sign assumption. The functional identities alone exclude no
control cycle.
