---
name: theory/models_computation/moving_scale_hubs/L5976_positive_spatial_cost_bound
title: "An open positive spatial escape-cost estimate"
desc: "The complete auxiliary time tail is paid, but the actual escape mask must have a subcritical Green-weighted positive residue imbalance."
id: "L5976"
statement: "For the ordinary 3x+1 complete escape mask and positive Green cost U_+ of L5449, there exists an unbounded sequence of dyadic R along which R^(43/32)U_+(R-1,R^3) tends to zero."
status: "open"
depends_on: ["L5449"]
created: 2026-10-27T08:45:00Z
updated: 2026-10-27T10:17:12Z
---

# An open positive spatial escape-cost estimate

[[theory/models_computation/moving_scale_hubs/_index|..]]

***

[[theory/models_computation/moving_scale_hubs/L5449_spatial_escape_resolvent/_index|The complete spatial consumer]]
proves that this would imply boundedness. Its finite expected-duration bound
pays every auxiliary future step. The remaining cost still depends on the
actual all-time integer escape mask.

The [[research/models_computation/moving_scale_hubs/spatial_escape|spatial sketch]]
retains both signs of the finite discrepancy and strictly positive cost even
when the complete source count is zero. A pointwise sign, uniform residue
replacement or finite-horizon mask is not an available premise.

The critical rate for the positive part of the *signed* Green cost would be
equivalent to the complete-count rate. That identity does not prove this
unsigned positive-cost bound. The assertion is neither refuted nor proved by
the complete finite tests.


## How to test

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared finite evidence]]
is run by:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --maximal-only
~~~

It tests exactly the declared finite domains. It cannot establish the
asymptotic or all-input assertion.

## Roadmap

The assertion is open and has no verification tier. No proof of boundedness,
strict-weakness classification or keystone claim is supplied.
The [[theory/models_computation/moving_scale_hubs/L5978_critical_spatial_cost_bound/_index|cofinal o(1/R) estimate]]
is a distinct weaker sufficient target, by the
[[theory/models_computation/moving_scale_hubs/L5977_density_root_cost_consumer/_index|density-root argument]].
Neither upper assertion is proved.
