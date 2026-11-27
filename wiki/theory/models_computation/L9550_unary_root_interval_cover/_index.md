---
name: theory/models_computation/L9550_unary_root_interval_cover
desc: "A disjoint guarded interval representation preserves every original root of a prescribed native unary prefix below a fixed dyadic cut."
tags: []
sources: []
id: L9550
statement: |
  For the plus-three shortcut map and fixed Y=2^q with integer q>=1, the roots
  0<x<Y with T(x)>=Y and exactly one native predecessor below Y at each
  of their first n inverse positions admit an exact disjoint finite cover
  by integer cylinders x=r+M*t, v_n=e+V*t, lo<=t<=hi. Intersecting
  native height and residue guards in the same parameter constructs the
  next cover. An empty cover certifies absence of such prefixes. No
  uniform logarithmic length or polynomial complexity bound is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:50:00Z
updated: 2026-10-28T09:03:17Z
---

# theory/models_computation/L9550_unary_root_interval_cover

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9550_unary_root_interval_cover/_proof|_proof]]: A disjoint guarded interval representation preserves every original root of a prescribed native unary prefix below a fixed dyadic cut.

***

Author-recorded theorem, tier 0. The [[theory/models_computation/L9550_unary_root_interval_cover/_proof|proof]] gives the
complete argument. The [[research/record_depth_duality/escaping_images/evidence/_index|shared executable evidence]] checks
the exact native arithmetic and finite interfaces; it is not independent
verification or a uniform asymptotic estimate.

## Roadmap

The finite cover algorithm is exact at author standing. The open next
step is to preserve certified sibling heights through the same source
parameter, so it applies to the pruned images in
[[theory/models_computation/L9548_escaping_image_depth/_index|L9548]].
The infinite sibling-imbalance counterfamily rules out a fixed bounded
correction to the full-tree unary guard.
