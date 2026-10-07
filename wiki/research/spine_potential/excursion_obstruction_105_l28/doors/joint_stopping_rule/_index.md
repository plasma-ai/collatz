---
name: research/spine_potential/excursion_obstruction_105_l28/doors/joint_stopping_rule
desc: |
  The open front behind L28: the straddle shows windows that
  overrun the excursion can pass, so gauge and stopping rule are a
  joint design problem -- stopping rules beyond first return
  (give-back points, (v, t)-word boundaries) remain unexplored.
tags: []
sources: []
status: open
created: 2026-07-23T13:00:00Z
updated: 2026-10-07T21:00:58Z
---

# research/spine_potential/excursion_obstruction_105_l28/doors/joint_stopping_rule

[[research/spine_potential/excursion_obstruction_105_l28/doors/_index|..]]

***

**The approach.** L28 kills every certificate whose windows stop at
the first return to t = 1; the straddle computation on its
[[theory/spine_potential/L28_excursion_obstruction_105/_proof|proof page]] shows
why the kill stops there: from 105 the five-block window has
valuations (2, 1, 1, 1, 3) and lands at 101 < 105 -- one block past
the first return, the orbit gives back everything the excursion
gained, for every gauge. The surviving program is therefore JOINT
design: choose the gauge g together with a stopping rule that is a
first-class design variable. Candidate rules: stop at "give-back"
points (t = 1 AND the previous block had v >= 2); stop at boundaries
of (v, t)-words rather than at t-values; or potentials carrying
statistics that do not cancel over t-excursions at all.

No theorem here bars a joint design, and no joint
design is exhibited. Two honest cautions frame the search. First, the
give-back is per-point, not per-class: the fifth valuation from 105
mod 128 is not class-determined at depth 7 (it varies across lifts),
so a straddling stopping rule must either work per-point or find
deeper classes on which the give-back block is determined -- the
bookkeeping lives in the (v, t)-transition structure of
[[theory/spine_potential/L37_vt_transition_structure/_index|L37]]. Second,
any rule that degenerates back to "stop at the first t = 1 return" on
105 mod 128 dies by L28 itself; a viable rule must genuinely straddle there.

**Machine leg.** L28's `evidence/main.py` (straddle legs) verifies
the five-block give-back at 105 and the per-point variability of the
fifth valuation across lifts -- the two facts any joint design must
navigate.
