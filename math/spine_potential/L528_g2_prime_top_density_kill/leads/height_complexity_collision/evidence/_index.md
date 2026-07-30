---
name: spine_potential/L528_g2_prime_top_density_kill/leads/height_complexity_collision/evidence
desc: |
  Exact-integer evidence for the band-to-digit transfer lead. main.py
  (no arguments, exits 0 = green): the greedy word from its threshold
  rule, formula (11) agreement, band/strip/carry, the cylinder tower
  walked on T itself, factor counts against the O(q^4) bound, four
  c = 2 collision certificates, three c-family certificates, the
  firing condition on real orbit data, and the positive-entropy
  boundary word. middle_row_checks.py (writes its report to the
  output directory named by its first argument; run with a scratch
  path) and mutation_controls.py: the theta = 1/4 bracket word
  generated exactly, strip, corner membership, four collision
  certificates, six mutation controls. Stdlib only; every verdict an
  integer or Fraction comparison.
tags: []
sources: []
created: 2026-07-30T16:20:00Z
updated: 2026-07-30T16:02:56Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/height_complexity_collision/evidence

[[spine_potential/L528_g2_prime_top_density_kill/leads/height_complexity_collision/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/height_complexity_collision/evidence/main.py|main.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/height_complexity_collision/evidence/middle_row_checks.py|middle_row_checks.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/height_complexity_collision/evidence/mutation_controls.py|mutation_controls.py]]: ...

***

Run commands (from this directory):

```sh
python3 main.py
python3 middle_row_checks.py /tmp/middle_row_output --depth 3000 --factor-starts 2700
python3 mutation_controls.py
```

Green lines: `BAND_TO_DIGIT_TRANSFER PASS …` (91 checks),
`MIDDLE_ROW_CHECKS PASS … checks=40 fails=0 certificates=4`,
`MUTATION_CONTROLS PASS controls=6 escaped=0`. Committed outputs carry
zero evidentiary weight; the drivers regenerate everything they judge.
