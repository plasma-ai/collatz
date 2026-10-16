---
name: walker_2022_integer_sets_large_harmonic_sum_which
title: "Walker (2022): Integer Sets of Large Harmonic Sum Which Avoid Long Arithmetic Progressions"
desc: |
  Kempner sets, the integers whose base-b digits lie in a set S, avoid
  k-term progressions when S is k-free mod b and contains 0; a search
  over them gives M_4 >= 4.43975 and M_10 >= 14.056 for the largest
  harmonic sum of a k-free set. Missing-digit context beside Lagarias's
  ternary digits of powers of 2 and Erdős–Mauduit–Sárközy; not consumed.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-04T09:21:15Z
updated: 2026-10-15T23:40:39Z
---

# Walker (2022): Integer Sets of Large Harmonic Sum Which Avoid Long Arithmetic Progressions

[[_index|..]]

[[walker_2022_integer_sets_large_harmonic_sum_which/walker_2022_integer_sets_large_harmonic_sum_which.pdf|walker_2022_integer_sets_large_harmonic_sum_which.pdf]]: ...

***

Alexander Walker, Integer Sets of Large Harmonic Sum Which Avoid Long Arithmetic
Progressions. arXiv:2203.06045 (2022). The held PDF is arXiv:2203.06045v2
(4 September 2025).

The Erdos-Turan conjecture on arithmetic progressions asks whether every integer
set with divergent harmonic sum contains arbitrarily long progressions;
equivalently whether M_k, the supremum of harmonic sums over k-free sets, is
finite for each k. The paper gives conditions under which Kempner sets K(S,b) -
the nonnegative integers all of whose base-b digits lie in S - avoid k-term
arithmetic progressions, and notes that the Baillie-Schmelzer algorithm
evaluates their harmonic sums in polynomial time, which makes them well suited
to large-scale search. Through such a search the author finds new lower
bounds: the 4-free set
K({0,1,2,4,5,9,10,11,14,16,17,18,21,24,30,37,39,41,42,45,47},55)+1 has harmonic
sum 4.43975, improving the record for M_4 (already the simpler set
K({0,1,2,4,5,7},11)+1 has harmonic sum 4.421746, beating the heuristic
prediction of about 4.3 for the greedy set G_4), and an explicit Kempner set to
base 77 is 10-free with harmonic sum 14.056, improving M_10 >= 13.5905 obtained
from (G_7+3) union {1,2,3}. The paper thus supplies new lower bounds on these
Erdos-Turan quantities, and reviews the general bounds M_k >= (1/2)k log 2
(Berlekamp) and M_k > (1-o(1))k log k (Gerver).

Source: <https://arxiv.org/abs/2203.06045v2>. The arXiv record
(https://arxiv.org/abs/2203.06045, read 2026-10-02) names the Creative Commons
Attribution 4.0 license.

**Results.**

- Lower bound for M_4: The 4-free Kempner set
  K({0,1,2,4,5,9,10,11,14,16,17,18,21,24,30,37,39,41,42,45,47},55)+1 has
  harmonic sum 4.43975, a new lower bound for M_4.
- Lower bound for M_10: An explicit Kempner set to base 77 is 10-free with
  harmonic sum 14.056, improving the previous bound M_10 >= 13.5905 from (G_7+3)
  union {1,2,3}.
- Simple 4-free example: K({0,1,2,4,5,7},11)+1 =
  {1,2,3,5,6,8,12,13,14,16,17,19,23,24,...} is 4-free with harmonic sum
  4.421746, exceeding the heuristic estimate for the greedy 4-free set G_4.
- Kempner sets and progressions: Conditions are given under which a Kempner set
  K(S,b) avoids k-term arithmetic progressions, extending the connection
  developed in earlier work (Theorem 1.2: for b >= 3, if S, a proper subset of
  [0,b-1], is k-free mod b and contains 0, then K(S,b) is k-free); the
  Baillie-Schmelzer algorithm evaluates the harmonic sums of such sets in
  polynomial time.

## Bears on

**Bears on.** Kempner sets are missing-digit sets, the objects of two cards
the library holds for their digit mechanisms:
[[lagarias_2009_ternary_expansions_powers_2/_index|Lagarias (2009), ternary expansions of powers of 2]],
on how often doubling produces a ternary expansion without the digit 2, and
[[erdos_mauduit_sarkozy_1998_missing_digits_residue_classes/_index|Erdős–Mauduit–Sárközy (1998)]],
on the distribution of missing-digit integers in residue classes, which
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/digit_fiber_count_estimate/_index|L568's digit_fiber_count_estimate lead]]
names as the foundational missing-digit result; the paper's introduction
cites Erdős, Mauduit and Sárközy among the arithmetic studies of Kempner
sets. What it could supply is technique: Theorem 1.2's passage from a digit
set that is k-free mod b to a k-free Kempner set, and the Baillie-Schmelzer
evaluation of the harmonic sums of such sets. That is context, not a
consumed result: the paper concerns progression-free sets and their harmonic
sums, says nothing about doubling orbits, residue-class distribution or the
Collatz map, and no page of the corpus consumes any of its statements.
