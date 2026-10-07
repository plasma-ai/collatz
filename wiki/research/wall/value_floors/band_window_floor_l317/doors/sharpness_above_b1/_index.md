---
name: research/wall/value_floors/band_window_floor_l317/doors/sharpness_above_b1
desc: |
  Whether the band floor is attained at widths B >= 2: sharp at
  B = 1 by the root chain; at B = 2..5 the populated cells sit
  strictly above the floor (realized minimum slack datum at B = 5:
  root 9, r = 6, slack 934). Dormant -- a finite question per
  width, unconsumed downstream.
tags: []
sources: []
status: dormant
created: 2026-07-23T22:40:00Z
updated: 2026-10-07T21:11:36Z
---

# research/wall/value_floors/band_window_floor_l317/doors/sharpness_above_b1

[[research/wall/value_floors/band_window_floor_l317/doors/_index|..]]

***

[[theory/wall/value_floors/L317_band_window_floor/_index|L317]] is sharp
at B = 1: the root chain attains the floor exactly. At B = 2..5 no
populated cell in the complete enumerations attains it -- the floor
takes the premium at the deepest allowed germ d = B, while the
populated chains' germs and slacks land above it (e.g. at B = 5 the
realized minimum slack above the floor is at root 9, r = 6,
E = 13, rho = 1631, slack 934 over the floor 697). Since the
per-width population is finite and completely enumerable
(clause (v)), sharpness at each width is a decidable question:
either exhibit the optimizing cell and record the exact constant
per width, or prove the B = 1 case is the only attained one and
quantify the gap. Nothing downstream consumes a sharper
constant; the door is bookkeeping for whoever wants the exact
per-width envelope.
