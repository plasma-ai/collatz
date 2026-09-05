---
name: research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/leads/adaptive_depth_resonance_runs/evidence
desc: |
  Evidence for the adaptive-depth resonance-run falsifier -- main.py
  re-derives the certified witnessed runs (length 3 at j = 171, length
  5 at j = 3357) from interval-certified CF digits of log2 3, checks
  the determinant recurrence and consecutive coprimality exhaustively
  at both levels, verifies the reuse law on sampled pairs plus the
  exact 23-instance (order 11 divides a_2504 = 22), and runs the
  adjacent-reuse coprimality control. Exact integers, stdlib only,
  exit 0 iff all pass.
tags: []
sources: []
created: 2026-08-05T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/leads/adaptive_depth_resonance_runs/evidence

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/leads/adaptive_depth_resonance_runs/_index|..]]

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/leads/adaptive_depth_resonance_runs/evidence/main.py|main.py]]: ...

***

Evidence for the adaptive-depth resonance-run falsifier. `main.py`
certifies 3,400+ CF digits of log2 3 by interval arithmetic (two
one-sided atanh-series bounds, common CF prefix only), then checks
seven groups: the ladder anchors, the determinant recurrence and
consecutive coprimality (exhaustive at j = 171 and j = 3357), the reuse
law on sampled pairs and the exact five-run reuse instance, both
certified runs with every witness prime's common order recomputed from
scratch, and the adjacent-reuse control (no single prime witnesses two
adjacent depths in either run). Expected terminal line:
`RESULT: PASS (7/7 check groups)`.
