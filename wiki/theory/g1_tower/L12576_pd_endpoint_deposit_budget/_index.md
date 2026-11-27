---
name: theory/g1_tower/L12576_pd_endpoint_deposit_budget
title: The pd-endpoint deposit budget
desc: |
  The exact pd-run identity gives cofinal deposit density at most 3/7; a bounded-mass literal H1 word has pre-run density 9/17.
tags: []
sources: []
id: L12576
statement: |
  For an infinite binary word with finite constant runs, depth equal to the remaining odd-run length (zero at even positions), score equal to three times depth minus twice position, attained future score maxima, and H1 (depths tend to infinity at every sufficiently late present-dominated time), choose a tail with no pd depth at most one. Between consecutive pd odd-run anchors, the counts in the proof satisfy the exact nonnegative-slack identity (P7). At odd ordinals U immediately after those runs, the number D_<U of complete nonzero literal deposits below U satisfies D_<U<=3U/7+O(1). With N=2 floor(U/2), m=N/2+1, D_<N<=6m/7+O(1). The explicit literal H1 word (P10) has finite weighted mass, endpoint density 3/7 and pre-run density 9/17, so the endpoint bound cannot be extended to all sufficiently late cuts, even under bounded mass. No ordinary infinite realizer of that word is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T03:48:27Z
updated: 2026-10-30T03:48:27Z
---

# The pd-endpoint deposit budget

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12576_pd_endpoint_deposit_budget/_proof|_proof]]: The exact pd-run identity gives cofinal deposit density at most 3/7; a bounded-mass literal H1 word has pre-run density 9/17.

[[theory/g1_tower/L12576_pd_endpoint_deposit_budget/dense_middle|dense_middle]]: A literal H1 family with deposit density 2/7 and arbitrary paired even-block choices.

***

The [proof](_proof.md) uses the minimum interior pd depth, rather than only the deep anchor length. It proves both the budget and the alignment countercontrol. An [arbitrary-middle control](dense_middle.md) separately preserves a positive density of free literal middle choices.

**Standing.** Author-recorded, tier 0. The argument and exact finite checks have no independent review or formal-verification warrant.

**Area frame.** [[theory/g1_tower/_index|The tower chapter frames the present-dominated depth problem]].

**Research role.** [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/_index|The integral-block sketch uses this result at its stated scope]].

**Evidence.** [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|the complete integral-block evidence]] gives the shared replay command, retained inputs and limitations.

## Roadmap

The stated result is proved at author standing. It supplies no cofinal actual-H1 selected-price bound.
