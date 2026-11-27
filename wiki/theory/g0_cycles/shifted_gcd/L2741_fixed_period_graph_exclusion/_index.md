---
name: theory/g0_cycles/shifted_gcd/L2741_fixed_period_graph_exclusion
title: "L2741: Arbitrary-height graph exclusion at four fixed periods"
desc: "L2741: Arbitrary-height graph exclusion at four fixed periods."
tags: []
sources: []
id: L2741
statement: "The strict rounding graph of L2737 has no closed walk of length K in {3,5,10,17}, without any bound on the positive integer vertices."
status: proved
tier: 0
depends_on: [L2737]
created: 2026-10-27T10:24:13Z
updated: 2026-10-27T10:24:13Z
---

# L2741: Arbitrary-height graph exclusion at four fixed periods

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2741_fixed_period_graph_exclusion/_proof|_proof]]: Author-recorded argument for L2741, with its hypotheses and limitations.

***

[[theory/g0_cycles/shifted_gcd/L2737_strict_rounding_embedding/_index|L2737 supplies the exact graph and the integer-prefix dictionary]]. The [proof](_proof.md) reduces each fixed period to finitely many words and odd cores. It gives no bound on the period of a hypothetical cycle.

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant is claimed.

**How to verify.** Read the argument on this card and its companion page, where present. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|the shared exact evidence]] states the exact finite checks and their single command; those checks do not prove an open uniform assertion.

## Roadmap

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/_index|the shifted-gcd research sketch]] records the remaining global obligation and the tested repairs. The stated result is complete at author standing; it does not settle the global target.
