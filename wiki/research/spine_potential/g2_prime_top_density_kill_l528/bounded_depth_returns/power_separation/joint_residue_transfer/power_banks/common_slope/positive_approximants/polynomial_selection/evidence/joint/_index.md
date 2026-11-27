---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/evidence/joint
title: "Exact joint interpolation evidence"
desc: "Deterministic replay of saturated rows, finite digit constraints, guarded shared-prefix spacing, unequal-order kernels and weighted Newton image indices."
tags: []
sources: []
created: 2026-10-28T17:07:03Z
updated: 2026-10-28T17:07:03Z
---

# Exact joint interpolation evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/evidence/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/evidence/joint/main.py|main.py]]: ...

***

This finite experiment supports the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/joint_interpolation|joint interpolation analysis]],
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/short_values|short-value tests]], and
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/signed_shadows|signed coordinate dictionary]].
The complete arguments for the full image and uniform price obstruction are
[[theory/g2_divergence/L4793_weighted_newton_image/_index|L4793]] and
[[theory/g2_divergence/L4794_uniform_joint_price_obstruction/_index|L4794]].
The computations are author checks, not independent verification of these
infinite statements or of GE_bin.

## Reproduction

Run `uv run --no-sync python` with this directory's `main.py` from the repository
root. Use the campaign memory wrapper where required. The default performs the
full deterministic check, with no quick subset, on one CPU; expected runtime
is several minutes. It uses Python integers and python-flint exact integer
matrices. Floating logarithms are descriptive diagnostics only; no proved
inequality or pass condition depends on a rounded logarithm.

The helper modules `../util/joint_probes.py`, `../util/joint_images.py` and
`../util/joint_checks.py` reconstruct the tests. The original power fixtures
are the existing `../assets/positive_pairs.json`, including the unchanged
128-macro words and original exponents. All other sources, cuts, orders and
degree ranges are explicit in the helpers. No input is read from private
working storage. Generated coefficient rows and index calculations go only
to ignored `../output/joint_interpolation/`.

## Coverage

The replay checks six original-source saturated linear modules through order
128, three fixed-power complete-digit controls, the nonlinear zero-value
example, all length-ten digit-array constraints, and four residue trees through
length 18. HNF transformations are checked as unimodular and their kernels are
verified exactly; LLL supplies witnesses only. No shortest-vector assertion is
made.

The joint checks include 27,357 guarded uncensored pairs, 12,935 available
unequal-order banks (12,310 excluded by contact and 625 by exact rank), 66
two-cut images, 16 higher-arity images and four lower-degree image tests.
The other 5,289 attempted parameter choices lack sufficient actual prefix
and are explicitly outside the bank census. All selected cuts in each bank
share one root. No source height is replaced by a modular representative.

The native signed and quinary controls, four mandatory original powers,
both nonpower cores and seven literal periodic-boundary fixtures are replayed
through the existing source checker. The entry point uses Checker and every
obligation raises on failure even under `python -O`. A failed obligation gives
a nonzero exit. A successful finite replay does not prove a uniform coefficient
supplier, arbitrary-switching exclusion or unrestricted H2 coverage.
