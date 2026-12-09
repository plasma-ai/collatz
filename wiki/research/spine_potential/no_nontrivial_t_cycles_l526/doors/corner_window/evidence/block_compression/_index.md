---
name: research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/block_compression
desc: |
  The block_compression page's engines (stdlib, exact): Lemma A on
  1387 block configurations, the analog and sub-octave occupancy
  rows, the corner comb family with the max-gap ladder, the exact IFS
  covering check and N_occ bound with the depth-20 hardened rows, the
  P(n) prefix census through n = 32, the comb-family membership
  checks with planted control, and the full-modulus congruence
  identity on 252,568 words over four cells — the last checking the
  full_modulus_exponential_congruence lead.
tags: []
sources: []
created: 2026-07-31T00:38:52Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/block_compression

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/block_compression/block_compression.py|block_compression.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/block_compression/comb_membership.py|comb_membership.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/block_compression/corner_comb_family.py|corner_comb_family.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/block_compression/full_modulus_congruence.py|full_modulus_congruence.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/block_compression/ifs_depth20.py|ifs_depth20.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/block_compression/ifs_interval.py|ifs_interval.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/block_compression/prefix_entropy.py|prefix_entropy.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/block_compression/suboctave_fast.py|suboctave_fast.py]]: ...

***

Run commands and expected printed lines are on
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/block_compression|the
block_compression page]]. One declared delta from the scratch source
it was filed from: `prefix_entropy.py`'s range literal was widened
`range(4, 27, 2)` → `range(4, 33, 2)` at filing so the committed
engine reproduces every quoted row (n = 28/30/32 independently
re-derived before filing). Outputs are regenerate-on-demand and never
committed.

The Python scripts in this subdirectory are archived research probes with no
`main.py` or `# evidence: entry` declaration and are not run by
`collatz evidence`.
