---
name: theory/models_computation/L7746_length_valuation_obstruction
title: "No fixed length-plus-valuation weight pays every edge"
desc: "An expanding g edge defeats nonpositive weights and incoming halving cancellation defeats every positive weight."
tags: []
sources: []
id: "L7746"
statement: "For every real w and each length function ell(A)=bit_length(A) or ell(A)=log2(A), the potential ell(A)+w*v2(17A+65) fails strict decrease on some positive integer edge of g(A)=(81A+65)/64, A=15 mod64, or h(A)=A/2, A even. This excludes only this specified family of scalar readouts."
status: proved
tier: 0
depends_on: []
created: "2026-10-28T09:30:00Z"
updated: 2026-10-28T09:43:14Z
---

# No fixed length-plus-valuation weight pays every edge

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7746_length_valuation_obstruction/_proof|_proof]]: An explicit expanding edge and all-parameter halving ancestors refute every real fixed weight.

***

The [author proof](_proof.md) establishes the statement at tier 0.
No independent review or formal verification is claimed.

**Evidence.** [[research/models_computation/automatic_order_compatibility/hull_compatibility/evidence/_index|The exact guarded replay]] checks the retained witnesses and the stated finite reductions.
Successful finite checks do not prove all-parameter extensions.

## Roadmap

The stated result has no remaining proof obligation at author standing.
[[research/models_computation/automatic_order_compatibility/hull_compatibility/_index|The comparison construction]] retains the separate open
problems of source-selected renewal, full native coverage and a finite
synchronous presentation. No solution of Collatz is asserted.
