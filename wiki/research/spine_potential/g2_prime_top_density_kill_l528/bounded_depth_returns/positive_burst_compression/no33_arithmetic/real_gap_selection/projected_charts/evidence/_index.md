---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/projected_charts/evidence
title: "Exact projected-chart evidence"
desc: "Complete coefficient lattices, actual image indices, boundary obstructions and full original-prefix prices are reconstructed with exact arithmetic."
tags: []
sources: []
created: 2026-10-28T20:00:00Z
updated: 2026-10-28T20:12:04Z
---

# Exact projected-chart evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/projected_charts/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/projected_charts/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/projected_charts/evidence/main.py
```

The default full check normally takes a few seconds and uses python-flint,
the shared Checker and the sibling polynomial_saturation algebra helpers.
It is deterministic, has no external input and writes no evidence output.
All theorem checks remain active under python -O. No independent review
or asymptotic conclusion follows from a passing finite check.

The assets named origin_n_family_D.json retain the complete free coefficient
basis P, the evaluated image basis PD and the primary-localized image S6
for the six cases of L9957. The separated_n_family_D.json assets retain
the complete coefficient basis for its four separated cases. These are
integer witnesses obtained by exact remainder equations and lattice
reduction. Discovery metadata and success logs are not inputs.

The checker proves exact polynomial membership, ambient primitivity by
Smith invariants, and full kernel dimension using a modular rank lower
bound plus exact null vectors. It reconstructs each evaluated lattice and
S6 independently and checks its true index. It then checks the original
integer equations, rank and full E,V price by integer comparison.
For separated rows it also verifies the common-top mod-three certificate
and price after shifting to D=n^2.

Small counterexamples are reconstructed rather than trusted as summaries:
the cancellation and scalar Gaussian failures, the two transferred-degree
failures, and both intrinsic leading-boundary failures and their repairs.
Every word at n=2,3,4 is checked for unique separated determinant extrema
and the degree-exchange bound. The edge reduced denominator is checked
at n=2,3,4,8. Determinant-exchange charts and their complete prices are
reconstructed at n=8 on TM, center and edge words; the retained function
also accepts larger orders for diagnostic reproduction. Literal ternary
and quinary macro maps and complete affine forms are checked on
first-3m-letter TM prefixes at m=3,5, using directly
verified positive integer finite realizations. These starts are finite
tests, never substitutes for a fixed infinite source. The native signed
and quinary cycles and the full quinary ramp denominator are retained.

The universal arguments are in [[theory/models_computation/burst_compression/L9955_cramer_primary_projection_and_edge/_index|L9955]],
[[theory/models_computation/burst_compression/L9956_separated_chart_paid_transfer/_index|L9956]] and [[theory/models_computation/burst_compression/L9959_bounded_run_macro_sourceful_prices/_index|L9959]];
the finite certificate statement is [[theory/models_computation/burst_compression/L9957_projected_spans_and_boundary_failures/_index|L9957]].
[[theory/models_computation/burst_compression/L9958_cofinal_separated_integral_supplier/_index|Cofinal selection]] and the ordinary-integer macro exclusions
remain open. No computation here covers arbitrary-no33 or actual-H2 sources.
