---
name: theory/g0_cycles/shifted_gcd/L2758_pair_terminal_families
title: "L2758: Two uniform terminal rules for coupled paths"
desc: "L2758: Two uniform terminal rules for coupled paths."
tags: []
sources: []
id: "L2758"
statement: "Let delta>=2, B=2^delta, M=B-1 and odd 0<d<M, and use exact positive ordinary integer paths 2^(1+delta k)V=3U+d*(B^k-1)/M. If l>0 and a=d*(B^l-1)/(3M) is integral, the two inputs u and B^l u-a have equal successors, so cannot be distinct phases of one primitive cycle. If the nonzero ordinary inputs u and B^l u both have infinite allowed paths, then 3^(delta l)=1 modulo B. For delta>=3 this condition is equivalent to 2^(delta-2) dividing delta l; for delta=2 it is automatic."
status: "proved"
depends_on: []
tier: 0
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:13:00Z
---

# L2758: Two uniform terminal rules for coupled paths

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2758_pair_terminal_families/_proof|_proof]]: Author-recorded argument for L2758.

***

Coalescence is a cycle-pair obstruction, not an obstruction to two trajectories allowed to merge. The zero-offset rule instead excludes infinite paired paths when its congruence fails. In the least cell it excludes every odd zero-offset level and every even-level coalescence pair.

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant is claimed.

The [complete argument](_proof.md) gives the exact hypotheses and scope.

**Evidence.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared evidence]] states the retained inputs, replay command, checked domains and limitations. Computational checks do not settle an unbounded open assertion.

## Roadmap

The stated result is complete at author standing. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closure_route|The closing sketch]] retains the separate all-level crossing and crossing-free obligations.
