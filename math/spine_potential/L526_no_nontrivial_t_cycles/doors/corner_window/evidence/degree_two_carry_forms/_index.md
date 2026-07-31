---
name: spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/degree_two_carry_forms
desc: |
  The degree-two decision page's engines (stdlib, exact integer /
  Fraction arithmetic; each takes an output directory, writes
  report.json, prints checks=N failures=0 then status=pass): main.py
  — the fixed-partition trichotomy (fiber separability at 6
  partitions, unit-difference triples, planted nonzero remainder
  nonzero at every grid point, proj Z == pivot-realizable, the corner
  no-wrap arithmetic, the vacuity-trap dimension counts; 13 checks, 4
  controls); adaptive.py — the local-adaptive closure (sublanguage
  separability, the K_i >= 2 boundary exact across 77 cells, the
  frozen degeneration; 7 checks, 3 controls); granularity.py —
  Theorem E at (2,4), (3,6), (5,8), twin (7,11) across 5 predicates
  each with exclusion == not-P exactly, Corollary E-prime, Theorem F
  on a genuinely global fiber plus the empty-fiber vacuity witness;
  15 checks, 6 controls; crosscheck.py — method-independent set
  equality of the universal wall on Z/35, Z/49, Z/7, identity (1)
  exact over Z, closing censuses, position-DP separability; 14
  checks, 2 controls; corner_sign_certificate.py — certified
  exact-rational enclosure: Delta > 0 at the corner and
  2^(A-74) < Delta < 2^(A-73); 5 checks, 2 controls;
  quadratic_wall.py and independent_division_check.py — the 2.14
  ATTACK engines (56 + 11 checks; three genuine verdict-flipping
  controls — even_modulus and anchor_mislabel are vacuous as
  controls, per the page's section 10 honesty note).
tags: []
sources: []
created: 2026-07-31T09:10:00Z
updated: 2026-07-31T09:14:19Z
---

# spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/degree_two_carry_forms

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/degree_two_carry_forms/adaptive.py|adaptive.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/degree_two_carry_forms/corner_sign_certificate.py|corner_sign_certificate.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/degree_two_carry_forms/crosscheck.py|crosscheck.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/degree_two_carry_forms/granularity.py|granularity.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/degree_two_carry_forms/independent_division_check.py|independent_division_check.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/degree_two_carry_forms/main.py|main.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/evidence/degree_two_carry_forms/quadratic_wall.py|quadratic_wall.py]]: ...

***

Run from this directory (`<out>` = any scratch directory; `output/`
is the conventional gitignored landing zone):

```sh
python3 main.py output/main                              # 13 checks, status=pass
python3 adaptive.py output/adaptive                      # 7 checks, status=pass
python3 granularity.py output/granularity                # 15 checks, status=pass
python3 crosscheck.py output/crosscheck                  # 14 checks, status=pass
python3 corner_sign_certificate.py output/corner         # 5 checks, status=pass
python3 quadratic_wall.py output/wall                    # 56 checks, status=pass
python3 independent_division_check.py output/indep       # 11 checks, status=pass
```

Genuine verdict-flipping controls (each prints
`status=control-detected`):
`quadratic_wall.py output/ctl --control
{add_remainder,drop_delta,wrong_relation}`; the other engines' controls
run inside their main pass (named in each report.json). Do not cite
`even_modulus` or `anchor_mislabel` as controls — vacuous, see the
page's section 10.
