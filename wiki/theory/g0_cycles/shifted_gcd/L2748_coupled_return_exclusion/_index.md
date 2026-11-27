---
name: theory/g0_cycles/shifted_gcd/L2748_coupled_return_exclusion
title: "L2748: Coupled return exclusions at ratio five sevenths"
desc: "L2748: Coupled return exclusions at ratio five sevenths."
tags: []
sources: []
id: "L2748"
statement: "On positive ordinary integers with exact partial-map rows 2^(1+3k)v=3u+5*(8^k-1)/7, k>=0, there are no two infinite paths starting at u and 8u-2. Over Z_2 the unique such initial pair is 67/171 and 194/171. Nor do two positive ordinary infinite paths start at u and 64u-a for any a=16,...,22, or at u and 4096u-1440. If two positive ordinary infinite paths start at a strict crossing u_high=8^l u_low-a, l>=3 and a=15 mod 64, then (u_high+15)/64 and u_low give a strict crossing at level l-2 with offset (a-15)/64 and infinite paths. Consequently all offsets a=(47*64^h-5)/21 at levels l=1+2h are excluded, h>=0."
status: "proved"
depends_on: []
tier: 0
created: "2026-10-27T14:30:00Z"
updated: 2026-10-27T14:38:35Z
---

# L2748: Coupled return exclusions at ratio five sevenths

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2748_coupled_return_exclusion/_proof|_proof]]: Author-recorded argument for L2748.

***

Complete finite residue covers reduce the level-one pair to the return R(v)=(243v+1045)/2048. Its noninteger fixed point separates ordinary integer persistence from rational or 2-adic persistence. These are partial crossing exclusions, with no conclusion for every level.

The [complete argument](_proof.md) gives the hypotheses, deductions and limits.

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant is claimed.

**How to verify.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared exact evidence]] gives the retained inputs, arithmetic model, scope and single replay command. Its finite checks do not settle a uniform open assertion.

## Roadmap

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/_index|The research sketch]] states the remaining global bound and the crossing and height obligations. The stated result is complete at author standing; it does not settle the global bound.
