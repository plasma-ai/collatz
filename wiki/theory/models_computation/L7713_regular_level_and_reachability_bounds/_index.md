---
name: theory/models_computation/L7713_regular_level_and_reachability_bounds
title: "Automata bounds for odd-step levels and exact reachability"
desc: "Let L_r be the canonical binary words of positive integers reaching one with at most r odd shortcut steps. For every r>=1 and finite h>=r, any NFA recognizing A with L_r subset A subset L_h has at least 2*3^(r-1) states, in either reading direction. Strict halted forward reachability is not synchronous regular. Any LSB-first DFA separating strict forward reachability from its inverse and the diagonal has at least 170 states."
tags: []
sources: []
id: L7713
statement: "Let L_r be the canonical binary words of positive integers reaching one with at most r odd shortcut steps. For every r>=1 and finite h>=r, any NFA recognizing A with L_r subset A subset L_h has at least 2*3^(r-1) states, in either reading direction. Strict halted forward reachability is not synchronous regular. Any LSB-first DFA separating strict forward reachability from its inverse and the diagonal has at least 170 states."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:43:54Z
updated: 2026-12-04T02:12:50Z
---

# Automata bounds for odd-step levels and exact reachability

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7713_regular_level_and_reachability_bounds/_proof|_proof]]: Exact arguments and the scope of the finite certificates.

***

Author-recorded, tier 0. No independent examination or Lean proof is claimed.



The [proof](_proof.md) gives the argument. The shared
[[research/models_computation/automatic_order_compatibility/invariants_and_budgets/evidence/_index|exact executable evidence]] checks the finite inputs.

## Roadmap

These scoped statements are closed at author standing. The
[[research/models_computation/automatic_order_compatibility/invariants_and_budgets/_index|global comparison construction]] remains open.
