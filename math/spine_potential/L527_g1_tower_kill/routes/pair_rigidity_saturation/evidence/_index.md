---
name: spine_potential/L527_g1_tower_kill/routes/pair_rigidity_saturation/evidence
desc: |
  Exact-integer legs for the pair-rigidity lead: the two-gap forced
  factorization on real toll residues, the full-period pure-form
  census with exact 3-power rigidity of close pairs, the
  designed-schedule scan, and the design-freedom statistics; stdlib
  only, exit 0 = green.
tags: []
sources: []
created: 2026-08-01T02:05:00Z
updated: 2026-08-01T02:07:47Z
---

# spine_potential/L527_g1_tower_kill/routes/pair_rigidity_saturation/evidence

[[spine_potential/L527_g1_tower_kill/routes/pair_rigidity_saturation/_index|..]]

[[spine_potential/L527_g1_tower_kill/routes/pair_rigidity_saturation/evidence/design_freedom_stats.py|design_freedom_stats.py]]: The saturation demand's measured slack on the (6/5, 3/10) and
(4/3, 1/4) rigid schedules, d = 24..1500 exact: per-c failure counts,
min margins, design-window statistics, in-window zero-run maxima.
Run: `python3 design_freedom_stats.py`; expect
`RESULT GREEN probe1_design_freedom` and exit 0.

[[spine_potential/L527_g1_tower_kill/routes/pair_rigidity_saturation/evidence/pair_rigidity_probe.py|pair_rigidity_probe.py]]: TEST1 the two-gap forced factorization (28/28), TEST2 the
full-period census + 3-power rigidity (128 rows, 61/61 no-wrap
pairs), TEST3 the designed-schedule scan to d = 12,629. Run:
`python3 pair_rigidity_probe.py`; expect the three TEST lines with
zero fails/violations and exit 0.

***

Exact-integer legs for the pair-rigidity lead, standard-library python3
throughout. `pair_rigidity_probe.py` carries the two-gap forced
factorization on real toll residues, the full-period pure-form census
with the 3-power rigidity of close pairs, and the designed-schedule
scan; `design_freedom_stats.py` measures the saturation demand's slack
on the two rigid schedules. Each driver prints its green line and exits
0 exactly when every check passes.
