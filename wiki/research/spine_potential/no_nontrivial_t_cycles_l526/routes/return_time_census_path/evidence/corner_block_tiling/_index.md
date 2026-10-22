---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/evidence/corner_block_tiling
desc: |
  The classwise-exact validation battery and block-uniform tiling for
  the census route's r2 instrument: census_port across five bands with
  zero mismatches, the SOUND (descent + budget) instrument at 111,623
  survivors per 2^25 corner block (subsumption of the fenced pathmerge
  and mod-9 cuts), the tiling certificate, and the exact tiled ledger
  (178,770,943,118,956 blocks, 25,243,534 fragments, sound remaining
  19,954,948,983,792,469,122, excluded fraction f >= 0.02746).
tags: []
sources: []
created: 2026-07-30T05:41:06Z
updated: 2026-10-19T01:45:17Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/evidence/corner_block_tiling

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/evidence/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/evidence/corner_block_tiling/census_port.py|census_port.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/evidence/corner_block_tiling/full_window_certificate.py|full_window_certificate.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/evidence/corner_block_tiling/main.py|main.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/evidence/corner_block_tiling/sound_dp.py|sound_dp.py]]: ...

***

`main.py` orchestrates the whole chain fresh (no committed artifact
consulted) and exits 0 iff every check passes (~2–4 minutes):
`census_port.py` (the five-band classwise-exact battery),
`sound_dp.py` (the sound instrument, pathmerge/mod-9 fenced off per
the map's r2 fence), `full_window_certificate.py` (the block-uniform
tiling), and the exact-integer tiled ledger re-derived in place. Run:

```sh
python3 wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/evidence/corner_block_tiling/main.py
```

Lineage: the shared-prefix recursion, pathmerge, and mod-9 mechanisms
are prior art. The recursion (Algorithm 2) and the pathmerge cut
(Lemmas 2.7-2.8) are V. Angeltveit's, arXiv:2602.10466; the mod-9 cut
is that paper's Lemma 2.6, which it calls a standard sieve, citing as
an example the 3^k sieve of
[[../library/barina_2025_improved_verification_limit/_index|Barina
(2025)]], Section 3.2
([[../library/angeltveit_2026_improved_collatz_check_algorithm/_index|Angeltveit's
card]]). The corner-budget predicate is
[[theory/g0_cycles/L619_corner_prefix_budget_exclusion/_index|L619]]'s.
Uniformity standing: candidate computer-assisted (the descent
envelope certifies constant decisions across the window; the
deeper-horizon endpoint sign-uniformity is the driver's own check,
not an independent certificate).
