---
name: research/spine_potential/g1_tower_kill_l527/leads/descriptive_axis_wall/evidence
desc: |
  One stdlib-only driver, no arguments, exit 0 = green: main.py (33
  checks) — brute-force residue-map confirmation for N <= 12
  (bijection plus the closed formula R_N = -C_N 3^{-O_N} mod 2^N),
  R_N = M stabilisation for integer seeds 1..256 with the exponential
  supply demand failing at integer-realised words, and the W3 witness
  certifications: L614's saturation word lands in the residual cell
  (rising log2 F(K)) while the greedy strip witness fires.
tags: []
sources: []
created: 2026-07-31T02:30:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g1_tower_kill_l527/leads/descriptive_axis_wall/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/descriptive_axis_wall/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/descriptive_axis_wall/evidence/main.py|main.py]]: ...

***

The driver runs from this directory with `python3 main.py`, stdlib only,
exact integer arithmetic except the positional height exponents (log-space
floating point, labelled in the docstring), and exits 0 exactly when every
check passes (it prints `CHECKS=33 FAILURES=0`). It writes its results JSON
to `output/results.json` in this directory, or to an optional output path
given as its first argument.
