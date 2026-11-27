---
name: theory/g2_divergence/L4154_full_rank_monic_window_completion/_refutation
title: "Refutation of full rank forces monic window completion"
desc: "A full-rank binary window lattice of index two misses an odd-weight target, refuting monic completion from rational rank alone."
tags: []
sources: []
created: 2026-10-26T07:04:33Z
updated: 2026-10-27T02:14:01Z
---

# Refutation of full rank forces monic window completion

***

Use the conventions of [[theory/g2_divergence/L4154_full_rank_monic_window_completion/_index|the exact statement]].

Take m=6, n=12, T=24 and the 30-bit tape

```text
(101000)^3 000000 100000.
```

The earlier windows are the six cyclic rotations of 101000,
each of even weight two. The all-one vector has weight six.
The target is (1,0,0,0,0,0), of odd weight. Taking the sum of
coordinates rules out the required integral equality.

The six cyclic rows have determinant of absolute value four, as
direct integer elimination verifies; their HNF diagonal is
(1,1,1,1,2,2). Adding the all-one row gives a lattice of index two,
with nonzero HNF diagonal (1,1,1,1,1,2). Thus the rational-rank
hypothesis holds.
Allowing target multiplier two repairs this exact obstruction:

```text
-v_0-v_2+v_4+2v_24=0.
```

Substitution verifies every coordinate, and parity proves that two
is the least positive multiplier. This is a refutation of the
displayed monic assertion, not of free-target completion or L528.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_return_relations/supply|free-target construction]]
retains full primitive normalization and also separates rational-span
failure, which no nonzero multiplier can repair.
