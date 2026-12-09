---
name: theory/g2_divergence/L4881_signed_quiet_mass_separation/_proof
title: "Signed quiet mass separation: proof"
desc: "An exact zero-carry return, neutral bridges and a lower bound at every bounded-depth subsequence."
tags: []
sources: []
created: 2026-10-28T01:00:00Z
updated: 2026-12-09T08:21:53Z
---

# Signed quiet mass separation: proof

***

Let f,e be the input/output T parities. The L4873 recurrence is
e=f xor (c mod 2), a'=a+f-e and

    c'=(3^k c+q'(1-f)-p'(1-e))/2,
    k=f+min(a,0)-min(a',0),
    p'=3^max(a',0), q'=3^max(-a',0).

At (a,c)=(1,0), the letter B=1 forces e=1 and leaves the state
unchanged. The input A=010000000111 forces output 000111010000.
Its twelve entering states are

    (1,0),(1,-1),(2,-6),(2,-7),(1,-3),(0,-1),
    (-1,0),(-1,1),(-2,6),(-2,7),(-1,3),(0,1).

It returns to (1,0). Both words have weight four, with multiplier
81/4096. Their plus-coordinate constants are 13797 and 4599,
respectively. Every concatenation of B and A has |a|<=2 and |c|<=7.
For example B^10 A is an exhibited expanding return, with multiplier
3^14/2^22>1. No maximum-cycle-density assertion is needed.

## Neutral bridges

For r>=1 form N_r from r macros B^b A, b in {9,10}. Start the
relative multiplier g at one. Choose b=9 if g lambda_9>=1, and
b=10 otherwise, where

    lambda_9=3^13/2^21<1,
    lambda_10=(3/2)lambda_9>1.

Every macro endpoint then lies in [1,3/2). Indeed the b=9 case
ends below (3/2)lambda_9<3/2, and the b=10 case lies between
lambda_10>1 and 3/2. The finite A prefixes, together with
b<=10, give at every bridge clock

    8/27 <= g <= 87.                                (1)

For the lower bound, the minimum within a macro is either its
entrance or the clock immediately before A's last three ones.
The latter multiplier is 8/27 times that macro's endpoint multiplier,
which is at least one. For the upper bound, the largest A-prefix
multiplier is at most one, so g<(3/2)^11<87. The bridge length lies
between 21r and 22r. Its input odd runs have length at most 13,
including the three final A ones joined to the next B run.

Concatenate, for j=16,17,...,

    B^j A N_(j+1).                                  (2)

Let q_j be the beginning of N_(j+1). It has carry zero and lag one.

## Complete depth and real growth

All runs not belonging to a long B^r burst have length at most 13.
A later long burst r>=j+1 has a preceding bridge of at least 21r
clocks after q_j. Its beginning may include three earlier A ones,
moving its start back by at most three and increasing its length by
at most three. Its score at q_j is at most
3(r+3)-2(21r-3)<0. Hence the complete infinite envelope satisfies
D_X(q_j)<=39.

The jth full block has multiplier at least (3/2)^j 81/4096
and length at most 23j+34. The logarithms of the multipliers sum
to at least log_2(3/2) sum j-O(number of blocks), whereas lengths
sum to at most 23 sum j+O(number of blocks). The unfinished block
has length O(j), negligible compared with the accumulated O(j^2)
clocks, and the fixed A-prefix and bridge lower bounds give only a
bounded loss from its entrance multiplier. Therefore

    liminf log_2(G_t)/t >= log_2(3/2)/23>0.

The input reciprocal series converges. The output multiplier differs
from G by the factor 3^(1-a), bounded between 1/3 and 27, so its
series converges too. The finite identity of L4880 and bounded c
then give F_Z-3F_U=0.

## Absolute mass at every quiet subsequence

Fix W<infinity. A clock t inside B^j with D_X(t)<=W has at most
W/3 ones remaining in that burst. If t is inside the next A,
that word has at most twelve remaining clocks. In either case the
distance to q_j is at most W/3+12. At q_j the bridge alone
contributes at least |N_(j+1)|/87 to the forward mass by (1).
Transporting that contribution back to t loses at most a factor
(2/3)^(W/3+12), since each input multiplier is at most 3/2.
The resulting lower bound tends to infinity with j.

If t lies in N_(j+1), let v be its distance to the next B^(j+1)
burst. The complete envelope condition implies
v>=(3(j+1)-W)/2. Every relative multiplier between two clocks of
this bridge is at most 87/(8/27)=2349/8. Its remaining v clocks
therefore contribute at least (8/2349)v. This also tends to infinity.
These cases cover every clock. The stated limit along every
bounded-depth subsequence follows.

## Finite ordinary realizations and limitations

For any finite T-parity word w with s ones and ordinary carry C(w),
its unique original residue is -C(w)3^(-s) modulo 2^|w|. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) Take
w to be an initial 1 followed by (2) through the desired last j.
Choose a positive original in that residue, adjusting only bits above
the full word to avoid residue two modulo three. The exact carry
recurrence then reproduces the companion word from the same h=(n-1)/2.

The three exact originals retained in evidence have last j=16,18,21
and 399,1262,2725 bits. Direct replay checks every original input
value against its fixed n and every companion carry against the
formal construction. These checks establish only their full finite
prefixes. An ordinary original for the entire infinite word is not
supplied, and a truncated ordinary future is not used as a complete
envelope. The complete-envelope assertions above concern the explicitly
specified infinite formal word.

At the formal q_j cuts, the multiplier to q_(j+1) is the bridge
endpoint multiplier times 3^(j+5)/2^(j+13), which exceeds two.
All return centers are zero, so L4880's signed renewal consumer
retains precisely the cancellation absent from the absolute bound.
The construction leaves the ordinary equality and center-bound
selection questions open.
