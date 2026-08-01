---
name: spine_potential/L526_no_nontrivial_t_cycles/leads/alpha_survivor_cylinder_floor/evidence
desc: |
  cylinder_certificate.py: exact verification of the g = 5,
  delta = 1, h = 2 survivor floor at depths 1..200, with the g = 4
  death mutation control (dies at depth 16). periodic_cylinder.py:
  the periodic generalization through period 128, including the
  (7,12) witness and the H = 11 noncontractive control.
  cylinder_certificate.md: the self-contained derivation. All
  arithmetic exact (int/Fraction); both scripts exit 0 from this
  location.
tags: []
sources: []
created: 2026-08-01T01:47:30Z
updated: 2026-08-01T01:47:30Z
---

# spine_potential/L526_no_nontrivial_t_cycles/leads/alpha_survivor_cylinder_floor/evidence

[[spine_potential/L526_no_nontrivial_t_cycles/leads/alpha_survivor_cylinder_floor/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/leads/alpha_survivor_cylinder_floor/evidence/cylinder_certificate|cylinder_certificate]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/alpha_survivor_cylinder_floor/evidence/cylinder_certificate.py|cylinder_certificate.py]]: ...

[[spine_potential/L526_no_nontrivial_t_cycles/leads/alpha_survivor_cylinder_floor/evidence/periodic_cylinder.py|periodic_cylinder.py]]: ...

***

- `cylinder_certificate.py` — the floor at depths 1..200, exact, with
  the g = 4 mutation control.
- `periodic_cylinder.py` — all periods through 128 (`--max-period 128`),
  contraction inequality and buffer computation exact.
- `cylinder_certificate.md` — the derivation the scripts check.
