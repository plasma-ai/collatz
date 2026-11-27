---
name: theory/g0_cycles/shifted_gcd/L2779_paired_block_return_exclusion
title: "L2779: A common interval excludes all paired-block closing words"
desc: "L2779: A common interval excludes all paired-block closing words."
tags: []
sources: []
id: L2779
statement: "Every nonempty cyclic concatenation of the return blocks (13,14) and (14,13), interpreted using R_t(u)=3^t*u/2^(t+8)+1/8, has every pair-boundary rational fixed coordinate in [1935396044800/1170495537221,2353338253312/1170495537221], a subinterval of (1,3). Consequently no such word closes on a positive ordinary integer sequence, for any number or arrangement of those blocks."
status: proved
tier: 0
depends_on: ["L2759", "L2760"]
created: 2026-10-28T03:26:10Z
updated: 2026-10-28T03:26:10Z
---

# L2779: A common interval excludes all paired-block closing words

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2779_paired_block_return_exclusion/_proof|_proof]]: Positive convex weights bound every pair boundary below its ordinary valuation floor.

***

Every nonempty cyclic concatenation of the return blocks (13,14) and (14,13), interpreted using R_t(u)=3^t*u/2^(t+8)+1/8, has every pair-boundary rational fixed coordinate in [1935396044800/1170495537221,2353338253312/1170495537221], a subinterval of (1,3). Consequently no such word closes on a positive ordinary integer sequence, for any number or arrangement of those blocks.

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L2759_unbounded_same_state_returns/_index|L2759 supplies the ordinary input cylinders and physical return words]]; [[theory/g0_cycles/shifted_gcd/L2760_mixed_return_closure/_index|L2760 identifies the rational fixed coordinates with the closing words]].

**Standing.** Author-recorded, tier 0. No independent examination or Lean warrant is claimed. The [complete argument](_proof.md) states the exact scope.

**Evidence.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared executable evidence]] preserves the required finite inputs, complete check domains and replay command. Its checks do not settle unrestricted closing.

## Roadmap

The stated result is complete at author standing. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/mixed_closing_repairs|The continuation sketch]] identifies the missing uniform argument. The global shifted-gcd bound remains open.
