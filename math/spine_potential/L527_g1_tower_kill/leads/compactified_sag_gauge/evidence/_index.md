---
name: spine_potential/L527_g1_tower_kill/leads/compactified_sag_gauge/evidence
desc: |
  The exhaustive least-odd family scan: all 87,722 admissible gap-1
  pairs through depth 512, exact integer thresholds (9,719 at
  theta >= 1/2, zero at 3/4 or beyond), with the top candidates
  verified as genuine pd anchors on their complete positive orbits.
tags: []
sources: []
created: 2026-07-30T15:55:00Z
updated: 2026-07-30T15:55:00Z
---

# spine_potential/L527_g1_tower_kill/leads/compactified_sag_gauge/evidence

[[spine_potential/L527_g1_tower_kill/leads/compactified_sag_gauge/_index|..]]

***

- `util/search_sag.py` — standard-library exact integers: enumerates
  the least-odd-realizer gap-1 family for `2 ≤ d ≤ d_max`,
  `d + 1 ≤ d' ≤ ⌊(5d+2)/3⌋`, computes the local gauge
  `θ_loc = (3d' − 2)/(3·log₂(3^d·m) + 3)` with exact integer threshold
  tests at 1/2, 3/4, 7/8, 15/16, and re-checks the numerically top
  candidates on their actual positive orbits (anchor genuinely pd;
  actual suffix clearance = scheduled `3d' − 2`). Run of record:
  `python3 util/search_sag.py` at bounds d from 2 to 512, top-16
  ranking with eight actual-orbit checks, 200,000-step orbit cap,
  120-second self-bound, JSON to `output/bounded512.json` — 87,722
  pairs, threshold counts 9,719 / 0 / 0 / 0, all eight top candidates
  verified on complete orbits.
- `output/bounded512.json` — the run's record.
