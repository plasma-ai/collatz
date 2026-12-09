---
name: research/models_computation/immortal_tag_configurations_l19/leads/minimal_gap_object/evidence/checks
desc: |
  Exact-arithmetic check programs for the lead's fences and repairs:
  the repaired modulus-1 identity, totalization bridge, and
  coupled-6Q scope; the bounded-microcode masking and radical fence
  probes with the repaired T' threshold; the two-adic island probe;
  the five-class floor, screen, and decidable checks; b(U_2) from its
  table; and the leg-B orbit check — with planted-fault mutation
  audits that must exit nonzero.
tags: []
sources: []
created: 2026-07-30T10:39:23Z
updated: 2026-12-09T06:58:27Z
---

# research/models_computation/immortal_tag_configurations_l19/leads/minimal_gap_object/evidence/checks

[[research/models_computation/immortal_tag_configurations_l19/leads/minimal_gap_object/evidence/_index|..]]

[[research/models_computation/immortal_tag_configurations_l19/leads/minimal_gap_object/evidence/checks/b_of_u2_from_table_check.py|b_of_u2_from_table_check.py]]: ...

[[research/models_computation/immortal_tag_configurations_l19/leads/minimal_gap_object/evidence/checks/bounded_microcode_mutation_audit.py|bounded_microcode_mutation_audit.py]]: ...

[[research/models_computation/immortal_tag_configurations_l19/leads/minimal_gap_object/evidence/checks/bounded_microcode_repair_check.py|bounded_microcode_repair_check.py]]: ...

[[research/models_computation/immortal_tag_configurations_l19/leads/minimal_gap_object/evidence/checks/five_class_decidable_check.py|five_class_decidable_check.py]]: ...

[[research/models_computation/immortal_tag_configurations_l19/leads/minimal_gap_object/evidence/checks/five_class_floor_check.py|five_class_floor_check.py]]: ...

[[research/models_computation/immortal_tag_configurations_l19/leads/minimal_gap_object/evidence/checks/five_class_screen_check.py|five_class_screen_check.py]]: ...

[[research/models_computation/immortal_tag_configurations_l19/leads/minimal_gap_object/evidence/checks/leg_b_orbit_check.py|leg_b_orbit_check.py]]: ...

[[research/models_computation/immortal_tag_configurations_l19/leads/minimal_gap_object/evidence/checks/microcode_masking_probe.py|microcode_masking_probe.py]]: ...

[[research/models_computation/immortal_tag_configurations_l19/leads/minimal_gap_object/evidence/checks/radical_fence_probe.py|radical_fence_probe.py]]: ...

[[research/models_computation/immortal_tag_configurations_l19/leads/minimal_gap_object/evidence/checks/repair_check.py|repair_check.py]]: ...

[[research/models_computation/immortal_tag_configurations_l19/leads/minimal_gap_object/evidence/checks/repair_mutation_audit.py|repair_mutation_audit.py]]: ...

[[research/models_computation/immortal_tag_configurations_l19/leads/minimal_gap_object/evidence/checks/two_adic_island_mutation_audit.py|two_adic_island_mutation_audit.py]]: ...

[[research/models_computation/immortal_tag_configurations_l19/leads/minimal_gap_object/evidence/checks/two_adic_island_probe.py|two_adic_island_probe.py]]: ...

***

The probes are exact-arithmetic programs, one file per named check,
and each load-bearing probe is paired with a mutation audit that
reruns it in planted-fault modes and must exit nonzero — a probe
counts only while its detection power is demonstrated.

These thirteen scripts have no standalone `main.py` or `# evidence: entry`
declaration here; the parent `evidence/main.py` runs them as its decision
battery (`five_class_floor_check.py` is omitted under `--quick`).
