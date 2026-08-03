---
name: spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence
desc: |
  Exact drivers for the (TC) reduction -- standard library only, exact
  int/Fraction arithmetic throughout, deterministic; each writes only
  the JSON beside itself. Run from this directory, any order:
  tc_reduction.py (split identity on 15,302 word/split pairs; the
  f >= 2 rational sign computation; the falsification sweep -- 277
  band-admissible rows, 67 (TC)-false, 113 firings, zero on a
  (TC)-false row; planted control `--control band` fires on 4,148
  (TC)-false rows and exits 1); tc_witness_check.py (both filed (TC)
  countermodels against the band hypothesis); strip_upper_edge.py
  (band-forced upper edge, 2,943 rows, crossover at 72.35);
  delta_dynamics.py (the exact 2^{delta_n} identity on 502 rows). All
  exit 0 from this location with terminal lines CONVERGE_*_OK; the
  control run exits 1 with CONVERGE_TC_REDUCTION_FAIL.
tags: []
sources: []
created: 2026-08-01T09:05:00Z
updated: 2026-08-01T08:59:47Z
---

# spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence

[[spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence/delta_dynamics.py|delta_dynamics.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence/delta_dynamics_run.log|delta_dynamics_run.log]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence/strip_upper_edge.py|strip_upper_edge.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence/strip_upper_edge_run.log|strip_upper_edge_run.log]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence/tc_reduction.json|tc_reduction.json]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence/tc_reduction.py|tc_reduction.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence/tc_reduction_control.json|tc_reduction_control.json]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence/tc_reduction_control_run.log|tc_reduction_control_run.log]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence/tc_reduction_run.log|tc_reduction_run.log]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence/tc_witness_check.py|tc_witness_check.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence/tc_witness_check_run.log|tc_witness_check_run.log]]: ...

***

Run order and expected terminal lines (from this directory; committed
logs and JSONs are provenance only and carry zero evidentiary weight —
re-run before trusting):

| driver | command | terminal line | exit |
|---|---|---|---|
| `tc_reduction.py` | `python3 tc_reduction.py` | `CONVERGE_TC_REDUCTION_OK` | 0 |
| planted control | `python3 tc_reduction.py --control band` | `CONVERGE_TC_REDUCTION_FAIL: ['the criterion never fires on a (TC)-false row']` | 1 |
| `tc_witness_check.py` | `python3 tc_witness_check.py` | `CONVERGE_TC_WITNESS_CHECK_OK` | 0 |
| `strip_upper_edge.py` | `python3 strip_upper_edge.py` | `CONVERGE_STRIP_EDGE_OK` | 0 |
| `delta_dynamics.py` | `python3 delta_dynamics.py` | `CONVERGE_DELTA_DYNAMICS_OK` | 0 |

The control drops the (BAND) filter the reduction's derivation consumes
— its exit-1 failure is the sweep's liveness certificate; the green
sweep's decisiveness counter (67 (TC)-false rows exposed, zero fired)
is printed in `tc_reduction_run.log` and recorded in
`tc_reduction.json`. The control run writes `tc_reduction_control.json`
beside itself and never clobbers the green JSON. The `CONVERGE_`
terminal-line prefixes record the authoring seat (the 133.3
`converge_*`/`resolve_*` engine-naming precedent).
