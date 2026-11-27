---
name: theory/models_computation/L7723_missing_boundary_minplus_certificate
title: "Whole-source certificates with missing min-plus boundary paths"
desc: "The finite-union whole-source/quotient certificate of L7712 remains sufficient when arbitrary seed entries, transition entries and final prices may be infinite, provided the raw final output on every canonical positive ternary word is separately proved finite and natural."
tags: []
sources: []
id: "L7723"
statement: "The finite-union whole-source/quotient certificate of L7712 remains sufficient when arbitrary seed entries, transition entries and final prices may be infinite, provided the raw final output on every canonical positive ternary word is separately proved finite and natural. Comparison matrices have entries in Z union {infinity}; actual seeds, exact quotient propagation, one common paying coordinate per whole final cone, infinity-1=infinity, the short edge 2->1, and the halt override at one are required. Such a certificate implies convergence of every positive integer; no Collatz instance is asserted."
status: "proved"
tier: 0
depends_on: ["L7712"]
created: "2026-10-28T00:40:00Z"
updated: 2026-10-28T00:48:33Z
---

# Whole-source certificates with missing min-plus boundary paths

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7723_missing_boundary_minplus_certificate/_proof|_proof]]: Author-recorded argument with its exact domain, guards and limitations.

***

The [author proof](_proof.md) establishes the statement at tier 0.
No independent examination or formal verification is claimed.

**Dependency role.** [[theory/models_computation/L7712_minplus_source_quotient_certificate/_index|L7712 supplies the exact quotient interface and nonunit lift]], restated in the proof with the relaxed boundary hypotheses.

**Evidence.** [[research/models_computation/automatic_order_compatibility/return_compatibility/evidence/_index|The shared exact replay]] checks the retained finite
witnesses and controls. It does not independently certify a general theorem.

## Roadmap

The stated result has no remaining proof obligation at author standing.
[[research/models_computation/automatic_order_compatibility/return_compatibility/_index|The all-input comparison construction]] remains open; this result
does not settle the Collatz conjecture.
