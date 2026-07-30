---
name: spine_potential/L526_no_nontrivial_t_cycles/leads/split_support_three_frame_rung/evidence
desc: |
  Exact-arithmetic evidence for the split-support three-frame lead:
  the enumeration/frame-closure engine, horizon and extended-shift
  scans, kill tests, and per-level result tables with SHA256 manifest.
tags: []
sources: []
created: 2026-07-30T15:39:10Z
updated: 2026-07-30T15:41:12Z
---

# spine_potential/L526_no_nontrivial_t_cycles/leads/split_support_three_frame_rung/evidence

[[spine_potential/L526_no_nontrivial_t_cycles/leads/split_support_three_frame_rung/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/leads/split_support_three_frame_rung/evidence/horizon_sample.py|horizon_sample.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/split_support_three_frame_rung/evidence/j12_extended_shifts.py|j12_extended_shifts.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/split_support_three_frame_rung/evidence/kill_tests.py|kill_tests.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/split_support_three_frame_rung/evidence/probe.py|probe.py]]: ...

***

All arithmetic exact (Python arbitrary-precision integers); no float
decides anything.

- `probe.py` — the engine: F1/F2 enumeration (fixed-cut interior
  convention), the exact two-/three-monomial defect forms verified
  literally against direct perturbed-word rho, the three-frame closure
  test, the dominance-budget classification, the adjacent-triple
  coalescence control, and the per-site divisibility checks.
- `horizon_sample.py` — the deterministic j = 9..13 horizon sample
  (fixed quantile grid plus seeded pairs).
- `j12_extended_shifts.py` — the {-2..2}^2 extended-shift retest of the
  j = 12 failure set (0/80 newly closed).
- `kill_tests.py` — the twin handling (semiconvergent, Delta < 0,
  printed by computation) and control checks; verdicts in
  `output/kill_tests.json`.
- `output/breadth/`, `output/deepening_j6/`, `output/deepening_j7/`,
  `output/deepening_j8_F1/` — per-level F1/F2 census tables (the j = 7
  and j = 8 closures 168,555/168,555 and 810,753/810,753 live here).
- `output/horizon_j12/`, `output/horizon_j13/` — the a_j = 1 failure
  band records, including the extended-shift outputs.
- `output/shift_patterns_j7/`, `output/shift_patterns_j8/` — which of
  the nine shift vectors fire (exactly three suffice on the closed
  range).
- `output/coalescence_control.stdout` — the 1,960-row adjacent-triple
  control (zero mismatches).
- `output/SHA256SUMS` — the source manifest.
