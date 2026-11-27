---
name: theory/g0_cycles/shifted_gcd/L2762_four_block_exclusion
title: "L2762: Shifted-gcd bound for words with at most four blocks"
desc: "L2762: Shifted-gcd bound for words with at most four blocks."
tags: []
sources: []
id: "L2762"
statement: "Using the effective irrationality measure of L328 with its published-source qualification: let w be a cyclic exponent word with D=2^E-3^K>0, exact H=gcd_i(e_i-1)>=2, and at most four exponents greater than one. Its shifted denominator d from L2731 satisfies d>=2^H-1. Hence every primitive positive rational literal-unit 3x+1 cycle whose exponent word has at most four entries greater than one satisfies G<=2q. At each of the 95 pairs (K,E) specified in the proof using rational upper bounds for S_m, every admissible m-block word also satisfies d>=2^(H+1)-3."
status: "proved"
depends_on: ["L2731", "L2732", "L328"]
tier: 0
created: 2026-10-27T17:44:00Z
updated: 2026-10-27T17:44:00Z
---

# L2762: Shifted-gcd bound for words with at most four blocks

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2762_four_block_exclusion/_proof|_proof]]: Author-recorded argument for L2762.

***

This extends the two-block case of L2733 to four blocks without using the exploratory word census. For each fixed block count the reduction leaves a finite list of length and exponent pairs. That list grows quickly with the block count, so the method gives no bound uniform in it.

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator/_index|L2731 supplies d, rho=M/d and the failure range log2(3)<E/K<2]]; [[theory/g0_cycles/shifted_gcd/L2732_cyclic_block_bound/_index|L2732 supplies the block-count size bound]]; [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies only the stated effective logarithm bound for the infinite tail]]. The Rhin theorem behind that input is consumed as published and is not re-derived here.

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant is claimed.

The [complete argument](_proof.md) gives the exact hypotheses and scope.

**Evidence.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared evidence]] states the retained inputs, replay command, checked domains and limitations. Computational checks do not settle an unbounded open assertion.

## Roadmap

The stated result is complete at author standing. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closure_route|The closing sketch]] records the remaining obligation, which is uniform in the block count.
