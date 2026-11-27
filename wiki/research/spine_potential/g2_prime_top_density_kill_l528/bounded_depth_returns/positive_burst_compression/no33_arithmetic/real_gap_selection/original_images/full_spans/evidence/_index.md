---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/full_spans/evidence
title: "Exact full-span and dual evidence"
desc: "Complete profile kernels, integral original lifts, finite dual lower certificates and endpoint counterexamples."
tags: []
sources: []
created: 2026-10-30T03:56:16Z
updated: 2026-10-30T03:56:16Z
---

# Exact full-span and dual evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/full_spans/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/full_spans/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/full_spans/evidence/main.py
```

The same command with `python -O` retains every check. The default and `--quick`
run the same complete finite coverage, normally under 30 seconds using one
thread and under 4 GiB. Dependencies are the repository environment and its
python-flint package, plus the neighboring profile-section and original-image
evidence utilities reached by explicit repository-relative imports.

The assets hold exact constructed mathematical witnesses: `attack_checks.json`,
`structural_checks.json`, `interior_repair.json`, `dual_coordinate_repair.json`,
and the complete labeled prefixes in `cases.json`. Each individual asset is
under 1 MB. They contain no success logs. The entry point reconstructs every
exact field and checks the actual norm, lattice, lift and original-price
predicates with nonzero failure under optimized Python as well.

Coverage is [[theory/models_computation/burst_compression/L12746_finite_primitive_dual_controls/_index|L12746's finite statement]], including the
Gaussian and terminal formula calibrations of [[theory/models_computation/burst_compression/L12745_gaussian_terminal_evaluated_spans/_index|L12745]].
The 135 distinct dual profiles are not a universal census. The counterexamples
do not refute the weaker useful-original supplier. There is no independent
verification, actual-H2 coverage, or proof of [[theory/models_computation/burst_compression/L12747_uniform_primitive_coordinate_dual_bounds/_index|the uniform bounds]].
Disposable products go only to ignored `output/`.
