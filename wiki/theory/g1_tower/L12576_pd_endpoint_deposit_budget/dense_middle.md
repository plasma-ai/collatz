---
name: theory/g1_tower/L12576_pd_endpoint_deposit_budget/dense_middle
title: Bounded-mass H1 with arbitrary middle choices
desc: |
  A literal H1 family with deposit density 2/7 and arbitrary paired even-block choices.
tags: []
sources: []
created: 2026-10-30T03:48:27Z
updated: 2026-10-30T03:48:27Z
---

# Bounded-mass H1 with arbitrary middle choices

***

Use rho=2/3 and the depth, score, pd and complete-deposit definitions in
[the endpoint-budget proof](_proof.md).

For each j>=1 concatenate

    1^(5j), 0, then 2j blocks 1 0^r.

Pair the 2j exponents r into j pairs, each either (1,3) or (3,1), with
arbitrary choices. The block has 7j odd letters, 4j+1 even letters and
11j+1 total letters. These are complete literal blocks.

Let t_j start its long odd run. Every depth <=B time in this block occurs
at t>=t_j+5j-B. The next long-run anchor has depth 5(j+1) at
t_(j+1)=t_j+11j+1. Its potential exceeds the earlier one by at least

    15(j+1)-2(6j+1+B)-3B=3j+13-5B.                 (D4)

For all sufficiently large j this is positive. Hence every sufficiently
late time of depth <=B is not pd. The potential tends to minus infinity
because elapsed time is quadratic in j and depth is O(j), so future maxima
are attained and pd times recur. This proves the FULL tending-depth H1
condition, uniformly over every middle choice.

Let D_j=2^E rho^O at the end of the jth block. Then exactly

    D_j=2^j(2^11/3^7)^(j(j+1)/2).                    (D5)

The ratio 2^11/3^7 is less than one. During the filler, successive
post-deposit clocks grow by at least 4/3, so its complete deposit mass,
including the first isolated even letter, is at most 4D_j. Thus the full
real source mass is finite. Nevertheless the nonzero deposit density in
odd ordinals tends to 2/7, and there are j arbitrary binary middle choices
in block j. H1 does not imply o(m) nonzero rows or the half-clock's pure
all-long-run sparsity. This refutes that possible simplification of (A2).
