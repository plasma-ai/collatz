---
name: g0_cycles/L283_degree2_signed_block_verdict/evidence
desc: |
  Machine evidence for L283: legs A-E of the signed decision layer
  re-implemented from scratch -- exact cycle-ring Motzkin refutations,
  sub-family soundness by orbit runs with coboundary checks, sixteen
  signed decisions with pinned counts and independent exact
  re-verification, the canonical exhibit's exact margin and certified
  hunts, and twin plain-catalog DEATH decisions. Quick = K2 battery;
  full = K in {2,4}.
tags: []
sources: []
created: 2026-07-23T19:47:11Z
updated: 2026-07-25T00:56:51Z
---

# g0_cycles/L283_degree2_signed_block_verdict/evidence

[[g0_cycles/L283_degree2_signed_block_verdict/_index|..]]

[[g0_cycles/L283_degree2_signed_block_verdict/evidence/main.py|main.py]]: Five-leg
deterministic harness (exact arithmetic in every verdict-bearing statement,
floats only in LIFE-CANDIDATE LP objects): exact cycle-ring Motzkin refutations
of full validity at c = -1 (6/6 INFEASIBLE), per-member orbit verification of
the sub-family grid with the coboundary lemma, the sixteen signed decisions
with pinned dead/feasible counts and independent re-verification of every exact
death certificate plus ablation invariance, the canonical exhibit R = a_L + a_E
with exact margin K above the Farkas bar at both signs and certified-interval
violation hunts, and the twin plain-catalog DEATH decisions at c = -1.
`--quick` (default) runs the K = 2 battery in under a minute; `--full` adds
K = 4.

***

`main.py` is the whole warrant: deterministic, exits 0 = green,
`--quick` (default) runs the K = 2 battery, `--full` the whole
battery K in {2, 4}.
