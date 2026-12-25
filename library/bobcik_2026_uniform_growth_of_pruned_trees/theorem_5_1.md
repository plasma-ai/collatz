---
name: bobcik_2026_uniform_growth_of_pruned_trees/theorem_5_1
title: "Entropy of the starting unit"
desc: |
  The trit rate is the lesser of gap entropy and a full trit.
tags: []
sources: []
created: 2026-12-24T17:23:56Z
updated: 2026-12-24T17:23:56Z
---

# Entropy of the starting unit

[[bobcik_2026_uniform_growth_of_pruned_trees/_index|Source digest]]

***

**Read status: claims checked.** Theorem 5.1 on p. 10 and
equations (4.4)–(4.5) on p. 9.

For a stationary ergodic process of positive gaps of finite mean,
write $S_i$ for its partial sums, $h$ for its entropy rate in
bits and $Z=\sum_{i\ge1}3^{i-1}2^{-S_i}$ in the $3$-adic integers.
The first $n$ trits of $Z$ have entropy
$n\min(h,\log_2 3)+o(n)$. The first $n$ gaps conditioned on the
whole root have entropy $n(h-\log_2 3)_++o(n)$.

Sections 4–5 compare conditional information on sliding windows
of trits, using Appendices A–C. The source uses natural logs.
The [[../wiki/theory/models_computation/tao_power_rate/L15023_information_in_the_ternary_record/_index|stationary record identity]] derives both
formulas from a bound for weighted inverse words and also treats
mixtures and binary inputs. The cyclic window argument in §6
motivates the [[../wiki/theory/models_computation/tao_power_rate/L15024_pattern_frequencies_at_one_target/_index|count with prescribed patterns]].
The geometric law of mean four in the optimization on p. 14
describes [[../wiki/theory/models_computation/tao_power_rate/L15025_patterns_of_a_random_predecessor/_index|typical gaps on an inverse level]].
