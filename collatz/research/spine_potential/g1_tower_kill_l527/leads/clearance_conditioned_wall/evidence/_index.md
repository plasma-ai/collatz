---
name: research/spine_potential/g1_tower_kill_l527/leads/clearance_conditioned_wall/evidence
desc: |
  Two argument-free stdlib legs, every verdict exact integers: main.py,
  the independent end-to-end reconstruction of the wall construction
  (two parameter sets, all CG clauses, suffix invariance, tape-zero bit
  by bit, the prelude census, mutation controls that must fire); and
  bank_clause.py, the BANK-clause sample -- one exact terminating
  completion of 1^4 0 1^5 0 with plus-lane replay, pd/clearance/bank
  checks and a minus-carry mutation (13 checks, 0 failures). Exit 0 =
  green.
tags: []
sources: []
created: 2026-07-30T19:05:28Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g1_tower_kill_l527/leads/clearance_conditioned_wall/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/clearance_conditioned_wall/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/clearance_conditioned_wall/evidence/bank_clause.py|bank_clause.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/clearance_conditioned_wall/evidence/main.py|main.py]]: ...

***

`main.py` re-runs the wall construction end to end, as described in the
lead page's Evidence section (run: `python main.py` from this directory,
no arguments; writes only into `output/`; exit 0 = green).

`bank_clause.py` is the BANK-clause sample behind the lead's note: one
exact terminating completion of `1^4 0 1^5 0`, the power-of-two exponent
found independently by baby-step/giant-step in `(Z/3^O Z)^*`, the
plus-lane word replayed, the pd/clearance/bank claims checked, and a
minus-carry sign mutation that must fire. Run: `python bank_clause.py`
(no arguments; the output JSON defaults to the system temp directory);
expect 13 checks, 0 failures, PASS lines including `E = 8828` and
`m0_bits = 8821 < m1_bits = 8822`.
