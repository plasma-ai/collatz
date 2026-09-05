---
name: research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/depth_free/util
desc: |
  The depth-free frame's three instruments of record, invoked by
  depth_free/main.py: combined_frame.py (the exact base table at
  j <= 6, depth x shift search), horizon_scan.py (the structured
  S_1 sweep at j = 8), random_sample_scan.py (the deterministic
  LCG samples at j = 8 and j = 10..13). Stamps scrubbed to
  timeless form; run through the wrapper, not directly.
tags: []
sources: []
created: 2026-07-30T02:24:28Z
updated: 2026-09-05T00:54:50Z
---

# research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/depth_free/util

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/depth_free/_index|..]]

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/depth_free/util/combined_frame.py|combined_frame.py]]: ...

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/depth_free/util/horizon_scan.py|horizon_scan.py]]: ...

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/depth_free/util/random_sample_scan.py|random_sample_scan.py]]: ...

***

The depth-free frame's three instruments of record: combined_frame.py
builds the exact base table at j <= 6 by depth x shift search,
horizon_scan.py runs the structured S_1 sweep at j = 8, and
random_sample_scan.py draws the deterministic LCG samples at j = 8 and
j = 10..13. All three are invoked through depth_free/main.py, which
asserts their printed counts — run the wrapper, not these directly.
