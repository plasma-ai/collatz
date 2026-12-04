---
name: theory/g2_divergence/L4896_binary_digit_rank_obstruction/_proof
title: "Obstructions to additive binary-block rankings: proof"
desc: "Digit sums fail at every fixed legal lookahead, even with the mod-115 phase; two exact certificates obstruct specified window rankings."
tags: []
sources: []
created: 2026-10-28T19:15:00Z
updated: 2026-10-28T19:15:00Z
---

# Obstructions to additive binary-block rankings: proof

***

Put p=243 and q=128. The two literal transitions are

~~~text
F(128m+39)=243m+76,
F(128m+91)=243m+175.
~~~

First consider phase-independent digit weights. Fix any legal K-block
low prefix and append L copies of a digit a in {1,...,126}. This leaves
the first K blocks legal. In multiplication of the high part the carry
recurrence is c'=floor((pa+c)/q), with c between 0 and p-1. It converges
to floor(pa/(q-1)): this is the unique integral fixed point since
pa is not divisible by q-1. All but a bounded number of output digits
are b=pa mod(q-1). Thus the change in the proposed ranking is
L(w_b-w_a)+O(1), and strict decrease for all L requires w_b<=w_a.
Multiplication by 116 modulo 127 permutes {1,...,126} in a single
cycle (the retained exact check lists this cycle). Consequently all
these weights equal w. Boundedness below on these arbitrarily long
integers implies w>=0.

For k=1+44j, j>=1, the least ordinary source of M0 repeated k times is

~~~text
r_k=(84q^k-287)/115,
F(r_k)=r_k+84q^(k-1).
~~~

Indeed q has order 44 modulo 115, and summing the affine deposits
gives the displayed source residue. The leading digit 93 is replaced
by 49,1; every lower digit is unchanged. All digits involved are in
{1,...,126}. To check the latter assertion at every depth, write the
successive residues as (a_j q^j-287)/115 with 1<=a_j<=114. Each new
digit is (q a_(j+1)-a_j)/115, strictly between 0 and 127; the initial
digit is 91. Taking k>=K gives change w>=0, a contradiction.

Now retain the phase s=x mod115. A block changes this phase by 84
on M0 and by 37 on M1, since q=p=13 modulo115 and 13 is invertible.
The repeated bulk digits can be assigned any starting phase by adding
a bounded number of high digits, without changing the legal low
prefix or the long repeated bulk. This follows from gcd(q,115)=1;
one high base-q digit already ranges over every residue modulo115.
The same leading-order comparison gives

~~~text
w_(s+84,116a mod127)<=w_(s,a),
w_(s+37,116a mod127)<=w_(s,a).
~~~

Each transformation is a permutation of the finite phase-digit set,
so each inequality is an equality on its cycles. Combining them gives
phase translation by 47 with the digit fixed. Since gcd(47,115)=1,
all interior weights are independent of phase and then equal to one
w>=0. For the periodic-prefix witnesses above,

~~~text
r_(1+44j)=91+59j mod115.
~~~

One exact check is ((q^44-1)/115) mod115=112 and 84q*112=59 mod115.
Thus arbitrarily large k cover every phase. Strict decrease would
require w+h(s+84)-h(s)<0 for every s. Summing gives 115w<0,
contradicting w>=0. This proves the all-K assertion.

For the binary-window assertion, read the bits least significant
first and pad by m-1 zeroes at both ends. Count every window other
than 0^m. A bounded-below weighting of these counts can be replaced
by nonnegative weights without changing its value: a negative cycle
in the de Bruijn graph could be repeated in the free high part of
K-block admissible integers. With no negative cycle, a vertex
potential makes all edge weights nonnegative. Its contribution
telescopes to zero because both padded endpoints are 0^(m-1).

The retained certificates use actual ordinary inputs, not abstract
multiplier states. They consist of 31 transitions for (m,K)=(6,3)
and 125 for (8,4). Each transition carries a positive integer c_i.
For every window a, exact recomputation gives

~~~text
sum_i c_i (C_a(source_i)-C_a(destination_i)) <= 0.
~~~

The coefficient sums are respectively 53186648567 and
31021621377996415234469986586408951873550. A positive combination
of the proposed strict decreases is therefore nonpositive, impossible.
The full sources, legal addresses and coefficients are the two JSON
assets in the shared evidence directory. The checker recalculates
each orbit and each count using integers; no numerical solver verdict
is a premise. These certificates claim only their stated widths and
lookaheads, not failure of every window or finite-state invariant.
