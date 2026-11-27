---
name: theory/models_computation/L11175_native_radius_balance
title: "Real growth and odd denominators on a divergent native path"
desc: "Divergence gives real radius two, but exact odd denominators leave the product with the nonintegral finite-place radius at most one."
tags: []
sources: []
id: L11175
statement: |
  Let a in {3,5}, b=1, and let one positive integer native shortcut
  orbit tend to infinity. With o_j=sum_(i<j)(x_i mod 2),
  y_j=x_j/a^o_j and t_j=2^j y_j, log t_j=o(j), so sum y_j X^j
  has real radius exactly 2. After the first odd step its reduced
  denominator is exactly a^o_j, and liminf o_j/j>=log(2)/log(a).
  The a-adic radius is a^(-limsup o_j/j), so its product with the
  real radius is at most one. The rescaled real Hankel determinant
  has an upper bound exp(o(n^2)); at the critical odd density its
  termwise odd clearing ceiling has logarithm n^2 log(2)+o(n^2).
  This gives no positive radius-product margin or paid determinant
  height estimate.
status: proved
tier: 0
depends_on: ["L11171"]
created: 2026-10-29T06:00:00Z
updated: 2026-10-29T06:16:00Z
---

# Real growth and odd denominators on a divergent native path

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11175_native_radius_balance/_proof|_proof]]: Divergence gives subexponential real normalization while the exact odd denominator restores the finite-place cost.

***

**Dependency roles.** [[theory/models_computation/L11171_native_source_modules/_index|L11171 supplies the complete native identities and primitive divisibility]].

The [proof](_proof.md) establishes exactly the displayed statement.
The [[theory/models_computation/L11176_native_useful_height/_index|useful height supplier]] remains open; this result
does not exclude a divergent source or a nontrivial cycle.

**Verification.** Author-recorded, tier 0. The shared
[[research/models_computation/native_source_modules/evidence/_index|exact finite evidence]]
checks the retained native interfaces and all four signed/quinary control cycles.
No independent examination or Lean proof is claimed.

## Roadmap

The stated algebraic or selection result is complete. Its application still
requires the original-source height and occurrence obligations in the
[[research/models_computation/native_source_modules/argument|full argument]].
