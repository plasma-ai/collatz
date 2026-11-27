---
name: theory/models_computation/L7741_progression_parser_basin
title: "A terminating progression parser and its rank patch"
desc: "A factor-closed language of arithmetic-progression phase gaps has a total source parser and enlarges a paid basin."
tags: []
sources: []
id: "L7741"
statement: "In the positive g/h subsystem, the language L defined in the proof allows partial endpoint H/J phases, an unrestricted initial J segment, and positive arithmetic-progression J gaps between subsequent H markers, where H=g^3 h and J=g^4 h. L is prefix and factor closed. Its counter parser has a finite last matching prefix on every positive integer source. For every basin B satisfying L7736, taking that prefix into B and closing under incoming halvings gives a decidable forward-closed basin E_L(B) with its exact raw-exit clock; its natural-pair patch preserves the original paid edges. It contains the L7737 adaptive basin but need not cover all subsystem edges. No synchronous finite-state presentation is claimed."
status: "proved"
tier: 0
depends_on: ["L7736", "L7737", "L7740"]
created: "2026-10-28T07:00:00Z"
updated: 2026-10-28T07:27:03Z
---

# A terminating progression parser and its rank patch

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7741_progression_parser_basin/_proof|_proof]]: Author-recorded derivation with exact integer guards and scope limitations.

***

The [author proof](_proof.md) establishes the stated result at tier 0.
No independent review or formal verification is claimed.

**Depends on.**

- [[theory/models_computation/L7736_periodic_predecessor_closure/_index|L7736]] supplies the basin and rank-patch interface.
- [[theory/models_computation/L7737_adaptive_period_selector/_index|L7737]] supplies the adaptive basin included by the progression language.
- [[theory/models_computation/L7740_arithmetic_ladder_divisibility_bound/_index|L7740]] supplies exclusion of infinite positive-difference ladders.

**Evidence.** [[research/models_computation/automatic_order_compatibility/pattern_budgets/evidence/_index|The exact pattern-budget replay]]
checks identities, native guards and finite witnesses. Finite checks do not
certify the general proof or its unproved extensions.

## Roadmap

The stated result has no remaining proof obligation at author standing.
[[research/models_computation/automatic_order_compatibility/pattern_budgets/_index|The all-edge construction]] retains the distinct open
problems of paying arbitrary changes of description and covering all native
edges. No solution of the Collatz conjecture is asserted.
