---
name: theory/models_computation/L7736_periodic_predecessor_closure
title: "Periodic predecessor closure with an exact source clock"
desc: "A terminating basin can be pulled back through every cyclic rotation of a fixed expanding literal word without losing old edge payments."
tags: []
sources: []
id: "L7736"
statement: "Let B be a decidable forward-closed and halving-ancestor-closed raw-exit basin for the positive g/h subsystem, containing every phase ending at a raw exit and equipped with its exact remaining clock. For any fixed literal word W with affine triple (a,d,c), a>d and c>0, the cyclic-prefix construction E_W(B) in the proof is a decidable basin with the same properties. Its natural-pair rank patch preserves the L7732 paid edges and all edges paid by the B patch. Arbitrarily long W repetitions followed by a B tail and all their incoming halvings are included. No synchronous finite-state presentation or complete subsystem coverage is asserted."
status: "proved"
tier: 0
depends_on: ["L7735"]
created: "2026-10-28T07:00:00Z"
updated: 2026-10-28T07:27:03Z
---

# Periodic predecessor closure with an exact source clock

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7736_periodic_predecessor_closure/_proof|_proof]]: Author-recorded derivation with exact integer guards and scope limitations.

***

The [author proof](_proof.md) establishes the stated result at tier 0.
No independent review or formal verification is claimed.

**Depends on.**

- [[theory/models_computation/L7735_suffix_closed_compressed_basins/_index|L7735]] supplies the compressed seed basins and the exact-clock patch argument.

**Evidence.** [[research/models_computation/automatic_order_compatibility/pattern_budgets/evidence/_index|The exact pattern-budget replay]]
checks identities, native guards and finite witnesses. Finite checks do not
certify the general proof or its unproved extensions.

## Roadmap

The stated result has no remaining proof obligation at author standing.
[[research/models_computation/automatic_order_compatibility/pattern_budgets/_index|The all-edge construction]] retains the distinct open
problems of paying arbitrary changes of description and covering all native
edges. No solution of the Collatz conjecture is asserted.
