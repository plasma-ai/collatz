---
name: theory/models_computation/L9556_retained_unary_grafts
desc: "Complete unary destinations admit arbitrarily costly retained grafts, even after every incoming old component is counted."
tags: []
sources: []
id: L9556
statement: |
  For every n>=1 there are an integer d>=n and c_n>0 such that, for every
  sufficiently large dyadic Y, at least c_n*Y distinct larger escaping
  components have the following configuration. An old root r returns in
  two steps to the leaf u of an entire unary old component of height d
  with root R. One has h_Y(r)>=n, R>8Y/9, R=3 mod4, and R exits 2Y
  in two steps. The excess h_Y(r)+2+d-max(h_Y(r),h_Y(R)) is at least
  n+2. If M is the maximum old height among all lower vertices of that
  larger component C, then its first empty image time H_C(2Y) satisfies
  H_C(2Y)-(M+1)>=n+3. All sources, returns and endpoints are native
  positive integers at the same dyadic cut.
status: proved
tier: 0
depends_on: ["L9548", "L9555"]
created: 2026-10-28T11:10:00Z
updated: 2026-10-28T11:27:10Z
---

# theory/models_computation/L9556_retained_unary_grafts

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9556_retained_unary_grafts/_proof|_proof]]: Complete unary destinations admit arbitrarily costly retained grafts, even after every incoming old component is counted.

***

Author-recorded theorem, tier 0. The [[theory/models_computation/L9556_retained_unary_grafts/_proof|proof]] gives the complete argument. The [[research/record_depth_duality/escaping_images/evidence/_index|shared executable evidence]] checks its finite interfaces and witnesses; it is not independent review or an asymptotic proof.


**Dependency roles.** [[theory/models_computation/L9548_escaping_image_depth/_index|L9548]]
identifies heights and image extinction; [[theory/models_computation/L9555_dyadic_forest_gluing/_index|L9555]]
organizes the retained returns between actual old components.


## Roadmap


The construction is complete at author standing. Its consequence for a
separable deficit budget is proved in
[[theory/models_computation/L9557_separable_deficit_cost/_index|L9557]].
It leaves signed cancellation across different components open.
