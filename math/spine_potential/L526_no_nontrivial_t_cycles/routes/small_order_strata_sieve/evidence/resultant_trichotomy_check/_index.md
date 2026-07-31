---
name: spine_potential/L526_no_nontrivial_t_cycles/routes/small_order_strata_sieve/evidence/resultant_trichotomy_check
desc: |
  Exact resultant confirmation that the per-stratum trichotomy's third
  branch is forced. probe.py computes Sylvester resultants of Phi_d
  against relation polynomials at d in {6, 18, 28}, verifies the
  prime-divisibility iff common-factor-over-F_p law for every p <= 97
  on nondegenerate controls, and exhibits the cyclotomic-degenerate
  branch (Phi_d | R != 0, resultant zero, no certificate) on the
  recorded witness. Exit 0 from this location; run.log ends PROBE_OK.
tags: []
sources: []
created: 2026-07-31T16:20:00Z
updated: 2026-07-31T16:11:26Z
---

# spine_potential/L526_no_nontrivial_t_cycles/routes/small_order_strata_sieve/evidence/resultant_trichotomy_check

[[spine_potential/L526_no_nontrivial_t_cycles/routes/small_order_strata_sieve/evidence/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/routes/small_order_strata_sieve/evidence/resultant_trichotomy_check/formulation|formulation]]: The probed formulation, verbatim: exact Sylvester resultants of Phi_d
against relation polynomials at d in {6,18,28}, the three-case
classification, and the prime-divisibility law checked by polynomial
gcd over F_p through p = 97.

[[spine_potential/L526_no_nontrivial_t_cycles/routes/small_order_strata_sieve/evidence/resultant_trichotomy_check/probe.py|probe.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/routes/small_order_strata_sieve/evidence/resultant_trichotomy_check/run.log|run.log]]: ...

***

Run from this directory:

```sh
python3 probe.py --prime-cap 97
```

Exact integer and F_p polynomial arithmetic throughout (Sylvester
determinants, finite-field gcds). Nondegenerate controls give
Res = 7, 37, 8149 at d = 6, 18, 28 with the divisibility law exact at
every prime through 97; the witness R_6 = (T-1)(T^3+1) and its
d = 18, 28 analogues realize the resultant-zero degenerate branch. The
captured output is `run.log`.
