---
name: theory/g1_tower/L3205_logarithmic_plateau_exclusion
desc: "Two specified logarithmic-depth formal H1 words, including one with shallow bursts, have no positive integer realizer."
tags: []
sources: []
id: L3205
statement: |
  Neither of the following infinite shortcut parity words is realized by one
  positive integer: (i) the concatenation of 1^d_i 0 with
  d_i=4+floor(log2(i+1)); (ii) the concatenation of 1^d_i 0(10)^b_i with
  d_i=16+floor(log2(i+1)) and
  b_i=floor((3*d_(i+1)-ceil(sqrt(d_i))-2)/4). Both words satisfy positional
  H1: the depths tend to infinity along their pd times.
status: proved
tier: 0
depends_on: [L3204]
created: 2026-10-27T09:30:00Z
updated: 2026-10-27T09:38:54Z
---

# theory/g1_tower/L3205_logarithmic_plateau_exclusion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3205_logarithmic_plateau_exclusion/_proof|_proof]]: Author-recorded proof of two specified logarithmic-depth formal H1 words, including one with shallow bursts, have no positive integer realizer.

***

**Standing.** Author-recorded proof, tier 0; no independent verification
or formal proof is claimed. The [proof](_proof.md) gives the full argument.
This result does not settle L527.

## Statement

Neither of the following infinite shortcut parity words is realized by one
positive integer: (i) the concatenation of 1^d_i 0 with
d_i=4+floor(log2(i+1)); (ii) the concatenation of 1^d_i 0(10)^b_i with
d_i=16+floor(log2(i+1)) and
b_i=floor((3*d_(i+1)-ceil(sqrt(d_i))-2)/4). Both words satisfy positional
H1: the depths tend to infinity along their pd times.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/_index|complete-block construction]] explains its role and remaining
arithmetic obligation. Definitions of the full normal-cut norm are in
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/definitions|the common conventions]].

## How to verify

Read the proof and run the command on the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/evidence/_index|shared exact evidence page]]. Finite checks support the
construction and counterexamples; they do not replace the general proof.

## Roadmap

The two specified exclusions are closed at author standing. Literal plateaux do not supply the arbitrary-H1 selection required by L527.
