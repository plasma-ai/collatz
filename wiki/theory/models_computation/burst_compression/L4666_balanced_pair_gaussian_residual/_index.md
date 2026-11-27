---
name: theory/models_computation/burst_compression/L4666_balanced_pair_gaussian_residual
title: "A Gaussian residual with exact integral reconstruction"
desc: "A Gaussian residual with exact integral reconstruction."
tags: []
sources: []
id: L4666
statement: |
  For any balanced-pair binary word epsilon_(2j)+epsilon_(2j+1)=1 and even n>=6, split the adjacent terminal matrix of L4498 into blocks B,C,J,G using even rows and the first n/2 even columns for B. Put t=n/2, d_t=product_(j=1)^(t-1)(1-Y^(4j)), D=Y^K d_t with the least K>=0 making U=D B^(-1) integral polynomial, and S=D G-J U C. Such K exists and is O(n^2); deg U=O(n^2), each entry of U has coefficient l1 norm at most 2^(2t-2), and each entry of S at most 2^(t-1)+t^2*2^(2t-2). An integral polynomial f reconstructs an integral original relation exactly when S f=0 and D divides every component of U C f; the pivot coordinates then equal -U C f/D. The specified odd coordinate remains f_(c+n)(0).
status: proved
tier: 0
depends_on: ["L4498"]
created: 2026-10-28T21:10:00Z
updated: 2026-10-28T21:16:09Z
---

# A Gaussian residual with exact integral reconstruction

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4666_balanced_pair_gaussian_residual/_proof|_proof]]: Balanced pairs, a Gaussian inverse, and its indispensable divisibility constraints.

***

**Statement.** For any balanced-pair binary word epsilon_(2j)+epsilon_(2j+1)=1 and even n>=6, split the adjacent terminal matrix of L4498 into blocks B,C,J,G using even rows and the first n/2 even columns for B. Put t=n/2, d_t=product_(j=1)^(t-1)(1-Y^(4j)), D=Y^K d_t with the least K>=0 making U=D B^(-1) integral polynomial, and S=D G-J U C. Such K exists and is O(n^2); deg U=O(n^2), each entry of U has coefficient l1 norm at most 2^(2t-2), and each entry of S at most 2^(t-1)+t^2*2^(2t-2). An integral polynomial f reconstructs an integral original relation exactly when S f=0 and D divides every component of U C f; the pivot coordinates then equal -U C f/D. The specified odd coordinate remains f_(c+n)(0).

**Current verification record.** Author-recorded, tier 0. No independent review or formal verification is claimed.

This prices the first elimination and retains every reconstruction divisibility. It does not construct a cofinal paid odd kernel input of the residual. General binary words need further work.

**Dependency roles.** [[theory/models_computation/burst_compression/L4498_uniform_integral_graph/_index|L4498 defines the terminal support, required character and complete price of the reconstructed relation]].

**Evidence.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/evidence/_index|Exact retained inputs and polynomial checks test the displayed constructions and counterexamples]].

## Roadmap

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/_index|The cofinal degree, parity and height problem remains at its exact integral residual]].
