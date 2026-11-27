---
name: theory/g0_cycles/shifted_gcd/L2733_one_two_block_exclusion
title: "L2733: One- and two-block denominator exclusion"
desc: "L2733: One- and two-block denominator exclusion."
tags: []
sources: []
id: L2733
statement: "Using the effective irrationality measure |log_2(3)-p/q|>1/(360 q^(143/10)) of L328 with its published-source qualification, every one-block positive word 1^(K-1),(1+A), A>=1, has D=2^(K+A)-3^K>=2^A-1, with equality only at K=A=1. For every two-block word 1^(a-1),(1+A),1^(b-1),(1+B) with a,b,A,B>=1, H=gcd(A,B)>=2 and 3^(a+b)<2^(a+b+A+B)<4^(a+b), its shifted denominator d from L2731 satisfies d>=2^(H+1)-3. Both classes therefore satisfy G<=2q whenever their rational cycle has minimum greater than one."
status: proved
tier: 0
depends_on: [L2731, L2732, L328]
created: 2026-10-27T10:24:13Z
updated: 2026-10-27T10:24:13Z
---

# L2733: One- and two-block denominator exclusion

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2733_one_two_block_exclusion/_proof|_proof]]: Author-recorded argument for L2733, with its hypotheses and limitations.

***

[[theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator/_index|L2731 identifies the denominator to be bounded]]; [[theory/g0_cycles/shifted_gcd/L2732_cyclic_block_bound/_index|L2732 supplies the cyclic size estimate]]; [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies only the stated effective logarithm bound for the infinite tail]]. The Rhin theorem behind that input is consumed as published and is not re-derived here. The [proof](_proof.md) separates this tail from a rational continued-fraction certificate and a complete finite base.

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant is claimed.

**How to verify.** Read the argument on this card and its companion page, where present. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|the shared exact evidence]] states the exact finite checks and their single command; those checks do not prove an open uniform assertion.

## Roadmap

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/_index|the shifted-gcd research sketch]] records the remaining global obligation and the tested repairs. The stated result is complete at author standing; it does not settle the global target.
