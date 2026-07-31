---
name: g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free
desc: |
  The depth-free frame's certificate search and the frame-rule proof
  checkers. main.py wraps the three drivers in util/ and asserts
  their printed counts — the exact base table at j = 3,4,5,6
  (certified 0/8, 34/283, 10,738/15,424, 35,820/36,144, zero
  self-check failures), the j = 8 samples (600 uniform + 197
  structured, all certified, full congruence-rebuild self-check), and
  the j = 10..13 samples (120 each, all certified, cross-depth
  self-check); --quick runs the base table and the j = 8 sample
  (~5 min); the full run (~15-20 min) adds j = 10..13. Beside the
  wrapper, six standalone exact checkers certify the door's frame-rule
  pages (run each from this directory; see each page's runnable
  check): rule_certify_j8.py (j8_frame_rule), horizon_rule_prove.py
  (horizon_frame_rule), s1_size_lemma_check.py (s1_size_lemma),
  selector_reduction.py (selector_reduction, validated measurement),
  selector_certify.py (selector_theorem), depth_reach_check.py
  (depth_reach). The DE dossier adds nine more: de_b_certificate.py
  (the decided DE(b) certificate on 8 <= j <= 117 plus the generalised
  L328 obstruction data; prints JSON to stdout and ignores --output —
  capture stdout as the artifact), s2_exact_check.py
  (delta_adjacent_window's self-contained (S2) leg),
  delta_bound_check.py (delta_adjacent_window),
  h4_level_free_check.py (h4_level_free), adjacent_selector_check.py,
  two_step_selector_check.py and fixed_horizon_selector_check.py
  (fixed_horizon_selector), renewal_reach.py (renewal_reach; stdout),
  residue_shape.py (the residue-shape measurement; stdout). The 2.10
  demand-set wave adds five more: demand_set_check.py (the
  three-clause certificate incl. conductor coprimality at all 110
  levels; writes demand_set_output.json; run with a scratch output
  path) with independent_audit.py (second implementation over the
  same payload), hr_geometric_gap.py (the ladder-free HR reduction,
  exact-Perron threshold sweep, two-regime ceilings; controls
  n1_ratio_too_big/n2_threshold_half/n3_linear_reach),
  norm_bound_check.py (the norm-bound theorem legs; controls
  cert_break/k_proxy), cp_witness_periods.py (clause CP's
  witness-period condition; control fake_period), cond3_scope.py (the
  Cond_3 iff a_j <= 2 scope theorem; control assume_all_levels).
  Every planted control must exit nonzero (list in the footer).
tags: []
sources: []
created: 2026-07-30T02:25:00Z
updated: 2026-07-30T21:15:53Z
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

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/output/_index|output/]]: Regenerable transcripts of the depth-free frame run and the
frame-rule checkers (machine reports and per-leg logs). Committed
outputs carry zero evidentiary weight — re-run depth_free/main.py
and the standalone checkers to regenerate; these exist for
diff-inspection only.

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
