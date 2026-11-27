---
name: theory/g0_cycles/shifted_gcd/L2739_union_certificate
title: "L2739: Union of raw and normalized size certificates"
desc: "L2739: Union of raw and normalized size certificates."
tags: []
sources: []
id: "L2739"
statement: "For a primitive positive rational unit cycle of minimum greater than one, use D,H,M,T_i from L2731, assume H>=2, and let strip(z) remove all factors of two and three from |z| for nonzero integers z. Let B be the least nonzero entry among strip(T_i), strip(T_i-T_j), and strip(strip(T_i)-strip(T_j)). Then M B<=D."
status: "refuted"
depends_on: ["L2731"]
tier: 0
created: "2026-10-27T10:24:13Z"
updated: 2026-10-27T14:38:35Z
---

# L2739: Union of raw and normalized size certificates

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2739_union_certificate/_refutation|_refutation]]: Author-recorded argument for L2739.

***

[[theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator/_index|L2731 identifies tau as a divisor prime to six of every candidate]]. A small candidate would prove the global bound, but a primitive 15601-letter closed word has no such candidate. The exact global bound is not refuted.

The [complete argument](_refutation.md) gives the hypotheses, deductions and limits.

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant is claimed.

**How to verify.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared exact evidence]] gives the retained inputs, arithmetic model, scope and single replay command. Its finite checks do not settle a uniform open assertion.

## Roadmap

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/_index|The research sketch]] states the remaining global bound and the crossing and height obligations. The stated result is complete at author standing; it does not settle the global bound.
