---
name: theory/g1_tower/L3824_finite_complete_center_minima
desc: "Complete finite center minima on actual integer words show why extra denominator and source content cannot be discarded."
tags: []
sources: []
id: L3824
statement: |
  For W and positive rational centers as in L3823, excluding zero
  primitive residual, the global minimum W on the complete normalized
  rows (M,m,N,S)=(7,7,27,17),(95,1,29,14),(1025,1,37,17)
  is respectively 320416,2657280,328746816. These rows arise from
  the retained complete shortcut words starting at 27,379,4099.
  Minimizers are (q0,qj)=(1,53/76),(-51/173,-5/32),(-1,-23/608).
  On the 379 row and fixed centered ray (r0,b0)=(9092,81), the
  unrestricted minimum is 47849472, whereas the minimum with the
  unique grid parameter tau=1 is 72771072. On the 27 row and ray
  (2273,2187), the unrestricted minimum is 3784968, whereas the
  minimum with grid content k=1 is 5939648. The seven row
  (M,m,N,S)=(1,7,2,3) has global minimum W=2. [map: shortcut T]
status: proved
tier: 0
depends_on: ['L3823']
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:20:52Z
---

# theory/g1_tower/L3824_finite_complete_center_minima

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3824_finite_complete_center_minima/_proof|_proof]]: Complete finite center minima on actual integer words show why extra denominator and source content cannot be discarded.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
verification or solution of L527 is asserted.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/complete_centers/_index|The complete-center sketch]] explains the role of this
result and retains the unproved cofinal arithmetic selection.
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/complete_centers/evidence/_index|The portable evidence]] replays the original
finite integer histories and checks the stated exact formulas and controls.
Finite checks do not prove an infinite-history supplier.

## Roadmap

The stated result is closed at author standing. Its role in a proof of
L527 still requires the explicitly open supplier in the linked sketch.
