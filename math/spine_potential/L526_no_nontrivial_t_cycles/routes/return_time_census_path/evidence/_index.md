---
name: spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/evidence
desc: |
  Evidence for the return-time census route: the validated toy
  transcription of the shared-prefix class recursion (the r2 plank's
  design datum).
tags: []
sources: []
created: 2026-07-30T00:26:53Z
updated: 2026-07-30T03:12:41Z
---

# spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/evidence

[[spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/evidence/pathmerge_miniport/_index|pathmerge_miniport/]]: Exact classwise port of the path-merging sieve (Angeltveit
arXiv:2602.10466, Lemmas 2.7-2.8) onto the validated shared-prefix
mini-port: the merge predicate propagates over whole low-bit classes
by the affine identity T^k(n_0 + 2^k a) = m + 3^f a with
2*3^(f-1) <= 2^k, validated against direct T-iteration with the same
path-joining predicate on all 5,505,024 inputs n == 3 (mod 4) below
2^20/2^22/2^24 -- zero bitvector mismatches; visited DP nodes fall
16.8-18.8% versus descent-only recursion.

[[spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/evidence/shared_prefix_miniport/_index|shared_prefix_miniport/]]: Toy descent-only transcription of the published shared-prefix class
recursion, validated exactly against direct T-iteration on all
5,505,024 inputs n == 3 (mod 4) below 2^20/2^22/2^24 -- zero
mismatches; DP-state rate falls 0.2421 -> 0.1753 states/input;
linear-depth memory. Design datum for the 2^30 sub-band port.

***
