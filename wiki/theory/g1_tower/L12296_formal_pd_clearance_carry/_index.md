---
name: theory/g1_tower/L12296_formal_pd_clearance_carry
title: A later anchor can supply a formal deep-checkpoint clearance
desc: "A positive rational literal cycle has every pd depth above two while an immediate shallow anchor fails the proposed necessary next-depth inequality."
tags: []
sources: []
id: L12296
statement: |
  For the periodic literal parity word (1^10 0 1 0^6)^infinity,
  the positive rational shortcut seed is 176123/84997 and its pd depths
  in each period are 10,9,...,3. At the exit of the depth-ten run the
  next anchor has depth d'=1 and gap g=1, but the clearance is 14:
  the immediate-anchor contribution is 1 and the carried contribution
  from the next exit is 18-2(1+1)=14. Thus formal H1_2 does not imply
  d'>(5*2+2g)/3 at the immediate next anchor. This is a rational-word
  control, not an actual positive-integer H1 counterexample.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T15:55:00Z
updated: 2026-10-29T16:01:43Z
---

# A later anchor can supply a formal deep-checkpoint clearance

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12296_formal_pd_clearance_carry/_proof|_proof]]: A positive rational literal cycle has every pd depth above two while an immediate shallow anchor fails the proposed necessary next-depth inequality.

***

For a formal parity word, depth is the remaining odd-run length and
pd means a suffix record of \(3\,\text{depth}-2\,\text{time}\).
The counterexample rules out replacing the whole future-anchor maximum
by the immediate next anchor. It does not contradict the full
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|carry/reset recursion of L577]].

The [proof](_proof.md) gives the complete argument. [[theory/g1_tower/L12295_filtered_native_image_witness/evidence/_index|The retained exact evidence]] checks its finite witnesses.

**Standing.** Author-recorded proof, tier 0. No independent verification or solution of L527 is asserted.

## Roadmap

The stated result is established at author standing. The remaining joint integral price on one actual positive H1 source is recorded in [[research/spine_potential/g1_tower_kill_l527/native_image_fibers|the complete native-image argument]].
