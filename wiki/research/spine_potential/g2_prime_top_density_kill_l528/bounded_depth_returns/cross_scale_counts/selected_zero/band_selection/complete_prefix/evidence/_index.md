---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/evidence
title: "Exact complete-prefix and shared-variance evidence"
desc: |
  Rebuilt CRT cylinders, independent transported tails and rational
  path estimates check the finite scope without cached success inputs.
tags: []
sources: []
created: 2026-10-27T19:53:23Z
updated: 2026-10-27T19:56:15Z
---

# Exact complete-prefix and shared-variance evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/evidence/main.py|main.py]]: ...

***

This is author evidence for
[[theory/g2_divergence/L4969_p5_complete_prefix_factorization/_index|the canonical selected-count factorization]],
[[theory/g2_divergence/L4970_p5_shared_past_variance/_index|the shared variance and path inequality]], and their
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/finite_tests|finite tests and counterexamples]].
It awards no independent tier and proves no uniform arithmetic supplier.

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/evidence/main.py
```

The default reconstructs the full declared scope. `--quick` retains
that coverage; the entry point is marked `full` for the evidence runner.
Runtime is typically under a few minutes on one core, with memory
below 4 GiB. Dependencies are Python and the repository tools package,
plus `clang++` or `g++` supporting C++17 and unsigned 128-bit integers.
There is no network dependency or installation step.

## Inputs and arithmetic

Every generated set and coefficient table is rebuilt in a fresh ignored
`output/` directory. The entry point recompiles both C++ helpers each
time and then checks the newly generated data. Required retained inputs
are only the literal parameters in the code and the sibling
`band_selection/evidence/assets/native_histories.json`. The independent
small-set comparison imports the existing arbitrary-precision cylinder
implementation under `affine_translation_energy/evidence/util/`.
All paths resolve from these files, independently of the current directory.

The C++ generator accepts b=6..91; the coefficient-table helper accepts
only b=60,91. Forward state (L,O,R,A) satisfies
2^L A=3^O R+E, and backward state (J,K,R,H) satisfies
3^K H=2^J R-C. The code performs the exact affine CRT lifts, retaining
both deposits and first-crossing budgets. Through b=91, forward odd
cost is at most 72 and inverse binary cost below 100; the displayed
state recursions and their intermediate products fit unsigned 128-bit
arithmetic. First-crossing word bounds certify the 32-bit histogram
and 64-bit pair counters in this finite scope. Python uses unbounded
integers and exact `Fraction` values. Square roots are rounded upward
to checked rationals, never used as unchecked floating-point premises.

## Checked obligations and limitations

The entry point checks complete sets at bands 40,60 against the
separate Python cylinders; unique ownership in full coefficient tables
at 60,91; all signed cost-family terms; complete prefix factorization
at ell=0..11; all 852 active six-label prefix pairs; 55800 independent
phase pins through the near-terminal cases; and the frozen-current
and fixed-marginal counterexamples.

It also checks exact weight-cone extrema, every retained determinant
correction, the entire relevant band-60 past tree and its telescoping
variance, per-level Cauchy bounds, all six-label variance certificates,
the failed coarse-word bound and the full eighteen-block weighted path.
Three independent tail recursions reproduce the actual transported
interval matrices, rechecking each accepted positive integer. Native
nonzero carries, the positive signed cycle, quinary ordinary-lattice
skips and complete shallow-pd guards remain controls.

All obligations use explicit checks or exceptions and remain active
under `python -O`. A failed helper produces a nonzero entry-point exit.
No success report from a previous run is an input. Generated JSON,
compiler products and diagnostic logs are disposable output.
The generic inequalities in the claim proofs, rather than a finite
extrapolation, establish their stated uniform algebraic scope.
