---
name: spine_potential/L528_g2_prime_top_density_kill/leads/confinement_digit_ledger/evidence
desc: |
  Exact stdlib-only drivers for the confinement digit ledger.
  confinement_digit_driver.py is the package battery: 16,770 exit-determining
  checks — all prefixes of all 256 eight-block codes compared five ways
  (direct cylinder residues, the I.2 digit recursion, the I.1 deposit ledger,
  the C.1-C.4 raw carry normalisation, the I.3 block packets), a 160-anchor
  actual integer prefix realizer with 159 I.4 determinism hops, an explicit
  supercritical periodic fixture and 200 powers-code nonperiodicity
  certificates, the annihilation criterion exercised on two prefix families,
  and nine exact THEOREM A window certificates; 3/3 mutation controls rebuild
  the object and each breaks a named predicate (deposit position shifted,
  word bit deleted from the lift, even-step +1 deleted).
  independent_check.py is a shared-nothing reimplementation: brute-force
  least-residue search that knows nothing of the deposit formula, compared
  against I.1 and C.1-C.3 on all sixteen four-block codes, plus the zero-code
  and powers-code fixtures and the THEOREM A window table re-derived from its
  stated rule. l647_discharge_check.py is THEOREM D's battery: A1 verified as
  the rep identity itself by an independent modular inverse on all 1024
  ten-block codes and five beyond-corner families including unbounded depths,
  B1 on 1,168 scanned positive orbits and 256 constructed realizers, and the
  d >= 2 scope boundary exhibited at unit depth. sharpened_horn_a.py is
  THEOREM E's battery: Lemma E0's exact factorisation on 775 real orbits, the
  bank bound, the powers-code E vs E' table, and the critical-window code
  certifying Z strictly inside Z' with aperiodicity certified; lambda is
  enclosed rationally by 7/12 < lambda < 3/5 and no float enters any
  assertion. effective_floor.py is COROLLARY E.1's battery: the floor at
  6,758 zero windows across 6,248 confined orbits, with the tightness
  instance n = 507 at window (0,3) where the slack is exactly the rational
  37/5 stand-in for e^2. resolve_d_e0_check.py is a second shared-nothing
  implementation of THEOREM D and Lemma E0 from the statements alone (own
  cylinder recursion, modular inverses, orbit runner): 225 words, 5,370
  blocks, 49,467 exit-determining checks, 2/2 mutation controls. Every driver
  states that its scope is finite identity and prefix checks only, with no
  L528 conclusion.
tags: []
sources: []
created: 2026-08-01T00:20:00Z
updated: 2026-08-01T00:19:28Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/confinement_digit_ledger/evidence

[[spine_potential/L528_g2_prime_top_density_kill/leads/confinement_digit_ledger/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/confinement_digit_ledger/evidence/confinement_digit_driver.py|confinement_digit_driver.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/confinement_digit_ledger/evidence/confinement_digit_report.txt|confinement_digit_report.txt]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/confinement_digit_ledger/evidence/effective_floor.out.txt|effective_floor.out.txt]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/confinement_digit_ledger/evidence/effective_floor.py|effective_floor.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/confinement_digit_ledger/evidence/independent_check.out.txt|independent_check.out.txt]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/confinement_digit_ledger/evidence/independent_check.py|independent_check.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/confinement_digit_ledger/evidence/l647_discharge_check.out.txt|l647_discharge_check.out.txt]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/confinement_digit_ledger/evidence/l647_discharge_check.py|l647_discharge_check.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/confinement_digit_ledger/evidence/resolve_d_e0_check.out.txt|resolve_d_e0_check.out.txt]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/confinement_digit_ledger/evidence/resolve_d_e0_check.py|resolve_d_e0_check.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/confinement_digit_ledger/evidence/sharpened_horn_a.out.txt|sharpened_horn_a.out.txt]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/confinement_digit_ledger/evidence/sharpened_horn_a.py|sharpened_horn_a.py]]: ...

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
