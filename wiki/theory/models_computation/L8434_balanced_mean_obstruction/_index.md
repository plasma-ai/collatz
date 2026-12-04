---
name: theory/models_computation/L8434_balanced_mean_obstruction
desc: "A balanced offset-five cycle refutes irreducibility under determinant-paid minimal-segment carry means."
tags: []
sources: []
id: L8434
statement: "For every positive odd q, no positive ordinary integer T_q cycle with a balanced cyclic binary word admits a nontrivial two-track weighted carry-mean schedule, with positive integer weights whose sum is coprime to 2^N-3^K for primitive source type (N,K), cut at every equality of the two accumulated odd counts. Here balanced means any two cyclic factors of equal length differ in odd count by at most one; nontrivial means the resulting closed output is a different cycle."
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T08:23:24Z
updated: 2026-10-28T08:23:24Z
---

# theory/models_computation/L8434_balanced_mean_obstruction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L8434_balanced_mean_obstruction/_refutation|_refutation]]: A complete minimal-sync interpolation of a balanced source also gives a two-way obstruction to uniform strict orders.

[[theory/models_computation/L8434_balanced_mean_obstruction/evidence/_index|evidence/]]: Public exact checks of actual-source carry means, all stated peak coefficients, complete cyclic witnesses, and finite counterexamples.

***

## Roadmap

The statement is false by the explicit [counterexample](_refutation.md).
It says nothing about ordinary unit existence in the balanced class.
The source-supply sketch instead uses the held balanced-unit exclusion
and keeps its unbalanced supplier open; see the
[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/overlapping_means/supply_obstructions|scope and origin analysis]].

## Evidence and standing

Author-recorded refutation, tier 0. The [evidence](evidence/_index.md)
checks both native cycles, the segment carry, and the reverse paid
arrow. No independent examination is claimed.
