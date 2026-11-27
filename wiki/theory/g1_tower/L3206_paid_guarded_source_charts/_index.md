---
name: theory/g1_tower/L3206_paid_guarded_source_charts
desc: "Parity-preserving source charts with the primitive-three guard cost at most eight paired minima, and guarded pairs cost at most seven."
tags: []
sources: []
id: L3206
statement: |
  Let g be a norm on R^2 and sigma_2 the least maximum g-cost of two
  independent primitive integer vectors with odd first coordinate. There is
  V in SL_2(Z) with first row (1,0) modulo 2 and V_12 divisible by 3,
  whose column costs are at most 5*sigma_2 and 8*sigma_2. The corresponding
  paired minimum restricted further to 3 dividing w_1 and not w_2 lies
  between sigma_2 and 7*sigma_2. For normal-cut source norms, these charts
  give C_(n,m)<=8/(eta_n*G_pair(m)), where eta_n is the minimum old chart
  norm on the ordinary l1 unit sphere. Thus unbounded cofinal paired gain
  is equivalent to the existence of cofinal guarded chart/block choices
  whose exact cost product tends to zero. A positive-power cofinal gain
  subsequence gives a positive-power product bound after subselection.
status: proved
tier: 0
depends_on: [L3202]
created: 2026-10-27T09:30:00Z
updated: 2026-10-27T09:38:54Z
---

# theory/g1_tower/L3206_paid_guarded_source_charts

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3206_paid_guarded_source_charts/_proof|_proof]]: Author-recorded proof of parity-preserving source charts with the primitive-three guard cost at most eight paired minima, and guarded pairs cost at most seven.

***

**Standing.** Author-recorded proof, tier 0; no independent verification
or formal proof is claimed. The [proof](_proof.md) gives the full argument.
This result does not settle L527.

## Statement

Let g be a norm on R^2 and sigma_2 the least maximum g-cost of two
independent primitive integer vectors with odd first coordinate. There is
V in SL_2(Z) with first row (1,0) modulo 2 and V_12 divisible by 3,
whose column costs are at most 5*sigma_2 and 8*sigma_2. The corresponding
paired minimum restricted further to 3 dividing w_1 and not w_2 lies
between sigma_2 and 7*sigma_2. For normal-cut source norms, these charts
give C_(n,m)<=8/(eta_n*G_pair(m)), where eta_n is the minimum old chart
norm on the ordinary l1 unit sphere. Thus unbounded cofinal paired gain
is equivalent to the existence of cofinal guarded chart/block choices
whose exact cost product tends to zero. A positive-power cofinal gain
subsequence gives a positive-power product bound after subselection.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/_index|complete-block construction]] explains its role and remaining
arithmetic obligation. Definitions of the full normal-cut norm are in
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/definitions|the common conventions]].

## How to verify

Read the proof and run the command on the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/evidence/_index|shared exact evidence page]]. Finite checks support the
construction and counterexamples; they do not replace the general proof.

## Roadmap

The paid chart and selection interface is closed at author standing. Cofinal paired-gain growth on arbitrary actual H1 remains open.
