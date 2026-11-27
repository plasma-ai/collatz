---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/pair_occupancy/evidence
title: Exact evidence for affine pair occupancy
desc: "Integer counts for the residue variances and all small dilation products, independent interval sweeps, exact rotation budgets and higher-support countertests."
tags: []
sources: []
created: 2026-10-28T08:57:55Z
updated: 2026-10-28T09:21:16Z
---

# Exact evidence for affine pair occupancy

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/pair_occupancy/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/pair_occupancy/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/pair_occupancy/evidence/main.py`.
Default and `--quick` run the same suite, normally within seconds.
No files outside this evidence directory are required. All mathematical
checks use integer or rational arithmetic and remain active under
Python optimization.

The checker recomputes the 27 variance numerators, all 156 coprime
pairs with product at most 89 and all their 27 offset breakpoints.
It compares the Chinese remainder formula against an independent
boundary sweep for 1404 cases, including the affine equality case.
The finite arithmetic is an essential part of L9446's author proof;
the offset reduction and the universal large-product bound are written
in that proof.

Additional checks cover exact rotation budgets, the elementary
Dirichlet comparison at specified rational slopes, the primitive
transport vector and its Gram determinant, and the three- and four-row
counterexamples. A changed-base-five code has a different zero-word
mass; no ternary constants are transferred to it. This phase evidence
does not claim an original integer orbit or a certificate supplier.

Six specified affine-offset grids test the distinct-dyadic-valuation
repair, including four actual clock patterns. They are first tests,
not exhaustive continuous-offset or all-order certificates. An exact
three-branch example refutes a proposed one-layer conditional bound.

Optional `--outdir` writes disposable diagnostics to the supplied
working location. Cached output is not used as a premise.
