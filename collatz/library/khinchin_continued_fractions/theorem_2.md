---
name: library/khinchin_continued_fractions/theorem_2
title: "Theorem 2: the determinant identity of consecutive convergents"
desc: |
  Theorem 2 (page 5): for all k >= 0, q_k p_{k-1} - p_k q_{k-1} = (-1)^k,
  with the order -1 convergent p_{-1} = 1, q_{-1} = 0 of the remark on
  page 5; the recursion (7) of Theorem 1 is its input.
tags: []
sources: []
created: 2026-09-09T20:42:29Z
updated: 2026-09-09T20:42:29Z
---

# Theorem 2: the determinant identity of consecutive convergents

[[library/khinchin_continued_fractions/_index|Source digest]]

## Statement

In Khinchin's notation a continued fraction [a_0; a_1, a_2, ...] has
convergents p_k/q_k, the canonical representations of its segments, with
p_0/q_0 = a_0/1 and the recursion of Theorem 1 (page 4),

    p_k = a_k p_{k-1} + p_{k-2},    q_k = a_k q_{k-1} + q_{k-2},    (7)

for k >= 2, extended to k = 1 by the remark on page 5 that sets
p_{-1} = 1 and q_{-1} = 0.

THEOREM 2 (page 5). For all k >= 0,

    q_k p_{k-1} - p_k q_{k-1} = (-1)^k.    (8)

COROLLARY (page 6). For all k >= 1,
p_{k-1}/q_{k-1} - p_k/q_k = (-1)^k / (q_k q_{k-1}) (9).

Theorem 3 on page 6, q_k p_{k-2} - p_k q_{k-2} = (-1)^{k-1} a_k for
k >= 1, and its corollary (10) are the two-step companions; the corpus
consumes neither.

## Proof and use

**Read status: claims checked; proof not read.** Read on the page images
of pages 4-6 of the held 1964 Chicago copy (SHA-256 `9fc6553d...`,
identified on the source digest). The printed proof multiplies the two
formulas of (7) crosswise and descends to q_0 p_{-1} - p_0 q_{-1} = 1.
The identity is algebraic in the elements; once the elements are integers
(section 4) it makes every convergent irreducible (Theorem 11, page 12).

[[theory/g0_cycles/L75_ray_zsygmondy/_proof|L75's part (iv)]] cites the
identity as p_j q_{j-1} - p_{j-1} q_j = (-1)^{j-1} "(classical; Khinchin,
Continued Fractions, ch. I)" to conclude gcd(p_j, q_j) = 1 for the
principal convergents of log_2 3; that is (8) with its two terms
exchanged. [[theory/g0_cycles/L46_records_are_rungs/_proof|L46's
conventions]] use the same identity as the unimodularity of the basis
matrix ((p_j, p_{j+1}), (q_j, q_{j+1})), and the recursion (7) as the
recurrence e_{j+1} = a_{j+1} e_j + e_{j-1} for e_j = q_j theta - p_j,
citing "sec. 4-6"; both facts are printed in section 2.
