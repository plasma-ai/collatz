---
name: spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/evidence/shared_prefix_miniport
desc: |
  Toy descent-only transcription of the published shared-prefix class
  recursion, validated exactly against direct T-iteration on all
  5,505,024 inputs n == 3 (mod 4) below 2^20/2^22/2^24 -- zero
  mismatches; DP-state rate falls 0.2421 -> 0.1753 states/input;
  linear-depth memory. Design datum for the 2^30 sub-band port.
tags: []
sources: []
created: 2026-07-30T00:26:53Z
updated: 2026-07-30T00:27:33Z
---

# spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/evidence/shared_prefix_miniport

[[spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/evidence/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/evidence/shared_prefix_miniport/miniport.py|miniport.py]]: The toy shared-prefix class DP and the full direct-iteration validator; exact integers for all verdicts.

[[spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/evidence/shared_prefix_miniport/result.json|result.json]]: Machine-readable totals: 5,505,024 inputs validated, zero mismatches, per-band state/prune/survivor counts.

[[spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/evidence/shared_prefix_miniport/run.stdout|run.stdout]]: Captured run output of miniport.py.

[[spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/evidence/shared_prefix_miniport/scaling.csv|scaling.csv]]: Per-band scaling table: DP states, weighted prunes, survivors, direct steps, wall time, DFS memory high-water.

***

`miniport.py` transcribes the shared-prefix branch table (Angeltveit,
arXiv:2602.10466, Algorithm 2) for the shortcut map, prunes a class at
first descent below its base, and validates EVERY input against direct
T-iteration -- no sampling. `scaling.csv` records DP states, weighted
prunes, survivors, direct steps, wall time, and DFS memory high-water
per band. The port still owes the production path-merging,
odd-even-even, mod-9, and corner-budget sieves; nothing here touches
the corner window itself.
