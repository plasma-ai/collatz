---
name: research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/degree_two_carry_forms
desc: |
  The degree-two decision page's engines (stdlib, exact; each prints
  checks=N failures=0 then status=pass): main.py — the
  fixed-partition trichotomy; adaptive.py — the local-adaptive
  closure; granularity.py — Theorems E/F with Corollary E-prime;
  crosscheck.py — method-independent set equality of the universal
  wall; corner_sign_certificate.py — the certified enclosure
  2^(A-74) < Delta < 2^(A-73); quadratic_wall.py and
  independent_division_check.py — the attack-pass engines.
tags: []
sources: []
created: 2026-07-31T09:10:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/degree_two_carry_forms

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/degree_two_carry_forms/adaptive.py|adaptive.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/degree_two_carry_forms/corner_sign_certificate.py|corner_sign_certificate.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/degree_two_carry_forms/crosscheck.py|crosscheck.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/degree_two_carry_forms/granularity.py|granularity.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/degree_two_carry_forms/independent_division_check.py|independent_division_check.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/degree_two_carry_forms/main.py|main.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/degree_two_carry_forms/quadratic_wall.py|quadratic_wall.py]]: ...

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
