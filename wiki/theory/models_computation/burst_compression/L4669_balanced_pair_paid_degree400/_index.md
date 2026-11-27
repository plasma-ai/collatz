---
name: theory/models_computation/burst_compression/L4669_balanced_pair_paid_degree400
title: "Paid degree-400 inputs for two balanced words"
desc: "Paid degree-400 inputs for two balanced words."
tags: []
sources: []
id: L4669
statement: "For each fixed word epsilon_j=popcount(j) mod 2 and epsilon=(1010010101)^infinity, the original terminal matrix of L4498 at n=18 has an integral polynomial kernel vector R of degree 400 with R_(c+18)(0) odd. Its terminal free coefficient height has respectively 299 and 265 bits, its full bound 576*72^400 H_f has 2777 and 2743 bits, and the entire integer specialization 9^400 R(8/9) has height 1565 and 1530 bits, below the 6215-bit allowance R_18. Both meet L<=810 and H_f<=2^1134, with first-tail excess zero and nonzero entire formal remainder. There also exist respectively five and seven degree-400 paid relations with terminal constants independent modulo two, in ambient dimensions eight and nine; their free heights are at most 305 and 271 bits."
status: proved
tier: 0
depends_on: ["L4498", "L4486", "L4485"]
created: 2026-10-29T00:30:00Z
updated: 2026-10-29T00:34:22Z
---

# Paid degree-400 inputs for two balanced words

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4669_balanced_pair_paid_degree400/_proof|_proof]]: Literal original-matrix witnesses, complete prices and partial constant frames.

***

**Statement.** For each fixed word epsilon_j=popcount(j) mod 2 and epsilon=(1010010101)^infinity, the original terminal matrix of L4498 at n=18 has an integral polynomial kernel vector R of degree 400 with R_(c+18)(0) odd. Its terminal free coefficient height has respectively 299 and 265 bits, its full bound 576*72^400 H_f has 2777 and 2743 bits, and the entire integer specialization 9^400 R(8/9) has height 1565 and 1530 bits, below the 6215-bit allowance R_18. Both meet L<=810 and H_f<=2^1134, with first-tail excess zero and nonzero entire formal remainder. There also exist respectively five and seven degree-400 paid relations with terminal constants independent modulo two, in ambient dimensions eight and nine; their free heights are at most 305 and 271 bits.

**Current verification record.** Author-recorded finite construction, tier 0. The [[theory/models_computation/burst_compression/L4669_balanced_pair_paid_degree400/_proof|proof specifies literal witnesses and every checked obligation]]. No independent review or formal verification is claimed.

**Dependency roles.** [[theory/models_computation/burst_compression/L4498_uniform_integral_graph/_index|L4498 defines the terminal support, character and full graph price]]; [[theory/models_computation/burst_compression/L4486_terminal_block_parity/_index|L4486 gives first-tail zero excess for that odd character]]; [[theory/models_computation/burst_compression/L4485_weighted_tail_certificate/_index|L4485 carries the first-tail criterion through the entire future remainder]].

**How to verify.** Run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/odd_lifts/evidence/_index|the exact evidence entry point]] from the repository root. The inputs are integral coefficient lists, checked against the original matrix without importing a search checkpoint.

**Scope.** These are two finite orders of two fixed words. Neither set of constant directions is a full frame; no pair-image rank, optimality, cofinal estimate or ordinary positive source is asserted. [[theory/models_computation/burst_compression/L4662_cofinal_odd_free_input/_index|L4662 still requires a cofinal construction]].

## Roadmap

The finite claim is complete. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/odd_lifts/constant_image|Degree shifts in the constant-image exact sequence give the next quantitative question]]; arbitrary H2 and no-33 coverage remain separate gaps.
