---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/evidence
title: "Exact original-image and adaptive-head evidence"
desc: "Read-only replay of full saturated lattices, original pairs, integer lift witnesses and polynomial head ideals."
tags: []
sources: []
created: 2026-10-29T19:15:00Z
updated: 2026-10-29T19:26:28Z
---

# Exact original-image and adaptive-head evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/evidence/main.py
```

The default run checks the full stated finite domain. It uses the repository
Python environment, python-flint, exact integers, rational fractions, and
explicit failure guards through the shared Checker. It writes no files.
No quick mode or private runtime input is required. A single-threaded run
takes a few minutes under a 4 GiB memory ceiling; runtime varies by host.

## Checked clauses

- All sixteen complete saturated first-test lattices, both original
  evaluations of every basis vector, unimodular image HNF, the exact
  rank table and seven retained independent pairs with full lift cost.
- The n=12 full-body coarse-window counterexample, including matching
  modular upper and explicit lower dimension bounds, its determinant
  product, complete original determinant and both native prices.
- The retained minimal/adaptive head rows, the zero-original operator at
  native bases three and five, and exact finite head-ideal sections.
- Three full original-image axis transformations with integral preimages,
  exact divisibility and the axis size obstruction. Displayed logarithms
  are descriptive; no decisive guard uses their rounding.
- Sharp suffix fixtures at orders 4,8,16,32, including one fixed infinite
  word's full prefixes, and paid Gaussian repairs with complete originals.
- Every order-four column-module test and the fixed 64-word order-five
  sample, exact mask426 annihilators, and reconstruction of every reported
  cyclotomic factorization.
- Shift sublattice indices through cutoff twelve on the order-eight
  Thue-Morse and structured words, and the narrow-support failure with
  its wider-support paid repair at order eight, cutoff eight.

The helper model reuses the retained `coefficient_profiles` original
evaluation and `joint_boundaries` literal coefficient system, Gaussian
recursion, unit-pivot/HNF saturation and integral back-lift. The new helpers
are in `util/`; no private path is imported. Sparse JSON assets contain the
exact prefixes and polynomial preimages discovered by integral lattice
reduction. Required input domain and coverage are checked on every replay.

The analytic proofs are on [[theory/models_computation/burst_compression/L12718_sharp_second_profile_index_bound/_index|L12718]] through
[[theory/models_computation/burst_compression/L12725_unpaid_original_coordinate_axes/_index|L12725]]; [[theory/models_computation/burst_compression/L12726_finite_saturated_original_image_fixtures/_index|L12726]] records the finite lattice claim.
The replay is author evidence. It certifies neither an independent review
nor a uniform integral-height bound, the conjectured cyclotomic
classification, arbitrary-H2 acquisition, or the mandatory language
exclusions.
