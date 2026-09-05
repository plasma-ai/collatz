---
name: library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_6_1
title: 'Theorem 6.1: the general-target density bound'
desc: |
  Krasikov-Lagarias Theorem 6.1: every positive target not divisible by three
  has at least x^0.84 shortcut-map predecessors below x for all sufficiently
  large x. The target-dependent threshold is unspecified; the statement is
  checked, and the published proof is not verified here.
tags: []
sources:
- I. Krasikov and J. C. Lagarias, Bounds for the 3x+1 Problem using Difference Inequalities,
  Acta Arith. 109 (2003), 237-258, Theorem 6.1.
created: 2026-09-05T00:36:37Z
updated: 2026-09-05T00:36:37Z
---

# Theorem 6.1: the general-target density bound

[[library/krasikov_lagarias_2003_bounds_difference_inequalities/_index|Source digest]]

***

## Statement

Use the shortcut map `T(n) = n/2` for even `n` and
`T(n) = (3n + 1)/2` for odd `n`. For a positive integer `a`, let
`pi_a(x)` count the positive integers `n <= x` for which some iterate
`T^j(n)` equals `a`.

For every positive integer `a` with `3` not dividing `a`, there is a
threshold `x_0(a)` such that

    pi_a(x) >= x^0.84    for every x >= x_0(a).

There is no parity or non-cycle restriction on the target. The threshold
depends on `a` and is unspecified in the published statement; this page
supplies neither a computable threshold nor uniformity over targets.

## Proof and read status

**Read status: claims checked; proof not verified.** The proof is the
published proof of Theorem 6.1 in the
[[library/krasikov_lagarias_2003_bounds_difference_inequalities/krasikov_lagarias_2003_bounds_difference_inequalities.pdf|held source]].
The existing primary-source read and independent literature-interface
audit are recorded in
[[theory/g2_divergence/b1/L83_asymptotic_size_floor/_proof|L83's proof, Step 4]]
and [[theory/g2_divergence/b1/L83_asymptotic_size_floor/_index|L83's standing]].
They check the imported statement and its hypotheses; they do not re-prove
the source theorem.

## Corpus use

L83 applies this theorem to a target on a hypothetical bad orbit. Its
[[theory/g2_divergence/b1/L83_asymptotic_size_floor/_proof|proof]] supplies
the map convention bridge, target construction, and predecessor inclusion.
The separate scale-free import from Theorem 2.2 and its numeric linear-program
qualification are additional inputs to L83, not clauses of Theorem 6.1.
