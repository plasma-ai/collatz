---
name: research/g2_divergence/c2/level4_barrier_bracket_l164/doors/extend_the_floor
desc: |
  Door on L164: raise the level-4 floor 321/500 with deeper or
  richer window certificates. The staged search's own growth data
  (~+0.004 per odd-depth step in the fixed-game band, +0.0049 at the
  windowed top edge o = 16 -> 18) shows the engine stopped at its
  compute limit, not at a wall; the partial-retirement certificate family
  is unexplored at level 4. Open.
tags: []
sources: []
status: open
created: 2026-07-23T22:05:00Z
updated: 2026-10-07T21:03:35Z
---

# research/g2_divergence/c2/level4_barrier_bracket_l164/doors/extend_the_floor

[[research/g2_divergence/c2/level4_barrier_bracket_l164/doors/_index|..]]

***

**Target.** A window-floor certificate at level 4 with gamma above
321/500 -- raising the certified floor of the bracket and, with it,
the strict-rise margin over the level-2 ceiling.

**Why the floor is not a wall.** The certified value is the best of a
staged search (odd-depth ladders with retire-policy families layered
on top), and the search's own growth data points upward at the edge:
the fixed-game band gains roughly +0.004 per odd-depth step, and the
windowed tops gained +0.0049 across the last certified edge step
(o = 16 to o = 18). The certified certificate retires at 28 cells
with window depth D = 78; nothing in the data suggests saturation --
the search stopped at its compute limit.

**Routes.**

- **Deeper windows:** push the odd-depth ladder past o = 18 with the
  same retire-policy family; the DP cost grows quadratically in the
  window depth, so this is compute, not ideas.
- **Partial retirement:** the partial-retirement certificate family -- retiring
  a cell's flow fractionally rather than fully, recorded as a policy direction
  on the window-schedule schema's
  [[research/g2_divergence/c2/window_schedule_certificates_l58/doors/partial_retirement_policies/_index|partial-retirement
  door]] ([[theory/g2_divergence/c2/L58_window_schedule_certificates/_index|L58]], this
  theme) -- is unexplored by any level-4 engine, and is the natural way to
  account for the band's interior cells that full retirement wastes.

**Why it matters.** The floor is the strict-rise endpoint: every gain
here widens the certified k = 2 to k = 4 rise and tightens the
level-4 bracket, the k = 4 counterpart of the level-2 and level-3
barriers that the missing-ingredient analysis (L151, this theme)
cites.

**Status.** Open: the deeper ladder and the partial-retirement family
are untried at level 4. The growth figures above are recorded on this
page only; the pinned floor certificates in L164's evidence carry the
staged search's caps (o up to 18 in the last stage), not its per-stage
values, so the figures are not re-checkable from the tree.
