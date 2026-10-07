---
name: research/g2_divergence/div/taut_crash_absorption_l271/doors
desc: |
  The named next-row families of the L271 LP program, one door per
  genuinely distinct mechanism: run-cap rows (walled -- realization
  argument), finer occupation bookkeeping (walled), corridor
  anchoring with bite at feasible windows (open -- the one shape
  that can kill), and the BS-4 cadence instrument (dormant, named
  only).
tags: []
sources: []
created: 2026-07-23T22:27:12Z
updated: 2026-10-07T21:27:26Z
---

# research/g2_divergence/div/taut_crash_absorption_l271/doors

[[research/g2_divergence/div/taut_crash_absorption_l271/_index|..]]

[[research/g2_divergence/div/taut_crash_absorption_l271/doors/bs4_cadence/_index|bs4_cadence/]]: Door (n4): price the ghost schedule against the BS-4 excursion
cadence instrument (L192, filed in this area's b1 family). Named
only, never
developed; carries the necessary-only rider -- an instrument row
may cut infeasible schedules but its satisfaction admits nothing.
Dormant.

[[research/g2_divergence/div/taut_crash_absorption_l271/doors/corridor_anchoring/_index|corridor_anchoring/]]: Door (n3): an anchoring mechanism that gives the corridor demand
bite at FEASIBLE window sizes. A sound min-anchored occupation
corridor row exists with no new lemma (x_start < V 2^{s_min+1}) but
first goes nonvacuous near w ~ 2^40.5 at V = 2^32; the door is any
mechanism bringing that demand down to exactly-solvable windows.
Open -- and the only recorded shape that can kill, since it
consumes whole-orbit structure.

[[research/g2_divergence/div/taut_crash_absorption_l271/doors/occupation_refinements/_index|occupation_refinements/]]: Doors (n2a)/(n2b): finer occupation bookkeeping -- per-cell
sharpening of the anti-collision counts, and the kappa mod-3 edge
refinement (exact CRT, shrinks transition counts ~3x, can never
empty an edge). Walled: both leave enormous slack at the surviving
ghost, and both are occupation-representation rows subject to the
realization argument.

[[research/g2_divergence/div/taut_crash_absorption_l271/doors/run_cap_rows/_index|run_cap_rows/]]: Door (n1): pair-transition run-cap rows -- consecutive
(K, D, s) = (1, 2, 0) blocks per octave are capped at 6 by the
single integer comparison 9^6 > 2 * 8^6, while the surviving LP
ghost demands w consecutive. Walled for the kill purpose: a
realization argument shows occupation rows of this type clean the
ghost's representation but can never produce c = +1 infeasibility.

***

The four doors record the named next-row families mined from the LP
program's closure, each with its honest limitation and, where one was
computed, its exact margin (the BS-4 cadence door was never priced);
see [[theory/g2_divergence/div/L271_taut_crash_absorption/_index|L271]]
and its [[theory/g2_divergence/div/L271_taut_crash_absorption/row_form|row form]]
for how the others were priced.
