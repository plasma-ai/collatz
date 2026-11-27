---
name: theory/g0_cycles/shifted_gcd/L2777_two_run_return_exclusion
title: "L2777: Every two-run mixed return word is nonintegral"
desc: "L2777: Every two-run mixed return word is nonintegral."
tags: []
sources: []
id: L2777
statement: "Using the effective irrationality measure of L328 with its published-source qualification, no nonempty positive ordinary cyclic sequence can follow a word of R_t(u)=3^t*u/2^(t+8)+1/8, t>=11, having at most two maximal constant cyclic runs. Equivalently, the closing numerator of every such word with D=2^(T+8m)-3^T>0 is not divisible by D. The mixed case covers every R_a^h R_b^k with a in {11,12,13}, b>=14 and h,k>=1."
status: proved
tier: 0
depends_on: ["L2760", "L328"]
created: 2026-10-28T03:26:10Z
updated: 2026-10-28T03:26:10Z
---

# L2777: Every two-run mixed return word is nonintegral

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2777_two_run_return_exclusion/_proof|_proof]]: Whole-divisor cancellation, ordinary phase floors, a qualified infinite tail and a complete finite base.

***

Using the effective irrationality measure of L328 with its published-source qualification, no nonempty positive ordinary cyclic sequence can follow a word of R_t(u)=3^t*u/2^(t+8)+1/8, t>=11, having at most two maximal constant cyclic runs. Equivalently, the closing numerator of every such word with D=2^(T+8m)-3^T>0 is not divisible by D. The mixed case covers every R_a^h R_b^k with a in {11,12,13}, b>=14 and h,k>=1.

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L2760_mixed_return_closure/_index|L2760 supplies ordinary closure iff D divides N and the phase valuations]]; [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies only the qualified infinite-tail logarithm bound]]. Rhin's published theorem is consumed as stated; its source proof is not re-derived here.

**Standing.** Author-recorded, tier 0. The infinite range retains the published-source qualification above. No independent examination or Lean warrant is claimed. The [complete argument](_proof.md) states the exact scope.

**Evidence.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared executable evidence]] preserves the required finite inputs, complete check domains and replay command. Its checks do not settle unrestricted closing.

## Roadmap

The stated result is complete at author standing. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/mixed_closing_repairs|The continuation sketch]] identifies the missing uniform argument. The global shifted-gcd bound remains open.
