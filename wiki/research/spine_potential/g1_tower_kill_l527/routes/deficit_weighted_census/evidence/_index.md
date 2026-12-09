---
name: research/spine_potential/g1_tower_kill_l527/routes/deficit_weighted_census/evidence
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
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/g1_tower_kill_l527/routes/deficit_weighted_census/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/deficit_weighted_census/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/deficit_weighted_census/evidence/common.py|common.py]]: ...

***

The probes use standard-library Python and exact integer/`Fraction` arithmetic.
`common.py` supplies the H1 window, carry recurrence, canonical addresses and
pins. Retained assets describe finite mathematics; rerun the probes to check it.

- `util/probe_weighted_census.py` checks renewal complementarity on the full
  tree through depth 14, its exact geometric deficit histogram, direct-orbit
  versus cylinder-tree survival counts on nine `(N, j)` cells, the strict
  scale-tail inequality at `θ = 1/4` through class length 40, and the `θ = 1/2`
  boundary witness. `assets/weighted_census.json` retains the histogram,
  exact rational class weights and finite comparison rows.
- `util/probe_extinction_clock.py` computes the per-scale extinction ladder
  `N(J)` for the gap-1 H1-window class. `assets/extinction_clock.json` retains
  the ladder through `J = 30`, its finite frontier rows, the check `N(J) > J`
  and the strict-depth-growth mutation, which differs from `J = 10`.
  In particular `N(21..30) = 29, 29, 31, 33, 33, 34, 39, 39, 44, 44`.

From this evidence directory, regenerate comparisons in ignored output:

```sh
mkdir -p output
python3 util/probe_weighted_census.py --max-N 40 --theta-num 1 --theta-den 4 --output output/weighted_census.json
python3 util/probe_extinction_clock.py --max-J 30 --max-N 60 --output output/extinction_clock.json
```

`common.py` is a shared helper module imported by the probe scripts under
`util/`; this folder has no `main.py` or `# evidence: entry` point enrolled
in `collatz evidence`, and the scripts are archived research probes.
