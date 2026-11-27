---
name: theory/g0_cycles/shifted_gcd/L2736_normalized_difference_bound
title: "L2736: Normalized single-difference certificate bound"
desc: "L2736: Normalized single-difference certificate bound."
tags: []
sources: []
id: L2736
statement: "For a primitive positive rational unit cycle of minimum greater than one, use D,H,M,T_i from L2731, assume H>=2, and let strip(z) remove all factors of two and three from |z| for nonzero integers z. Put c_i=strip(T_i), and let B_core be the least of c_i and all nonzero strip(c_i-c_j). Then M B_core<=D."
status: refuted
tier: 0
depends_on: [L2731]
created: 2026-10-27T10:24:13Z
updated: 2026-10-27T10:24:13Z
---

# L2736: Normalized single-difference certificate bound

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2736_normalized_difference_bound/_refutation|_refutation]]: Author-recorded argument for L2736, with its hypotheses and limitations.

***

[[theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator/_index|L2731 supplies the ordinary cyclic T values]]. The [refutation](_refutation.md) is a different 41-letter cycle. Raw differences succeed on this witness, so it does not refute the union recipe.

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant is claimed.

**How to verify.** Read the argument on this card and its companion page, where present. [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|the shared exact evidence]] states the exact finite checks and their single command; those checks do not prove an open uniform assertion.

## Roadmap

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/_index|the shifted-gcd research sketch]] records the remaining global obligation and the tested repairs. The stated result is complete at author standing; it does not settle the global target.
