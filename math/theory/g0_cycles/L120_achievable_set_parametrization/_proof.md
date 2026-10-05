---
name: theory/g0_cycles/L120_achievable_set_parametrization/_proof
title: Proof of L120 (achievable-set parametrization)
desc: |
  Proof of L120: the four parts -- bijection with valid
  displacements, the mass evaluator for rho, greedy block-move
  reachability through valid intermediates, and the single-move
  prefix-sum shift algebra -- derived from the affine word calculus.
tags: []
sources: []
created: 2026-07-23T16:36:51Z
updated: 2026-07-23T16:36:51Z
---

# Proof of L120 (achievable-set parametrization)

***

Map convention: the shortcut map T (odd step (3x + 1)/2, even step
x/2). Fix a rung (n, k) with D = 2^n - 3^k > 0.

## Setup: rho and the base word

For a cyclic parity word s in {0,1}^n of shape (n, k), the affine
composite of T over s is x -> (3^k x + rho(s)) / 2^n, where rho
accumulates by rho -> 3 rho + 2^i at each odd step i: unrolling,

rho(s) = sum_{j : s_j = 1} 3^{a_j} 2^j,   a_j = #{ones strictly after j}.

The unique fixed point is x_0 = rho(s)/D, the forced rational
solution of the word; s is the parity word of an integer T-cycle
exactly when x_0 is a positive integer.

Words are normalized to s[0] = 1; such a word is determined by its
1-positions 0 = p'_0 < p'_1 < ... < p'_{k-1} <= n - 1, equivalently
by its block composition c = (c_0, ..., c_{k-1}) with c_t >= 1 and
sum c_t = n (c_t = the cyclic gap from the t-th one to the next; the
positions are the partial sums p'_t = c_0 + ... + c_{t-1}). The BASE
word is the mechanical (Sturmian) rung word, 1-positions
p_t = floor(tn/k); its masses are M_t := 3^{k-1-t} 2^{p_t}. A
displacement u = (u_0, ..., u_{k-1}), u_0 = 0, is VALID iff the
shifted positions p_t + u_t are strictly increasing and lie in
[0, n-1]; s(u) denotes the word with 1-positions p_t + u_t.

## 1. Bijection

Writing a word's 1-positions against the base's, p'_t = p_t + u_t,
defines u with u_0 = 0 (both words have a one at position 0); the
validity constraints -- strictly increasing, in [0, n-1], u_0 = 0 --
restate exactly "the p'_t are k distinct positions in [0, n-1] with
p'_0 = 0". So u <-> s(u) is a bijection between valid displacements
and shape-(n, k) words with s[0] = 1. QED.

## 2. Evaluation

In the rho formula, the t-th one from the left (position
p'_t = p_t + u_t) has exactly k - 1 - t ones strictly after it, so
its term is 3^{k-1-t} 2^{p_t + u_t} = M_t 2^{u_t}. Summing,
rho(s(u)) = sum_t M_t 2^{u_t}; each term is the integer
3^{k-1-t} 2^{p_t + u_t} since p_t + u_t >= 0 by validity. QED.

## 3. Reachability through valid intermediates

A single BLOCK-MOVE transfers one even step between blocks: it picks
i != j with b_i >= 2, replaces b_i by b_i - 1 and b_j by b_j + 1,
and leaves a valid composition (all entries >= 1, sum n), hence a
valid word.

Let b be the base composition and c the target's. While b != c,
sum_t b_t = sum_t c_t = n forces some i with b_i > c_i >= 1 (so
b_i >= 2: a legal donor) and some j with b_j < c_j; move one even
step from block i to block j. The L1 distance sum_t |b_t - c_t|
strictly drops by 2, so this greedy path reaches c in exactly
(1/2) sum_t |b_t - c_t| moves, every intermediate a valid
shape-(n, k) word with the donor's entry holding >= 2 at each step.
Reversibility: each move is undone by a legal move (the recipient
block now holds >= 2), so the reversed path is a valid move sequence
from target to base. Hence the many-move achievable rho-set at the
rung is exactly { sum_t M_t 2^{u_t} : u valid }. QED.

## 4. Single-move shift algebra

Move one even step from block i to block j. The 1-positions are the
partial sums of the composition, so exactly the positions t with
min(i, j) < t <= max(i, j) shift, by +1 when j < i (donation from a
later block to an earlier one) and by -1 when i < j; all other
positions are fixed. By part 2 the rho change is
sum over the shifted t of M_t 2^{u_t} (2^{+-1} - 1), i.e.

+S (later-to-earlier, doubling case) or -S/2 (earlier-to-later,
halving case), with S = sum_{min(i,j) < t <= max(i,j)} M_t 2^{u_t}

-- a prefix-sum over the affected masses at the current
displacement. A shift of one contiguous interval of positions is the
one-interval special case (rotation-style shifts). QED.
