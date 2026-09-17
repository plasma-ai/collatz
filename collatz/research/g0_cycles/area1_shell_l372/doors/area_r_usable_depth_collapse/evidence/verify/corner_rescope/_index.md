---
name: research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/verify/corner_rescope
desc: Independent verification harness for Theorem M21-X (the mixed 2+1 rung) -- six verifier-owned legs in exact integer/rational arithmetic (direct necklace reproduction, coalescence, wrap transport, frame arithmetic, the author battery, the per-site gate attack), run by run_all.py, which requires every real leg to pass and every planted control to flip.
tags: []
sources: []
created: 2026-08-05T01:37:13Z
updated: 2026-09-17T09:33:17Z
---

# research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/verify/corner_rescope

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/verify/_index|..]]

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/verify/corner_rescope/README|README]]: Rerun instructions and leg inventory for the pooled verification's harness preserved for the M21-X mixed-rung door.

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/verify/corner_rescope/leg1_direct_necklace.py|leg1_direct_necklace.py]]: ...

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/verify/corner_rescope/leg2_coalescence.py|leg2_coalescence.py]]: ...

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/verify/corner_rescope/leg3_wrap_transport.py|leg3_wrap_transport.py]]: ...

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/verify/corner_rescope/leg4_frame_arithmetic.py|leg4_frame_arithmetic.py]]: ...

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/verify/corner_rescope/leg5_author_battery.py|leg5_author_battery.py]]: ...

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/verify/corner_rescope/leg6_per_site_gate_attack.py|leg6_per_site_gate_attack.py]]: ...

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/verify/corner_rescope/run_all.py|run_all.py]]: ...

***

The independent six-leg harness preserved for the M21-X mixed-rung
dossier. Legs 1-4 reproduce the finite content without importing the
dossier's code (no lifted (r,V,B) coordinates, no T/H frames); leg 5
replays the author battery; leg 6 attacks the per-site gate. run_all.py
executes every real leg (must print REAL LEG PASS and exit 0) and every
planted control (must flip to nonzero exit).
