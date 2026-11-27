---
name: theory/g1_tower/L3681_proportional_gap_odd_saturation
desc: Odd saturation of the complete source image admits exact odd lifts and preserves
  full primitive output payment; an independent pair replaces the ternary guard.
tags: []
sources: []
id: L3681
statement: Let I_h be the canonical rank-two source image, J_h=det I_h, j_h=v2(J_h),
  and Jodd_h=J_h/2^j_h. Then I_h^(2)=(I_h tensor Z_2) intersect Z^2=I_h+2^j_h Z^2
  has determinant 2^j_h, and Jodd_h u belongs to I_h for every u in I_h^(2). Odd lifting
  preserves the primitive polynomial, its complete coefficient norm, and its dyadic
  value lower bound K_h-v2(content(u)). Two independent vectors supply at least one
  nonzero evaluation at every same fixed integer. The fixed ternary bad lattice has
  the same odd saturation and its original finite-index counting guard does not survive.
  This removes every odd image-index charge when there is no additional input-height
  restriction, but supplies no cofinal second-minimum estimate.
status: proved
tier: 0
depends_on:
- L3667
- L3668
- L3674
created: '2026-10-27T21:40:00Z'
updated: 2026-10-27T21:54:36Z
---

# theory/g1_tower/L3681_proportional_gap_odd_saturation

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3681_proportional_gap_odd_saturation/_proof|_proof]]: Odd saturation of the complete source image admits exact odd lifts and preserves full primitive output payment; an independent pair replaces the ternary guard. Proof and exact scope.

***

**Standing and verification.** Author-recorded, tier 0. The
[proof](_proof.md) establishes exactly the displayed statement, with its
external premises and limitations. No independent review or Lean proof
is claimed. The fixed proportional-gap tape exclusion remains open.

**Dependency roles.** [[theory/g1_tower/L3674_proportional_gap_image_determinants/_index|L3674 identifies the actual rank-two seven-column image]]; [[theory/g1_tower/L3667_proportional_gap_weighted_descent/_index|L3667 gives its common original-bank precision]]; [[theory/g1_tower/L3668_proportional_gap_weighted_escape/_index|L3668 defines the ternary guard whose odd index disappears under saturation]].

**Evidence.** [[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The source-index and projective-image evidence reconstructs the finite checks and exact witnesses]].
Finite checks supplement the proof and do not establish its asymptotic claims.

## Roadmap

[[theory/g1_tower/L3683_proportional_gap_second_minimum/_index|The remaining second-minimum estimate is equivalent to irrationality of this bank]]. [[research/spine_potential/g1_tower_kill_l527/proportional_gap/projective_image|Exact pairs at orders six and ten test the construction and full payment]].
