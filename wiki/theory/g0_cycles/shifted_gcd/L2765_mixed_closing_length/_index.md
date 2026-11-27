---
name: theory/g0_cycles/shifted_gcd/L2765_mixed_closing_length
title: "L2765: Integral mixed closing requires at least 460 returns"
desc: "L2765: An exact odd-integer recurrence, a certified return-length floor, and the limit of its scalar inequality."
tags: []
sources: []
id: "L2765"
statement: "For a nonempty cyclic word t_j>=11, let T=sum t_j and let D,N_m be the mixed-return denominator and numerator of L2760. With D>0, D dividing N_m is equivalent to a cyclic solution in positive odd ordinary integers of 2^(t_(j+1)+8)z_(j+1)=3^t_j z_j+1. Any such solution satisfies 0<(T+8m)ln(2)-T ln(3)<m/(2^19-1) and m>=460. The aggregate pair (m,T)=(460,6291) satisfies this necessary inequality, and for every m>=212581 some integer T>=11m satisfies it; neither assertion supplies an integral closing."
status: "proved"
depends_on: ["L2760"]
tier: 0
created: 2026-10-27T20:32:49Z
updated: 2026-10-28T05:49:39Z
---

# L2765: Integral mixed closing requires at least 460 returns

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2765_mixed_closing_length/_proof|_proof]]: Author-recorded argument and exact rational certificate for L2765.

***

The result constrains [[theory/g0_cycles/shifted_gcd/L2761_mixed_return_nondivisibility/_index|the open arbitrary-length divisibility problem]]. It counts returns in the given word, not blocks in its primitive literal cycle.

[[theory/g0_cycles/shifted_gcd/L10106_two_sided_length_floor/_index|The two-sided residue floor strengthens the necessary count to 111457]],
while retaining the same distinction between a scalar admissibility test
and actual ordinary closing.

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L2760_mixed_return_closure/_index|L2760 supplies the unique rational closing and every cyclic valuation]].

**Standing.** Author-recorded, tier 0. The [argument](_proof.md) includes an exact finite logarithm certificate. No independent review or Lean warrant is claimed.

**Evidence.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared evidence]] replays the rational logarithm bounds and the repeated-word control.

## Roadmap

The stated necessary condition is complete at author standing. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/mixed_returns|The mixed-return approach]] retains switching and arbitrary-length ordinary divisibility as open obligations.
