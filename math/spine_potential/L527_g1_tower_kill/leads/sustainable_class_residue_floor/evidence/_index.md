---
name: spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence
desc: |
  The lead's machine faces: exact enumerators and certificates for the
  fixed-t rung, the relaxation-wall witnesses, the defined-c prefix
  floor, the ACCEPT census (bijection, semantics agreement, gauge and
  ledger mutations), the ordered-minima scanner, and the
  selection-price table with the r_V threshold checker. main.py runs
  the bounded legs and exits 0 iff every decisive check is green.
tags: []
sources: []
created: 2026-07-30T08:21:36Z
updated: 2026-07-30T13:40:30Z
---

# spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence

[[spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence/candidate_b_probe.py|candidate_b_probe.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence/census_audit.py|census_audit.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence/census_source.py|census_source.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence/check_proved_floor.py|check_proved_floor.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence/check_threshold_formula.py|check_threshold_formula.py]]: adversarial exhaustive check of the r_V threshold formula (N = 2..13, V <= 64, all F).

[[spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence/floor_scan.py|floor_scan.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence/main.py|main.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence/relaxation_probe.py|relaxation_probe.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence/residue_floor.py|residue_floor.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence/selection_price.cpp|selection_price.cpp]]: the exact-integer exhaustive driver behind the table.

[[spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence/selection_price.csv|selection_price.csv]]: the exact count-vs-F selection-price table (N = 16..28, V in {1,2,4,8}, all F).

[[spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence/threshold_formula_check.json|threshold_formula_check.json]]: its result record (6,264,870 evaluations, zero failures; strict-inequality mutation fires).

[[spine_potential/L527_g1_tower_kill/leads/sustainable_class_residue_floor/evidence/threshold_lemma|threshold_lemma]]: Self-contained candidate argument for the exact all-N nonemptiness
threshold r_V of the outer ACCEPT surrogate: necessity from the
all-ones-prefix gauge ceiling before the last V-dip, sufficiency by
the constructive word 1^(r_V-1) 0 1^(N-r_V); checked adversarially at
N = 2..13, V <= 64 (6,264,870 evaluations, zero failures).

***

Run `python3 main.py` (no arguments; ~10 seconds). The scale legs quoted
on the lead page but not re-run by the driver: the exhaustive j <= 60
fixed-t record (56,048,997 patterns, no collapse; the Python enumerator
here reproduces every row it covers), the complete N = 28 census
(census_source.py both --N 28, ~2 minutes), the V <= 64 / 400-period
relaxation table (relaxation_probe.py --V-max 64 --periods 400), and the
ordered scan of odd C < 2^20 through N = 200 (floor_scan.py, the growth
signal's scanner — minutes with --procs 16).
