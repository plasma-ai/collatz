---
name: theory/g0_cycles/shifted_gcd/L2776_grouped_residue_growth
title: "L2776: Three-return exponential residue growth is false"
desc: "L2776: Three-return exponential residue growth is false."
tags: []
sources: []
id: L2776
statement: "For t>=11 let R_t(u)=(3^t*u+2^(t+5))/2^(t+8). For an ordered m-letter word W put T=sum t_i, B=T+8m and R_W(u)=(3^T*u+N_W)/2^B. Let a_m be the minimum of the least positive residue -N_W*3^(-T) modulo 2^B over all such words with 2^B>3^T. Then a_(m+3)>=2^48*a_m for every m>=1."
status: refuted
tier: 0
depends_on: ["L2759", "L2760"]
created: 2026-10-28T03:26:10Z
updated: 2026-10-28T03:26:10Z
---

# L2776: Three-return exponential residue growth is false

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2776_grouped_residue_growth/_refutation|_refutation]]: An exact length-eight minimum and a length-eleven witness defeat the proposed factor.

***

For t>=11 let R_t(u)=(3^t*u+2^(t+5))/2^(t+8). For an ordered m-letter word W put T=sum t_i, B=T+8m and R_W(u)=(3^T*u+N_W)/2^B. Let a_m be the minimum of the least positive residue -N_W*3^(-T) modulo 2^B over all such words with 2^B>3^T. Then a_(m+3)>=2^48*a_m for every m>=1.

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L2759_unbounded_same_state_returns/_index|L2759 supplies the full ordinary return cylinders]]; [[theory/g0_cycles/shifted_gcd/L2760_mixed_return_closure/_index|L2760 supplies the numerator recurrence and positive rational closing convention]].

**Standing.** Author-recorded, tier 0. No independent examination or Lean warrant is claimed. The [complete argument](_refutation.md) states the exact scope.

**Evidence.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared executable evidence]] preserves the required finite inputs, complete check domains and replay command. Its checks do not settle unrestricted closing.

## Roadmap

The stated supplier is refuted at author standing. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/mixed_closing_repairs|The continuation sketch]] identifies the missing uniform argument. The global shifted-gcd bound remains open.
