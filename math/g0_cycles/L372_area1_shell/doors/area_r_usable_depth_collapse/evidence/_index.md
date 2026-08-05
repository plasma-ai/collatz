---
name: g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence
desc: |
  Exact-integer checks for the area-r usable-depth-collapse door.
  main.py runs the balanced-word fact, Cond_r at r = 2..5, the
  exhaustive r = 3 cover at j = 7, the r = 3
  certificate/witness/collapse/unit-chain checks at j = 7 and 9, and
  the exhaustive r = 3 hit search at j = 4,5,6. r3_direct_j7.py is
  the definition-first exhaustive rho-divisibility scan of all
  37,458,880 three-defect configurations at j = 7 (no cover, no
  certificate). r4_wall_test.py is the falsification attempt at
  r = 4,5. depth_free/ is the depth-free frame's certificate search:
  the exact base table at j <= 6 and the deterministic horizon
  samples at j = 8 and j = 10..13.
tags: []
sources: []
created: 2026-07-29T21:50:00Z
updated: 2026-08-05T01:37:13Z
---

# g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/_index|..]]

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/_index|depth_free/]]: The depth-free frame's certificate search and the frame-rule proof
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

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/main.py|main.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/mixed_rung/_index|mixed_rung/]]: Exact-integer evidence for Theorem M21-X (the mixed 2+1 rung).
census.py: CF-certified ladder, both census conventions through
j = 13, divisibility by integer arithmetic, wrap-transport and
witness predicates, per-level H/T envelopes, four planted controls.
per_site_certificate.py: the per-site frame classification and exact
integer size bound with mod-2/mod-3 witness at all 146,008
letter-valid sites. independent_audit.py: direct perturbed-word
rebuild at j <= 8 sharing no code with census.py; records the
letter-invalid (3,N,3) refutation of the rejected formal
strengthening. kill_tests.py: bar item 7's five mechanical kill
tests against the recorded artifacts. All stdlib, deterministic,
exit 0 iff all checks pass.

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/r3_direct_j7.py|r3_direct_j7.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/r4_wall_test.py|r4_wall_test.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/verify/_index|verify/]]: ...

***

Run: `python3 main.py` (~2 min), `python3 r3_direct_j7.py` (~10 min),
`python3 r4_wall_test.py` (~5 min), and
`python3 depth_free/main.py --quick` (~5 min). Exit 0 on each is the
pass condition; committed transcripts carry zero evidentiary weight.
