---
name: spine_potential/L527_g1_tower_kill/leads/tape_infinitude_form/evidence
desc: |
  Exact checks for the tape-infinitude form: the affine cylinder
  lifts realize their words under T with residue bit-tallies as
  tabled, and the identity x_N = P_N(n + S_N) holds exactly at 120
  prefixes for nine seeds with DIV* separating divergent-shaped
  templates from real convergent orbits.
tags: []
sources: []
created: 2026-07-30T02:40:00Z
updated: 2026-07-30T02:57:02Z
---

# spine_potential/L527_g1_tower_kill/leads/tape_infinitude_form/evidence

[[spine_potential/L527_g1_tower_kill/leads/tape_infinitude_form/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/tape_infinitude_form/evidence/divergence_is_positional.py|divergence_is_positional.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/tape_infinitude_form/evidence/main.py|main.py]]: ...

[[spine_potential/L527_g1_tower_kill/leads/tape_infinitude_form/evidence/tape_infinitude.py|tape_infinitude.py]]: ...

***

`main.py` runs both checks and exits 0 iff every assertion holds:

- `tape_infinitude.py` — an independent exact affine cylinder lift
  (nothing read from any census driver), which for each template and
  each length verifies that the lift realizes the word by iterating
  `T`, then reports `bitlength(R_N)`, `ones(R_N)`, and the exact
  integer comparison `3^{O_N}` vs `2^N` (the parent page's table).
- `divergence_is_positional.py` — the identity `x_N = P_N(n + S_N)`
  with `P_N`, `S_N` exact `Fraction`s from the word, checked against
  the iterated orbit at 120 prefixes for each of nine seeds
  (0 mismatches), and DIV* separating the two divergent-shaped
  templates (log_2 magnitude rising without bound) from real
  convergent orbits (bounded, ending below 1).
