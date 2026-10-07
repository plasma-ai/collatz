---
name: research/g2_divergence/div/run_count_law_kernel_l348/doors/cross_block_complexity
desc: |
  Open door: extend the discrete Sturmian argument CROSS-BLOCK --
  words over the block-transition alphabet with a zone-separation
  analog at block exits -- toward a global corridor-complexity
  bound. The in-window proof is window-uniform (any [P, 2P)), which
  is exactly the shape a corridor argument consumes; the missing
  piece is the exit/entry letter calculus between windows.
tags: []
sources: []
status: open
created: 2026-07-24T01:10:00Z
updated: 2026-10-07T20:41:54Z
---

# research/g2_divergence/div/run_count_law_kernel_l348/doors/cross_block_complexity

[[research/g2_divergence/div/run_count_law_kernel_l348/doors/_index|..]]

***

Status: **open**.

The complexity bound p_W(m) <= m+1 of part (c) is per-window: it
counts itineraries while the orbit dwells in one [P, 2P). The door
is the cross-block extension -- words over the block-transition
alphabet (which block next, entering high or low), with a
zone-separation analog at block exits playing the role that
step_zone's image gap plays inside the window. The target is a
global corridor-complexity bound: subexponentially few realizable
corridor itineraries, which is the counting currency a
divergence-corridor argument would spend.

Why it is plausible: the in-window machinery is already
window-uniform (the cut c, the zones, and the balance hold for
every integer P >= 4, not just powers of two -- the Remark in
_proof.md), so the only genuinely new content is the letter calculus
at exits, where the orbit leaves [P, 2P) and enters another window.
Exit images are confined by the same integer bracketing that builds
the zones, so a finite exit alphabet with separated image zones is
a concrete first check (machine-checkable per window pair).

Why it is not done: no seam analysis exists in the earlier record --
the door was recorded there as the named next step ("the shallow
horn's currency") with no attempt logged. Open, unattempted,
genuinely live: this is the one door on this claim whose payoff
grows rather than shrinks after the earlier record's hover-channel
closure, since corridor complexity feeds the spray residual carried
by the program doors on
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]]
(the reciprocal-sum floor program this lane serves). L325's card records
the floor itself as supplied by
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683]] (tier 0), so
the spray residual, and this door with it, is an alternative route to
the floor rather than a requirement for it.
