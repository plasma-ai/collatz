---
name: theory/g0_cycles/shifted_gcd/L2742_integer_slice
title: "L2742: The ordinary integer slice of the shifted-gcd bound"
desc: "L2742: The ordinary integer slice of the shifted-gcd bound."
tags: []
sources: []
id: "L2742"
statement: "Every nontrivial positive ordinary integer literal-unit 3x+1 cycle (q=1) all of whose odd-step exponents are odd violates G<=2q. In the exact H=2 slice of L2731, a violation d<3 is equivalent to a nontrivial ordinary integer cycle with gcd_i(e_i-1)=2. This does not identify all odd-exponent cycles with exact H=2."
status: "proved"
depends_on: ["L2731"]
tier: 0
created: "2026-10-27T14:30:00Z"
updated: 2026-10-27T14:38:35Z
---

# L2742: The ordinary integer slice of the shifted-gcd bound

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L2742_integer_slice/_proof|_proof]]: Author-recorded argument for L2742.

***

[[theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator/_index|L2731 supplies the exact cancellation denominator d and q=d/gcd(d,M)]]. The result diagnoses a hard ordinary-integer subcase; it excludes neither that subcase nor the full rational target.

The [complete argument](_proof.md) gives the hypotheses, deductions and limits.

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant is claimed.

**How to verify.** [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/evidence/_index|The shared exact evidence]] gives the retained inputs, arithmetic model, scope and single replay command. Its finite checks do not settle a uniform open assertion.

## Roadmap

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/_index|The research sketch]] states the remaining global bound and the crossing and height obligations. The stated result is complete at author standing; it does not settle the global bound.
