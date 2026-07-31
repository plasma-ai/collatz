---
name: spine_potential/L527_g1_tower_kill/leads/wide_gap_ratio_corridor/evidence
desc: |
  Exact stdlib-only driver for the geometric wide-gap corridor kill.
  wide_gap_driver.py runs four corridor schedules (led by d0 = 100,
  d_{i+1} = floor(17d_i/10), g_i = floor(d_i/10)) and the (3/2, 0)
  below-threshold sign control, computing floor-log2 of the block-height
  quotient and the virtual-lock quotient exactly at every sampled block;
  the corridor points rise (10,560 / 10,559 by block 11) while the
  control falls by 4,150 — the driver distinguishes the analytic sign of
  R + beta - log2(3). Takes its output-report path as argument;
  exit-determining in the content sense.
tags: []
sources: []
created: 2026-07-31T13:20:00Z
updated: 2026-07-31T13:33:49Z
---

# spine_potential/L527_g1_tower_kill/leads/wide_gap_ratio_corridor/evidence

[[spine_potential/L527_g1_tower_kill/leads/wide_gap_ratio_corridor/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/wide_gap_ratio_corridor/evidence/wide_gap_driver.py|wide_gap_driver.py]]: four corridor points + the sign control, exact arithmetic.

[[spine_potential/L527_g1_tower_kill/leads/wide_gap_ratio_corridor/evidence/wide_gap_report.json|wide_gap_report.json]]: ...

***
