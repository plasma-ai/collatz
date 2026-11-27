---
name: theory/models_computation/burst_compression/L4668_automatic_balanced_pair_divisibility
title: "Automatic full balanced-pair divisibility"
desc: "Automatic full balanced-pair divisibility."
tags: []
sources: []
id: L4668
statement: "For every balanced-pair binary word and every even n>=6, with D,U,C,S as in L4666, every integral polynomial vector g satisfying Sg=0 also satisfies D divides UCg componentwise."
status: refuted
tier: 0
depends_on: ["L4666"]
created: 2026-10-29T00:30:00Z
updated: 2026-10-29T00:34:22Z
---

# Automatic full balanced-pair divisibility

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4668_automatic_balanced_pair_divisibility/_refutation|_refutation]]: A single defective alternating pair realizes a pole at one.

***

**Statement.** For every balanced-pair binary word and every even n>=6, with D,U,C,S as in L4666, every integral polynomial vector g satisfying Sg=0 also satisfies D divides UCg componentwise.

**Current verification record.** Author-recorded refutation, tier 0. No independent review or formal verification is claimed.

**Counterexample.** Alternate 0,1 except for the pair at indices 98,99, which is 1,0. At n=6 a degree-83 residual vector has a genuine simple pole at Y=1 after reconstruction. The [[theory/models_computation/burst_compression/L4668_automatic_balanced_pair_divisibility/_refutation|exact refutation]] and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/odd_lifts/evidence/_index|literal input and checker]] retain every original row.

**Dependency roles.** [[theory/models_computation/burst_compression/L4666_balanced_pair_gaussian_residual/_index|L4666 defines the exact blocks and divisibility being tested]].

**Scope.** This refutes the unrestricted assertion as stated. The retained counterexample has even specified constant; it alone does not refute an assertion restricted to odd residual vectors. It supplies no divergent ordinary orbit.

## Roadmap

The assertion is false. [[theory/models_computation/burst_compression/L4667_balanced_pair_cyclotomic_clearing/_index|Costed cyclotomic clearing remains available]]; [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/odd_lifts/_index|the cofinal paid odd construction remains open]].
