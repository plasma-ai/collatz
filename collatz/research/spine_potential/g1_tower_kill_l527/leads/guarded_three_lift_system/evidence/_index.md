---
name: research/spine_potential/g1_tower_kill_l527/leads/guarded_three_lift_system/evidence
desc: |
  Exact verification of the guarded three-lift lower operator: transfer
  construction, exhaustive ternary-lift class audits, pathwise integer
  dominance against the exact guarded forest, and rational
  Collatz-Wielandt spectral certificates.  Standard library only; exact
  integer and rational arithmetic throughout (floating point only
  proposes eigenvector candidates).
tags: []
sources: []
created: 2026-07-31T10:45:06Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g1_tower_kill_l527/leads/guarded_three_lift_system/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/guarded_three_lift_system/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/guarded_three_lift_system/evidence/exact_guard_dominance.py|exact_guard_dominance.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/guarded_three_lift_system/evidence/guarded_three_lift.py|guarded_three_lift.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/guarded_three_lift_system/evidence/independent_source_audit.py|independent_source_audit.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/guarded_three_lift_system/evidence/independent_three_lift_audit.py|independent_three_lift_audit.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/guarded_three_lift_system/evidence/independent_transport_audit.py|independent_transport_audit.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/guarded_three_lift_system/evidence/main.py|main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/guarded_three_lift_system/evidence/residue_transport.py|residue_transport.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/guarded_three_lift_system/evidence/saturated_mass_source.py|saturated_mass_source.py]]: ...

***

- `main.py` — the driver: runs the operator construction, the two
  independent class-lift audits, the three dominance blocks, and every
  spectral certificate; exit 0 is the evidence.
- `guarded_three_lift.py` — the operator (states, transitions, layers,
  SCC decomposition, Collatz-Wielandt enclosures).
- `independent_three_lift_audit.py` — the second implementation: never
  constructs the fixed-k operator; exhausts all higher ternary lifts at
  precision 3^{k+8} and reproduces the E, O, A masses layer by layer.
- `exact_guard_dominance.py` — the pathwise dominance checker: realizes
  class blocks by CRT, computes exact integer orbits, and compares the
  lower language path-by-path with the exact guarded forest.
