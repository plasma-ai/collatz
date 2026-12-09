---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/split_support_three_frame_rung/evidence
desc: |
  Exact-arithmetic evidence for the split-support three-frame lead:
  the enumeration/frame-closure engine, horizon and extended-shift
  scans, kill tests, the envelope-hardening and cyclic-wrap engines
  with their corridor table and full-row audits, and per-level result
  tables.
tags: []
sources: []
created: 2026-07-30T15:39:10Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/split_support_three_frame_rung/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/split_support_three_frame_rung/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/split_support_three_frame_rung/evidence/cyclic_wrap_census.py|cyclic_wrap_census.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/split_support_three_frame_rung/evidence/cyclic_wrap_frames.py|cyclic_wrap_frames.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/split_support_three_frame_rung/evidence/envelope_hardening.py|envelope_hardening.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/split_support_three_frame_rung/evidence/horizon_sample.py|horizon_sample.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/split_support_three_frame_rung/evidence/j12_extended_shifts.py|j12_extended_shifts.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/split_support_three_frame_rung/evidence/kill_tests.py|kill_tests.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/split_support_three_frame_rung/evidence/probe.py|probe.py]]: ...

***

All arithmetic exact (Python arbitrary-precision integers); no float
decides anything.

- `probe.py` — the engine: F1/F2 enumeration (fixed-cut interior
  convention), the exact two-/three-monomial defect forms (each F1 form
  checked against the changed-summand computation from the moved
  heights, and the first 64 rows of each family per level against
  direct perturbed-word rho), the three-frame closure test, the
  dominance-budget classification, and the per-configuration
  divisibility checks.
- `horizon_sample.py` — the deterministic j = 9..13 horizon sample
  (fixed quantile grid plus seeded pairs).
- `j12_extended_shifts.py` — the {-2..2}^2 extended-shift retest of the
  j = 12 failure set (0/80 newly closed).
- `kill_tests.py` — the twin handling (semiconvergent, Delta < 0,
  printed by computation) and control checks; verdicts in
  `assets/kill_tests.json`.
- `envelope_hardening.py` — the corridor engine: exact rational
  atanh-series CF certification, the j = 7..20 Cond+/corridor table by
  integer-power comparison, the hardened fixed-cut region constants
  (116/148/596/412 with witnesses 3^15 > 148·412 and
  3^16 > 596·116·412), and the promised-frame audit on all 979,308
  fixed-cut rows; outputs in `assets/envelope/` (corridor_table.tsv,
  result.json).
- `cyclic_wrap_census.py` — the full cyclic split-support census at
  j = 7, 8 (986,166 rows, 5,026 seam-zero, zero divisibility hits;
  fixed-cut counts reproduced as literal subsets), constant-time
  cyclic updates cross-checked against direct recomputation; output in
  `assets/cyclic_wrap/`.
- `cyclic_wrap_frames.py` — the four-case seam-zero normal form
  (literal formulas, no pattern inferred from the census), the cyclic
  taxonomy audit, and per-row N/H1/H2/X selection with the
  0 < |C'| < |D_j| window check (cyclic constants 228/596/8568/1412,
  witnesses 3^13 > 596·1412 and 3^20 > 8568·228·1412); output in
  `assets/cyclic_frames/`.
- `assets/base_census/` — the independent rerun of the committed
  generator (168,555 + 810,753 closures, zero identity failures, zero
  hits).
- `assets/breadth/`, `assets/deepening_j6/`, `assets/deepening_j7/`,
  `assets/deepening_j8_F1/` — per-level F1/F2 census tables (the j = 7
  and j = 8 closures 168,555/168,555 and 810,753/810,753 live here).
- `assets/coalescence_coefficients.json` — the sibling lead's
  adjacent-triple coalescence-identity tables (1,960 triples, zero
  identity failures) and its 32 signed coefficient cases, retained as
  printed; no script here generates or re-runs them.
- `assets/horizon_j12/`, `assets/horizon_j13/` — the a_j = 1 failure
  band records, including the extended-shift outputs.
- `assets/shift_patterns_j7/`, `assets/shift_patterns_j8/` — which of
  the nine shift vectors fire (exactly three suffice on the closed
  range).


## Retained mathematical data

`assets/` preserves the exact finite census tables, corridor comparisons,
shift patterns, and failure witnesses described above. These are mathematical
inputs and coverage records, not run logs or a substitute for rerunning the
checkers. In particular, `j12_extended_shifts.py` reads the retained
`assets/horizon_j12/j12.json` failure set. Fresh script outputs go to ignored
`output/`; stdout, stderr, execution logs, and the obsolete source manifest
are not part of the published record.

`assets/breadth/`, `assets/deepening_j6/`, `assets/deepening_j7/` and
`assets/deepening_j8_F1/` were written before `probe.py` recorded its
`direct_word_identity_checks` and `F1_shift_patterns` members: the first
two lack both, the last two lack `F1_shift_patterns`. A rerun reproduces
every retained member of those tables exactly and adds the missing ones;
`assets/base_census/`, `assets/shift_patterns_j7/` and
`assets/shift_patterns_j8/` carry both.

The Python scripts in this folder are archived research probes with no
`main.py` or `# evidence: entry` declaration and are not run by
`collatz evidence`.
