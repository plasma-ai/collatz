---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/evidence
title: "Evidence for common intervals and full-type transfers"
desc: |
  Fresh exact cylinders and rational or interval checks reproduce the declared finite construction without scratch inputs.
tags: []
sources: []
created: 2026-10-27T22:06:32Z
updated: 2026-10-27T22:06:32Z
---

# Evidence for common intervals and full-type transfers

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/evidence/main.py|main.py]]: ...

***

This entry point owns the finite evidence for L4971--L4976 and the
bilateral type-transfer research. Its mathematical coverage is detailed on
the finite-tests page. It uses exact integer and rational arithmetic for the
cylinder and variance calculations, plus outward-rounded mpmath intervals
for the43 declared character evaluations. These are author checks, not an
independent review, uniform estimate, P5 exclusion or H2 bridge.

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/evidence/main.py
```

Requires the repository environment, mpmath and a C++17 compiler. Allow
several minutes. The full run includes complete bands60 and91; --quick
retains full coverage. Calculations are single-threaded. C++ uses unsigned
128-bit arithmetic in its explicitly guarded b<=91 range; Python integer
and rational calculations have arbitrary precision. Failures exit nonzero,
including under Python optimization.

The entry point compiles its local cylinder helpers and the retained parent
complete-prefix aggregate generator, then regenerates all comparison inputs.
The only new retained asset, assets/prefix_weights.json, contains the three
exact mathematical matrix witnesses; both independent endpoint constructions
are rerun against them. The native history controls are read from the existing
band_selection evidence assets. No scratch directory, cached-success record,
machine-local file or external network input is needed.

The checks cover common-interval extrema and boundary exceptions, literal
interior occupancy inputs, selected four-cell profiles, whole typed variance
forests, every term of the finite weighted pair certificate, failed local
exchanges and packet covariance, exact phase-polynomial identities, the declared
interval character evaluations, complete future coefficients, parametric pd
witnesses, and the finite periodic-parity comparisons. A final coverage check
pins the stated finite domains and outcomes. All regenerated tables, binaries,
candidate details and result logs go to a fresh ignored output subdirectory.
They are disposable products, never input certificates of success.


[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/finite_tests|The finite-tests page states the logical scope of every computation]].
