---
name: theory/g1_tower/L3962_area_positive_root_barrier
desc: "An area-only bound cannot both beat the dyadic scale and exclude all positive roots."
tags: []
sources: []
id: L3962
statement: |
  Let h be a norm on R^2 satisfying h(A,B)>=|A|+|B|, let a be the
  area of its unit ball, and k=min_(x>=1)h(1,-x). Then a*k<=4.
  Consequently, for every Q>0 and R=2 sqrt(Q/a), the inequalities
  R<Q and R<k cannot both hold. In particular the area-only
  first-minimum estimate cannot simultaneously certify positive
  dyadic surplus and exclude every positive integer root by this cone.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:40:00Z
updated: 2026-10-28T01:51:32Z
---

# theory/g1_tower/L3962_area_positive_root_barrier

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3962_area_positive_root_barrier/_proof|_proof]]: An area-only bound cannot both beat the dyadic scale and exclude all positive roots.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is an
elementary convex-geometric inequality. It rules out only the stated
area-plus-root certificate, not a height estimate using actual word data.

**How to verify.** Read the proof and run the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/evidence/_index|exact polygon and root-breakpoint checks]].
The hypothesis control $h=\ell_1/4$ gives $ak=16$ and lies outside the claim.

## Roadmap

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/height_repairs|Joint coefficient constraints and source-dependent minima remain possible inputs]].
No dynamical hypothesis is used, so this theorem excludes no orbit of
either signed three-map or the five-map.
