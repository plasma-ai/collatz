---
name: theory/models_computation/L7722_return_cycle_compatibility
title: "Finite opposed-pair tests miss a three-way return cycle"
desc: "There is a complete 7243-state binary diagonal automaton separating all 37158 retained suffix-closed opposed-pair constraints while merging the low words 11, 1001010 and 0010111."
tags: []
sources: []
id: "L7722"
statement: "There is a complete 7243-state binary diagonal automaton separating all 37158 retained suffix-closed opposed-pair constraints while merging the low words 11, 1001010 and 0010111. Actual halted returns on these words induce the top cycle 1->2->3->1. Consequently the finite pair-test conjunction is insufficient for an irreflexive transitive all-edge comparison. This does not assert satisfaction of all infinitely many opposed-pair constraints."
status: "proved"
tier: 0
depends_on: ["L7721"]
created: "2026-10-28T00:40:00Z"
updated: 2026-10-28T00:48:33Z
---

# Finite opposed-pair tests miss a three-way return cycle

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7722_return_cycle_compatibility/_proof|_proof]]: Author-recorded argument with its exact domain, guards and limitations.

***

The [author proof](_proof.md) establishes the statement at tier 0.
No independent examination or formal verification is claimed.

**Dependency role.** [[theory/models_computation/L7721_diagonal_return_separation/_index|L7721 supplies same-positive-top transfer]].

**Evidence.** [[research/models_computation/automatic_order_compatibility/return_compatibility/evidence/_index|The shared exact replay]] checks the retained finite
witnesses and controls. It does not independently certify a general theorem.

## Roadmap

The stated result has no remaining proof obligation at author standing.
[[research/models_computation/automatic_order_compatibility/return_compatibility/_index|The all-input comparison construction]] remains open; this result
does not settle the Collatz conjecture.
