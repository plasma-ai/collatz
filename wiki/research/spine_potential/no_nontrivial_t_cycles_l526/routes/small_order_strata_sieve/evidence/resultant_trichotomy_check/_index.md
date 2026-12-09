---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/resultant_trichotomy_check
desc: |
  Exact resultant confirmation that the per-stratum trichotomy's third
  branch is forced. probe.py computes Sylvester resultants of Phi_d
  against relation polynomials at d in {6, 18, 28}, verifies the
  prime-divisibility iff common-factor-over-F_p law for every p <= 97
  on nondegenerate controls, and exhibits the cyclotomic-degenerate
  branch (Phi_d | R != 0, resultant zero, no certificate) on the
  recorded witness. Exit 0 from this location; a fresh run ends PROBE_OK.
tags: []
sources: []
created: 2026-07-31T16:20:00Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/resultant_trichotomy_check

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/resultant_trichotomy_check/formulation|formulation]]: The probed formulation, verbatim: exact Sylvester resultants of Phi_d
against relation polynomials at d in {6,18,28}, the three-case
classification, and the prime-divisibility law checked by polynomial
gcd over F_p through p = 97.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/resultant_trichotomy_check/probe.py|probe.py]]: ...

***

Run from this directory:

```sh
python3 probe.py --prime-cap 97
```

Exact integer and F_p polynomial arithmetic throughout (Sylvester
determinants, finite-field gcds). Nondegenerate controls give
Res = 7, 37, 8149 at d = 6, 18, 28 with the divisibility law exact at
every prime through 97; the witness R_6 = (T-1)(T^3+1) and its
d = 18, 28 analogs realize the resultant-zero degenerate branch. The
captured output is `assets/resultant_cells.json`.

`probe.py` is an archived research probe with no `main.py` or
`# evidence: entry` declaration and is not run by `collatz evidence`.
