---
name: theory/models_computation/burst_compression/L11429_cofinal_parity_coset_bound
title: "Cofinal terminal parity-coset bound"
desc: "The open finite-boundary estimate sufficient for paid odd binary-ramp inputs."
tags: []
sources: []
id: "L11429"
statement: "For every fixed infinite binary word, cofinally among integers n>=6 divisible by three, the adjacent terminal polynomial kernel K_L of L4498 has some degree L with d_L=rank K_L>0 and delta_L >= d_L*9^(L+1)/R_n, where m=2n-c+1, R_n=9^(n^2+1)*2^(16n^2), V_L=span_R K_L, e is the constant coordinate c+n, and delta_L=min{norm(proj_V_L(e/2+z)):z in Z^(m(L+1))}."
status: "open"
depends_on: ["L11428", "L4498", "L4493"]
created: "2026-10-29T03:00:00Z"
updated: 2026-10-29T03:01:43Z
---

# Cofinal terminal parity-coset bound

[[theory/models_computation/burst_compression/_index|..]]

***

**Statement.** For every fixed infinite binary word, cofinally among integers n>=6 divisible by three, the adjacent terminal polynomial kernel K_L of L4498 has some degree L with d_L=rank K_L>0 and delta_L >= d_L*9^(L+1)/R_n, where m=2n-c+1, R_n=9^(n^2+1)*2^(16n^2), V_L=span_R K_L, e is the constant coordinate c+n, and delta_L=min{norm(proj_V_L(e/2+z)):z in Z^(m(L+1))}.

**Standing.** Open; no verification tier is assigned. No uniform or cofinal estimate is proved.

**Conditional consequence.** [[theory/models_computation/burst_compression/L4498_uniform_integral_graph/_index|L4498 supplies the actual terminal support and odd-character consumer]]. [[theory/models_computation/burst_compression/L11428_parity_character_transference/_index|L11428 converts a positive coset lower bound into an odd vector of norm at most d_L/delta_L]]. The entire 9^L specialization then pays R_n; [[theory/models_computation/burst_compression/L4493_source_quotient_interface/_index|L4493 forces every sufficiently late paid pair onto the line of one fixed ordinary source]]. This contradicts the odd-character nonzero remainder through L4498.

**Scope.** This is sufficient for the binary-ramp subproblem. It neither extracts a handled class from an actual H2 orbit nor excludes arbitrary no-33 schedules or the native positive block languages. Its logical comparison with L528 is unknown, and no weaker-keystone ruling is asserted.

## Roadmap

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/parity_cosets/finite_boundaries|Finite boundaries show why constant-image indices and real lifts do not price the parity class]]. The next construction must retain noncyclotomic cancellation, degree and coefficient costs.
