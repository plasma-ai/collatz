---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/conductor_discrepancy_orbit/evidence
desc: |
  Evidence for the conductor-discrepancy orbit: the exact orbit
  factorization checks at every boundary, the state-interval ladder and
  its adversarial directive family, the compressed census reproduction,
  and the CRT divisor profile.
tags: []
sources: []
created: 2026-07-30T23:02:38Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/conductor_discrepancy_orbit/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/conductor_discrepancy_orbit/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/conductor_discrepancy_orbit/evidence/orbit_probe/_index|orbit_probe/]]: The orbit route's computations: derivation.md (the identity's proof,
the r >= 1 state-interval derivation, the recorded r = 0 kill, the
(7, 5) compression record); orbit_compression.py/json (factorization
checked at every boundary, normalized form on all 32,444 realized
triples, independent state DP); state_ladder plus the 4,096-row
adversarial directive family; divisor_profile (CRT of D_5: the
largest prime alone gives zero in-window triples); z_states.tsv.
Floats never decide.

***

One probe directory, `orbit_probe/`, carries the whole record: the
derivation note, the exact factorization and compression checks, the
state-interval ladder with its adversarial directive family, and the
CRT divisor profile. Exact integer arithmetic throughout; floats never
decide.
