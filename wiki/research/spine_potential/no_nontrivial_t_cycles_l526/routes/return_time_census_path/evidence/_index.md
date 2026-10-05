---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/evidence
desc: |
  Evidence for the return-time census route: the classwise-exact
  battery and block-uniform tiling of the r2 instrument
  (corner_block_tiling), the two-sided rigorous cost bracket
  (census_price_bracket), and the validated toy transcription of the
  shared-prefix class recursion (the r2 plank's design datum).
tags: []
sources: []
created: 2026-07-30T00:26:53Z
updated: 2026-09-07T06:00:46Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/evidence/allodd_deep_sweep/_index|allodd_deep_sweep/]]: The deep all-odd sweep: every corner-window integer with
v_2(n+1) >= 44 descends below itself, so no all-odd bar class of
depth h >= 44 holds a corner-cell cycle minimum (340,978,513
integers, zero survivors). Two independent implementations — Python
big-int with the jump identity, C odd-Syracuse without it — agree
exhaustively; the reduction is a candidate proof, the exhaustion
computational evidence.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/evidence/census_price_bracket/_index|census_price_bracket/]]: The two-sided rigorous cost bracket for the census computation: the
ceiling 2^64.44 (s = 3.5, optimum h = 70; 2^65.14 at the measured
s = 6 rate) by exact word-DP with the self-anchoring
ballot(25) = 573,162 assert, and the floor 2^56.15 / 2^56.93
(attained at h = 72) from the exact safe budget cap with 60-digit
head. Both ends exact computations, no growth fit.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/evidence/corner_block_tiling/_index|corner_block_tiling/]]: The classwise-exact validation battery and block-uniform tiling for
the census route's r2 instrument: census_port across five bands with
zero mismatches, the SOUND (descent + budget) instrument at 111,623
survivors per 2^25 corner block (subsumption of the fenced pathmerge
and mod-9 cuts), the tiling certificate, and the exact tiled ledger
(178,770,943,118,956 blocks, 25,243,534 fragments, sound remaining
19,954,948,983,792,469,122, excluded fraction f >= 0.02746).

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/evidence/pathmerge_miniport/_index|pathmerge_miniport/]]: Exact classwise port of the path-merging sieve (Angeltveit
arXiv:2602.10466, Lemmas 2.7-2.8) onto the validated shared-prefix
mini-port: the merge predicate propagates over whole low-bit classes
by the affine identity T^k(n_0 + 2^k a) = m + 3^f a with
2*3^(f-1) <= 2^k, validated against direct T-iteration with the same
path-joining predicate on all 5,505,024 inputs n == 3 (mod 4) below
2^20/2^22/2^24 -- zero bitvector mismatches; visited DP nodes fall
16.8-18.8% versus descent-only recursion.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/evidence/shared_prefix_miniport/_index|shared_prefix_miniport/]]: Toy descent-only transcription of the published shared-prefix class
recursion, validated exactly against direct T-iteration on all
5,505,024 inputs n == 3 (mod 4) below 2^20/2^22/2^24 -- zero
mismatches; DP-state rate falls 0.2421 -> 0.1753 states/input;
linear-depth memory. Design datum for the 2^30 sub-band port.

***

The census route's machine floor, one subdirectory per instrument: the
r2 validation battery and tiling, the two-sided cost bracket, the
deep all-odd sweep, and the two shared-prefix mini-ports (descent-only
and path-merging) that serve as design data for the sub-band port.
Reductions are candidate proofs; the exhaustions are computational
evidence.
