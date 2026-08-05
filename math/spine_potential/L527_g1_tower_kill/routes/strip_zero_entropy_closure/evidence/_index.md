---
name: spine_potential/L527_g1_tower_kill/routes/strip_zero_entropy_closure/evidence
desc: |
  Exact-integer drivers, stdlib only, exit 0 = green:
  strip_gap_probe.py checks the inhabited defect (the greedy strip
  word's endpoint band, minimal recoveries, decreasing anchor
  scores, positive clearances, finite DIV* floors, and the direct
  failure of the route inference S_N <= N/3);
  strip_complexity_quadratic.py checks THEOREM Q's finite shadow;
  wf_skeleton_probe.py and h1_derivation carry the W_F skeleton's
  probe and its candidate H1 proof.
tags: []
sources: []
created: 2026-07-31T02:39:47Z
updated: 2026-08-05T02:50:54Z
---

# spine_potential/L527_g1_tower_kill/routes/strip_zero_entropy_closure/evidence

[[spine_potential/L527_g1_tower_kill/routes/strip_zero_entropy_closure/_index|..]]

[[spine_potential/L527_g1_tower_kill/routes/strip_zero_entropy_closure/evidence/h1_derivation|h1_derivation]]: Tier-0 candidate proof that the W_F skeleton word satisfies H1 in the eventually-always TENDING form -- greedy recovery clearances Q_j grow linearly (positive slope exactly because lambda < 5/3), late recovery anchors are the pd anchors, and the minimum pd depth ceil(Q_j/5) tends to infinity -- plus the exact stage-end excess bound E(N_j) >= j-3. Discharges only the H1 and excess obligations, not DIV*, factor complexity, or integer realizability.

[[spine_potential/L527_g1_tower_kill/routes/strip_zero_entropy_closure/evidence/strip_complexity_quadratic.py|strip_complexity_quadratic.py]]: THEOREM Q's finite shadow on an independent third build of the
witness (cross-validated against strip_gap_probe.py at stage 36 and
a second independent build at stage 48, to stage 80, N = 471092):
every stage-j recovery length in {D_j - 1, D_j} exactly; the
per-stage d-choice window count <= 2w + 2 with an iid control
exceeding it; p(K) <= 20 K^2 at every swept K; the deep-region shape
count <= 2K + 2; the (Q3) envelope shadow bounded; and log2 F(K)
falling from K = 16 on — 8 checks, 0 failures.

[[spine_potential/L527_g1_tower_kill/routes/strip_zero_entropy_closure/evidence/strip_gap_probe.py|strip_gap_probe.py]]: The inhabited defect, exact to stage 36 (N = 43873): every recovery
endpoint in [1, 3/2) with minimal depth; anchor scores strictly
decreasing and next-anchor clearances positive with the stage-minimum
tail rising; finite DIV* floors H >= (j-1)/9 at every zero exit;
zero-entropy-shaped factor counts; and the direct failure of the
route inference S_N <= N/3 — 13 checks, 0 failures.

[[spine_potential/L527_g1_tower_kill/routes/strip_zero_entropy_closure/evidence/strip_gap_results.json|strip_gap_results.json]]: strip_gap_probe.py's stored results JSON, regenerated
byte-identically by `python3 strip_gap_probe.py strip_gap_results.json`;
a committed output, carrying zero evidentiary weight.

[[spine_potential/L527_g1_tower_kill/routes/strip_zero_entropy_closure/evidence/wf_skeleton_probe.py|wf_skeleton_probe.py]]: ...

***

Both drivers run from this directory with `python3 <name>.py`, stdlib only,
and exit 0 exactly when every check passes (each prints
`CHECKS=<n> FAILURES=0`). Every mathematical verdict is an exact integer
comparison, except `strip_complexity_quadratic.py`'s height-envelope shadow,
which is log-space floating point and labelled as such. Each driver accepts
an optional output path for its results JSON as its first argument and
writes no file without one.
