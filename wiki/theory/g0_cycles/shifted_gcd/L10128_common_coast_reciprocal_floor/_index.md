---
name: theory/g0_cycles/shifted_gcd/L10128_common_coast_reciprocal_floor
title: "L10128: An unconditional reciprocal packing period bound"
desc: "Ordinary two-sided packing bounds the reciprocal phase sum independently of period and forces m>2^3125 by certified continued fractions."
tags: []
sources: []
id: "L10128"
statement: "Let K=1551848006402113504948370330097145984603738386486617026684794267558205, a=3^266, b=2^422 and C=ab. Every primitive positive ordinary cycle of Z_next=3^(s-156)Z/2^s+K with exact v2(Z)=s in {422,423}, of length m and with n letters 423, satisfies sum_i 1/Z_i<=256/(C^3(C-4)), 0<(422m+n)-(266m+n)log_2(3)<2^-3135, and m>2^3125. These are necessary conditions, not a nonexistence assertion."
status: "proved"
tier: 0
depends_on: ["L10124"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T18:36:03Z
---

# L10128: An unconditional reciprocal packing period bound

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10128_common_coast_reciprocal_floor/_proof|_proof]]: Ordinary two-sided packing bounds the reciprocal phase sum independently of period and forces m>2^3125 by certified continued fractions.

[[theory/g0_cycles/shifted_gcd/L10128_common_coast_reciprocal_floor/evidence/_index|evidence/]]: The checker constructs rigorous 7000-bit logarithm intervals, recomputes the common continued-fraction prefix and checks the exact denominator inequalities. Expected runtime: a few seconds.

***

The [proof](_proof.md) gives the argument and its exact scope.
The [executable evidence](evidence/_index.md) checks its finite numerical obligations.

**Dependency roles.** The [[theory/g0_cycles/shifted_gcd/L10124_common_coast_phase_packing/_index|unconditional context packing and representative exclusion]] supply the phase count and initial floor; none of its qualified logarithm bounds is used.

**Standing.** Author-recorded, tier 0. No independent examination or
formal verification is asserted. This result does not settle the rational
shifted-gcd bound or the unbounded ordinary closing problem.

## Roadmap

The stated result is established at this standing. The
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/zero_exit_returns|complete closing problem and remaining repairs]]
retain their unresolved obligations.
