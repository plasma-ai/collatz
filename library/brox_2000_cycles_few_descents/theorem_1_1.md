---
name: brox_2000_cycles_few_descents/theorem_1_1
title: "Theorem 1.1: finiteness with few descents"
desc: |
  Only finitely many odd-integer cycles satisfy delta(Gamma) < 2 log |Gamma|.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-10-07T05:42:03Z
---

# Theorem 1.1: finiteness with few descents

[[brox_2000_cycles_few_descents/_index|Source digest]]

***

## Statement

For each odd integer x, set `k(x) = v_2(3x+1)` and `T_1(x) = (3x+1)/2^k(x)`. A cycle Gamma consists of distinct odd integers cyclically permuted by T_1. Write `|Gamma|` for its number of members and `delta(Gamma)` for the number of its members with `k(x) >= 2`.

There are only finitely many such cycles satisfying

    delta(Gamma) < 2 log |Gamma|.

Here log is the natural logarithm: page 181 does not say so, but the proof's constant `gamma = 1 - 2 log theta = 0.0788...` with `theta = log_2 3` (page 185) holds only for the natural logarithm, and the print writes `log_2` where it means base two. The source domain is odd integers, including negative ones; “descending” is the defined exponent condition, not an added real-order inequality. Cycles are counted as cyclic orbits. The number `|Gamma|` counts odd terms, whereas the corresponding shortcut-map period is the sum of the k(x).

## Proof and use

**Read status: claims checked; proof not verified.** Section 1's conventions and the theorem were read in [the journal source](brox_2000_cycles_few_descents.pdf), page 181. The published proof occupies the following sections and passes through a divisibility formulation and bounds; this page does not reproduce or independently verify it.

The result isolates a restricted low-descent regime where infinitely many cycles cannot occur. It gives neither an explicit list of exceptions nor nonexistence of nontrivial positive cycles. The separate Corollary 1.2 states finiteness for each fixed upper bound on delta; it should not be mistaken for a uniform finite bound over all descent counts.
