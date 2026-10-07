---
name: research/g2_divergence/z/critical_line_residue_routing_l313/doors/schedule_switching
desc: |
  The schedule-switching interface: the floor-word schedule is dead
  as an eternal schedule (no rotation has an integral realizer at
  the (17, 27) cell, and eventual periodicity dies by rigidity), so
  escaping corridor walks must switch tight-cell words cofinally --
  the census multiplicity data becomes load-bearing for the
  corridor endgame. Open legs: the dwell bound (corridor-side) and
  the 30-rotation scan at the (19, 30) floor, where the full period
  turns supercritical. Open.
tags: []
sources: []
status: open
created: 2026-07-24T01:40:00Z
updated: 2026-10-07T20:51:43Z
---

# research/g2_divergence/z/critical_line_residue_routing_l313/doors/schedule_switching

[[research/g2_divergence/z/critical_line_residue_routing_l313/doors/_index|..]]

***

**What is proved (_proof.md appendix B of
[[theory/g2_divergence/z/L313_critical_line_residue_routing/_index|L313]]).**
The floor word W*(17) = 0 1 (011)^8 at the (17, 27) cell -- the
unique tight word of that cell, and the escape shape of the whole funded
tight ladder (registry id
[[theory/wall/wallb/d1/L298_floor_word/_index|L298]]) --
is dead as an eternal schedule for any escaping orbit: no rotation
of the 27-letter period has an integral realizer (2^27 - 3^17 =
5077565 divides no rotation constant; minimum residue distance
121789), and eventually-periodic schedules die by the aperiodicity
corollary, sign-free.

**The interface (why this is a door and not just a theorem).** The
kill forces cofinal word/cell switching on any escaping corridor
walk, which makes the census multiplicity data (L298: branching
first opens at the non-tight cell (22, 35), 12 words) load-bearing
for the corridor endgame -- the walk's schedule diversity is
exactly what the census counts. The approach this door records:
price the corridor's escaping walks through their forced switching
schedule, with the census as the supply ledger.

**Open legs.**

- **The dwell bound (corridor-side).** The kill does not bound how long a walk
  may dwell on one cell's word between switches; the quantitative dwell bound is
  corridor-side terrain (see the
  [[research/g2_divergence/z/critical_line_residue_routing_l313/doors/f2_corridor_closure/_index|f2_corridor_closure]]
  door for ownership).
- **The (19, 30) transport (in-lane, unexecuted).** The realized
  floor moved to (19, 30) (registry id
  [[theory/wall/wallb/d1/L307_schedule_cycle_bridge/_index|L307]], whose
  subcritical pinch kills the (17, 27) cell outright for funded segments,
  and with it every subcritical census cell within the fence N <= 45, all
  12 words at (22, 35) among them), where the FULL
  period
  is supercritical (3^19 > 2^30) and the sign law bites the
  schedule reading -- the minus-sign realizer classification
  (registry id [[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]]) applies
  where at (17, 27) it did not. The
  30-rotation no-integral-realization scan at the new floor is the
  natural next arithmetic step; it is recorded here as open work,
  not claimed.
