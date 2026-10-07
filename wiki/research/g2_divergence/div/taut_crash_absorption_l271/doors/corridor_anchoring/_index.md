---
name: research/g2_divergence/div/taut_crash_absorption_l271/doors/corridor_anchoring
desc: |
  Door (n3): an anchoring mechanism that gives the corridor demand
  bite at FEASIBLE window sizes. A sound min-anchored occupation
  corridor row exists with no new lemma (x_start < V 2^{s_min+1}) but
  first goes nonvacuous near w ~ 2^40.5 at V = 2^32; the door is any
  mechanism bringing that demand down to exactly-solvable windows.
  Open -- and the only recorded shape that can kill, since it
  consumes whole-orbit structure.
tags: []
sources: []
status: open
created: 2026-07-23T22:30:00Z
updated: 2026-10-07T20:47:17Z
---

# research/g2_divergence/div/taut_crash_absorption_l271/doors/corridor_anchoring

[[research/g2_divergence/div/taut_crash_absorption_l271/doors/_index|..]]

***

**The approach.** The corridor forms (Lemma C of the
[row form](../../../../../../theory/g2_divergence/div/L271_taut_crash_absorption/row_form.md)) demand that an all-distinct window's
maximal prefix ratio beat p^{5/6}(1000/1649)/x_start -- a genuine
whole-orbit constraint, since it reaches through the window to its
start value. Min-anchoring makes x_start visible to occupation
coordinates (x_start < V 2^{s_min + 1} at the least occupied
stratum), so a sound occupation-form corridor row exists with no new
mathematics. Its defect is purely parametric: the demand first beats
the supply when w^{5/6} > (1649/1000) 2V, i.e. near w ~ 2^40.5 at
V = 2^32 -- far beyond any exactly-solvable window, with
exact-integer margins of order 2^131 to 2^151 at the windows actually
assembled (demands of order 2^45, 2^55 and 2^65 against supply 2^196,
even at the minimal start x_start = V). The door is any anchoring
mechanism that brings the corridor's bite down to feasible w: a
stronger anchor (better than the running-minimum bound on x_start), a
sharper packing input, or a depth-escalation theorem that forbids the
ghost's schedule outright.

**Why this door is the live one.** The realization argument that walls the
[[research/g2_divergence/div/taut_crash_absorption_l271/doors/run_cap_rows/_index|run-cap]]
and
[[research/g2_divergence/div/taut_crash_absorption_l271/doors/occupation_refinements/_index|refinement]]
doors does not apply here: a corridor row consumes the relation between the
window and its orbit's origin, which convergent realizing segments do not share.
Note the parametric bar is about the w PARAMETER at fixed LP dimension -- a
big-w exact solve of the few-row corridor system is computationally routine --
but rows satisfied by realizing segments still cannot kill, so the mechanism,
not the solve, is what is missing.

**Recorded suppliers.** The corpus holds
depth-escalation theorems of exactly this shape -- anchor
Phi-minimality with depth escalation at rate 2/3 (registry row
[[theory/wall/wallb/connector/L332_theorem_aw_anchored_depth_law/_index|L332]]),
and a no-rest escalation theorem forbidding precisely the
constant-(1, 2) ghost schedule that survived the assembly (registry
row [[theory/wall/wallb/connector/L334_theorem_dl_deep_horn_ladder/_index|L334]]);
both rows belong to the wall area's anchored-depth lane
and are filed there.
The same record notes the honest expectation: escalation theorems
forbid constant DEEP-anchor schedules, pushing any surviving
constant-itinerary ghost into the shallow horn, whose only pricing
is the open v2 premium-rate question -- so the realistic deliverable
through this door is a REDUCTION (registered-family LP kill
equivalent to a shallow-premium rate statement), not an outright
kill.
