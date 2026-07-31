---
name: spine_potential/L527_g1_tower_kill/leads/descriptive_axis_wall/evidence
desc: |
  One stdlib-only driver, no arguments needed, exit 0 = green: main.py
  (33 checks) — the residue-map brute-force confirmation for N <= 12
  (bijection plus the closed formula R_N = -C_N 3^{-O_N} mod 2^N),
  R_N = M stabilisation for every integer seed 1..256 with the
  exponential supply demand exhibited failing at integer-realised
  words, and the W3 witness certifications: L614's saturation word has
  strictly decreasing anchor scores, growing clearances, endpoint P
  growth (exact integer certificates), quadratic factor complexity and
  rising log2 F(K) (residual cell), against the greedy strip witness
  whose log2 F(K) falls (firing class).
tags: []
sources: []
created: 2026-07-31T02:30:00Z
updated: 2026-07-31T02:30:00Z
---

# spine_potential/L527_g1_tower_kill/leads/descriptive_axis_wall/evidence

[[spine_potential/L527_g1_tower_kill/leads/descriptive_axis_wall/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/descriptive_axis_wall/evidence/main.py|main.py]]: Block A rebuilds the plus-lane residue map by brute force for
N <= 12 and confirms the closed formula; block B confirms R_N = M for
integer seeds 1..256 and exhibits the supply-demand failure; block C
certifies L614's saturation word as a computable residual-cell member
(scores, clearances, endpoint P, p(K)/K^2, rising log2 F(K)); block D
runs the same measurements on the greedy strip witness and gets the
opposite verdict — 33 checks, 0 failures.

***

The driver runs from this directory with `python3 main.py`, stdlib only,
exact integer arithmetic except the positional height exponents (log-space
floating point, labelled in the docstring), and exits 0 exactly when every
check passes (it prints `CHECKS=33 FAILURES=0`). It writes its results JSON
to `output/results.json` in this directory, or to an optional output path
given as its first argument.
