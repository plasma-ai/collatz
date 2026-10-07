---
name: theory/wall/wallb/excursion/L288_m1g_reduction_legs/_proof
title: Proof of L288 (M1-G reduction legs)
desc: |
  Proof of L288: RX1 by clearing the step relation and
  telescoping (three lines), with the exact equality analysis at
  both port ends; RX2 by the evolution (u_j + 1) = 2^j 3^(L-j) t of
  the 3-adic part along letter-1 backward steps; RX3 by exhibiting
  the weight-1 self-loop lifts at -1 mod 3^k and capping the
  relaxation's min mean cycle weight at 1.
tags: []
sources: []
created: 2026-07-24T00:21:26Z
updated: 2026-10-07T20:06:59Z
---

# Proof of L288 (M1-G reduction legs)

***

Conventions as in the statement: U_c(u) = (3u + c)/2^{e(u)} on odd
u, e(u) = v_2(3u + c), c in {+1, -1}; an INTO-1 chain of depth r is
w_r -> ... -> w_0 = 1 with w_{i-1} = U_c(w_i) and letters
e_i = e(w_i), E = sum e_i.

## RX1: the port identity

The step relation, cleared of its division, reads exactly

2^{e_i} w_{i-1} = 3 w_i + c = 3 w_i (1 + c/(3 w_i)).

Multiply over i = 1, ..., r. The left side is
2^E prod_{i=0}^{r-1} w_i; the right side is
3^r prod_{i=1}^{r} w_i prod_{i=1}^{r} (1 + c/(3 w_i)). The states
w_1, ..., w_{r-1} appear once on each side and are nonzero; cancel
them. With w_0 = 1 what remains is

2^E = 3^r w_r prod_{i=1}^{r} (1 + c/(3 w_i)).

That is the identity; the integer-cleared form in the statement is
the same product before cancellation.

**Equality analysis at c = +1.** For odd w >= 1 the factor
1 + 1/(3w) is decreasing in w, so it is at most 4/3 with equality
iff w = 1. An undercut E <= 2r - 1 means 2^E <= 4^r / 2, which by
the identity is 3^r w_r prod <= 4^r / 2, i.e.
w_r prod(1 + 1/(3 w_i)) <= (4/3)^r / 2. Both sides are exact
rationals, so equality holds exactly at E = 2r - 1 and strict
inequality characterizes E <= 2r - 2. Since the pure ride
(all w_i = 1) realizes w_r prod = (4/3)^r, all-ones optimality
B_1^+(r) = 2r is precisely the assertion that no integer-realized
chain pushes the w_r-adjusted port mass down to half the all-ones
value.

**Both baselines.** On the all-ones ride every factor is
1 + c/3 = (3 + c)/3 and w_r = 1, so
2^E = 3^r ((3 + c)/3)^r = (3 + c)^r: E = 2r at c = +1
(factor 4/3, the factor maximum) and E = r at c = -1 (factor 2/3,
the factor floor — for odd w >= 1 the factor 1 - 1/(3w) is
increasing in w, so w = 1 is its minimum). The two signs' baseline
rides therefore sit at opposite ends of their port ranges, one
closed computation apart.

## RX2: the cheap-letter tower (c = +1)

A letter-1 predecessor of an odd state u is an odd w with
(3w + 1)/2 = u, i.e. w = (2u - 1)/3. Divisibility needs
2u == 1 (mod 3), i.e. u == -1 (mod 3); writing u + 1 = 3v then
w = 2v - 1, which is odd automatically. So a letter-1 backward step
below u exists iff 3 | (u + 1), and then it is unique with

w + 1 = (2u + 2)/3 = (2/3)(u + 1).

Iterating: from u_0 with u_0 + 1 = 3^L t, the quantity u_j + 1
evolves as u_j + 1 = 2^j 3^{L-j} t, and a further letter-1 step
exists exactly while 3 divides u_j + 1, i.e. for j < L — with a
(L+1)-th step iff 3 | t. Hence u_0 admits L consecutive letter-1
predecessor steps iff 3^L | (u_0 + 1), i.e. u_0 == -1 (mod 3^L);
u_0 odd makes u_0 + 1 = 3^L t even, forcing t even; and the run is
exactly u_j = 2^j 3^{L-j} t - 1 with letters all 1 (the forward
step from u_{j+1} gives 3 u_{j+1} + 1 = 2 u_j with u_j odd, so the
letter is exactly 1). Each step multiplies u + 1 by 2/3, so the
deep end u_L = 2^L t - 1 is the small end of the run and the attach
state u_0 ~ 3^L t is the large end. The tower -1 mod 3^L is the
3-adic analog, at the other prime, of the 2-adic ladder
n == -1 mod 2^K that feeds v_2(n + 1).

## RX3: congruence-relaxation blindness (c = +1)

Fix a level k >= 1. The relaxation named in the statement is sound
by construction: every real INTO-1 chain projects to a walk in the
level-k graph whose weights are lower bounds for the real letters,
so any lower bound proved in the graph is a lower bound for real
chains. Multiples of 3 admit no backward step (2^e u - c == 0
(mod 3) has no solution when 3 | u), so they are backward-tree
leaves and the units mod 3^k cover every interior state of every
chain: restricting the node set to units loses no interior pricing.

The self-loop: for any s >= 1 put u = 2 3^{k+1} s - 1 and
w = (2u - 1)/3 = 4 3^k s - 1. Both are odd; both are == -1
(mod 3^k) (indeed u == -1 mod 3^{k+1}); and
3w + 1 = 12 3^k s - 2 = 2 (6 3^k s - 1) = 2u with u odd, so
U_+(w) = u with letter exactly 1. Thus the class -1 mod 3^k admits
a letter-1 backward step landing in the class -1 mod 3^k — a
weight-1 self-loop — and this holds at EVERY level k.

Any congruence-relaxation lower bound on the chain-mean letter is
at most the minimum mean cycle weight of the level-k graph, which
the self-loop caps at 1. The certified truth on real chains is mean
2 (B_1^+(r) = 2r, certified r <= 10 by the direct route cited on
the row this claim reduces, and r <= 12 by the window route of
[[theory/wall/wallb/excursion/L297_excursion_ledger/_index|L297]];
[[theory/wall/wallb/excursion/L314_diagonal_break/_index|L314]]
certifies it through r = 21 and refutes it from r = 22). So no
fixed-level 3-adic congruence relaxation can certify the truth:
all-ones optimality is invisible to congruence data at every finite
level. The data the relaxation discards is exactly the magnitude
content of RX1's port factors — the factor 1 + 1/(3w) remembers the
SIZE of w, the congruence class does not — which is why the port
identity, not a congruence scheme, is the reduction's carrier.

## The named consequence

The excursion reduction — B_1^+(r) = 2r for all r iff every
excursion of length l has letter sum >= 2l — follows from the
excursion decomposition theorem EX0 of
[[theory/wall/wallb/excursion/L297_excursion_ledger/_index|L297]], where
it is proved as a corollary. Its resolution (negative at
r = 22, both sides failing together, the iff intact) is recorded in
the statement bracket.
