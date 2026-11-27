---
name: theory/g0_cycles/shifted_gcd/L2752_noncoprime_amplitude
title: "L2752: A necessary amplitude in the least consumer cell"
desc: "L2752: A necessary amplitude in the least consumer cell."
tags: []
sources: []
id: "L2752"
statement: "For a primitive positive ordinary integer cycle 2^(1+3k_i)U_(i+1)=3U_i+5*(8^k_i-1)/7 with nonnegative integers k_i, let K be its period and m=sum k_i. If gcd(K,m)>1, then max U_i/min U_i>=330."
status: "proved"
depends_on: ["L2750", "L2748"]
tier: 0
created: "2026-10-27T14:30:00Z"
updated: 2026-10-27T17:13:00Z
---

# L2752: A necessary amplitude in the least consumer cell

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2752_noncoprime_amplitude/_proof|_proof]]: Author-recorded argument for L2752.

***

[[theory/g0_cycles/shifted_gcd/L2750_crossing_free_rotation/_index|L2750 forces a crossing when the rotation count is not coprime]]; [[theory/g0_cycles/shifted_gcd/L2748_coupled_return_exclusion/_index|L2748 excludes crossing levels one and two in this cell]]. This is a necessary condition, not a cycle exclusion. [[theory/g0_cycles/shifted_gcd/L2757_higher_pair_exclusion/_index|The complete level-three and level-four exclusions give the stronger necessary amplitude 21066]].

The [complete argument](_proof.md) gives the hypotheses, deductions and limits.

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant is claimed.

**How to verify.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared exact evidence]] gives the retained inputs, arithmetic model, scope and single replay command. Its finite checks do not settle a uniform open assertion.

## Roadmap

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/_index|The research sketch]] states the remaining global bound and the crossing and height obligations. The stated result is complete at author standing; it does not settle the global bound.
