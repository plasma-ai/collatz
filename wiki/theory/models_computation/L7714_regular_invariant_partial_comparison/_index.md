---
name: theory/models_computation/L7714_regular_invariant_partial_comparison
title: "A regular invariant and its partial well-founded comparison"
desc: "For the halted shortcut map, U={n>=1:oddpart(3*oddpart(n)+1) lies in {1,5,13,17}} is regular, forward invariant, contained in L_4, contains 11 and excludes 7. The lexicographic order of K(n)=(0,sigma_odd(n),n) on U and (1,0,n) off U is a synchronous strict transitive well-founded comparison. It pays every edge inside U, every even edge and every entry into U, but fails at 9->14. No finite union of invariant bounded odd-step levels can complete this construction while retaining numerical order on its complement."
tags: []
sources: []
id: L7714
statement: "For the halted shortcut map, U={n>=1:oddpart(3*oddpart(n)+1) lies in {1,5,13,17}} is regular, forward invariant, contained in L_4, contains 11 and excludes 7. The lexicographic order of K(n)=(0,sigma_odd(n),n) on U and (1,0,n) off U is a synchronous strict transitive well-founded comparison. It pays every edge inside U, every even edge and every entry into U, but fails at 9->14. No finite union of invariant bounded odd-step levels can complete this construction while retaining numerical order on its complement."
status: proved
tier: 0
depends_on: ["L7713"]
created: 2026-10-27T17:50:00Z
updated: 2026-10-27T17:43:54Z
---

# A regular invariant and its partial well-founded comparison

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7714_regular_invariant_partial_comparison/_proof|_proof]]: Exact arguments and the scope of the finite certificates.

***

Author-recorded, tier 0. No independent examination or Lean proof is claimed.

The terminating family in [[theory/models_computation/L7713_regular_level_and_reachability_bounds/_index|L7713]] supplies the exact obstruction to finite bounded-level patching.

The [proof](_proof.md) gives the argument. The shared
[[research/models_computation/automatic_order_compatibility/invariants_and_budgets/evidence/_index|exact executable evidence]] checks the finite inputs.

## Roadmap

These scoped statements are closed at author standing. The
[[research/models_computation/automatic_order_compatibility/invariants_and_budgets/_index|global comparison construction]] remains open.
