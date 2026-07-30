---
name: spine_potential/L527_g1_tower_kill/routes/deficit_weighted_census/evidence
desc: |
  The exact-arithmetic pack behind the route: the weighted-census
  battery (renewal complementarity exhaustive to depth 14, exactly
  geometric full-tree deficit histogram, direct-vs-tree survival
  census agreement on nine cells, strict scale-tail checks at
  theta = 1/4 through class length 40) and the extinction-clock
  ladder through J = 30, with JSON records.
tags: []
sources: []
created: 2026-07-30T17:50:00Z
updated: 2026-07-30T17:56:36Z
---

# spine_potential/L527_g1_tower_kill/routes/deficit_weighted_census/evidence

[[spine_potential/L527_g1_tower_kill/routes/deficit_weighted_census/_index|..]]

[[spine_potential/L527_g1_tower_kill/routes/deficit_weighted_census/evidence/common.py|common.py]]: Shared cylinder/window machinery (the H1 window, the carry
recurrence, canonical addresses and pins) imported by the util probes.

***

All scripts are standard-library python3 with exact integer/`Fraction`
arithmetic and explicit command-line bounds; runs are deterministic.
`common.py` carries the shared cylinder/window machinery (the H1
window, the carry recurrence, canonical addresses and pins) the
scripts import.

- `util/probe_weighted_census.py` — the route's link-2 battery: the
  renewal complementarity at every full-tree node through depth 14,
  the exact geometric deficit histogram, the direct-orbit vs
  cylinder-tree survival-census identity on nine `(N, j)` cells, the
  strict scale-tail inequality at `θ = 1/4` through class length 40,
  and the `θ = 1/2` strictness witness. Run of record:
  `python3 util/probe_weighted_census.py` with `--max-N 40`,
  `--theta-denom 4`, and the JSON output flag pointed at
  `output/weighted_census.json`; every check green, recorded there.
- `util/probe_extinction_clock.py` — the link-5 empirical shadow: the
  exact per-scale extinction ladder `N(J)` for the gap-1 H1-window
  class, extended through `J = 30` with the forced `N(J) > J` check
  and the strict-depth-growth mutation (fires from `J = 10`). Run of
  record: `python3 util/probe_extinction_clock.py` with `--max-J 30`,
  `--max-N 60`, and the JSON output flag pointed at
  `output/extinction_clock.json`; the ladder
  `N(21..30) = 29, 29, 31, 33, 33, 34, 39, 39, 44, 44` is recorded in
  `output/extinction_clock.json`.
