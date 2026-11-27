---
name: theory/g1_tower/residue_lifts/L3235_positional_packet_surplus_sharpness
title: "Sharp positional pd-packet surplus"
desc: "The multiplier-three packet-surplus constant is sharp on formal H1 words even when all intervening pd exclusions and positive forward growth are imposed."
tags: []
sources: []
id: L3235
statement: |
  Put alpha=log2(3) and delta=(5-3alpha)/2>0. There is an infinite formal
  shortcut-Collatz reset word with attained future score maxima, satisfying
  H1 in the tending sense, whose successive pd anchors have depths d_i,
  gap lengths G_i after their odd-run exits, positive odd packet tolls tau_i,
  and sigma_i=G_i+d_(i+1)-log2(tau_i), such that
  sigma_i/d_(i+1) tends to delta. Every intervening nonselected anchor is
  strictly dominated by the next selected anchor. Its forward affine
  multiplier tends to infinity. No positive integer realization is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T11:02:09Z
updated: 2026-10-26T11:02:09Z
---

# Sharp positional pd-packet surplus

[[theory/g1_tower/residue_lifts/_index|..]]

[[theory/g1_tower/residue_lifts/L3235_positional_packet_surplus_sharpness/_proof|_proof]]: Complete author-recorded argument for L3235, with its scope limitations.

***

**Standing.** Author-recorded, tier 0. The [complete proof](_proof.md)
has no independent review or Lean warrant. The universal conclusions rest on
the proof, not on extrapolation from finite examples.

The multiplier-three packet-surplus constant is sharp on formal H1 words even when all intervening pd exclusions and positive forward growth are imposed.

**How to verify.** Read the proof and run the
[[research/spine_potential/g1_tower_kill_l527/residue_lifts/evidence/_index|shared exact checks]], whose page states their
finite scope, inputs, and command. These checks confer no independent tier.

## Roadmap

The stated proposition is closed at author standing. The
[[research/spine_potential/g1_tower_kill_l527/residue_lifts/_index|whole-target sketch]] keeps the cofinal obstruction for
one positive integer open; this proposition does not prove L527.
