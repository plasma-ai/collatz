---
name: theory/g0_cycles/shifted_gcd/L2751_crossing_free_cancellation
title: "L2751: No crossing forces unit cyclic cancellation"
desc: "L2751: No crossing forces unit cyclic cancellation."
tags: []
sources: []
id: "L2751"
statement: "For every primitive positive rational literal-unit cycle of minimum greater than one with H>=2, set B=2^H, r=d/(B-1), and U_i as in L2731. If no phase pair at any l>=1 satisfies U_i=B^l U_j-a with r(B^l-1)/3<a<r(B^l-1)/2, then tau=1."
status: "refuted"
depends_on: ["L2731"]
tier: 0
created: "2026-10-27T14:30:00Z"
updated: 2026-10-27T14:38:35Z
---

# L2751: No crossing forces unit cyclic cancellation

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2751_crossing_free_cancellation/_refutation|_refutation]]: Author-recorded argument for L2751.

***

[[theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator/_index|L2731 supplies the exact cyclic cancellation tau]]. The conclusion fails at a relaxed ratio r>1; the small-r version remains open.

The [complete argument](_refutation.md) gives the hypotheses, deductions and limits.

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant is claimed.

**How to verify.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared exact evidence]] gives the retained inputs, arithmetic model, scope and single replay command. Its finite checks do not settle a uniform open assertion.

## Roadmap

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/_index|The research sketch]] states the remaining global bound and the crossing and height obligations. The stated result is complete at author standing; it does not settle the global bound.
