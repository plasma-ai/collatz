---
name: research/g0_cycles/duty_atlas_descent_l370/doors
desc: |
  Doors of the descent decoupling: descent_boundary_184 (open; push
  the emptiness boundary past 184 -- provably equivalent to killing
  the m = 92 corner window), hover_branch (open; close the hover
  half of the general-cell dichotomy -- the norm floor sits ~66 bits
  short at the corner), and atlas_beyond_112 (open; extend the
  certified atlas past m = 112 -- pure compute with named precision,
  v-box, and tagging hazards).
tags: []
sources: []
created: 2026-07-23T18:33:31Z
updated: 2026-10-07T21:23:57Z
---

# research/g0_cycles/duty_atlas_descent_l370/doors

[[research/g0_cycles/duty_atlas_descent_l370/_index|..]]

[[research/g0_cycles/duty_atlas_descent_l370/doors/atlas_beyond_112/_index|atlas_beyond_112/]]: Door (open): extend the certified duty atlas past m = 112. Pure
compute with named hazards: a fixed v-scan window loses
completeness from m = 107 (the certified dynamic box reaches
v = 537 at m = 112 and grows), factor-table shortcuts first alter
a sector tag at m = 111, and 224 fractional bits provably
straddle the closing price (256 suffice in range). Real-window
survivor counts overcount integer-live windows from m = 107, so
extensions should record both.

[[research/g0_cycles/duty_atlas_descent_l370/doors/descent_boundary_184/_index|descent_boundary_184/]]: Door (open): push the descent-emptiness boundary past m = 184.
Provably equivalent to killing the m = 92 corner window W92*
(~2^71.35 odd integers) -- the sector is its shadow, in bijection
with the surviving corner population, and no rung-184 instrument
can touch it. After a corner kill the boundary walks to 186, then
up the even rungs chasing the live census; L = 3 shadows first
enter at 276.

[[research/g0_cycles/duty_atlas_descent_l370/doors/hover_branch/_index|hover_branch/]]: Door (open): close the hover branch of the general-cell dichotomy.
Descent is emptied below rung 184 by this claim; a nonvanishing
checkpoint sum (hover) has an unconditional norm floor at every
gcd >= 2 cell, but the floor sits ~66 bits below what a kill needs
at the corner.
Hover content thins fast: the first hover-vacuous live cell is
rung 94 spine-3, and content persists only on small-eps even-d
cells (each CF generation's doubled corner).

***

Three doors: the boundary walk, the hover half, and the atlas compute.
