---
name: flatto_lagarias_pollington_1995_fractional_parts/theorem_1_2
title: "Theorem 1.2: the partial-decoupling band"
desc: |
  Under (C1*) t ≥ 1/q and (C2*) qt − 1 ≤ (p − q)s ≤ q − pt, the set
  Z_{p/q}(s, s + t) has at most one member in each unit interval
  [m, m + 1); for 3/2 the widest band is [1/5, 4/5], as printed.
tags: []
sources: []
created: 2026-09-09T15:13:08Z
updated: 2026-10-07T09:30:26Z
---

# Theorem 1.2: the partial-decoupling band

[[flatto_lagarias_pollington_1995_fractional_parts/_index|Source digest]]

***

## Statement

Suppose that p > q ≥ 2 are relatively prime integers, and that the
interval [s, s + t] ⊂ [0, 1] is such that

    (1.9)     (C1*)    t ≥ 1/q,
    (1.10)    (C2*)    qt − 1 ≤ (p − q)s ≤ q − pt.

Then the set Z_{p/q}(s, s + t) contains at most one element in each unit
interval [m, m + 1), for all nonnegative integers m.

This is page 128, transcribed from the page image. As printed, the
hypothesis names the closed interval [s, s + t] while Z_{p/q}(s, s + t)
is defined by the half-open condition s ≤ {ξ(p/q)^n} < s + t (display
(1.4)). Page 128 adds: the result applies only when q < p ≤ q^2, since
p > q^2 makes q − pt < 0 under (C1*); the proof establishes a "partial
decoupling condition", the integer parts g_n = [ξ(p/q)^n] iterating a map
T_{p/q} on Z^+ with a simple deterministic relation between g_n and
x_n = {ξ(p/q)^n}, while the authors know of no analogue of the
fractional-part map (property (ii)); the result was originally developed
in Pollington's 1978 thesis. For p/q = 3/2 the widest band is [1/5, 4/5]
(s = 1/5, t = 3/5, where (C2*) holds with both equalities,
1/5 ≤ 1/5 ≤ 1/5), and page 128 sets this beside Pollington's 1981 result
that Z_{3/2}(γ, 1 − γ) has positive Hausdorff dimension, hence is
uncountable, for γ = 4/65.

## Proof and use

**Read status: claims checked; proof not verified.** The proof is in
Section 2 and was not read.

[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/mahler_sparse_decoupling/_index|The mahler_sparse_decoupling lead]]
and its evidence index read this as the partial band, and take
Pollington's 1981 wide band as the published mirror of the lead's
post-tape universality (weak confinement admits rich realizations). The
theorem gives property (A) only, with no counting exponent, so it
supplies no O(x^γ) currency; like Theorem 1.1 it constrains real ξ with
an every-step archimedean confinement and says nothing 2-adic.
