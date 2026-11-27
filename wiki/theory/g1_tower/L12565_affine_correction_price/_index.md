---
name: theory/g1_tower/L12565_affine_correction_price
title: Full affine correction and surplus price
desc: |
  Full affine correction and surplus price, with its precise source scope and author-recorded argument.
tags: []
sources: []
id: L12565
statement: |
  For an integral native quadratic contact lattice Lambda(m,s), a transported
  normal form R and an additive finite character chi, addition by R bijects
  the complete fresh-jet correction fiber with the selected surplus fiber.
  When these fibers are nonempty, their minimum weighted l1 prices differ
  by at most the full norm of R. A nonzero weighted ambient dual representing
  lambda dot chi/p gives the translated phase lower bound for every correction. A surplus-s seed transported to
  n=m+s has normal price margin gamma(m-1)+s-log2(norm(A)), where
  gamma=2-log2(3).
status: proved
tier: 0
depends_on: [L12561]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T21:14:40Z
---

# Full affine correction and surplus price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12565_affine_correction_price/_proof|_proof]]: Full affine correction and surplus price, including all quantifiers, costs and scope limitations.

***

The [proof](_proof.md) states all conventions and the argument.

**Dependency roles.** [[theory/g1_tower/L12561_contact_surplus_transport/_index|L12561 supplies exact surplus transport and the image scaling]].

**Standing.** Author-recorded, tier 0. No independent review or formal
verification is claimed. This result neither proves nor refutes L527.

**How to verify.** Read the stated argument and its scope. Numerical
witnesses, where used, have their exact replay with
[[theory/g1_tower/L12568_paid_endpoint_certificates/_index|the paid endpoint certificates]].

## Roadmap

The stated proved result is closed at author standing. Its consequence for
[[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/endpoint_regeneration|the selected-price construction]]
leaves the cofinal actual-H1 estimate open.
