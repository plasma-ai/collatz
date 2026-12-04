---
name: theory/g0_cycles/shifted_gcd/L10132_three_residual_cylinder_exclusions
title: "L10132: Three complete residual cylinder exclusions"
desc: "Ten exact affine path certificates exclude three specified 90-bit cylinders; seven other first-test inputs retain their unresolved leaves."
tags: []
sources: []
id: "L10132"
statement: "In the cell (delta,d)=(3,5), no positive ordinary u in any of the following cylinders supports two infinite permitted physical paths starting from U=u and V=8^5*u-a, where each physical numerator is 14U-5 and every exact exponent in (3n+5)/2^e is 1 modulo3: (a,u mod2^90)=(8048,48316505212346850350113926), (11176,65892202892652735983540870), or (10472,80519321870048552395243684). The complete rejecting covers have respectively two, six and two leaves."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T18:36:03Z
---

# L10132: Three complete residual cylinder exclusions

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10132_three_residual_cylinder_exclusions/_proof|_proof]]: Ten exact affine path certificates exclude three specified 90-bit cylinders; seven other first-test inputs retain their unresolved leaves.

[[theory/g0_cycles/shifted_gcd/L10132_three_residual_cylinder_exclusions/evidence/_index|evidence/]]: The checker replays the ten complete rejecting leaves and the retained partial covers using exact affine arithmetic. It verifies all cylinder coverage and endpoint interfaces; unresolved leaves remain unresolved. Expected runtime: about a minute.

***

The [proof](_proof.md) gives the argument and its exact scope.
The [executable evidence](evidence/_index.md) checks its finite numerical obligations.

**Dependency roles.** The exclusion is a direct affine-valuation calculation. The [[theory/g0_cycles/shifted_gcd/L2766_coalescing_sibling_closure/_index|equal-clock continuation framework]] is contextual; no consumer theorem is needed for the ten rejecting leaves.

**Standing.** Author-recorded, tier 0. No independent examination or
formal verification is asserted. This result does not settle the rational
shifted-gcd bound or the unbounded ordinary closing problem.

## Roadmap

The stated result is established at this standing. The
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/zero_exit_returns|complete closing problem and remaining repairs]]
retain their unresolved obligations.
