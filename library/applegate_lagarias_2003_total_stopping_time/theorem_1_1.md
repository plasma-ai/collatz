---
name: applegate_lagarias_2003_total_stopping_time/theorem_1_1
title: "Theorem 1.1: infinitely many long convergent trajectories"
desc: |
  A ones-ratio of at least 14/29 infinitely often, and the resulting total-stopping-time lower bound.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-10-07T11:06:32Z
---

# Theorem 1.1: infinitely many long convergent trajectories

[[applegate_lagarias_2003_total_stopping_time/_index|Source digest]]

***

Use the 3x+1 function `T(n)=n/2` for even `n` and `T(n)=(3n+1)/2` for odd
`n`, defined on all integers; the statements below concern positive `n`.
For an input that reaches 1, let `sigma_inf(n)` be the least nonnegative
iteration count reaching 1. Its ones-ratio `rho(n)` is the proportion of odd
entries in `n,T(n),...,T^(sigma_inf(n)-1)(n)`, excluding the terminal 1.
For `n>1`, put `gamma(n)=sigma_inf(n)/log(n)`, with natural logarithms.

There are infinitely many positive integers with finite total stopping time
and `rho(n) >= 14/29`. Consequently infinitely many `n>1` satisfy

    gamma(n) >= 29 / (29 log(2) - 14 log(3)) = 6.14316... .

This is an existence theorem about long trajectories that converge, not a
lower bound holding for every input and not a universal convergence theorem.
The displayed exact constant, rather than a rounded decimal, is the bound.

**Read status: claims checked; proof not verified.** The statement is
Theorem 1.1 on p. 4 of the
[2001 preprint](https://arxiv.org/pdf/math/0103054v1); definitions are on pp. 1–2.
The proof in Section 4 combines Theorem 3.1's extension argument with the
certificate of Theorem 4.1, using the noncyclic target 41 which reaches 1.
The reported finite search reaches depth 60. Its certificates and search have
not been rerun here. This source can constrain proposed universal upper bounds,
but importing its computationally supported proof requires retaining that
source-evidence limitation.

An unrefereed 2026 Zenodo preprint by David Leen
(10.5281/zenodo.23268828) claims a larger coefficient: for every
c < 7.626913 there is an exponent e > 0, depending on c, such that every large
octave [X, 2X) holds at least X^e starts reaching 1 with total stopping time at
least c log n. The
[[../wiki/research/g2_divergence/b1/bs4_excursion_profile_l192/leads/rrw_extremal_shapes/_index|stochastic-model
lead]] records it at the level of its abstract; it is not checked here.
