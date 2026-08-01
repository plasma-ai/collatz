---
name: spine_potential/L528_g2_prime_top_density_kill/leads/collision_face_ceiling/evidence
desc: |
  Exact stdlib-only drivers for the collision face: the collapse
  identity, the firing functional E_T, the Thue-Morse optimum and
  complexity counts, an independent re-derivation of Proposition F's
  ingredients, the conversion lemma, and literal two-sided repeat
  checks; main.py is the exit-determining green gate. It runs all seven
  gate drivers with pinned arguments, sends every report to a fresh
  temporary directory outside evidence/ (nothing writes into evidence/
  at run time), and exits 0 iff every driver exits 0 and prints its
  verdict lines. explicit_witness.py (Theorem PB4's finite legs) is a
  standalone eighth driver beside the gate.
tags: []
sources: []
created: 2026-08-01T06:06:58Z
updated: 2026-08-01T09:37:19Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/collision_face_ceiling/evidence

[[spine_potential/L528_g2_prime_top_density_kill/leads/collision_face_ceiling/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/collision_face_ceiling/evidence/ceiling_driver.py|ceiling_driver.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/collision_face_ceiling/evidence/collapse_check.py|collapse_check.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/collision_face_ceiling/evidence/explicit_witness.py|explicit_witness.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/collision_face_ceiling/evidence/independent_check.py|independent_check.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/collision_face_ceiling/evidence/main.py|main.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/collision_face_ceiling/evidence/q2_repeat_excess.py|q2_repeat_excess.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/collision_face_ceiling/evidence/resolve_check.py|resolve_check.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/collision_face_ceiling/evidence/tm_complexity.py|tm_complexity.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/collision_face_ceiling/evidence/tm_optimum_check.py|tm_optimum_check.py]]: ...

***

The green gate, run from anywhere with any Python 3 interpreter (no
third-party dependencies), full run ~20 seconds:

    python3 <path>/main.py

`main.py` runs the seven drivers below, pointing every report at a fresh
`tempfile.mkdtemp()` directory and running each driver with that directory
as its working directory, so nothing writes into `evidence/` at run time
(bytecode caching is disabled with `-B`). It exits 0 iff every driver exits
0 and prints its verdict lines. `collapse_check.py`, `tm_optimum_check.py`
and `tm_complexity.py` exit 0 unconditionally, so their verdicts are
content-determined: the gate requires their printed zero-mismatch,
factor-equality and complexity-count lines. Committed outputs carry zero
evidentiary weight; all drivers are deterministic.

The drivers and their required lines:

- `collapse_check.py` — the two-sided/one-sided collapse identity with exact
  rational coefficients of `log2 3` on 2000 random `{2,3}` words and the
  Thue-Morse contexts `R = 1..128`, plus the per-letter accounting and the
  exact constant identity. Required:
  `trials=2000  mismatches=0`,
  `exact identity (3/4)/((3/4)log2 3 - 1) == 3/(3log2 3 - 4): True`, and
  `PASS collapse_check`.

- `ceiling_driver.py <out>/ceiling_report.json` — the truncated firing
  functional `E_T` on five families: growth (Thue-Morse, periodic,
  Sturmian; `mmax = T/2` so the cap cannot mask growth) against silence
  (the exact-`isqrt` sqrt(2)-bit word, `E_T` frozen at `27.167` through
  `T = 65536` with a slack cap). Prints the longest previous factor
  against the cap on every row, so a binding cap is visible. Required:
  `PASS ceiling_driver`.

- `tm_optimum_check.py` — the level-`k` block equality
  `d[0:2R] = d[3R:5R]` and the per-`R` excess `5.612781` at `k = 1..16`,
  with the sign certificate. Required:
  `2^35 = 34359738368 > 3^15 = 14348907: True` and
  `PASS tm_optimum_check`.

- `tm_complexity.py` — exact factor-complexity counts of the Thue-Morse
  depth word against the `kappa_*` floor. Required: `kappa_* = 3.9741021`,
  the `n = 4096` count `12286`, and the classical-bound line.

- `independent_check.py` — Proposition F's ingredients re-derived from the
  block map alone: strict plus-lane growth with the minus-lane fixed point
  exhibited, the Thue-Morse context and balance facts, the excess
  coefficients as exact rational pairs, literal integer divisibility on
  constructed cylinder seeds, and the Archimedean envelope on a literal
  66-block orbit. Required: `divides=True` and `PASS independent_check`.

- `resolve_check.py <out>/resolve_check_report.json` — an independently
  written verifier sharing no code with the others: the parity<->depth
  bridge (3728 checks, 7 germ families), the conserved-offset window
  checks, the collapse identity with a `K > 0` mutation control, Lemma C's
  inequality by exact in-window counting (96 windows, phase control fired
  62x, max ratio 3.667), the certified constants, and the Thue-Morse
  subsumption counts. Required: the six `PASS A:`-`PASS F:` lines
  (including `500/500 exact pair equalities, mutation detected 422/422`
  and `96 (word,N) windows`) and `PASS resolve_check`.

- `q2_repeat_excess.py <out>/q2_repeat_excess_report.json` — literal
  two-sided divisibility `2^F 3^P | z_t - z_s` on Thue-Morse cylinder
  orbits through 256 blocks, steering-prefixed tails, and 200 generic
  planted two-sided repeats, with past/future-context over-extension and
  sign mutations required to fail. Required:
  `PASS repeat-excess: 12 contexts, 18 divisibility checks`.

One further driver is standalone, run directly rather than by `main.py`
(~10 seconds; its report defaults to the system temporary directory, never
under `evidence/`):

- `explicit_witness.py [REPORT_JSON]` — Theorem PB4's finite legs in exact
  integer arithmetic: the structure of `xi*` (zeros isolated, zero gaps
  strictly increasing), the at-most-one-zero agreement lemma, the
  anti-agreement bound, the certified-`gamma = 13211/10^5` run-bound sweep
  returning `C0 = 35367/2500` exactly over 981,400 cases, the `n = 32`
  tail threshold, the PB3-constant certificate `3^12 > 2^19` with
  `floor(10^6 log2 3) = 1584962`, and the exhibited collision's exact
  clocks `(N_300, D_240) = (1050, 600)`. Required: `EXPLICIT WITNESS PASS`.

All scopes are finite identity and census checks only; no driver asserts an
infinite exclusion and none carries an L528 conclusion.
