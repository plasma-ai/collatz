---
name: theory/g2_divergence/b1/L82_sharpened_cycle_window/_proof
title: Proof of L82 (sharpened cycle-pinning window)
desc: |
  Proof of L82 (sharpened cycle-pinning window): both edges from
  L10's clauses over the L9 floor -- the upper edge is L10(d)'s
  pinning, the lower edge prices the exact cycle identity with
  log(1 + x) <= x -- plus the crossing identity showing the lower
  edge sits strictly above L10(d)'s, certified by 4 < 6.
tags: []
sources: []
created: 2026-07-24T06:16:03Z
updated: 2026-10-07T20:17:55Z
---

# Proof of L82 (sharpened cycle-pinning window)

***

Throughout, C is the charter map, V = 2^68 the verified floor, and
the cycle carries a odd values, e even values, period p = a + e,
odd values v_1, ..., v_a. All logarithms are exact real logarithms.
Inputs: [[theory/g2_divergence/b1/L9_bad_set_structure/_index|L9]] (b),(c)
(every nontrivial-cycle value lies in B and exceeds V) and
[[theory/g2_divergence/b1/L10_parity_words_above_floor/_index|L10]]
(b),(c),(d) (drift identity and caps, density window, cycle
pinning).

## Step 0: floor and non-degeneracy

A nontrivial C-cycle never contains 1, so each of its values has a
C-orbit (the cycle itself) never containing 1: every cycle value
lies in B, hence exceeds V by L9(b) (equivalently, L9(c) records
nontrivial cycles as entirely > V, entirely inside B). L10(d) gives
a >= 1 and e >= 1, so p >= 2 and the density a/p is defined and in
(0, 1).

## Step 1: upper edge (from L10(d))

L10(d) states exactly 2^e = 3^a prod_j (1 + 1/(3 v_j)) > 3^a, hence
e log2 > a log3 and

a/p < log2/log6.

This is L10(d)'s pinning verbatim; nothing new.

## Step 2: lower edge (from the same identity over the floor)

Taking logarithms in the identity and applying 0 < log(1 + x) <= x
with x = 1/(3 v_j) < 1/(3V) (Step 0):

e log2 = a log3 + sum_j log(1 + 1/(3 v_j)) < a log3 + a/(3V).

Adding a log2 to both sides:

p log2 < a (log6 + 1/(3V)),

i.e. a/p > log2/(log6 + 1/(3V)) = X. In particular a/p >= X, the
committed closed-edge form. (The same edge also follows from
L10(c): a cycle is a B-orbit, its prefix densities a(k)/k converge
to a/p by periodicity, and L10(c)'s liminf bound is exactly
liminf a(k)/k >= X. The identity route above is kept as the primary
derivation because it is strict.)

Steps 1-2 give: every nontrivial C-cycle density lies in
(X, log2/log6), a fortiori in [X, log2/log6).

## Step 3: strict narrowing (the crossing identity)

L10(d)'s window at floor W = V is [Y, log2/log6) with
Y = log2/log6 - 1/(6V log6) = log2/log6 - eps/(2 log6), where
eps = 1/(3V). Both windows share the upper edge, so narrowing is
exactly the edge comparison X > Y. Compute, with common denominator
2 log6 (log6 + eps):

X - Y = log2/(log6 + eps) - log2/log6 + eps/(2 log6)
      = [2 log2 log6 - 2 log2 (log6 + eps) + eps (log6 + eps)]
        / [2 log6 (log6 + eps)]
      = eps [log6 + eps - 2 log2] / [2 log6 (log6 + eps)]
      = (eps/log6) (1/2 - log2/(log6 + eps)).

The bracket is positive iff log6 + eps > 2 log2 = log4. Since
eps > 0, it suffices that log6 >= log4, i.e. 6 >= 4 -- certified by
the integer inequality 4 < 6 (which gives strict inequality already
at eps = 0). Hence X > Y: the window of Steps 1-2 is strictly
narrower than L10(d)'s, for every V > 0. QED

## Remarks

- The sharpening is free: both edges come from L10's already-filed
  clauses over the L9 floor; no new computation or input enters.
- The gap X - Y is eps/log6 times the bracket (~0.113): numerically
  ~2^{-73.6} at V = 2^68 (certified rational brackets in
  `evidence/main.py`). The window itself has width
  (log2/log6)/(3V log6 + 1) ~ 2^{-71.8}, so the sharpening trims a
  constant fraction (twice the bracket, ~22.6 percent) off L10(d)'s
  window width eps/(2 log6).
- Sign specificity: on 3n-1 the cycle identity reads
  2^e = 3^a prod (1 - 1/(3 v_j)) < 3^a, pushing densities strictly
  ABOVE log2/log6 -- and the known 3n-1 cycles realize this
  (density certificates 6^a > 2^p checked in evidence). The window
  direction is carried entirely by the +1 sign.
