---
name: g1_tower/L601_tape_infinitude_form/evidence
desc: |
  Exact checks for the tape-infinitude form: the affine cylinder
  lifts realize their words under T with residue bit-tallies as
  tabled, the identity x_N = P_N(n + S_N) holds exactly at 120
  prefixes for nine seeds with DIV* separating divergent-shaped
  templates from real convergent orbits, and the card note's
  H1-forces-divergence sanity face.
tags: []
sources: []
created: 2026-07-30T02:40:00Z
updated: 2026-07-30T05:50:00Z
---

# g1_tower/L601_tape_infinitude_form/evidence

[[g1_tower/L601_tape_infinitude_form/_index|..]]

[[g1_tower/L601_tape_infinitude_form/evidence/divergence_is_positional.py|divergence_is_positional.py]]: ...

[[g1_tower/L601_tape_infinitude_form/evidence/h1_implies_div_check.py|h1_implies_div_check.py]]: Sanity face for the card note (H1 forces divergence on positive
integers): the depth-size bound, pd recurrence exhibited on real
orbits, and the contrapositive shape on bounded orbits.

[[g1_tower/L601_tape_infinitude_form/evidence/main.py|main.py]]: ...

[[g1_tower/L601_tape_infinitude_form/evidence/tape_infinitude.py|tape_infinitude.py]]: ...

***

`main.py` runs three checks and exits 0 iff every assertion holds:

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
- `h1_implies_div_check.py` — the card note's sanity face: the
  depth-size bound `2^d | x+1 ⟹ x ≥ 2^d − 1` in exact integers, pd
  recurrence exhibited on real orbits (the kernel row
  `exists_isPd_iterate_ge` is cited, not re-proved), and the
  contrapositive shape on bounded orbits (pd depths ending at the
  cycle's, never tending to infinity). Prints
  `VERDICT: PASS h1_implies_div_check`.
