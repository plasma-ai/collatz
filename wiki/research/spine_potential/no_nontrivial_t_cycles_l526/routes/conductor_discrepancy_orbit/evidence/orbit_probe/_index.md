---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/conductor_discrepancy_orbit/evidence/orbit_probe
desc: |
  The orbit route's computations: derivation.md (the identity's proof,
  the r >= 1 state-interval derivation, the recorded r = 0 kill, the
  (7, 5) compression record); orbit_compression.py/json (factorization
  checked at every boundary, normalized form on all 32,444 realized
  triples, independent state DP); state_ladder plus the 4,096-row
  adversarial directive family; divisor_profile (CRT of D_5: the
  largest prime alone gives zero in-window triples); z_states.tsv.
  Floats never decide.
tags: []
sources: []
created: 2026-07-30T23:02:38Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/conductor_discrepancy_orbit/evidence/orbit_probe

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/conductor_discrepancy_orbit/evidence/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/conductor_discrepancy_orbit/evidence/orbit_probe/derivation|derivation]]: The orbit route's derivation record: the exact factorization
identity with its two-line lattice proof, the normalized quotient
form, the r >= 1 state-interval law with the balanced-word
derivation and the recorded r = 0 kill, the (7, 5) compression and
CRT divisor profile, and the honest bridge obligation.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/conductor_discrepancy_orbit/evidence/orbit_probe/divisor_profile.py|divisor_profile.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/conductor_discrepancy_orbit/evidence/orbit_probe/divisor_profile.tsv|divisor_profile.tsv]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/conductor_discrepancy_orbit/evidence/orbit_probe/orbit_compression.json|orbit_compression.json]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/conductor_discrepancy_orbit/evidence/orbit_probe/orbit_compression.py|orbit_compression.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/conductor_discrepancy_orbit/evidence/orbit_probe/state_identity_adversarial.json|state_identity_adversarial.json]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/conductor_discrepancy_orbit/evidence/orbit_probe/state_identity_adversarial.py|state_identity_adversarial.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/conductor_discrepancy_orbit/evidence/orbit_probe/state_ladder.py|state_ladder.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/conductor_discrepancy_orbit/evidence/orbit_probe/state_ladder.tsv|state_ladder.tsv]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/conductor_discrepancy_orbit/evidence/orbit_probe/z_states.tsv|z_states.tsv]]: ...

***

`derivation.md` carries the identity's proof, the r >= 1
state-interval derivation (with the r = 0 endpoint recorded as false),
and the (7, 5) compression record. `orbit_compression.py` verifies the
factorization at every one of the 305 interior boundaries and the
normalized quotient form on all 32,444 realized signed-state triples
(zero mismatches), and reproduces the census multiplicities by an
independent left-to-right nonadjacency state DP; receipts in
`orbit_compression.json`. `state_ladder.py` checks the interval law at
every available cell 3 <= j <= 12 (`state_ladder.tsv`);
`state_identity_adversarial.py` runs the 4,096-check directive family
(no counterexample; `state_identity_adversarial.json`).
`divisor_profile.py` reduces the compressed pins through every divisor
of D_5 = 19 * 29 * 17021 * 44835377399 above the window: the largest
prime alone gives zero in-window state triples
(`divisor_profile.tsv`). `z_states.tsv` lists the 57 letter-valid
signed states. Exact integer arithmetic throughout; floats never
decide.

The Python scripts in this subdirectory are archived research probes with no
`main.py` or `# evidence: entry` declaration and are not run by
`collatz evidence`.
