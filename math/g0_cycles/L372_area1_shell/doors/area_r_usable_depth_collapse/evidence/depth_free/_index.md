---
name: g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free
desc: |
  The depth-free frame's certificate search and the frame-rule proof
  checkers. main.py wraps the three drivers in util/ and asserts their
  printed counts — the exact base table at j = 3,4,5,6, the j = 8
  samples, the j = 10..13 samples; --quick runs the base table and
  j = 8, the full run adds j = 10..13. Beside the wrapper, twenty
  standalone exact checkers certify the door's
  frame-rule, DE-dossier and demand-set pages (each page names its
  checker); every planted control must exit nonzero.
tags: []
sources: []
created: 2026-07-30T02:25:00Z
updated: 2026-08-05T00:54:49Z
---

# g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/_index|..]]

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/adjacent_selector_check.py|adjacent_selector_check.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/cond3_scope.py|cond3_scope.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/cond3_scope_output.json|cond3_scope_output.json]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/cond3_scope_run.log|cond3_scope_run.log]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/cp_witness_output.json|cp_witness_output.json]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/cp_witness_periods.py|cp_witness_periods.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/cp_witness_run.log|cp_witness_run.log]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/de_b_certificate.py|de_b_certificate.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/delta_bound_check.py|delta_bound_check.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/demand_set_check.py|demand_set_check.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/demand_set_output.json|demand_set_output.json]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/depth_reach_check.py|depth_reach_check.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/fixed_horizon_selector_check.py|fixed_horizon_selector_check.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/h4_level_free_check.py|h4_level_free_check.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/horizon_rule_prove.py|horizon_rule_prove.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/hr_geometric_gap.py|hr_geometric_gap.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/hr_geometric_gap_output.json|hr_geometric_gap_output.json]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/hr_geometric_gap_run.log|hr_geometric_gap_run.log]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/independent_audit.py|independent_audit.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/main.py|main.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/norm_bound_check.py|norm_bound_check.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/norm_bound_output.json|norm_bound_output.json]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/norm_bound_run.log|norm_bound_run.log]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/renewal_reach.py|renewal_reach.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/residue_shape.py|residue_shape.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/rule_certify_j8.py|rule_certify_j8.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/s1_size_lemma_check.py|s1_size_lemma_check.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/s2_exact_check.py|s2_exact_check.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/selector_certify.py|selector_certify.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/selector_reduction.py|selector_reduction.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/two_step_selector_check.py|two_step_selector_check.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/util/_index|util/]]: The depth-free frame's three instruments of record, invoked by
depth_free/main.py: combined_frame.py (the exact base table at
j <= 6, depth x shift search), horizon_scan.py (the structured
S_1 sweep at j = 8), random_sample_scan.py (the deterministic
LCG samples at j = 8 and j = 10..13). Stamps scrubbed to
timeless form; run through the wrapper, not directly.

***

Run: `python3 main.py --quick` (base table + j = 8, ~5 min) or
`python3 main.py` (full, ~15-20 min; the j = 10..13 samples dominate).
Exit 0 iff every check passes; output under `output/`. The drivers in
`util/` are the instruments of record for the depth-free frame; the
samplers are deterministic (fixed LCG seeds), so reproduction is
exact, not statistical. The horizon rows are computational evidence
at a sample, never a theorem — the bar's rule obligation is the
door's pose docket item 1.

The DE-dossier checkers (run each from the door directory; see each
page's runnable check). `de_b_certificate.py` prints JSON to stdout
and ignores `--output` — capture stdout as the artifact
(`output/de_b_certificate_output.json`); read
`levels_with_NONE == []`, `levels_with_undecided_brackets == []`,
`uncovered_levels_all_certified == true`; the full run takes a few
minutes. `renewal_reach.py` and `residue_shape.py` also print JSON to
stdout (captures under `output/`); `renewal_reach.py` exits 0 iff its
soundness checks pass (Theorem R must never certify a level the exact
(W)/(G) predicates refuse). Planted controls, each of which must exit
nonzero: wrong_gamma and j0_minus_one (`delta_bound_check.py`);
upper_too_strong (offset 3/100 → 1) and lower_too_strong (offset
103/100 → 2/5) (`s2_exact_check.py`, both exit 1); wrong sign,
exception-as-uniform, and admitting the letter-invalid low-tie rows
(`h4_level_free_check.py`); j0_minus_one and wrong_gcd_digit
(`adjacent_selector_check.py`); j0_minus_one and bad_tail
(`two_step_selector_check.py`); wrong_series and undercut_k
(`fixed_horizon_selector_check.py`). Recorded outputs and transcripts
live under `output/`; committed outputs carry zero evidentiary
weight — re-run to regenerate.
