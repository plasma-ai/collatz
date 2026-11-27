---
name: theory/g1_tower/L3674_proportional_gap_image_determinants
desc: Seven-column integer matrices determine the exact source image, kernel volumes and maximal
  leading-divisor filter.
tags: []
sources: []
id: L3674
statement: Let G_5 be the full-rank primitive 60-by-5 integer descent matrix of L3667, ell
  and c its integral leading and constant output columns, G_6=[G_5,ell], G_7=[G_5,ell,c],
  Delta_j=det(G_j^T G_j), and i_j=[Z^j:row_Z(G_j)]. These matrices have ranks 5,6,7. For S=ker_Z
  G_5, Z=ker_Z G_7 and I={(u ell,u c):u in S}, covol(S)^2=Delta_5/i_5^2, covol(Z)^2=Delta_7/i_7^2,
  det(I)=i_7/i_5, and gcd_{I} c_1=i_6/i_5. For E_p(u)=(2^p u,u ell), covol(E_p(S))^2=2^(108p)(2^(2p)Delta_5+Delta_6)/i_5^2.
  If l=gcd_I c_1 and c_I=gcd_I(c_1,c_0), then Bmax={Q in I:l divides c_0} has index l/c_I
  and contains every affine polynomial with an integer root.
status: proved
tier: 0
depends_on:
- L3664
- L3667
created: '2026-10-27T19:00:00Z'
updated: 2026-10-27T19:10:06Z
---

# theory/g1_tower/L3674_proportional_gap_image_determinants

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3674_proportional_gap_image_determinants/_proof|_proof]]: Seven-column integer matrices determine the exact source image, kernel volumes and maximal leading-divisor filter. Proof and scope.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
the stated scope. No independent review or formal verification is claimed.
The fixed proportional-gap tape remains open.

**Dependency roles.** [[theory/g1_tower/L3667_proportional_gap_weighted_descent/_index|L3667 defines the saturated descent lattice and integral output columns]]; [[theory/g1_tower/L3664_proportional_gap_source_normal_form/_index|L3664 supplies full field-source rank, hence the two independent output coordinates]].

**Evidence.** [[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The source-image evidence reconstructs the exact finite checks and countermodels]].
Its finite successes do not establish a cofinal height or shape bound.

## Roadmap

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/image_quotient|The actual-image sketch states the remaining index and ordinary-shape obligations]].
