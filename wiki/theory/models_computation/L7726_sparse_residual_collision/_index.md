---
name: theory/models_computation/L7726_sparse_residual_collision
title: "Sparse finite fits fail global unit descent"
desc: "Exact sparse tuples pass native and unit-composition tests but fail on retained ordinary integer edges and paths."
tags: []
sources: []
id: "L7726"
statement: "The exact two-coordinate five-state min-plus tuple retained in five_state_parameters.json, with three active states, a zero reference with absent final path, an isolated cost-nine-per-trit fallback and the override F(1)=0, strictly pays the 43 unit sources 2<=n<=64 together with 80. Nevertheless F(71)=(4,0), F(107)=(4,6), and F(81A+20)=F(81A+8) for every positive integer A. The literal eight-step path 263->+251 has equal endpoint values (4,8), so this fixed tuple is not an all-edge rank. A second tuple, in unit_composition_parameters.json with the same cost and state bounds, pays those 43 sources and the three actual unit paths 263->+251, 446->+425 and 500->+244, but has F(67)=F(101)=(6,0) and fails 70 of the 191 retained unit calibration edges."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T00:40:00Z"
updated: 2026-10-28T00:48:33Z
---

# Sparse finite fits fail global unit descent

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7726_sparse_residual_collision/_proof|_proof]]: Author-recorded argument with its exact domain, guards and limitations.

***

The [author proof](_proof.md) establishes the statement at tier 0.
No independent examination or formal verification is claimed.



**Evidence.** [[research/models_computation/automatic_order_compatibility/return_compatibility/evidence/_index|The shared exact replay]] checks the retained finite
witnesses and controls. It does not independently certify a general theorem.

## Roadmap

The stated result has no remaining proof obligation at author standing.
[[research/models_computation/automatic_order_compatibility/return_compatibility/_index|The all-input comparison construction]] remains open; this result
does not settle the Collatz conjecture.
