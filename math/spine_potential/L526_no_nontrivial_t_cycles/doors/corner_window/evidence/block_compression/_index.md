---
name: spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/block_compression
desc: |
  The block_compression page's engines (stdlib, exact): Lemma A on
  1387 block configurations (block_compression.py), the analogue and
  sub-octave occupancy rows (suboctave_fast.py), the corner comb
  family with the max-gap ladder (corner_comb_family.py), the exact
  IFS covering check and N_occ bound (ifs_interval.py), the depth-20
  hardened rows (ifs_depth20.py), the P(n) prefix census through
  n = 32 (prefix_entropy.py), the comb-family membership theorem
  checks with planted control (comb_membership.py), and the
  full-modulus congruence identity on 252,568 words over four cells
  (full_modulus_congruence.py) — the last is the check of the
  full_modulus_exponential_congruence lead.
tags: []
sources: []
created: 2026-07-31T00:38:52Z
updated: 2026-07-31T00:38:52Z
---

# spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/block_compression

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/block_compression/block_compression.py|block_compression.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/block_compression/comb_membership.py|comb_membership.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/block_compression/corner_comb_family.py|corner_comb_family.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/block_compression/full_modulus_congruence.py|full_modulus_congruence.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/block_compression/ifs_depth20.py|ifs_depth20.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/block_compression/ifs_interval.py|ifs_interval.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/block_compression/prefix_entropy.py|prefix_entropy.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/block_compression/suboctave_fast.py|suboctave_fast.py]]: ...

***

Run commands and expected printed lines are on
[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/block_compression|the
block_compression page]]. One declared delta from the 2.11 CONVERGE
scratch source: `prefix_entropy.py`'s range literal was widened
`range(4, 27, 2)` → `range(4, 33, 2)` at filing so the committed
engine reproduces every quoted row (n = 28/30/32 independently
verified at 2.11 RESOLVE). Outputs are regenerate-on-demand and never
committed.
