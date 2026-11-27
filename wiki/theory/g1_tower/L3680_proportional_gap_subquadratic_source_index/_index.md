---
name: theory/g1_tower/L3680_proportional_gap_subquadratic_source_index
desc: Fixed-base power gcds give a subquadratic source-ideal index and a useful complete
  image-index upper bound.
tags: []
sources: []
id: L3680
statement: For the canonical source of L3678, every fixed odd a>=3 and eta=+/-1 have
  log(k_h)=o(h^2). With n=2h, D_c(L)=gcd(a^(cL)-1,2^(cL)-1) and G_n=product_{L=1}^n(D_9(L)D_15(L))^floor(n/L),
  at a=3 one has k_h | 2^delta_h 5^B5(n) (n!)^20 G_n^40, where B5(n)=20(floor(n/4)+v5(floor(n/4)!)).
  Consequently log2(J_h)<=(299/20+(13/2)log2(a))h^2+o(h^2). For a=3 this lies below
  2K_h by (299/20-(13/2)log2(3))h^2+o(h^2)>0. The asymptotic conclusion imports the
  fixed-base Bugeaud-Corvaja-Zannier power-gcd theorem and does not imply ordinary
  escape.
status: proved
tier: 0
depends_on:
- L3664
- L3678
- L3679
created: '2026-10-27T21:40:00Z'
updated: 2026-10-31T22:10:48Z
---

# theory/g1_tower/L3680_proportional_gap_subquadratic_source_index

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3680_proportional_gap_subquadratic_source_index/_proof|_proof]]: Fixed-base power gcds give a subquadratic source-ideal index and a useful complete image-index upper bound. Proof and exact scope.

***

**Standing and verification.** Author-recorded, tier 0. The
[proof](_proof.md) establishes exactly the displayed statement, with its
external premises and limitations. No independent review or Lean proof
is claimed. The fixed proportional-gap tape exclusion remains open.

**Dependency roles.** [[theory/g1_tower/L3664_proportional_gap_source_normal_form/_index|L3664 supplies the degree-three source relations]], whose identity the proof extends to every moment with integral coefficients away from 2a; [[theory/g1_tower/L3679_mixed_grid_local_multiplicity/_index|L3679 bounds higher local multiplicities]]; [[theory/g1_tower/L3678_proportional_gap_index_certificate/_index|L3678 supplies the complete projected-index upper certificate and its exceptional local parts]]. The external fixed-base gcd theorem is stated with its exact specialization in the proof and linked to its library card.

**Evidence.** [[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The source-index and projective-image evidence reconstructs the finite checks and exact witnesses]].
Finite checks supplement the proof and do not establish its asymptotic claims.

## Roadmap

The useful complete image-index upper bound is established. [[research/spine_potential/g1_tower_kill_l527/proportional_gap/image_quotient|The same-sequence ordinary escape bound remains open]]. [[research/spine_potential/g1_tower_kill_l527/proportional_gap/projective_image|Odd saturation gives an alternative that does not need odd-index payment]].
