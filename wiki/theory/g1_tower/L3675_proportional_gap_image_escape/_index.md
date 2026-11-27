---
name: theory/g1_tower/L3675_proportional_gap_image_escape
desc: Two explicit cofinal bounds on the actual output image would exclude the fixed tape
  with a positive quadratic margin.
tags: []
sources: []
id: L3675
statement: At a=3 use the canonical output image I_h of L3667, J_h=det I_h, e_h=2h^2+29h+60,
  K_h=d+ceil((65h^2+890h+622)/20), and B_h={Q in I_h:3^e_h divides c_0}. Put alpha=log2(3),
  lambda_h=min_{0!=Q in B_h} ||Q||_2 and delta_h=(log2 det B_h)/2-log2 lambda_h. If along
  the same cofinal sequence log2 J_h<=K_h+(41alpha/20)h^2+o(h^2) and delta_h<=alpha h^2/2+o(h^2),
  then no positive integer realizes the entire d_i=10+i, g_i=ceil(3(11+i)/10) tape. The construction
  gives primitive affine polynomials with no integer root and value-height margin at least
  ((299-41alpha)/40)h^2+o(h^2). Both cofinal hypotheses are open and no strict-weakness assertion
  is made.
status: proved
tier: 0
depends_on:
- L3650
- L3667
- L3668
- L3674
created: '2026-10-27T19:00:00Z'
updated: 2026-10-27T19:10:06Z
---

# theory/g1_tower/L3675_proportional_gap_image_escape

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3675_proportional_gap_image_escape/_proof|_proof]]: Two explicit cofinal bounds on the actual output image would exclude the fixed tape with a positive quadratic margin. Proof and scope.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
the stated scope. No independent review or formal verification is claimed.
The fixed proportional-gap tape remains open.

**Dependency roles.** [[theory/g1_tower/L3650_proportional_gap_normalization/_index|L3650 supplies one original compatible bank]]; [[theory/g1_tower/L3667_proportional_gap_weighted_descent/_index|L3667 supplies the uniform output value]]; [[theory/g1_tower/L3668_proportional_gap_weighted_escape/_index|L3668 supplies the exact three-adic escape index]]; [[theory/g1_tower/L3674_proportional_gap_image_determinants/_index|L3674 identifies the actual rank-two integral image]].

**Evidence.** [[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The source-image evidence reconstructs the exact finite checks and countermodels]].
Its finite successes do not establish a cofinal height or shape bound.

## Roadmap

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/image_quotient|The actual-image sketch states the remaining index and ordinary-shape obligations]].
