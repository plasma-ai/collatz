---
name: theory/g0_cycles/shifted_gcd/L2746_large_prime_power_supplier
title: "L2746: A large prime-power supplier for the denominator bound"
desc: "L2746: A large prime-power supplier for the denominator bound."
tags: []
sources: []
id: "L2746"
statement: "For every primitive positive rational literal-unit cycle with minimum greater than one and H>=2, the denominator d of L2731 has a maximal prime-power factor p^v_p(d) at least M=2^H-1."
status: "refuted"
depends_on: ["L2731"]
tier: 0
created: "2026-10-27T14:30:00Z"
updated: 2026-10-27T14:38:35Z
---

# L2746: A large prime-power supplier for the denominator bound

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2746_large_prime_power_supplier/_refutation|_refutation]]: Author-recorded argument for L2746.

***

[[theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator/_index|L2731 defines the uncancelled denominator d]]. Bounding one prime power cannot supply the global bound in this form.

The [complete argument](_refutation.md) gives the hypotheses, deductions and limits.

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant is claimed.

**How to verify.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared exact evidence]] gives the retained inputs, arithmetic model, scope and single replay command. Its finite checks do not settle a uniform open assertion.

## Roadmap

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/_index|The research sketch]] states the remaining global bound and the crossing and height obligations. The stated result is complete at author standing; it does not settle the global bound.
