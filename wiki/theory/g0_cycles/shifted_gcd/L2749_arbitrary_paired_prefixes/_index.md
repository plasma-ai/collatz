---
name: theory/g0_cycles/shifted_gcd/L2749_arbitrary_paired_prefixes
title: "L2749: Arbitrarily long paired crossing prefixes"
desc: "L2749: Arbitrarily long paired crossing prefixes."
tags: []
sources: []
id: "L2749"
statement: "For every N>=1 there are positive ordinary integers z and 8z-2, both coprime to five, whose first N exact rows have exponents in {1,4} for the partial map 2^(1+3k)v=3u+5*(8^k-1)/7 with nonnegative integer k. Their initial pair is a strict level-one two-centering crossing. No uniform finite number of forward rows rejects every ordinary input pair at this crossing."
status: "proved"
depends_on: []
tier: 0
created: "2026-10-27T14:30:00Z"
updated: 2026-10-27T14:38:35Z
---

# L2749: Arbitrarily long paired crossing prefixes

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2749_arbitrary_paired_prefixes/_proof|_proof]]: Author-recorded argument for L2749.

***

The construction retains the same ordinary q=5 at both paths. It asserts two finite paths, not a closed cycle or a single-orbit crossing.

The [complete argument](_proof.md) gives the hypotheses, deductions and limits.

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant is claimed.

**How to verify.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared exact evidence]] gives the retained inputs, arithmetic model, scope and single replay command. Its finite checks do not settle a uniform open assertion.

## Roadmap

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/_index|The research sketch]] states the remaining global bound and the crossing and height obligations. The stated result is complete at author standing; it does not settle the global bound.
