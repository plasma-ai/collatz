---
name: theory/g1_tower/L12058_sharp_complete_word_toll_ceiling
desc: "The raw toll exponent (3/5)log2(3) is sharp for compatible deep pd words, even when each finite prefix must have a globally pd convergent realization."
tags: []
sources: []
id: L12058
statement: |
  For every integer d_0>=16 there is one consistent infinite formal parity word with anchor depths d_i=d_0+i and gaps w_i starting and ending even such that, with A_i, G_i, K_i and Q_i as in L12057, 0<Q_i<=5d_i, each internal score is strictly below Q_i, the minimum pd depth in stretch i is ceil(Q_i/5) and tends to infinity, and log2(A_i)/K_i tends to (3/5)log2(3). Every finite prefix has an ordinary positive convergent realization with its prescribed anchors globally pd, by L12057; its source is allowed to depend on the prefix. Consequently no exponent beta<(3/5)log2(3) bounds all sufficiently deep raw complete pd tolls by 2^(beta K), even on finite positive trajectories whose whole specified stretch has arbitrarily large pd depths. This asserts no positive-integer realization of the infinite formal word. [map: shortcut T raw complete-word tolls]
status: proved
tier: 0
depends_on: [L12057]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T08:46:32Z
---

# theory/g1_tower/L12058_sharp_complete_word_toll_ceiling

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12058_sharp_complete_word_toll_ceiling/_proof|_proof]]: The raw toll exponent (3/5)log2(3) is sharp for compatible deep pd words, even when each finite prefix must have a globally pd convergent realization.

***

The [complete argument](_proof.md) is author-recorded, tier 0.
No independent verification, claim of strict weakening, or solution of L527
is asserted.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/_index|The complete-word loss sketch]] explains how the result
constrains the open original-source estimate.
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/evidence/_index|The portable evidence]] reruns the finite
checks; those checks do not replace the algebraic proof.

## Roadmap

The stated result is closed at author standing. Its finite-word scope does
not supply a cofinal price estimate for one infinite positive orbit.

**Dependency role.** [[theory/g1_tower/L12057_finite_pd_word_completion/_index|L12057]]
turns each finite formal prefix into a positive convergent realization with
the specified global pd checkpoints; it supplies no common infinite source.
