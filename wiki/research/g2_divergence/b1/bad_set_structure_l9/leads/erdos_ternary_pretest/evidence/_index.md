---
name: research/g2_divergence/b1/bad_set_structure_l9/leads/erdos_ternary_pretest/evidence
desc: |
  Machine support for the lead's pre-test protocol: the CALIBRATE
  clause's finite calibration, reconstructing the base-3 digits of
  2^n by two independent exact integer methods for every exponent
  through 10^4 and checking that the digit-2-free exponent set is
  exactly {2, 8}.
tags: []
sources: []
created: 2026-07-27T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/b1/bad_set_structure_l9/leads/erdos_ternary_pretest/evidence

[[research/g2_divergence/b1/bad_set_structure_l9/leads/erdos_ternary_pretest/_index|..]]

[[research/g2_divergence/b1/bad_set_structure_l9/leads/erdos_ternary_pretest/evidence/main.py|main.py]]: ...

***

main.py is deterministic, standard library only, and runs in
seconds; exit 0 = every exact assertion holds. Scope, stated in the
file header and repeated here: this is the finite calibration data
through n = 10^4 only -- the conjecture that every 2^n with n > 8
has a ternary digit 2 remains open, and the leg checks the
calibration table, not the conjecture; nothing here bears on
never-dip non-realization. Ladder-grade support for an open lead,
not a claim of record.
