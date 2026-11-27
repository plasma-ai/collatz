---
name: theory/models_computation/L7740_arithmetic_ladder_divisibility_bound
title: "Finite divisibility bounds for arithmetic-progression block ladders"
desc: "Increasing J-run lengths force an irrational two-adic realizer, with an effective source-dependent prefix bound."
tags: []
sources: []
id: "L7740"
statement: "For the positive g/h subsystem with H=g^3 h and J=g^4 h, no rational top whose ladder remains two-adically integral can execute J^m H, J^(m+d) H, J^(m+2d) H, ... indefinitely, for integers m,d>=1. In particular no ordinary positive integer can do so, even after a finite guarded prefix. For a positive integer A, the exact inequality in the proof provides a computable N such that 2N+1 complete ladder rungs are impossible. This is a bound for the prescribed itinerary, not termination of arbitrary subsystem itineraries."
status: "proved"
tier: 0
depends_on: ["L7739"]
created: "2026-10-28T07:00:00Z"
updated: 2026-10-28T07:27:03Z
---

# Finite divisibility bounds for arithmetic-progression block ladders

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7740_arithmetic_ladder_divisibility_bound/_proof|_proof]]: Author-recorded derivation with exact integer guards and scope limitations.

***

The [author proof](_proof.md) establishes the stated result at tier 0.
No independent review or formal verification is claimed.

**Depends on.**

- [[theory/models_computation/L7739_partial_theta_irrationality/_index|L7739]] supplies the partial-theta irrationality and exact approximant error.

**Evidence.** [[research/models_computation/automatic_order_compatibility/pattern_budgets/evidence/_index|The exact pattern-budget replay]]
checks identities, native guards and finite witnesses. Finite checks do not
certify the general proof or its unproved extensions.

## Roadmap

The stated result has no remaining proof obligation at author standing.
[[research/models_computation/automatic_order_compatibility/pattern_budgets/_index|The all-edge construction]] retains the distinct open
problems of paying arbitrary changes of description and covering all native
edges. No solution of the Collatz conjecture is asserted.
