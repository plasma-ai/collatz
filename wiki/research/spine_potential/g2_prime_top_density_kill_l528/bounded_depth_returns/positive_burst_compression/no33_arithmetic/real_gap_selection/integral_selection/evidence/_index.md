---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/integral_selection/evidence
title: "Evidence for boundary images and original integer spans"
desc: "Exact polynomial witnesses, a modular index certificate and a reconstructed degree floor, with optional finite construction procedures."
tags: []
sources: []
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T17:29:40Z
---

# Evidence for boundary images and original integer spans

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/integral_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/integral_selection/evidence/main.py|main.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/integral_selection/evidence/produce.py|produce.py]]: ...

***

From the repository root run:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/integral_selection/evidence/main.py
~~~

The default check takes about one minute on a typical development machine,
uses one FLINT thread, and fits within a 2 GiB ceiling in the retained
runs. It uses the repository's installed Python dependencies and the shared
`tools.Checker`; every obligation remains active under `python -O`.
There is no quick mode because the full finite check is modest.

The mathematical scope is finite and author-recorded. The all-order
proofs are [[theory/models_computation/burst_compression/L9950_filtered_boundary_and_origin_index/_proof|the filtered-image argument]] and
[[theory/models_computation/burst_compression/L9953_logconcave_toeplitz_last_minimum/_proof|the generic Toeplitz counterexample argument]].
The cofinal suppliers L9947 and L9954 remain open.

## Retained inputs and their meaning

- `assets/origin_index_8.json` holds the exact word, selected original
  equations and pivot columns modulo eight, and nine integral polynomial
  lifts. The checker derives the relaxed image, verifies the inverse and
  all original equations, and forces the actual image index to equal eight.
- `assets/boundary_families.json` holds fifteen selected constant-boundary
  families, including deficient families. Their recorded rank is the
  number of independent retained rows, not a completeness assertion for
  the whole image. Combining the degree-$56$ index-eight lifts and the
  degree-$57$ constant determinant $51$ certifies the unit image at $57$.
- `assets/selected_families.json` holds nine blind families and sixteen
  boundary-selected families. It includes the exact free minors needed
  for the two failed low/leading index certificates. A sampled gcd is
  not treated as the full index polynomial.
- `assets/enlarged_circuit_families.json` holds nine finite families from
  the two-block primitive reduction. Their exact equations, ranks and
  original prices are checked independently of that construction.
- `assets/filtered_lifts_4.json` holds four actual lifts of $(1+Y)u$ for
  the order-four obstruction. The checker reconstructs the complete
  integral coefficient kernels with verified unimodular transformations,
  the rational and modular degree profiles, and both quotient maps.
- `assets/integer_24_center.json` and `assets/integer_24_tm.json` hold all
  rows of the paid original integer families. The checker verifies full
  matrix rank, kernel membership, independent rows, complete norms, Gram
  determinants and exact strict price inequalities. The Gram values
  describe the row lattices; they are not bounds on the last minimum.
- `assets/staircase_floor_24.json` records the exact local word and
  consecutive-minor degree differences. Every determinant and adjacent
  gcd is recomputed; the listed degree total is not accepted from cache.

All data needed for these claims are under this evidence owner. The local
helpers reuse the exact normalized equations from the sibling
`polynomial_saturation/evidence/util/` directory. No private working file,
success log, floating-point acceptance, or discovery completeness claim
is a premise.

## Optional reconstruction of the finite procedures

`produce.py` reconstructs specified circuit reductions, origin images or
original integer bases. Its products go to ignored `output/`, or to an
explicit `--outdir`; they do not overwrite retained assets. For example:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/integral_selection/evidence/produce.py local --n 12 --family tm
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/integral_selection/evidence/produce.py integer --n 24 --family tm
~~~

Modes `stair`, `local`, `origin`, `pool`, `image`, and `integer` preserve
the specified algorithms in [the limits](../limits.md). `pool` defaults
to reduction local at three and accepts `--unrestricted`. `image` uses
`--degree`. Large optional runs need an external memory ceiling; the
order-24 integer reconstruction and the order-eight complete origin
image can take several minutes. The small direct certificate in
`main.py` avoids that image reconstruction.

The default evidence checks all full prefix prices, including the quinary
inequality $5^E>2^V$. For the native cycles and the denominator reconstruction,
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/evidence/_index|the original rectangular-refinement evidence retains the full quinary denominator and six native signed/quinary cycle controls]]. This algebra does not claim to exclude those cycles.
