---
name: theory/g0_cycles/shifted_gcd/L2775_finite_return_components
title: "L2775: Finite canonical components exclude ordinary periodic itineraries"
desc: "L2775: Finite canonical components exclude ordinary periodic itineraries."
tags: []
sources: []
id: L2775
statement: "In cell (delta,d)=(3,5), neither of the two finite canonical row graphs defined by evidence/assets/component_certificate.json under the shifted_gcd research owner admits a positive ordinary periodic itinerary all of whose states stay in that graph. The graphs have respectively 834 and five states. The first contains S(5,11176). Its internal periodic exclusion does not exclude excursions leaving the graph and later returning."
status: proved
tier: 0
depends_on: ["L2755", "L2769"]
created: 2026-10-28T03:26:10Z
updated: 2026-10-28T03:26:10Z
---

# L2775: Finite canonical components exclude ordinary periodic itineraries

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2775_finite_return_components/_proof|_proof]]: Complete local rows, exact potentials and finite ordinary acyclicity.

***

In cell (delta,d)=(3,5), neither of the two finite canonical row graphs defined by evidence/assets/component_certificate.json under the shifted_gcd research owner admits a positive ordinary periodic itinerary all of whose states stay in that graph. The graphs have respectively 834 and five states. The first contains S(5,11176). Its internal periodic exclusion does not exclude excursions leaving the graph and later returning.

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L2755_general_sibling_reduction/_index|L2755 supplies canonical sibling replacement]]; [[theory/g0_cycles/shifted_gcd/L2769_signed_shadow_jump_bound/_index|L2769 supplies complete local exponent lists from rejecting signed shadows]].

**Standing.** Author-recorded, tier 0. No independent examination or Lean warrant is claimed. The [complete argument](_proof.md) states the exact scope.

**Evidence.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared executable evidence]] preserves the required finite inputs, complete check domains and replay command. Its checks do not settle unrestricted closing.

## Roadmap

The stated result is complete at author standing. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/complete_return_components|The continuation sketch]] identifies the missing uniform argument. The global shifted-gcd bound remains open.
