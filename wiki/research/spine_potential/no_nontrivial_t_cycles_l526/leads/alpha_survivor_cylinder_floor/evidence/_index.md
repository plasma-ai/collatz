---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/alpha_survivor_cylinder_floor/evidence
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
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/alpha_survivor_cylinder_floor/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/alpha_survivor_cylinder_floor/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/alpha_survivor_cylinder_floor/evidence/cylinder_certificate|cylinder_certificate]]: The self-contained derivation of the surviving-cylinder floor for
the L620 perpetuity: the g = 5, delta = 1, h = 2 cylinder's exact
alpha_n and Haar cost giving sigma_n >= (1/16) 8^(-n), the periodic
strengthening with its 2^(n+H) < 3^H criterion, and the scope notes
(a survival floor, not an exclusion; twin-compatible; silent on
MCLD's conductor divisibility). A tier-0 experiment derivation, not
a filed claim.

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/alpha_survivor_cylinder_floor/evidence/cylinder_certificate.py|cylinder_certificate.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/alpha_survivor_cylinder_floor/evidence/periodic_cylinder.py|periodic_cylinder.py]]: ...

***

- `cylinder_certificate.py` — the floor at depths 1..200, exact, with
  the g = 4 mutation control.
- `periodic_cylinder.py` — all periods through 128 (`--max-period 128`),
  contraction inequality and buffer computation exact.
- `cylinder_certificate.md` — the derivation the scripts check.

The Python scripts in this folder are archived research probes with no
`main.py` or `# evidence: entry` declaration and are not run by
`collatz evidence`.
