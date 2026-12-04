---
name: theory/models_computation/L10957_payer_polynomial_degree_transfer
title: "Payment transfers maximal polynomial degree"
desc: "The maximal degree equals the number of complete components minus one and survives a full-matrix collision."
tags: []
sources: []
id: "L10957"
statement: "For a finite natural binary payer as in L10956, let k be its minimal uniform polynomial word-growth degree after gating and trimming. Call a strongly connected component complete when every binary word has a nonzero restricted product, and let s be the maximum number of complete components on a productive component path. Then k=s-1>=1. There are distinct equal-length words a,b with identical full matrices and fixed canonical odd-unit collars Q,R such that for every sufficiently large t every word Q{a,b}^tR is an ordinary unit and has output c*t^k+O(t^(k-1)), c>0. The proof uses the published finite-automaton ambiguity characterization; it does not identify the global maximal leading coefficient."
status: "proved"
tier: 0
depends_on: ["L10954", "L10956"]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T05:18:28Z
---

# Payment transfers maximal polynomial degree

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10957_payer_polynomial_degree_transfer/_proof|_proof]]: Argument, imported premises, and exact scope.

[[theory/models_computation/L10957_payer_polynomial_degree_transfer/evidence/_index|evidence/]]: Finite domains, exact arithmetic and replay limits.

***

**Dependency roles.** [[theory/models_computation/L10956_zero_exponent_natural_payers/_index|L10956 supplies polynomial growth and unique paths inside components]]; [[theory/models_computation/L10954_payer_periodic_growth/_index|L10954 supplies the literal lift and rational-period window bound]].

The published ambiguity criterion is consumed explicitly through [[../library/weber_seidl_1991_degree_ambiguity/_index|Weber–Seidl, Theorems 3.1 and 4.2]]. Neither the source converse nor this application has an independent in-tree examination. The remaining mass comparison is stated at the end of the proof.

**Standing.** Author-recorded, tier 0. No independent adversarial examination
or formal verification has been completed. Finite checks certify only their
stated finite subjects; the infinite conclusions rest on the proof and its
explicit premises.

## Roadmap

The stated result is closed at author standing. The
[[research/models_computation/correlated_arithmetic_readouts|whole-integer construction sketch]]
keeps the all-source payer and complete paying-cone obligations open.
The [proof](_proof.md) gives the argument; the
[evidence page](evidence/_index.md) gives the exact replay and its limits.
