---
name: theory/models_computation/L9549_complete_unary_components
desc: "Every prescribed finite height occurs as a whole unary escaping component at a dyadic cut, including native signed controls."
tags: []
sources: []
id: L9549
statement: |
  For every odd a>=3, c in {-1,1} and n>=1, there is a dyadic
  Y and a complete native escaping component in [1,Y) consisting of
  exactly n+1 vertices in one chain. Its root exits in one step and has
  ancestry height n. For a=3 the root can be chosen nonzero modulo 3.
  Hence no fixed K>0 gives ancestry volume at least 2^(h/K) on all
  such components, even for unit roots of the plus-three map.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:50:00Z
updated: 2026-10-28T09:03:17Z
---

# theory/models_computation/L9549_complete_unary_components

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9549_complete_unary_components/_proof|_proof]]: Every prescribed finite height occurs as a whole unary escaping component at a dyadic cut, including native signed controls.

***

Author-recorded theorem, tier 0. The [[theory/models_computation/L9549_complete_unary_components/_proof|proof]] gives the
complete argument. The [[research/record_depth_duality/escaping_images/evidence/_index|shared executable evidence]] checks
the exact native arithmetic and finite interfaces; it is not independent
verification or a uniform asymptotic estimate.

## Roadmap

The counterfamily is complete at author standing. A logarithmic depth
proof must pay for the original integer size instead of demanding
exponential branching at every height. The
[[theory/models_computation/L9550_unary_root_interval_cover/_index|exact unary interval cover]]
tests that replacement without claiming a uniform bound.
