---
name: g0_cycles/L574_corner_unit_interval_certificate/evidence
desc: |
  Machine evidence for L574, two legs: Theorem G (certified 1200-bit
  T sandwich validated by exponentiating back, the 25 base floors,
  the P_2 = 150..P_91 = 302 staircase, saturation by exact identity,
  the exhaustive 2014585-word small-cell control with zero false
  kills, SC-tail subsumption, the coverage lower bound) and
  Corollary G2 (the complete depth-2 census: 10395 live pairs, all
  decided off Z, worst distance 1.047e-4).
tags: []
sources: []
created: 2026-07-29T13:37:02Z
updated: 2026-07-29T13:37:02Z
---

# g0_cycles/L574_corner_unit_interval_certificate/evidence

[[g0_cycles/L574_corner_unit_interval_certificate/_index|..]]

[[g0_cycles/L574_corner_unit_interval_certificate/evidence/main.py|main.py]]:
entry point; exit 0 = green. Runtime ~1 min; runs util/theorem_g.py
(25 checks) then util/depth2.py (the depth-2 census).

***

Run `python3 main.py`; exit 0 = green (both legs must pass).
