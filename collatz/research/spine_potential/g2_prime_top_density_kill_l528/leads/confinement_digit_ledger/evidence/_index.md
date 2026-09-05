---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/confinement_digit_ledger/evidence
desc: |
  Exact stdlib-only drivers for the confinement digit ledger: the
  package battery (16,770 checks, five-way code comparison, 3/3
  mutation controls), a shared-nothing independent reimplementation,
  THEOREM D's L647-discharge battery, THEOREM E's battery (Lemma E0,
  bank bound, Z strictly inside Z'), COROLLARY E.1's effective floor,
  and a second shared-nothing THEOREM D/E0 leg (49,467 checks, 2/2
  controls). Finite identity and prefix checks only; no L528
  conclusion.
tags: []
sources: []
created: 2026-08-01T00:20:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/confinement_digit_ledger/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/confinement_digit_ledger/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/confinement_digit_ledger/evidence/confinement_digit_driver.py|confinement_digit_driver.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/confinement_digit_ledger/evidence/confinement_digit_report.txt|confinement_digit_report.txt]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/confinement_digit_ledger/evidence/effective_floor.out.txt|effective_floor.out.txt]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/confinement_digit_ledger/evidence/effective_floor.py|effective_floor.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/confinement_digit_ledger/evidence/independent_check.out.txt|independent_check.out.txt]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/confinement_digit_ledger/evidence/independent_check.py|independent_check.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/confinement_digit_ledger/evidence/l647_discharge_check.out.txt|l647_discharge_check.out.txt]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/confinement_digit_ledger/evidence/l647_discharge_check.py|l647_discharge_check.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/confinement_digit_ledger/evidence/resolve_d_e0_check.out.txt|resolve_d_e0_check.out.txt]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/confinement_digit_ledger/evidence/resolve_d_e0_check.py|resolve_d_e0_check.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/confinement_digit_ledger/evidence/sharpened_horn_a.out.txt|sharpened_horn_a.out.txt]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/confinement_digit_ledger/evidence/sharpened_horn_a.py|sharpened_horn_a.py]]: ...

***

Run from the worktree root, with any CPython >= 3.10 (no third-party
dependencies):

    python <path>/confinement_digit_driver.py <out>/confinement_digit_report.txt
    python <path>/independent_check.py
    python <path>/l647_discharge_check.py
    python <path>/sharpened_horn_a.py
    python <path>/effective_floor.py
    python <path>/resolve_d_e0_check.py

Committed reports carry zero evidentiary weight; all six drivers are
deterministic and their outputs are byte-reproducible across runs and
environments (the package battery's report at SHA-256
df2e7940272cec26d53d1325ea9b2a64746554ccdb31c4d55a2ffcda6041bc3d, reproduced
at four seats).
