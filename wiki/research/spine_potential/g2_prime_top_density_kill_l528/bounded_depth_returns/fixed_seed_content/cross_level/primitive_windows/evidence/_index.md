---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/evidence
title: Exact finite evidence for primitive windows
desc: |
  Reconstructs the digit, Hankel, period-window and paid-image tests for L4338–L4343; all caps and finite-history scopes remain explicit.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-12-04T04:00:12Z
---

# Exact finite evidence for primitive windows

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/evidence/main.py
```

The entry point uses `Checker`, exits nonzero on failure, and runs nineteen
single-threaded finite probes in dependency order. Exact input integers,
branch words, target directions and search caps are retained in `util/`.
Each invocation reconstructs them and overwrites only ignored `output/`
files. No cached success report is an input to a check: dependent reports
are regenerated earlier in the same invocation. The helper paths are
resolved from the source tree, not from a machine-local scratch path.

The checks are exact integer and rational arithmetic. LLL only changes an
integer lattice basis; rational LDL bounds enclose the stated coefficient
balls. A capped search reports a feasible incumbent, never a certified
minimum or optimum. A quality budget based on such an incumbent is labeled
accordingly. The entry point offers no reduced quick mode.

| Probe group | Reconstructed scope |
| --- | --- |
| Linear exits | 495 root, 1890 branch, 1345 tied-branch and 22680 full-content checks; two exact cycle controls and six quinary square controls. |
| Adaptive and direction prices | 25 available full kernels, 75 completed searches and two unavailable finite banks; 22 completed all-scalar direction searches. |
| Digit roots and congruences | 352 certified pd anchors; 20 carry banks, with 18 completed and 22 capped searches; 49 fixed-multiplier congruence classes, six empty and 86 completed searches in the others. |
| Digit delays and full prefixes | Eight delayed unions; seven saturated-basis tests; 1515 complete pullback-content identities; twelve complete-prefix delayed kernels with explicit caps. |
| Local parity criterion | 395 independent lattice comparisons; 3044 globally pd sources at each of six delays; 44 long-run, 60 two-block and 42 periodic controls. |
| Fixed-span masks and pairs | 100 square banks, sixteen pd windows, 2495 mask tests and 680 determinant-identity checks; 57 full rank-two banks, 140 completed and 31 capped searches. |
| Source-period construction | 584 finite words, 57 actual banks, deficient-language graphs, 38 repeated-word banks and four affine lift families totaling 28 lifts. |
| Forced targets | 28 banks and 166 odd targets, checking the exact first failure, full content and both primitive coordinates. |
| Logarithmic occurrence | 2676 small-state cases, eighteen expanding shadows and eighteen long-C cases; every case has an odd period image or an exact short cycle. |
| Full height kernels and interface | Twelve pd-window banks with nineteen completed and seventeen capped searches; exact rank-two image, original price and six fixed-dimension/unbounded-run controls. |

All orbit histories are finite or certified eventually cyclic controls. No
tested seed is asserted to diverge. A finite first-failure horizon with no
failure is recorded as such, not as an infinite vanishing proof. The two
specified equal-phase cycle identities have separate algebraic proofs.

These checks support author-recorded statements and scope failures. They
are not an independent verification, a proof of the universal window theorem,
or a useful-height theorem. The exact missing estimate is on
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/_index|the supplier sketch]].

`util/README.md` describes the files in `util/`.
