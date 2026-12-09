---
name: theory/g1_tower/L12572_finite_pd_exit_controls
title: Finite present-dominated exit controls
desc: "A full finite census of true present-dominated shallow exits and deduplicated transitions, with exact maxima and no asymptotic inference."
tags: []
sources: []
id: L12572
statement: |
  For every ordinary shortcut start 1<=x<2^24, the full trajectory reaches
  the 1--2 cycle. For V=2,4,8, let h_V(x) be the first true present-dominated
  time with depth v2(x_t+1)<=V. On 2<=x<2^24 the maxima of h_V(x)/log2(x)
  are attained at (x,h)=(16147297,59),(378043,37),(459759,33), respectively.
  The bit-length maxima are 59/24,37/19,33/19. The deduplicated deep-state
  post-run census has exactly the finite counts in the proof. These checks
  do not assert a universal logarithmic exit bound or probabilistic
  independence on an individual orbit.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# Finite present-dominated exit controls

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12572_finite_pd_exit_controls/_proof|_proof]]: A full finite census of true present-dominated shallow exits and deduplicated transitions, with exact maxima and no asymptotic inference.

[[theory/g1_tower/L12572_finite_pd_exit_controls/evidence/_index|evidence/]]: Exhaustive replay of the 24-bit present-dominated exit census.

***

The [proof](_proof.md) gives the full statement, argument and scope.

**Standing.** Author-recorded, tier 0. No independent review or formal
verification is claimed. L527 remains open.

**Area frame.** [[theory/g1_tower/_index|The tower chapter supplies the present-dominated depth problem motivating this construction]].

**Research role.** [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/normal_order_replenishment|The selected-price sketch identifies the actual-H1 estimate left open by these results]].

## Roadmap

The stated finite census of present-dominated shallow exits and transitions is closed at author standing (tier 0; no independent review or Lean formalization). Proving the asymptotic actual-H1 estimate identified in [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/normal_order_replenishment|the selected-price sketch]] remains open.
