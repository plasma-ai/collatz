---
name: spine_potential/L526_no_nontrivial_t_cycles/leads/split_support_three_frame_rung/evidence
desc: |
  Exact-arithmetic evidence for the split-support three-frame lead:
  the enumeration/frame-closure engine, horizon and extended-shift
  scans, kill tests, the envelope-hardening and cyclic-wrap engines
  with their corridor table and full-row audits, and per-level result
  tables with SHA256 manifest.
tags: []
sources: []
created: 2026-07-30T15:39:10Z
updated: 2026-07-30T18:00:19Z
---

# spine_potential/L526_no_nontrivial_t_cycles/leads/split_support_three_frame_rung/evidence

[[spine_potential/L526_no_nontrivial_t_cycles/leads/split_support_three_frame_rung/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/leads/split_support_three_frame_rung/evidence/cyclic_wrap_census.py|cyclic_wrap_census.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/split_support_three_frame_rung/evidence/cyclic_wrap_frames.py|cyclic_wrap_frames.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/split_support_three_frame_rung/evidence/envelope_hardening.py|envelope_hardening.py]]: ...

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
- `envelope_hardening.py` — the corridor engine: exact rational
  atanh-series CF certification, the j = 7..20 Cond+/corridor table by
  integer-power comparison, the hardened fixed-cut region constants
  (116/148/596/412 with witnesses 3^15 > 148·412 and
  3^16 > 596·116·412), and the promised-frame audit on all 979,308
  fixed-cut rows; outputs in `output/envelope/` (corridor_table.tsv,
  result.json).
- `cyclic_wrap_census.py` — the full cyclic split-support census at
  j = 7, 8 (986,166 rows, 5,026 seam-zero, zero divisibility hits;
  fixed-cut counts reproduced as literal subsets), constant-time
  cyclic updates cross-checked against direct recomputation; output in
  `output/cyclic_wrap/`.
- `cyclic_wrap_frames.py` — the four-case seam-zero normal form
  (literal formulas, no pattern inferred from the census), the cyclic
  taxonomy audit, and per-row N/H1/H2/X selection with the
  0 < |C'| < |D_j| window check (cyclic constants 228/596/8568/1412,
  witnesses 3^13 > 596·1412 and 3^20 > 8568·228·1412); output in
  `output/cyclic_frames/`.
- `output/base_census/` — the independent rerun of the committed
  generator (168,555 + 810,753 closures, zero identity failures, zero
  hits).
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
