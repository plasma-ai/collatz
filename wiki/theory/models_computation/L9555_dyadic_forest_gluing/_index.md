---
name: theory/models_computation/L9555_dyadic_forest_gluing
desc: "Returning upper excursions attach to old leaves and reconstruct the complete larger escaping forest."
tags: []
sources: []
id: L9555
statement: |
  For positive 3x+1 and dyadic Y>=4, an old escaping root r<Y either exits
  [1,2Y) in at most three shortcut steps or returns below Y in exactly one
  of these cases: r=1 mod4 gives u=(3r+1)/4 in two steps; r=3 mod8 and
  9r+5<8Y give u=(9r+5)/8 in three steps. Each returning u is at least
  Y/2 and is 1 mod3, hence a leaf of the entire old inverse graph.
  Collapse each escaping old component to its root, with a returning edge
  weighted by the excursion length plus the distance from u to its old root.
  Terminal exits, absorption into old bounded components, and directed cycles
  classify the larger escape exactly. Weighted terminal distances recover all
  exit times, and maximum propagation along the retained edges recovers all
  ancestry heights and image ranks of the larger escaping forest.
status: proved
tier: 0
depends_on: ["L9548"]
created: 2026-10-28T11:10:00Z
updated: 2026-10-28T11:27:10Z
---

# theory/models_computation/L9555_dyadic_forest_gluing

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9555_dyadic_forest_gluing/_proof|_proof]]: Returning upper excursions attach to old leaves and reconstruct the complete larger escaping forest.

***

Author-recorded theorem, tier 0. The [[theory/models_computation/L9555_dyadic_forest_gluing/_proof|proof]] gives the complete argument. The [[research/record_depth_duality/escaping_images/evidence/_index|shared executable evidence]] checks its finite interfaces and witnesses; it is not independent review or an asymptotic proof.


**Dependency role.** [[theory/models_computation/L9548_escaping_image_depth/_index|L9548]]
supplies the complete escaping forest and its height-to-image identity.


## Roadmap


The finite reconstruction is complete. A uniform estimate on its signed
rank differences remains open in the [[research/record_depth_duality/escaping_images/dyadic_comparison|dyadic depth route]].
