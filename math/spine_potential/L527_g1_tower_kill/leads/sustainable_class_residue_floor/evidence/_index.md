---
name: spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence
desc: |
  The lead's machine faces: residue_floor.py enumerates min I_0(j, j-t)
  exactly by cylinder residues (validated against a direct carry
  recurrence through j = 12); check_proved_floor.py checks every
  enumerated minimum against the candidate proof's rational certificate;
  relaxation_probe.py verifies the flat size-relaxed witness rows in
  exact Fraction arithmetic with the d-1 boundary mutation firing;
  candidate_b_probe.py verifies the defined-c e.p. prefix floor and
  refutes the order-only column; census_audit.py and census_source.py
  verify the ACCEPT census (bijection, three semantics, direct-vs-tree
  agreement, gauge and ledger mutations); floor_scan.py is the ordered
  minima scanner behind the growth signal. main.py runs the bounded legs
  and exits 0 iff every decisive check is green.
tags: []
sources: []
created: 2026-07-30T08:21:36Z
updated: 2026-07-30T11:55:00Z
---

# spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence

[[spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence/candidate_b_probe.py|candidate_b_probe.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence/census_audit.py|census_audit.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence/census_source.py|census_source.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence/check_proved_floor.py|check_proved_floor.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence/floor_scan.py|floor_scan.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence/main.py|main.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence/relaxation_probe.py|relaxation_probe.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence/residue_floor.py|residue_floor.py]]: ...

***

Run `python3 main.py` (no arguments; ~10 seconds). The scale legs quoted
on the lead page but not re-run by the driver: the exhaustive j <= 60
fixed-t record (56,048,997 patterns, no collapse; the Python enumerator
here reproduces every row it covers), the complete N = 28 census
(census_source.py both --N 28, ~2 minutes), the V <= 64 / 400-period
relaxation table (relaxation_probe.py --V-max 64 --periods 400), and the
ordered scan of odd C < 2^20 through N = 200 (floor_scan.py, the growth
signal's scanner — minutes with --procs 16).
