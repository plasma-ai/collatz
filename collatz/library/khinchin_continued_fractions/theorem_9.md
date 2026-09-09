---
name: library/khinchin_continued_fractions/theorem_9
title: "Theorem 9: the upper error bound 1/(q_k q_{k+1})"
desc: |
  Theorem 9 (page 9): the value alpha of a convergent infinite continued
  fraction satisfies |alpha - p_k/q_k| < 1/(q_k q_{k+1}) for every k >= 0;
  for a finite fraction the same holds for k < n, with equality at
  k = n - 1.
tags: []
sources: []
created: 2026-09-09T20:42:29Z
updated: 2026-09-09T20:42:29Z
---

# Theorem 9: the upper error bound 1/(q_k q_{k+1})

[[library/khinchin_continued_fractions/_index|Source digest]]

## Statement

THEOREM 9 (page 9). The value alpha of the convergent infinite continued
fraction (13) for arbitrary k >= 0 satisfies the inequality

    |alpha - p_k/q_k| < 1/(q_k q_{k+1}).

Khinchin adds (page 9) that the theorem also holds for a finite continued
fraction [a_0; a_1, ..., a_n] for all k < n, except that for k = n - 1
the inequality becomes an equality, and (footnote 1) that q_k > 0 for all
k >= 0 under the standing assumptions.

## Proof and use

**Read status: claims checked; proof not read.** Read on the page image
of page 9 of the held 1964 Chicago copy (SHA-256 `9fc6553d...`,
identified on the source digest); the print derives it from Theorem 8 and
the corollary (9) of Theorem 2. Multiplied by q_k it reads
|q_k alpha - p_k| < 1/q_{k+1}, the form the corpus uses;
[[library/khinchin_continued_fractions/theorem_13|Theorem 13]] (page 15)
is the matching lower bound.

[[theory/g0_cycles/L5_real_relaxation_barrier/_proof|L5's Step 2]] cites
"convergents satisfy |q_j alpha - p_j| < 1/q_{j+1}" from "ch. I", which is
this theorem. [[theory/g0_cycles/L46_records_are_rungs/_proof|L46]] lists
the strict decrease of |e_j| = |q_j theta - p_j| among its standard
facts; the inspected edition prints no separately numbered statement of
that decrease, which follows from this bound with Theorem 13.
