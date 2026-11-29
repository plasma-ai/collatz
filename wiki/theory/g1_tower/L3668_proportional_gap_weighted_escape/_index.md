---
name: theory/g1_tower/L3668_proportional_gap_weighted_escape
desc: An exact residue sublattice and a Gram--Schmidt deficit bound supply a conditional
  fixed-tape exclusion.
tags: []
sources: []
id: L3668
statement: At a=3 in L3667, let e_h=2h^2+29h+60 and B_h={U in S_h:c_0(U)=0 mod 3^e_h}.
  Then [S_h:B_h]=3^e_h, every c_1 is divisible by 3^e_h, and every U outside B_h has
  primitive affine output nonzero at every integer. Put L_h=E_h(S_h), N_h=E_h(B_h).
  For any basis of N_h, let gamma_h be its least Gram--Schmidt length and delta_h=log2(covol(N_h))/55-log2(gamma_h).
  Every nonzero vector of N_h has length at least gamma_h. If cofinally delta_h<=h^2/20+O(h),
  the positive integer bank for the full d_i=10+i, g_i=ceil(3(11+i)/10) word cannot
  exist. Existence of such bases cofinally is open; no strict-weakness claim is made.
status: proved
tier: 0
lean: Collatz.L3668.claim
depends_on:
- L3650
- L3662
- L3663
- L3667
created: '2026-10-27T16:00:00Z'
updated: 2026-11-24T18:27:42Z
---

# theory/g1_tower/L3668_proportional_gap_weighted_escape

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3668_proportional_gap_weighted_escape/_proof|_proof]]: An exact residue sublattice and a Gram--Schmidt deficit bound supply a conditional fixed-tape exclusion. Proof and scope.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
precisely the recorded statement; no independent review is claimed. The
declaration named in the `lean:` field, `Collatz.L3668.claim`, exists in the Lean
corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no
sorry, no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the card
stays author-recorded (tier 0). The fixed proportional-gap tape remains open.

**Dependency roles.** [[theory/g1_tower/L3667_proportional_gap_weighted_descent/_index|L3667 supplies the weighted lattice and positive full-height budget]]; [[theory/g1_tower/L3662_residue_escape_height/_index|L3662 supplies residue-based integer nonvanishing]]; [[theory/g1_tower/L3650_proportional_gap_normalization/_index|L3650 identifies the same original integer bank at every prefix]]. The Lean proof uses the Lean modules of L3650, L3663 and L3667.

**Evidence.** [[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The exact construction evidence reconstructs the finite checks and symbolic certificates]].
Finite lattice successes do not establish a cofinal height or basis theorem.

## Roadmap

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/weighted_escape|The cofinal deficit bound is open; finite positive separation is a first test only]].
