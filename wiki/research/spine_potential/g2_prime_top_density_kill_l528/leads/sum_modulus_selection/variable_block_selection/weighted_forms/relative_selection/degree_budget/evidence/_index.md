---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/degree_budget/evidence
title: Evidence for actual-degree forcing and simultaneous operation controls
desc: |
  Checks actual-degree integer clearing, prime-three relative division,
  primitive constant relations and their polynomial repair, the failed
  physical-denominator substitution, and an exceptional-prime literal
  normal prefix.
tags: []
sources: []
created: 2026-10-21T12:18:19Z
updated: 2026-10-21T12:18:19Z
---

# Evidence for actual-degree forcing and simultaneous operation controls

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/degree_budget/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/degree_budget/evidence/main.py|main.py]]: ...

***

The entry point is [main.py](main.py). From the repository root:

~~~sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/degree_budget/evidence/main.py
~~~

It uses integers, fractions and exact FLINT polynomials and matrices,
with one FLINT thread. Runtime is a few seconds. No files are written.
The default and quick modes have identical coverage: every retained
case is inexpensive and every named failure remains included.

The driver imports the existing relative_selection evidence helpers,
whose declared chain is jet_selection, module_saturation and
root_division. Its source prefixes and exceptional-prime anchor are
specified directly in the driver. No private input, outside source,
cached success or discovery program is needed.

The checks cover:

- Actual-degree clearing and its exact relation to degree-d clearing
  on finite literal cylinders, including degree-one boundary pairs,
  the same centered factors, numerator and order.
- All 40 inverse cases with e in {1,2,3,4,8} and
  ell in {1,5,6,7,12,13,60,186}, with exact polynomial identity
  and degree checks. Wrong sign, a missing factor two and an
  insufficient truncation degree are rejected.
- The retained e=3,h_0=32 relative rounding, its integral output,
  unchanged order, exact evaluation scaling and norm bound. The
  original input is already within the actual-degree allowance.
- Six primitive Hermite rays with (e,h_0) equal to
  (3,32),(3,64),(4,32),(4,64),(4,128),(8,32), including full
  scalar gcd, actual degree and the exact displayed norm comparisons.
- The simultaneous constant-generator controls (r,e)=(33,3),
  (65,4),(129,4): integral paired inputs, all order equations,
  rank and unique primitive constant relation, exact norms, a
  nonzero quotient value, the admissible shifted-generator repair,
  and the degree failure of replacing scalar coordinates by
  physical denominators.
- The literal r=21,s=32 exceptional-prime prefix: all cumulative
  counts, rational normality, the full polynomial identity modulo
  five, the degree/order implication for every integral pair,
  the displayed positive anchor and all its 189 literal depths,
  and the seed-line discrepancy modulo five.

The same-form order, degree and centered integrality predicates are
checked together. The operation families deliberately use selected
constant spans; their actual all-bounded source spaces are full.
The exceptional-prime test concerns the complete seed-line lattice,
not a short-basis surrogate.

These finite checks do not prove an asymptotic selector or an
infinite positive realizer. The unbounded forcing comparison, the
four-jet primitive growth and the all-pair modular implication are
the written arguments on the owning pages. Author checks confer
no independent standing.
