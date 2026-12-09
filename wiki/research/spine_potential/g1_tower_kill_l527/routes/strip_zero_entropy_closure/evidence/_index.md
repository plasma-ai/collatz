---
name: research/spine_potential/g1_tower_kill_l527/routes/strip_zero_entropy_closure/evidence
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
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/g1_tower_kill_l527/routes/strip_zero_entropy_closure/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/strip_zero_entropy_closure/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/strip_zero_entropy_closure/evidence/h1_derivation|h1_derivation]]: Tier-0 candidate proof that the W_F skeleton word satisfies H1 in the eventually-always TENDING form -- greedy recovery clearances Q_j grow linearly (positive slope exactly because lambda < 5/3), late recovery anchors are the pd anchors, and the minimum pd depth ceil(Q_j/5) tends to infinity -- plus the exact stage-end excess bound E(N_j) >= j-3. Discharges only the H1 and excess obligations, not DIV*, factor complexity, or integer realizability.

[[research/spine_potential/g1_tower_kill_l527/routes/strip_zero_entropy_closure/evidence/strip_complexity_quadratic.py|strip_complexity_quadratic.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/routes/strip_zero_entropy_closure/evidence/strip_gap_probe.py|strip_gap_probe.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/routes/strip_zero_entropy_closure/evidence/wf_skeleton_probe.py|wf_skeleton_probe.py]]: ...

***

Both drivers run from this directory with `python3 <name>.py`, stdlib only,
and exit 0 exactly when every check passes (each prints
`CHECKS=<n> FAILURES=0`). Every mathematical verdict is an exact integer
comparison, except `strip_complexity_quadratic.py`'s height-envelope shadow,
which is log-space floating point and labeled as such. Each driver accepts
an optional output path for its results JSON as its first argument and
writes no file without one.

The Python scripts in this folder are archived research probes with no
`main.py` or `# evidence: entry` declaration and are not run by
`collatz evidence`.
