---
name: theory/models_computation/L7735_suffix_closed_compressed_basins
title: "Suffix-closed compressed raw-exit basins"
desc: "Exact valuation compression with an initial-phase suffix repair preserves incoming halvings and existing rank payments."
tags: []
sources: []
id: "L7735"
statement: "For the guarded positive-top subsystem g(A)=(81A+65)/64 at A=15 mod64 and h(A)=A/2 at even A, every k>=1 has the decidable basin B_k of at most k compressed phase chunks defined in the proof, allowing a suffix of the first chunk. B_k is forward closed and closed under halving ancestors, and its exact raw-exit clock is computable. Replacing the L7732 rank by (0,clock) on B_k preserves every previously paid g/h edge and every h edge. B_2 contains every enabled H^j g^r h^s path ending at a raw exit, for H=g^3 h and j,r,s>=1. Every fixed chunk bound still omits explicit alternating (HJ)^j sources, where J=g^4 h; this is not an obstruction to arbitrary comparisons."
status: "proved"
tier: 0
depends_on: ["L7732"]
created: "2026-10-28T07:00:00Z"
updated: 2026-10-28T07:27:03Z
---

# Suffix-closed compressed raw-exit basins

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7735_suffix_closed_compressed_basins/_proof|_proof]]: Author-recorded derivation with exact integer guards and scope limitations.

***

The [author proof](_proof.md) establishes the stated result at tier 0.
No independent review or formal verification is claimed.

**Depends on.**

- [[theory/models_computation/L7732_guarded_checkpoint_comparison/_index|L7732]] supplies the original checkpoint rank and its paid edges.

**Evidence.** [[research/models_computation/automatic_order_compatibility/pattern_budgets/evidence/_index|The exact pattern-budget replay]]
checks identities, native guards and finite witnesses. Finite checks do not
certify the general proof or its unproved extensions.

## Roadmap

The stated result has no remaining proof obligation at author standing.
[[research/models_computation/automatic_order_compatibility/pattern_budgets/_index|The all-edge construction]] retains the distinct open
problems of paying arbitrary changes of description and covering all native
edges. No solution of the Collatz conjecture is asserted.
