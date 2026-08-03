---
name: spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/universal_crossing_collision
desc: |
  The universal_crossing_collision page's engines (stdlib, exact
  integers): main.py -- N1 on 1,309,404 real crossing pairs (557,053
  sharing a factor), N2's bounds and adjacent specialisation, N3's
  run-length identity, N4 on 3,000 conductor vectors, N6's parity
  criterion on 963,487 pairs; controls `defect` and `n4` each exit 1;
  expected terminal line RESULT: PASS. third_check.py -- a fully
  independent second battery (own harness and RNG): N1/N6 on 250,075
  fresh pairs, the v_3(L_r) formula on 400 trajectories, an independent
  lcm-waste implementation, the exact corner pricing arithmetic; expected
  terminal line RESULT: PASS. p1_multiplicity_check.py -- the
  completion-side constant on 16 toy cells (3-free C in [1.002, 1.091];
  3-part C up to 2.83). lcm_waste_check.py -- the Mertens waste table,
  three populations x five values of r (~3 min).
tags: []
sources: []
created: 2026-07-31T23:24:34Z
updated: 2026-07-31T23:24:34Z
---

# spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/universal_crossing_collision

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/universal_crossing_collision/lcm_waste_check.py|lcm_waste_check.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/universal_crossing_collision/main.py|main.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/universal_crossing_collision/p1_multiplicity_check.py|p1_multiplicity_check.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/universal_crossing_collision/third_check.py|third_check.py]]: ...

***

Engines for
[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/universal_crossing_collision|the
universal_crossing_collision page]]. All run standalone from the repo root
on a stock Python 3 (standard library only). `main.py` and
`third_check.py` must exit 0 printing `RESULT: PASS`; the two
measurement scripts must exit 0 printing their tables.
