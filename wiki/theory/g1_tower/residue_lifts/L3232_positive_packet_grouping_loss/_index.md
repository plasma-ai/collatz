---
name: theory/g1_tower/residue_lifts/L3232_positive_packet_grouping_loss
title: "Loss under adaptive positive packet grouping"
desc: "Adaptive consecutive grouping into sublinearly many positive packets loses the surplus on diffuse depth ramps, independently of the chosen cuts."
tags: []
sources: []
id: L3232
statement: |
  For positive integers d_0,...,d_n put S_j=sum_(i<j)d_i and
  T_j=sum_(i<j)(1+d_(i+1)). Group the n unit-gap reset rows into k consecutive
  nonempty intervals [s,t), and let J be their start indices. Give each interval
  its exact positive toll tau_[s,t)=sum_(s<=i<t)3^(S_t-S_(i+1))2^(T_i-T_s).
  For alpha=log2(3), its retained surplus F=T_n-sum_groups log2(tau_[s,t)) obeys
  F<=-(alpha-1)S_n+(d_n-d_0)+n+alpha sum_(s in J)d_s.
  If d_i=c*i+O(1) with c>0 and k/n tends to theta, nonnegative surplus for
  all sufficiently large n requires theta>=1-1/sqrt(alpha). In particular,
  k=o(n) gives limsup F/S_n<=-(alpha-1)<0. If instead
  d_i=log2(i+2)+O(1), the analogous necessary threshold is
  theta>=(alpha-1)/alpha.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T11:02:09Z
updated: 2026-10-26T11:02:09Z
---

# Loss under adaptive positive packet grouping

[[theory/g1_tower/residue_lifts/_index|..]]

[[theory/g1_tower/residue_lifts/L3232_positive_packet_grouping_loss/_proof|_proof]]: Complete author-recorded argument for L3232, with its scope limitations.

***

**Standing.** Author-recorded, tier 0. The [complete proof](_proof.md)
has no independent review or Lean warrant. The universal conclusions rest on
the proof, not on extrapolation from finite examples.

Adaptive consecutive grouping into sublinearly many positive packets loses the surplus on diffuse depth ramps, independently of the chosen cuts.

**How to verify.** Read the proof and run the
[[research/spine_potential/g1_tower_kill_l527/residue_lifts/evidence/_index|shared exact checks]], whose page states their
finite scope, inputs, and command. These checks confer no independent tier.

## Roadmap

The stated proposition is closed at author standing. The
[[research/spine_potential/g1_tower_kill_l527/residue_lifts/_index|whole-target sketch]] keeps the cofinal obstruction for
one positive integer open; this proposition does not prove L527.
