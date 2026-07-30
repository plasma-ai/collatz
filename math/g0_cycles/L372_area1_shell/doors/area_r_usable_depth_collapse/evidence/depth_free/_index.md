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
  (depth_reach).
tags: []
sources: []
created: 2026-07-30T02:25:00Z
updated: 2026-07-30T09:16:32Z
---

# g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/_index|..]]

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/depth_reach_check.py|depth_reach_check.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/horizon_rule_prove.py|horizon_rule_prove.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/main.py|main.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/output/_index|output/]]: Regenerable transcripts of the depth-free frame run and the
frame-rule checkers (machine reports and per-leg logs). Committed
outputs carry zero evidentiary weight — re-run depth_free/main.py
and the standalone checkers to regenerate; these exist for
diff-inspection only.

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/rule_certify_j8.py|rule_certify_j8.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/s1_size_lemma_check.py|s1_size_lemma_check.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/selector_certify.py|selector_certify.py]]: ...

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/evidence/depth_free/selector_reduction.py|selector_reduction.py]]: ...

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
