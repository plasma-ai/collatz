---
name: library/khinchin_continued_fractions/theorem_12
title: "Theorem 12: geometric growth of the denominators"
desc: |
  Theorem 12 (page 13): for continued fractions with natural elements,
  q_k >= 2^{(k-1)/2} for arbitrary k >= 2, so the denominators of the
  convergents grow at least geometrically.
tags: []
sources: []
created: 2026-09-09T20:42:29Z
updated: 2026-09-09T20:42:29Z
---

# Theorem 12: geometric growth of the denominators

[[library/khinchin_continued_fractions/_index|Source digest]]

## Statement

From section 4 (page 12) on, the elements a_1, a_2, ... are natural
numbers and a_0 is an integer. Page 13 notes that then q_k > q_{k-1} for
every k >= 2, so q_1, q_2, ..., q_k, ... is increasing, and states:

THEOREM 12 (page 13). For arbitrary k >= 2,

    q_k >= 2^{(k-1)/2}.

Footnote 2 restricts k, for a finite continued fraction, to the values
for which q_k is meaningful. Khinchin's gloss: "the denominators of the
convergents increase at least as rapidly as the terms of a geometric
progression".

## Proof and use

**Read status: claims checked; proof not read.** Read on the page image
of page 13 of the held 1964 Chicago copy (SHA-256 `9fc6553d...`,
identified on the source digest); the printed proof is the descent
q_k >= 2 q_{k-2} from the recursion (7).

[[theory/g0_cycles/L5_real_relaxation_barrier/_proof|L5's Step 2]] needs
only q_j -> infinity from "ch. I"; this theorem is the printed source of
that growth.
