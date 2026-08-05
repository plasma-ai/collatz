---
name: spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/evidence/pathmerge_miniport
desc: |
  Exact classwise port of the path-merging sieve (Angeltveit
  arXiv:2602.10466, Lemmas 2.7-2.8) onto the validated shared-prefix
  mini-port: the merge predicate propagates over whole low-bit classes
  by the affine identity T^k(n_0 + 2^k a) = m + 3^f a with
  2*3^(f-1) <= 2^k, validated against direct T-iteration with the same
  path-joining predicate on all 5,505,024 inputs n == 3 (mod 4) below
  2^20/2^22/2^24 -- zero bitvector mismatches; visited DP nodes fall
  16.8-18.8% versus descent-only recursion.
tags: []
sources: []
created: 2026-07-30T03:25:00Z
updated: 2026-08-05T02:50:54Z
---

# spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/evidence/pathmerge_miniport

[[spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/evidence/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/evidence/pathmerge_miniport/DESIGN_NOTE|DESIGN_NOTE]]: Tier-0 implementation note for the pathmerge mini-port: why
Angeltveit's path-merging prune lifts exactly from a class
representative to its whole low-bit class — the affine class form
T^k(n_0 + 2^k a) = m + 3^f a with the asserted margin
2*3^(f-1) <= 2^k keeps the merge residue and the below-start
comparison uniform over the class — and how the independent direct
engine's bitvector agreement serves as the implementation
cross-check.

[[spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/evidence/pathmerge_miniport/pathmerge.py|pathmerge.py]]: The merged DP, the unmerged descent-only baseline, and the direct T-iteration validator; exact integers only.

[[spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/evidence/pathmerge_miniport/result.json|result.json]]: Machine-readable rows per band N = 20/22/24: node/branch/prune counts, survivor bitvector agreement, timings.

[[spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/evidence/pathmerge_miniport/run.stdout|run.stdout]]: Captured exact-run output of pathmerge.py.

[[spine_potential/L526_no_nontrivial_t_cycles/routes/return_time_census_path/evidence/pathmerge_miniport/scaling.csv|scaling.csv]]: State-rate and speedup scaling across the three bands.

***

Port engineering datum beside `evidence/shared_prefix_miniport/`,
validating the classwise-exact propagation of the path-merging sieve.
FENCE CONTEXT (the route index's r2 fence, binding): path-merging and
mod-9 smaller-predecessor cuts are UNSOUND as cycle-minimum exclusions
in this map's census — their licence is strong induction on starts, a
convergence census's — so this datum is consumable for
convergence-census work only, never as a sieve owed to this map's
kill. Path-merging here is the paper's named sieve, not
DP-state memoization: a residue class at state `(n_0, m, k, f)` with
`m = T^k(n_0)` is pruned when `m == 2 (mod 3)` and `(2m - 1)/3 < n_0`.
The port grounds the prune's classwise exactness in the affine identity
`T^k(n_0 + 2^k a) = m + 3^f a` together with `2*3^(f-1) <= 2^k`: every
lift of the class has the same merge residue and its predecessor
`(2(m + 3^f a) - 1)/3 = r_0 + 2*3^(f-1) a < n_0 + 2^k a`, so the
smaller predecessor persists across the entire pruned class. Direct
T-iteration applying the same path-joining predicate at every prefix
produced ZERO survivor-bitvector mismatches at N = 20, 22, 24
(5,505,024 total inputs). Against the descent-only recursion the merge
cuts visited nodes by 18.755% / 16.787% / 17.948% and the state rate at
N = 24 from 0.175332 to 0.143862 states per input. The adjacent named
sieves of the same paper (odd-even-even, mod-9) sit under the same
fence for this map; the corner-budget layer is this route's own sound
instrument (L619) and needs no port.
