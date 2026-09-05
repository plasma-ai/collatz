---
name: research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/universal_crossing_collision
desc: |
  The universal_crossing_collision page's engines (stdlib, exact
  integers): main.py — N1 on real crossing pairs, N2's bounds and
  adjacent specialisation, N3's run-length identity, N4 on conductor
  vectors, N6's parity criterion, plus exit-1 controls;
  third_check.py — a fully independent second battery with its own
  harness and RNG; p1_multiplicity_check.py — the completion-side
  constant on toy cells; lcm_waste_check.py — the Mertens waste
  table. Both batteries expect the terminal line RESULT: PASS.
tags: []
sources: []
created: 2026-07-31T23:24:34Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/universal_crossing_collision

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/universal_crossing_collision/lcm_waste_check.py|lcm_waste_check.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/universal_crossing_collision/main.py|main.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/universal_crossing_collision/p1_multiplicity_check.py|p1_multiplicity_check.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/universal_crossing_collision/third_check.py|third_check.py]]: ...

***

Engines for
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/universal_crossing_collision|the
universal_crossing_collision page]]. All run standalone from the repo root
on a stock Python 3 (standard library only). `main.py` and
`third_check.py` must exit 0 printing `RESULT: PASS`; the two
measurement scripts must exit 0 printing their tables.
