---
name: theory/g0_cycles/shifted_gcd/L2738_bounded_height_rank
title: "L2738: A bounded correction to logarithmic height decreases on every return"
desc: "L2738: A bounded correction to logarithmic height decreases on every return."
tags: []
sources: []
id: L2738
statement: "For the strict rounding graph of L2737, there exist a real c>0 and a bounded real function B on the positive integers such that V(u)=c log(u)+B(u) strictly decreases on every odd return (one odd-u edge followed by all forced even-u edges until the next odd vertex)."
status: refuted
tier: 0
depends_on: [L2737]
created: 2026-10-27T10:24:13Z
updated: 2026-10-27T10:24:13Z
---

# L2738: A bounded correction to logarithmic height decreases on every return

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2738_bounded_height_rank/_refutation|_refutation]]: Author-recorded argument for L2738, with its hypotheses and limitations.

***

[[theory/g0_cycles/shifted_gcd/L2737_strict_rounding_embedding/_index|L2737 defines the ordinary-integer graph and its return operation]]. The [refutation](_refutation.md) constructs arbitrarily many growing returns at one fixed forcing ratio, with exact reduced denominator five. It constructs prefixes, not a cycle.

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant is claimed.

**How to verify.** Read the argument on this card and its companion page, where present. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|the shared exact evidence]] states the exact finite checks and their single command; those checks do not prove an open uniform assertion.

## Roadmap

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/_index|the shifted-gcd research sketch]] records the remaining global obligation and the tested repairs. The stated result is complete at author standing; it does not settle the global target.
