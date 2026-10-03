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

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/verify/corner_rescope/README|README]]: Rerun instructions and leg inventory for the batch verification's harness preserved for the M21-X mixed-rung door.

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

On 2026-10-02 `leg5_author_battery.py` was converted to read the door's
mixed_rung programs from the tree by path (it copies the door folder to
scratch and replays them there); it exited 0 on that tree, and the
conversion is not a rerun of the verification. The running check is the
door's
`collatz/research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/evidence/main.py`,
which passes. `leg6_per_site_gate_attack.py` exhibits the missing exit gate
of the per-site checker as it stood on 2026-07-30 (the current checker gates
and exits 1 on the same mutation); it is declared historical and is not
rerun, so `run_all.py`, which starts both legs, no longer passes as a whole
on the current tree.
