---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/boundary_sources/evidence
desc: |
  Exact boundary-source kernels, integral gauges, complete coefficient
  prices and same-bank cycle controls at finite degrees.
tags: []
sources: []
created: 2026-10-27T16:30:00Z
updated: 2026-10-27T16:31:11Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/boundary_sources/evidence

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/boundary_sources/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/boundary_sources/evidence/main.py|main.py]]: ...

***

From the repository root run

    uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/boundary_sources/evidence/main.py

The entry point reconstructs full saturated integer kernels, their
unimodular reductions, both original coefficient polynomials, the
integral boundary gauge and its two norm inequalities. It checks
the original-prefix identity for every returned source row.
No stored output or private scratch is an input.

Degrees are 12,20,32,48 on the ramp and persistent tapes, and 12,20
on the actual seed-seven, seed-837799, seed-27-prefix and positive
3x+1 and 3x-1 cyclic controls. Boundary orders are the distinct
values 0,1,2,D/4,D/2,3D/4,D-1 at L=2D-K. The 5x+1 cycle uses
D=12,20 and K=0,D/4,D-1. Exact nonzero evaluations retain their
integer height ceiling; zero evaluations are counted separately.
The `--quick` option limits the two infinite formal tapes to
degrees 12 and 20.

Acceptance comparisons are exact. Printed floating margins are
diagnostics only. The finite checks establish no infinite integer
realization, cofinal margin, or bound on the optimal source price.
