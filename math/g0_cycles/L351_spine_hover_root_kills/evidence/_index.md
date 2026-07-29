---
name: g0_cycles/L351_spine_hover_root_kills/evidence
desc: |
  Machine evidence for L351, exact integers and rationals: the ray
  table and integrality, the mod-4 pin sweep, the R3-1(b) step-1
  kill grid with random large minima, the root-box distinguisher
  valuation, the twin mirror with its exact failure at x_min = 1,
  the master identity (Z[1/2] and integer regimes) and twin-flow
  recursion along sampled pair orbits, the twin-side mirror, and
  the S-bridge segment and hover-root readings.
tags: []
sources: []
created: 2026-07-24T12:50:00Z
updated: 2026-07-24T12:24:31Z
---

# g0_cycles/L351_spine_hover_root_kills/evidence

[[g0_cycles/L351_spine_hover_root_kills/_index|..]]

[[g0_cycles/L351_spine_hover_root_kills/evidence/main.py|main.py]]: Exact
verifier (exit 0 = green, 13 checks, ~0.2 s --quick, ~1.5 s full): the ray
table N = -(2^k+1)/3 with its integrality, the mod-4 pin sweep, the
R3-1(b) step-1 kill on the whole (k, x_min) grid including random
1e12-scale minima, the root-box distinguisher v_2(3N + 1 - 2^k) = k + 1,
and the twin mirror failing exactly at x_min = 1. Also replays the master
identity (Z[1/2] and integer readings), the twin-flow recursion and split,
the twin-side mirror, and the S-bridge segment and hover-root identities
along sampled pair orbits. Integers and Fractions only, no floats.

***

Run `python3 main.py` (full) or `python3 main.py --quick` (reduced
ranges). Both modes green: 13 checks in each.
