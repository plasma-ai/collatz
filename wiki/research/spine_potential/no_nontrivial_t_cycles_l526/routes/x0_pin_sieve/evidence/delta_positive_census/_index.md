---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/evidence/delta_positive_census
desc: |
  The Delta > 0 non-adjacent area-3 census: preflight.py/json (exact
  cell-sign preflight over j in {5, 7, 9, 11}; j = 9, 11 above the
  cap, preflight only); census.cpp (exact modular enumeration at
  (5, 4) and (7, 5) with definition-first rebuild checks);
  postprocess.py (exact reconstruction of every survivor and equality
  test); semantic_reference.py (independent exhaustive reproduction);
  census.json (tallies); survivors_j5.tsv + survivor_structure.json.
  Floats never decide.
tags: []
sources: []
created: 2026-07-30T23:02:38Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/evidence/delta_positive_census

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/evidence/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/evidence/delta_positive_census/analyze_survivors.py|analyze_survivors.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/evidence/delta_positive_census/census.cpp|census.cpp]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/evidence/delta_positive_census/census.json|census.json]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/evidence/delta_positive_census/postprocess.py|postprocess.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/evidence/delta_positive_census/preflight.json|preflight.json]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/evidence/delta_positive_census/preflight.py|preflight.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/evidence/delta_positive_census/semantic_reference.py|semantic_reference.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/evidence/delta_positive_census/survivor_structure.json|survivor_structure.json]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/evidence/delta_positive_census/survivors_j5.tsv|survivors_j5.tsv]]: ...

***

`preflight.py` decides every candidate cell j in {5, 7, 9, 11} by
exact integer powers (all four have D_j > 0, gcd(D_r, D_j) = 1, and
|D_r| above the window; j = 9, 11 sit above the enumeration cap and
carry preflight only; `preflight.json`). `census.cpp` (one worker,
exact modular arithmetic) enumerates the full fixed-cut interior
pairwise-nonadjacent three-singleton stratum at (5, 4) and (7, 5) with
definition-first word rebuilds; `postprocess.py` reconstructs every
in-window survivor exactly and tests every equality (zero);
`semantic_reference.py` is an independent exhaustive implementation
reproducing all tallies, both pin minima, and the survivor-key
digests (`survivor_key_sha256`, the digest of the sorted computed
survivor keys). `census.json` carries the tallies (12,752 valid / 4,032
in-window at (5, 4); 7,295,302 valid / 0 in-window at (7, 5));
`survivors_j5.tsv` and `survivor_structure.json` carry the complete
control-cell survivor record (`analyze_survivors.py` regenerates the
structure). Floats never decide.

The Python scripts in this subdirectory are archived research probes with no
`main.py` or `# evidence: entry` declaration and are not run by
`collatz evidence`.
