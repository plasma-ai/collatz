---
name: theory/g1_tower/L3669_proportional_gap_source_connection
desc: The actual moving two-source windows have an invertible three-by-three connection
  and exact descent-lattice recurrence.
tags: []
sources: []
id: L3669
statement: For odd a>=3, h>=1 and m>=2h+4, let F_(h,m) have rows (A_(v^j)(1),B_(0,v^j)(1),B_(1,v^j)(1)),
  j=0,1,2, for the L3667 auxiliary. With N=2h, u_s=r^-m/z_s, s=u_0+u_1, p=u_0u_1,
  R=r^(-h-1), q=r^(-N-3), q'=r^(-N-4), the matrices J_h and J_m displayed in the proof
  satisfy F_(h+1,m)=J_h F_(h,m) and F_(h,m+1)=J_m F_(h,m), whenever both sides are
  defined. Their determinants are r^(-2N-7)p(R-1)^2(Ru_0-u_1)(Ru_1-u_0) and r^(-2N-1)/p.
  Along m=4h+4, T_h=J_m(h+1,m+3)...J_m(h+1,m)J_h(h,m) gives the exact 60-coordinate
  raw descent/output recurrence. Transporting one input by T_h^-1 and clearing denominators
  preserves its primitive affine output up to sign. The matrices and inverses have
  O(h) logarithmic height at m=4h+O(1); no ordinary lattice-shape bound follows merely
  from this height.
status: proved
tier: 0
depends_on:
- L3664
- L3667
created: '2026-10-27T16:00:00Z'
updated: 2026-10-27T16:15:43Z
---

# theory/g1_tower/L3669_proportional_gap_source_connection

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3669_proportional_gap_source_connection/_proof|_proof]]: The actual moving two-source windows have an invertible three-by-three connection and exact descent-lattice recurrence. Proof and scope.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
precisely the recorded statement; no independent review or formal verification is
claimed. The fixed proportional-gap tape remains open.

**Dependency roles.** [[theory/g1_tower/L3664_proportional_gap_source_normal_form/_index|L3664 supplies the full-source kernel relations and rank three]]; [[theory/g1_tower/L3667_proportional_gap_weighted_descent/_index|L3667 defines the five descent equations and affine output]].

**Evidence.** [[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The exact construction evidence reconstructs the finite checks and symbolic certificates]].
Finite lattice successes do not establish a cofinal height or basis theorem.

## Roadmap

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/source_connection|The connection supports local saturation analysis, but transporting a single form preserves its primitive output]].
