---
name: research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/signed_residual_carry
desc: |
  The signed_residual_carry page's check: independent_recheck.py
  (stdlib, takes an output-dir argv) rebuilds the carry language from
  the defining rule to length 12, checks lift/dynamics/terminal on
  51,870 real orbit prefix states both signs, closure membership on
  47 closed orbits, all 15 twin cycle representatives from the
  integers, and the corner comparisons at Decimal 300/500. Expected:
  "INDEPENDENT RECHECK PASS: 0 failures" (21 checks).
tags: []
sources: []
created: 2026-07-31T00:38:52Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/signed_residual_carry

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/signed_residual_carry/independent_recheck.py|independent_recheck.py]]: ...

***

Run: `python3 independent_recheck.py <output-dir>` (any Python 3,
stdlib only). Outputs are regenerate-on-demand and never committed.

`independent_recheck.py` is an archived research probe with no `main.py` or
`# evidence: entry` declaration and is not run by `collatz evidence`.
