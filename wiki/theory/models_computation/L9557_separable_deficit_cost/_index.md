---
name: theory/models_computation/L9557_separable_deficit_cost
desc: "Separately maximizing positive component deficits has a linear cost in the interval size at every fixed lag."
tags: []
sources: []
id: L9557
statement: |
  For the positive 3x+1 map, let C range over all maximal escaping
  components below 2Y, and let E_m be the full escaping images. For a
  fixed integer b>=0 define D_C(m)=|E_(m+b)(2Y) intersect C|-|E_m(Y)
  intersect C| and K_b(Y)=sum_C max_{m>=0}(D_C(m))_+.
  There are c_b>0 and Y_b such that K_b(Y)>=c_b*Y for every dyadic
  Y>=Y_b. In particular this separable budget cannot be O(log Y).
  This does not assert the same lower bound after signed component
  differences and absorbed-component credits are summed before maximizing.
status: proved
tier: 0
depends_on: ["L9548", "L9556"]
created: 2026-10-28T11:10:00Z
updated: 2026-10-28T11:27:10Z
---

# theory/models_computation/L9557_separable_deficit_cost

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9557_separable_deficit_cost/_proof|_proof]]: Separately maximizing positive component deficits has a linear cost in the interval size at every fixed lag.

***

Author-recorded theorem, tier 0. The [[theory/models_computation/L9557_separable_deficit_cost/_proof|proof]] gives the complete argument. The [[research/record_depth_duality/escaping_images/evidence/_index|shared executable evidence]] checks its finite interfaces and witnesses; it is not independent review or an asymptotic proof.


**Dependency roles.** [[theory/models_computation/L9556_retained_unary_grafts/_index|L9556]]
supplies a positive density of components with an old-to-new extinction gap;
[[theory/models_computation/L9548_escaping_image_depth/_index|L9548]]
turns that gap into surviving vertices at the selected image time.


## Roadmap


The specified separable budget is ruled out. The
[[research/record_depth_duality/escaping_images/dyadic_comparison|signed global replacement]] retains both negative
component differences and absorbed-component credits; its uniform estimate
is unresolved.
