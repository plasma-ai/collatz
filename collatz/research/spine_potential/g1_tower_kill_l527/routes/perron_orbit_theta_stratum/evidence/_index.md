---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/evidence
desc: |
  Exact-integer witness driver for the x^5 = x + 1 Perron schedule:
  the per-one seed series equals the block telescope modulo 2^2048,
  anchor scores strictly decrease, clearances positive and growing;
  stdlib only, exit 0 = green.
tags: []
sources: []
created: 2026-07-31T15:26:17Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/evidence/perron_witness_probe.py|perron_witness_probe.py]]: ...

***

Single-driver directory for the Perron route's witness.
`perron_witness_probe.py` builds the x^5 = x + 1 schedule from its
matrix recurrence and checks, in exact integer arithmetic, that the
per-one seed series equals the block telescope modulo 2^2048, that
every generated anchor score strictly decreases, and that clearances
stay positive and growing. Standard library/_index.md only; every verdict is an
assert, so exit 0 is green.
