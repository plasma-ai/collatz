---
name: research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence
desc: |
  Exact-integer checks for the area-r usable-depth-collapse door.
  main.py: Cond_r at r = 2..5, the r = 3 cover at j = 7, the
  certificate/witness/collapse/unit-chain checks at j = 7 and 9, the
  hit search at j = 4,5,6. r3_direct_j7.py: exhaustive rho-divisibility
  scan of the 37,458,880 three-defect configurations at j = 7.
  r4_wall_test.py: falsification attempt at r = 4,5. depth_free/: the
  depth-free frame's certificate search — exact base table at j <= 6,
  horizon samples at j = 8 and 10..13.
tags: []
sources: []
created: 2026-07-29T21:50:00Z
updated: 2026-12-09T06:13:26Z
---

# research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/_index|..]]

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/depth_free/_index|depth_free/]]: The depth-free frame's certificate search and the frame-rule proof
checkers. main.py wraps the three drivers in util/ and asserts their
printed counts — the exact base table at j = 3,4,5,6, the j = 8
samples, the j = 10..13 samples; --quick runs the base table and
j = 8, the full run adds j = 10..13. Beside the wrapper, twenty
standalone exact checkers certify the door's
frame-rule, DE-dossier and demand-set pages (each page names its
checker); every planted control must exit nonzero.

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/main.py|main.py]]: ...

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/mixed_rung/_index|mixed_rung/]]: Exact-integer evidence for Theorem M21-X (the mixed 2+1 rung).
census.py: CF-certified ladder, both census conventions through
j = 13, exact divisibility, four planted controls.
per_site_certificate.py: per-site frame classification and exact
size bound at all 146,008 letter-valid sites. independent_audit.py:
perturbed-word rebuild at j <= 8 sharing no code with census.py.
kill_tests.py: bar item 7's five mechanical kill tests. All stdlib,
deterministic, exit 0 iff all checks pass.

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/r3_direct_j7.py|r3_direct_j7.py]]: ...

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/r4_wall_test.py|r4_wall_test.py]]: ...

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/verify/_index|verify/]]: Non-author verification record for the door's M21-X mixed-rung dossier -- the corner_rescope harness (six verifier-owned legs plus planted controls under run_all.py) and the batch re-verification report carrying the door's verdict.

***

Run: `uv run --no-sync python wiki/research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/main.py` (~2 min), `python3 r3_direct_j7.py` (~10 min),
`python3 r4_wall_test.py` (~5 min), and
`python3 depth_free/main.py --quick` (~5 min). Exit 0 on each is the
pass condition; committed transcripts carry zero evidentiary weight.
