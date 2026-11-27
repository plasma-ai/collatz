---
name: theory/g0_cycles/L2516_rotated_upper_content_equality
desc: >-
  L2516: All-phase upper-anchor content equality fails on a primitive normalized unit source with minimum greater than three.
tags: []
sources: []
id: L2516
statement: >-
  For every primitive positive cyclic word e of length K>=2 with
  E=sum e_i, D=2^E-3^K>0 and minimum literal unit source value at
  least three, let P_r(X)=sum_i 2^(sum_(j<i)e_(r+j))*X^(K-1-i)
  for its K rotations, and g=gcd(D,P_0(3)). Then the gcd over all
  rotations r of core Res(X^(K+1)-3*2^E,P_r) equals g, where core
  removes only the factors two and three.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T19:34:58Z
updated: 2026-10-27T19:34:58Z
---

# theory/g0_cycles/L2516_rotated_upper_content_equality

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2516_rotated_upper_content_equality/_refutation|_refutation]]: Full argument location, exact scope and author standing for L2516.

***

The [counterexample](_refutation.md) has K=49,E=83,g=5 and
all-phase upper gcd 25. Its minimum exceeds three and a permitted
normalized cut is explicitly retained. The lower-anchor family has
gcd five on this example, so the opposite-degree repair survives.
The ramification explanation retains complete prime powers.

**Standing.** Author-recorded, tier 0. No independent verification or
whole-target solution is claimed.

## How to verify

The [[research/g0_cycles/shared_integer_values/residual_shadows/evidence/_index|exact evidence contract]]
gives the complete command, inputs, arithmetic model and finite scope.

## Roadmap

No gap is claimed in the stated result. The
[[research/g0_cycles/shared_integer_values/residual_shadows/_index|whole-target sketch]]
retains the uniform strict divisor gap and the tested carry construction.
