---
name: theory/g0_cycles/shifted_gcd/L2743_coprime_denominator
title: "L2743: Coprime defect and the reduced cycle denominator"
desc: "L2743: Coprime defect and the reduced cycle denominator."
tags: []
sources: []
id: "L2743"
statement: "In the notation of L2731, if gcd(D,M)=1, then gcd(D,T_0)=gcd(D,C_0) and d=q, where C_0=2M T_0-D. Without this coprimality hypothesis d=q need not hold."
status: "proved"
depends_on: ["L2731"]
tier: 0
created: "2026-10-27T14:30:00Z"
updated: 2026-10-27T14:38:35Z
---

# L2743: Coprime defect and the reduced cycle denominator

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2743_coprime_denominator/_proof|_proof]]: Author-recorded argument for L2743.

***

[[theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator/_index|L2731 supplies C_0+D=2M T_0 and the exact denominator formulas]]. This is an arithmetic specialization, not a lower bound on q.

The [complete argument](_proof.md) gives the hypotheses, deductions and limits.

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant is claimed.

**How to verify.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared exact evidence]] gives the retained inputs, arithmetic model, scope and single replay command. Its finite checks do not settle a uniform open assertion.

## Roadmap

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/_index|The research sketch]] states the remaining global bound and the crossing and height obligations. The stated result is complete at author standing; it does not settle the global bound.
