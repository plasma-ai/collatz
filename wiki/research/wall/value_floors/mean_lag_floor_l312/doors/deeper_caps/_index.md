---
name: research/wall/value_floors/mean_lag_floor_l312/doors/deeper_caps
desc: |
  Extending the mean-lag floor beyond depth cap 2: the per-cap
  route consumes the sibling ramp strata and is carried at cap 3
  to L472 (the cap-3 ramp carries a single exceptional cell that
  must be priced separately), with the expected shape tau_M from
  the per-cap deficit and a deficit-over-(M+1) toll pattern;
  cross-cap monotonicity tau_2 > tau_3 (cap 3 lowers the floor)
  rides on one committed compare. General caps open. Dormant.
tags: []
sources: []
status: dormant
created: 2026-07-23T23:20:00Z
updated: 2026-10-07T21:11:31Z
---

# research/wall/value_floors/mean_lag_floor_l312/doors/deeper_caps

[[research/wall/value_floors/mean_lag_floor_l312/doors/_index|..]]

***

[[theory/wall/value_floors/L312_mean_lag_floor/_index|L312]] proves the
floor at depth cap 2, where the committed ramp is 3O <= 2l - 3
(L296). The extension pattern per cap M is mechanical once the
per-cap ramp is committed: compose the factor bound with the
ramp, read off the reader R and the floor tau_M as the ratio of
the composed bound's constant term to its slope in the lag l
(tau_2 = 3c/(2c - 3) from l(2c - 3) - 3c).

At cap 3 the route is carried to a filed theorem:
[[theory/wall/value_floors/L472_mean_lag_floor_cap3/_index|L472]]
consumes the sibling ramp 4O <= 3l - 6 with its one EXCEPTIONAL
cell (l = 3 admits a single odd step where the ramp formula would
forbid it -- the class must carry its own reader term, folding it
into the ramp being unsound by exactly c per event) and the
(9, 14) corridor floor cell, and lands tau_3 = 6c/(3c - 4) with
the threshold compare 124^9 > 41^9 2^14, a ramped toll of 3c/2
bits per re-issue (deficit-over-(M+1): cap 2's deficit 3 on the
3O-vs-2l ledger gave 3c/3 = c), an exceptional toll of 3 - c
bits, and cross-cap monotonicity tau_2 > tau_3 by the compare
124 < 164: a deeper cap LOWERS the mean-lag floor -- faster
re-certification becomes affordable as depth budget grows.

General caps are open, recorded on L472's
[[research/wall/value_floors/mean_lag_floor_cap3_l472/doors/general_caps/_index|general_caps]]
door: the toll shape deficit_M/(M+1) x c is a coordinated conjecture pending the
general-cap ramp, and the cap-3 sup-lag question (a bounded-lag witness stream
against the cap-3 clauses) is unworked -- the cap-3 clause inventory beyond
the ramp is sibling terrain. This door stays dormant because nothing downstream
consumes the per-cap program: the reader-lane reduction already runs through
the cap-2 floor, and the extensions' value is coverage, not necessity.
