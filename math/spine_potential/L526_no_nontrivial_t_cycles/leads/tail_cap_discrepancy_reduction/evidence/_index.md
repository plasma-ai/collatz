---
name: spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence
desc: |
  Exact drivers for the (TC) reduction and its adjudication -- standard
  library only, exact int/Fraction arithmetic throughout, deterministic;
  each writes only the JSON beside itself; drivers locate the repo root
  by walking up from their own path, so all run from this directory.
  Reduction drivers: tc_reduction.py (split identity on 15,302 word/split
  pairs; the f >= 2 rational sign computation; the falsification sweep;
  planted control `--control band` exits 1); tc_witness_check.py (both
  filed (TC) countermodels against the band hypothesis);
  strip_upper_edge.py (band-forced upper edge, 2,943 rows);
  delta_dynamics.py (the exact 2^{delta_n} identity on 502 rows).
  Adjudication drivers: block_law_dichotomy.py (the branch-(b) families,
  39/39); excursion_bridge.py (the strict bridge, the non-converse row,
  the finite-threshold correction, 45/45); band_strip_count.py (the
  block-carry identity on 2,805 words, the 2301/500 budget, the <= 16
  strip-count bound, the corner application, 23/23);
  corner_tc_countermodel.py (the W* word at the actual corner: totals,
  full carry band, upper edge, breach pattern, 35/35);
  resolve_check.py (independent re-derivation: orbit-realized S(w)
  convention, element-pin equivalence both directions on 87 splits,
  W* window-admissibility brackets, L619 budget-test pass, 51/51).
  Every clean driver exits 0 with a printed PASS line; every planted
  control exits 1.
tags: []
sources: []
created: 2026-08-01T09:05:00Z
updated: 2026-08-01T11:45:00Z
---

# spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence

[[spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence/band_strip_count.json|band_strip_count.json]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence/band_strip_count.py|band_strip_count.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence/block_law_control.json|block_law_control.json]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence/block_law_dichotomy.py|block_law_dichotomy.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence/block_law_results.json|block_law_results.json]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence/corner_tc_countermodel.json|corner_tc_countermodel.json]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence/corner_tc_countermodel.py|corner_tc_countermodel.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence/delta_dynamics.py|delta_dynamics.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence/delta_dynamics_run.log|delta_dynamics_run.log]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence/excursion_bridge.py|excursion_bridge.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence/excursion_bridge_control.json|excursion_bridge_control.json]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence/excursion_bridge_results.json|excursion_bridge_results.json]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence/resolve_check.json|resolve_check.json]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence/resolve_check.py|resolve_check.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/tail_cap_discrepancy_reduction/evidence/resolve_check_control.json|resolve_check_control.json]]: ...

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
| `block_law_dichotomy.py` | `python3 block_law_dichotomy.py --output block_law_results.json` | `RESULT: PASS (39/39 checks)` | 0 |
| planted control | `python3 block_law_dichotomy.py --control cap --output block_law_control.json` | `RESULT: FAIL (34/38 checks)` | 1 |
| `excursion_bridge.py` | `python3 excursion_bridge.py --output excursion_bridge_results.json` | `RESULT: PASS (45/45 checks)` | 0 |
| planted control | `python3 excursion_bridge.py --control sign --output excursion_bridge_control.json` | `RESULT: FAIL (42/45 checks)` | 1 |
| `band_strip_count.py` | `python3 band_strip_count.py --output band_strip_count.json` | `RESULT: PASS (23/23 checks)` | 0 |
| planted control | `python3 band_strip_count.py --control shift --output /tmp/bs_control.json` | `RESULT: FAIL (21/23 checks)` | 1 |
| `corner_tc_countermodel.py` | `python3 corner_tc_countermodel.py --output corner_tc_countermodel.json` | `RESULT: PASS (35/35 checks)` | 0 |
| planted control | `python3 corner_tc_countermodel.py --control order --output /tmp/ctc_control.json` | `RESULT: FAIL (32/34 checks)` | 1 |
| `resolve_check.py` | `python3 resolve_check.py --output resolve_check.json` | `RESULT: PASS (51/51 checks)` | 0 |
| planted control | `python3 resolve_check.py --control sign --output resolve_check_control.json` | `RESULT: FAIL (50/51 checks)` | 1 |

Control bite, by design: the block `--control cap` (767/500 → 766/500)
fails exactly the four band rows; the excursion `--control sign`
(+S → −S) fails exactly the affine-identity rows (the sign-site);
the band-strip `--control shift` (identity index `δ_{ν−1}` → `δ_ν`)
fails all 2,805 identity rows; the corner `--control order` (swaps the
`G` and `R` phases of `W*`) fails exactly the carry-band and
terminal-breach rows — the phase order is load-bearing; the resolve
`--control sign` (flips the tail law) fails exactly the tail-law row.
The `CONVERGE_` terminal-line prefixes on the first-filing drivers
record their authoring seat (the 133.3 engine-naming precedent); the
adjudication drivers print `RESULT:` lines and record their JSON
`--output` beside themselves.
