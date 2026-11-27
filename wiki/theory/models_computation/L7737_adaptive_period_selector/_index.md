---
name: theory/models_computation/L7737_adaptive_period_selector
title: "A finite source selector for an unbounded period parameter"
desc: "Six compressed chunks select periods whose maximal prefixes dominate every cyclic H J^m prefix at the same source."
tags: []
sources: []
id: "L7737"
statement: "For H=g^3 h and J=g^4 h in the positive g/h subsystem, the source selector in the proof inspects at most six compressed chunks and returns finitely many positive parameters. At every source its selected cyclic H J^m periods dominate the valid-prefix lengths of all m>=1. Consequently, for every basin B satisfying L7736, the finite selector computes exactly the union over m>=1 of E_(HJ^m)(B), with its exact raw-exit clock and preserved original paid edges. This union need not cover all subsystem edges."
status: "proved"
tier: 0
depends_on: ["L7735", "L7736"]
created: "2026-10-28T07:00:00Z"
updated: 2026-10-28T07:27:03Z
---

# A finite source selector for an unbounded period parameter

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7737_adaptive_period_selector/_proof|_proof]]: Author-recorded derivation with exact integer guards and scope limitations.

***

The [author proof](_proof.md) establishes the stated result at tier 0.
No independent review or formal verification is claimed.

**Depends on.**

- [[theory/models_computation/L7735_suffix_closed_compressed_basins/_index|L7735]] supplies maximal constant-phase compression.
- [[theory/models_computation/L7736_periodic_predecessor_closure/_index|L7736]] supplies the exact periodic-prefix and basin-closure construction.

**Evidence.** [[research/models_computation/automatic_order_compatibility/pattern_budgets/evidence/_index|The exact pattern-budget replay]]
checks identities, native guards and finite witnesses. Finite checks do not
certify the general proof or its unproved extensions.

## Roadmap

The stated result has no remaining proof obligation at author standing.
[[research/models_computation/automatic_order_compatibility/pattern_budgets/_index|The all-edge construction]] retains the distinct open
problems of paying arbitrary changes of description and covering all native
edges. No solution of the Collatz conjecture is asserted.
