---
name: theory/g1_tower/L3781_cofinal_valuation_gap
desc: |
  A paid bank potential supplies cofinal complete pd resets whose ternary
  toll valuation is separated from the odd clock by a fixed fraction of depth.
tags: []
sources: []
id: L3781
statement: |
  On a divergent positive integer shortcut-T orbit satisfying H1, enumerate
  successive sufficiently late pd anchors c_i with depths d_i, odd banks
  m_i, complete stretches of length G_i and odd count o_i, and positive
  odd tolls A_i. Put h_i=G_i-o_i, D_i=d_i+o_i and nu_i=v3(A_i).
  There are cofinally many indices i with h_i<19d_i/20 and
  D_i-nu_i>2d_i/5. More precisely, once x_t+1>=512 on every subsequent
  state and G_i<3d_(i+1)/2, the potential V_i=log_2(m_i)+d_i/12 obeys
  V_(i+1)<V_i-d_i/300-d_(i+1)/120 whenever h_i>=19d_i/20.
  All sufficiently late future-minimum indices of V satisfy the two
  cofinal inequalities. [map: shortcut T]
status: proved
tier: 0
depends_on: [L577, L1453]
created: 2026-10-27T09:56:58Z
updated: 2026-10-27T09:56:58Z
---

# theory/g1_tower/L3781_cofinal_valuation_gap

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3781_cofinal_valuation_gap/_proof|_proof]]: Exact even-letter correction and contraction of the nonnegative bank potential.

***

The [proof](_proof.md) charges every shallow step through an exact positive
correction and uses the nonnegative height of the ordinary integer bank.
It selects terminals within the original complete list. It does not replace
the stretch between selected terminals by a new uncharged toll.

**Dependency roles.**
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577 supplies recurrent
pd anchors and tending anchor depths under H1]].
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 supplies the eventual
consecutive-pd inequality G_i<3d_(i+1)/2]]. Divergence is an explicit
hypothesis here.

**Standing.** Author-recorded proof, tier 0. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/evidence/_index|shared
evidence]] checks the local contraction on actual finite orbit intervals,
including a multiplier-five countercontrol to transferring its constants.
It does not certify an infinite orbit or independently review this proof.

## Roadmap

The selection statement is closed at author standing. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/moving_forms|moving-form
analysis]] still needs a coefficient-height and common-factor estimate at
useful selections; cofinal good terminals alone do not supply it.
