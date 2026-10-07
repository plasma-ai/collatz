---
name: research/g0_cycles/duty_atlas_descent_l370/doors/atlas_beyond_112
desc: |
  Door (open): extend the certified duty atlas past m = 112. Pure
  compute with named hazards: a fixed v-scan window loses
  completeness from m = 107 (the certified dynamic box reaches
  v = 537 at m = 112 and grows), factor-table shortcuts first alter
  a sector tag at m = 111, and 224 fractional bits provably
  straddle the closing price (256 suffice in range). Real-window
  survivor counts overcount integer-live windows from m = 107, so
  extensions should record both.
tags: []
sources: []
status: open
created: 2026-07-23T18:40:00Z
updated: 2026-10-07T21:02:01Z
---

# research/g0_cycles/duty_atlas_descent_l370/doors/atlas_beyond_112

[[research/g0_cycles/duty_atlas_descent_l370/doors/_index|..]]

***

**Status: open.**

**What an extension gives.** The certified terrain ends at m = 112. Beyond it the
census keeps measuring the Archimedean completion (live windows per rung, integer
occupancy, duty share of the corner ray — which erodes from its ~86 percent peak
near rung 105 toward 61.5 percent at 112), and each new rung feeds the descent
boundary walk of the
[[research/g0_cycles/duty_atlas_descent_l370/doors/descent_boundary_184/_index|descent_boundary_184]]
door (sector(2s) tracks the rung-s live census).

**Named hazards (all realized in range, all certified).** A fixed
v-scan window is complete only through m = 106 — the certified
dynamic box reaches v = 537 at m = 112 and keeps growing, so any
extension must derive its box per rung. Factor-table shortcuts on
sector tagging first produce a material difference at m = 111 (a
d = 74 cell tagged mod-[H], not unconditional). Precision must
exceed 224 fractional bits — 224 provably straddles the 23-digit
closing price, and 256 suffice in range. And from m = 107
real-window survivor counts strictly overcount integer-live
windows (160 certified integer-empty survivors through 112), so
extensions should record both counts or the census silently
inflates.

**Prior independent computation on this road (recorded, not re-run).** A
separate general-m duty-curve computation reproduced the m = 92 census
exactly against the crown's records and extended survivor-cell data
through m = 112 with a measured growth ratio of delta ~ 0.664
bits/rung and a per-cell ray/translate lattice decomposition — the
residual-class object in exactly the coordinates the RC-0 register
([[theory/g0_cycles/L367_rc0_statement/_index|L367]]) asks for. Its next
rung would be a compiled port to m ~ 130. Any extension should
reconcile against that run's decomposition as well as the hazards
above.
