---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/evidence
desc: |
  Exact GF(2)[t] verification of the link-8 function-field falsifier:
  at the cells (K, A) = (2^k - 1, 2(2^k - 1)) primitive words exist
  whose gcd with Delta_t = t^A + (1+t)^K has degree >= A/2 (k = 3, 4;
  exhaustive at k = 3, pinned witness at k = 4), against exhaustive
  off-family controls where the ratio stays small. The char-2
  Frobenius is the mechanism.
tags: []
sources: []
created: 2026-08-05T12:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/evidence/main.py|main.py]]: ...

***

`main.py` verifies the function-field fence at link 8 (the route page's
closing section) in exact GF(2) polynomial arithmetic: the transcription
`2 -> t`, `3 -> 1 + t` of the carry `rho` and conductor `Delta`, the
exhaustive gcd-degree maxima at the family cells `(3, 6)` and `(7, 14)`,
the pinned primitive witness at `(15, 30)`, four exhaustive off-family
control cells where the maximum stays strictly below `A/2`, and the
char-2 Frobenius identity `(1+t)^(2^k) = t^(2^k) + 1` that powers the
family. Integers-as-bitmasks, standard library only, deterministic,
under a minute; exit 0 = every check passes; writes
`output/results.json`.
