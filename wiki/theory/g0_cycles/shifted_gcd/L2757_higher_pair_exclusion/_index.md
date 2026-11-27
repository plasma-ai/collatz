---
name: theory/g0_cycles/shifted_gcd/L2757_higher_pair_exclusion
title: "L2757: Complete higher-level pair exclusions and a necessary amplitude"
desc: "L2757: Complete higher-level pair exclusions and a necessary amplitude."
tags: []
sources: []
id: "L2757"
statement: "In the cell delta=3,d=5, with exact positive ordinary integer rows 2^(1+3k)V=3U+5*(8^k-1)/7, no two infinite paths start at a strict crossing (u,8^l u-a) of level l=3 or l=4. Here a ranges over 122,...,182 or 976,...,1462 respectively. At level five, no pair with offset in A={7946,7951,8028,8128,8202,8207,8380,8424,8634,8688,8762,8791,8842,8847,8855,8999,9167,9594,9639,9679,9856,9916,10108,10250,10255,10408,10583,10762,10767,11130,11322,11356} can be distinct phases of one primitive cycle. Consequently any primitive cycle in this cell with gcd(K,sum k_i)>1 has max U_i/min U_i>=21066."
status: "proved"
depends_on: ["L2758", "L2748", "L2750"]
tier: 0
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:13:00Z
---

# L2757: Complete higher-level pair exclusions and a necessary amplitude

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2757_higher_pair_exclusion/_proof|_proof]]: Author-recorded argument for L2757.

***

The complete dyadic covers quantify over all ordinary inputs and allow unbounded exponents. Levels three and four concern infinite paths. The level-five clause uses cycle injectivity at coalescence leaves, so has the narrower scope stated.

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L2758_pair_terminal_families/_index|L2758 supplies the terminal cycle-pair rules]]. [[theory/g0_cycles/shifted_gcd/L2748_coupled_return_exclusion/_index|L2748 excludes levels one and two]], and [[theory/g0_cycles/shifted_gcd/L2750_crossing_free_rotation/_index|L2750 forces a crossing for noncoprime counts]], giving the amplitude consequence.

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant is claimed.

The [complete argument](_proof.md) gives the exact hypotheses and scope.

**Evidence.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared evidence]] states the retained inputs, replay command, checked domains and limitations. Computational checks do not settle an unbounded open assertion.

## Roadmap

The stated result is complete at author standing. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closure_route|The closing sketch]] retains the separate all-level crossing and crossing-free obligations.
