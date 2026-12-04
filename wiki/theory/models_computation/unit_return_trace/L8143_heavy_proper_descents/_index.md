---
name: theory/models_computation/unit_return_trace/L8143_heavy_proper_descents
title: "Heavy proper integer first descents"
desc: "Let s=log_2(3), u=3076/3075 and rho=(6/3^s)u^(-s). For every integer r>=1 with u^r>2 there is a positive odd integer n whose first value below n occurs at odd step r and whose length-r density weight 6^r/3^A is greater than rho^r, where A is the total dyadic exponent. Thus proper first descents of arbitrarily large lengths need not contract the normalized density weight."
id: "L8143"
statement: "Let s=log_2(3), u=3076/3075 and rho=(6/3^s)u^(-s). For every integer r>=1 with u^r>2 there is a positive odd integer n whose first value below n occurs at odd step r and whose length-r density weight 6^r/3^A is greater than rho^r, where A is the total dyadic exponent. Thus proper first descents of arbitrarily large lengths need not contract the normalized density weight."
status: "proved"
depends_on: []
tier: 0
created: "2026-10-28T00:06:08Z"
updated: 2026-10-28T00:12:00Z
---

# Heavy proper integer first descents

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8143_heavy_proper_descents/_proof|_proof]]: Argument, exact scope, and limitations for the stated claim.

***

Let s=log_2(3), u=3076/3075 and rho=(6/3^s)u^(-s). For every integer r>=1 with u^r>2 there is a positive odd integer n whose first value below n occurs at odd step r and whose length-r density weight 6^r/3^A is greater than rho^r, where A is the total dyadic exponent. Thus proper first descents of arbitrarily large lengths need not contract the normalized density weight.

[[research/models_computation/unit_return_trace/height_depth/repeated_words|Exact additional examples occur at r=306 and r=4096, with full original integer inputs]]. These inputs are too large to refute the much slower source-height ladder.

## Evidence and standing

Author-recorded tier 0; no independent review or Lean proof is asserted.

[_proof.md](_proof.md) gives the argument.

[[research/models_computation/unit_return_trace/height_depth/evidence/_index|The executable evidence states the finite scope, exact witnesses, and replay command]].

## Roadmap

The stated proof or refutation is complete at author level. [[research/models_computation/unit_return_trace/height_depth/_index|The height and depth sketch records what remains needed for cycle exclusion]].
