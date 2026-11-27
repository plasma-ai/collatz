---
name: theory/models_computation/L9548_escaping_image_depth
desc: "Exact maximal escaping images, their native collision losses and a conditional logarithmic record-depth bound."
tags: []
sources: []
id: L9548
statement: |
  Let E_0(Y) be all positive integers below Y whose native shortcut
  orbit first exits [1,Y), and E_(m+1)(Y)=T(E_m(Y)) intersect [1,Y).
  Then E_m is exactly the set of escaping vertices of ancestry height at
  least m. For the plus-three map N_(m+1)=N_m-e_m-c_m, where e_m
  counts upward exits and c_m counts odd x with x,3x+1 in E_m.
  If a fixed integer b>=1 and constants 0<rho<1, B>0 satisfy N_m(2^q)>Bq implies
  N_(m+b)(2^q)<=rho N_m(2^q) for all sufficiently large q and all m,
  then D(y)<=(b/log2(1/rho)+B)log2(y)+O(1) at divergent endpoints.
  The uniform pressure antecedent is not asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:50:00Z
updated: 2026-10-28T09:03:17Z
---

# theory/models_computation/L9548_escaping_image_depth

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9548_escaping_image_depth/_proof|_proof]]: Exact maximal escaping images, their native collision losses and a conditional logarithmic record-depth bound.

***

Author-recorded theorem, tier 0. The [[theory/models_computation/L9548_escaping_image_depth/_proof|proof]] gives the
complete argument. The [[research/record_depth_duality/escaping_images/evidence/_index|shared executable evidence]] checks
the exact native arithmetic and finite interfaces; it is not independent
verification or a uniform asymptotic estimate.

## Roadmap

The finite graph identities and conditional implication are proved.
The uniform pressure antecedent remains open, as does the matching FAST
estimate in the [[research/record_depth_duality/escaping_images/_index|complete conditional consumer]].
Finite pressure checks give neither conclusion.
