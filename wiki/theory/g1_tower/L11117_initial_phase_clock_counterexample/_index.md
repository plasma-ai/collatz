---
name: theory/g1_tower/L11117_initial_phase_clock_counterexample
desc: An unbounded family of complete globally pd rows refutes a finite clock bound without its initial depth.
tags: []
sources: []
id: L11117
statement: |
  For every integer g>=3 there is a positive even integer d with
  v2(d)=g-2 and 3^d congruent to 1-2^g+2^(2g) modulo 2^(2g+1).
  For the positive shortcut orbit starting at x_0=2^d-1, the initial
  anchor is globally present-dominated and has odd source bank u_0=1.
  Its first raw successor anchor occurs at time d+g and has depth g.
  Let c be the next globally pd anchor after that initial odd run,
  G=c-d, d'=v2(x_c+1), and k=G+d'. Then G>=g, d'>=g,
  3d'-2G>=g, and k>=2g. The row from the initial anchor to c retains
  every intervening letter. Thus no constants C>0,D_0>=1 can make
  sum k_i<=C(log2 u_0+sum log2(2+k_i)) hold for all finite nonempty
  stretches of successive complete pd-anchor rows of positive integer
  orbits whose anchor depths are at least D_0 and whose exit clearances
  are positive. One-row stretches already refute it. This does not
  refute the estimate restricted to an infinite hypothetical H1 orbit,
  or its repaired form with the initial depth d_0 included on the right.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T23:04:43Z
updated: 2026-10-28T23:18:54Z
---

# theory/g1_tower/L11117_initial_phase_clock_counterexample

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11117_initial_phase_clock_counterexample/_proof|_proof]]: Modular construction and global pd proof for the uncharged initial-phase counterexample.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) constructs
the sources and proves global pd status without assuming termination.
The target L527 is not refuted.

**Scope and area.** The pd convention agrees with
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577's anchor-score
criterion]]; the score and attainment needed here are derived in the proof.
[[theory/g1_tower/_index|The g1 tower area]] frames the complete-clock
budget being tested. [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/integer_source/initial_phase|The repaired sufficient
estimate]] pays d_0+log2 u_0 and remains open. The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/integer_source/evidence/_index|exact evidence]] reconstructs the modular
construction, full terminating sample orbits and all their complete rows.

## Roadmap

The counterexample family is proved at author standing. It leaves the
paid initial-state repair and an H1-only uniform estimate open.
