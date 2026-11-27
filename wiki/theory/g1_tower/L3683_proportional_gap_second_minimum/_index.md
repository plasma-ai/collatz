---
name: theory/g1_tower/L3683_proportional_gap_second_minimum
desc: The odd-saturated independent-pair margin is equivalent to irrationality of
  the compatible bank; bounded dyadic excess alone cannot supply it.
tags: []
sources: []
id: L3683
statement: For the canonical source and its odd saturation I_h^(2), K_h<=log2 det(I_h^(2))<=K_h+23
  and 2^23 L_{K_h}(rho) subset I_h^(2) subset L_{K_h}(rho), where L_K(rho)={(a,b)
  in Z^2:a rho+b=0 mod 2^K}. If lambda_1,lambda_2 are its Euclidean successive minima,
  K_h-log2(lambda_2)=log2(lambda_1)+O(1). This quantity is unbounded on a cofinal
  sequence if and only if rho is irrational; in the irrational case it tends to infinity
  through all h. For an exact reduced pair, full primitive content does not change
  this equivalence. The odd-saturated lattices 2<(1,-M),(0,2^(K-1))> for fixed integer
  M give a counterexample to deriving this conclusion from bounded dyadic excess alone.
  Irrationality and the tape exclusion remain open.
status: proved
tier: 0
depends_on:
- L3678
- L3681
created: '2026-10-27T21:40:00Z'
updated: 2026-10-27T21:54:36Z
---

# theory/g1_tower/L3683_proportional_gap_second_minimum

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3683_proportional_gap_second_minimum/_proof|_proof]]: The odd-saturated independent-pair margin is equivalent to irrationality of the compatible bank; bounded dyadic excess alone cannot supply it. Proof and exact scope.

***

**Standing and verification.** Author-recorded, tier 0. The
[proof](_proof.md) establishes exactly the displayed statement, with its
external premises and limitations. No independent review or Lean proof
is claimed. The fixed proportional-gap tape exclusion remains open.

**Dependency roles.** [[theory/g1_tower/L3678_proportional_gap_index_certificate/_index|L3678 bounds the excess dyadic index uniformly]]; [[theory/g1_tower/L3681_proportional_gap_odd_saturation/_index|L3681 transfers precision, full content and the independent-pair root argument to odd saturation]].

**Evidence.** [[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The source-index and projective-image evidence reconstructs the finite checks and exact witnesses]].
Finite checks supplement the proof and do not establish its asymptotic claims.

## Roadmap

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/projective_image|Irrationality of this one bank, or a different positive-integer escape supplier, remains open]]. A finite pair and bounded dyadic excess alone do not prove either assertion.
