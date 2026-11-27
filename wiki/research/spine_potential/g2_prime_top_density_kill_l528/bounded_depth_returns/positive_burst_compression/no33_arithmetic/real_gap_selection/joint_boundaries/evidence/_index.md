---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/evidence
title: "Executable joint-boundary evidence"
desc: "Reconstructs the exact rows, full prefixes, whole coefficient kernels and native-three/five controls."
tags: []
sources: []
created: 2026-10-29T08:30:00Z
updated: 2026-10-29T09:43:29Z
---

# Executable joint-boundary evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python` on this directory's `main.py` from the repository
root. Its default run executes every retained finite certificate and exits
nonzero on a failed check. The same guards run under `python -O`. It uses
python-flint, one thread, no downloads and no cached success output. The full
run takes a few minutes under a 4 GiB ceiling and writes no result files.

The literal two-row repairs at (n,t)=(10,3),(16,4) are retained in
`assets/structured_pair_repairs.json`. Their full prefixes, every integral
coefficient interval, every original equation and the complete pair determinant
are checked directly; no precomputed success flag is accepted. They can be
constructed with `eliminate(..., integral_basis=False)`, whose rational
nullspace mode claims neither integral saturation nor a uniform height bound.

The helpers in `util/` reconstruct deterministic input words, exact Gaussian
rows, formal boundary recurrences, all coefficient equations, full integral
kernels and complete original pairs. Shared unchanged arithmetic routines
come from `coefficient_profiles/evidence/util/`. The proper dimension-60/66
module is replayed through `ghost_recovery/evidence/main.py`, including all
six extra equations. Positive signed-three/quinary cycles, expensive lifts,
and the paid zero-pair control are included.

The whole-body rank-one certificates use a matching explicit rational lower
bound and finite-field upper bound on kernel dimension. No modular rank-one
image is treated as a rational rank-one certificate by itself. Strict integer
surpluses are computed from bit lengths after exact common native division
of both full original integers. Decimal logarithms are descriptive output
only. All asymptotic claims rest on the written arguments, not this finite grid.

The circuit leg reconstructs 26 fundamental circuits of the fixed Thue-Morse
word at orders 4 through 7, including every exact gcd division, polynomial
equation and evaluated rank. It also checks twelve families after integral
leading-term cancellation and exact scalar-content removal. It reproduces the
degree table in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/circuits|the canonical-row application]]. It checks no minimal-basis or saturation
claim, and computes no new complete original pairs for these circuit families.
