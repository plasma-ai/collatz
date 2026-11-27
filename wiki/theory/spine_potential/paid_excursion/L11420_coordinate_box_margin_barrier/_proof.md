---
name: theory/spine_potential/paid_excursion/L11420_coordinate_box_margin_barrier/_proof
title: "L11420: Proof"
desc: "Uniformly bounded complete integer bases can have exponentially small coordinate-box margin even when the same binary bank has a robust height-one positive vector."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L11420: Proof

***

Set L=K-1. Construct u in Z[x] of degree at most L with
E(u)=sum_(j=0)^L u_j p^j q^(L-j)=1. Start N_0=1, and for j<L
choose the balanced representative u_j of N_j(q^(L-j))^(-1) mod p,
then put N_(j+1)=(N_j-u_j q^(L-j))/p. Set u_L=N_L.
The construction is integral and telescopes to E(u)=1. With beta=q/p,

    |u_j|<p/2 for j<L,
    |u_L|<=p^(-L)+q(p-1)/(2(p-q)).

For the last bound divide the recurrence for N_j by q^(L-j) and
sum the resulting geometric series. Thus all heights are bounded.

The integral kernel of E is exactly (qx-p)Z[x]_(<=L-1).
Indeed an integer polynomial vanishing at p/q is divisible by qx-p
over Q[x]; coprimality forces its integer leading coefficient to be
divisible by q, and descending division gives an integer quotient.
Since E(u)=1, the vectors u and x^j(qx-p), 0<=j<L, are a complete
integer basis of Z[x]_(<=L).

Multiply this basis by x-1. It becomes a complete integer basis B_i
of the all-one bank's kernel. Its first suffix functional satisfies

    L_0(B_0)=(p-q)/p^K,   L_0(B_i)=0 for i>0.

This proves the coordinate-box upper bound. On the other hand,
x^K-1 kills every row and has all L_j=1 for j>=1 and
L_0=1-beta^K. The failure concerns coordinates, not polynomial height.

The coordinates of x^K-1 in the displayed bad basis have first entry
(p^K-q^K)/(p-q), by evaluating its quotient 1+x+...+x^(K-1).
They can be large while the polynomial remains small.
[[theory/spine_potential/paid_excursion/L11419_short_span_suffix_rounding/_index|L11419 bounds rounding errors independently of coordinate size]],
so normalizing the polynomial repairs this particular obstruction.

The exact p/q=9/8 tests use K=7,15,31,63 and h=(K+1)/2, with
one fixed original v_0=8^320-1 admitting320 one digits. The bases
have height17. Adding 1/(10^60+7) to the second coordinate of
x^K-1 gives a strict real cone point; direct primitive clearing has
height10^60+7. L11419's exact T is9 in these four tests and its
primitive output is x^K-1. All original and terminal payments remain
present. The family is not a counterexample to fixed-source NC.
On the negative native fixed point Z=-1 the same filters have S_0=0,
which explains why the positive-source assumption cannot be dropped.
