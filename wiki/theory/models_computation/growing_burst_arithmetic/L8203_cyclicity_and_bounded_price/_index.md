---
name: theory/models_computation/growing_burst_arithmetic/L8203_cyclicity_and_bounded_price
title: "L8203: Eventual cyclicity and bounded native price"
desc: "Eventual cyclicity and bounded native price."
tags: []
sources: []
id: "L8203"
statement: "For one fixed positive ordinary Collatz source, eventual cyclicity implies the sourcewise assertion BQ of L8200; in fact the joint rank of (Gamma,s) on K_N is zero for every sufficiently large N when L=floor(3N/4). Conversely, conditional on the distinct-prefix estimate of L6000 at its recorded standing, sourcewise BQ implies eventual cyclicity. Thus global BQ is equivalent to L529 with the L6000 qualification in the forward direction from BQ. This is not a strict-weakness or independently verified keystone classification."
status: "proved"
tier: 0
depends_on: ["L8199", "L6000"]
created: 2026-10-28T18:30:22Z
updated: 2026-10-28T18:30:22Z
---

# L8203: Eventual cyclicity and bounded native price

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8203_cyclicity_and_bounded_price/_proof|_proof]]: Eventual cyclicity and bounded native price at its stated scope.

***

For one fixed positive ordinary Collatz source, eventual cyclicity implies the sourcewise assertion BQ of L8200; in fact the joint rank of (Gamma,s) on K_N is zero for every sufficiently large N when L=floor(3N/4). Conversely, conditional on the distinct-prefix estimate of L6000 at its recorded standing, sourcewise BQ implies eventual cyclicity. Thus global BQ is equivalent to L529 with the L6000 qualification in the forward direction from BQ. This is not a strict-weakness or independently verified keystone classification.

**Dependency roles.** [[theory/models_computation/growing_burst_arithmetic/L8199_native_two_functional_consumer/_index|L8199 supplies the implication from BQ to eventual cyclicity]]; [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 remains the author-standing distinct-prefix premise of that implication]]. The converse below is elementary and uses neither an unbounded price estimate nor L6000.

The assertion BQ itself remains open. A hypothetical divergent source is not a constructed counterexample to it.

This is author-recorded, tier 0. The [proof](_proof.md) has no independent verification or Lean warrant.

## How to verify

Read the proof and run the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/evidence/_index|exact finite replay of the source lifts and controls]]. The finite replay does not establish an unbounded source estimate.

## Roadmap

The stated result has no remaining proof obligation at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/_index|directional-price argument]] identifies the unproved source estimate needed for L529 or GE_bin.
