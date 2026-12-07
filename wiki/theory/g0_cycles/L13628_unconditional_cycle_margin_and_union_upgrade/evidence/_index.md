---
name: theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/evidence
desc: |
  Exact integer, Fraction, and 256-bit flint.arb verification suite for
  L13628: self-contained mod-2^16 descent sieve on 1 <= x < 2^24,
  exact K >= 12276 floor, 3q class-count lemma and L13496(a) constants,
  dual independent exact-Fraction 8-multiplier absorbing-barrier
  certificates for f in {24, 68, 71}, Part 2 exponents, and controls.
tags: []
sources: []
created: 2026-12-07T10:45:41Z
updated: 2026-12-07T10:45:41Z
---

# theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/evidence

[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|..]]

[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/evidence/main.py

Exit status 0 means every check passed. The default full run takes about
19 seconds under `python -O`; `--quick` takes about 6 seconds. All sieve
steps, `3q` class counts, absorbing-barrier dynamic programs, and
piecewise mass integrals use exact Python `int` and `Fraction`
arithmetic; logarithms (`ln 2`, `log_2 3`) use 256-bit `flint.arb` ball
arithmetic. The program reads no external files and writes no files.

**What is checked.**

1. **Exhaustive `1 <= x < 2^24` verification.** Verifies every
   `1 <= x < 2^16` directly, applies the exact mod-`2^16` affine descent
   sieve (`2114/65536` surviving classes), and checks every surviving
   `x = 2^16 m + r` (`1 <= m <= 255`, `539070` starts).
2. **Exact `K >= 12276` floor.** Certifies
   `min_(1 <= K <= 12275) (ceil(K theta) - K theta) / K` in
   `(3.48054995e-8, 3.48054996e-8)` (at `K = 11611`) strictly above
   `1 / (3 * 2^24 ln 2) in (2.86637e-8, 2.86638e-8)`.
3. **`3q` class-count lemma and `L13496(a)` constants.** Exhaustive
   exact check of `2q = 2(M/3)` non-multiples of `3` per residue class
   mod `2^j` (`j = 1..7`, `M in {3, 9, 15, 21}`), plus exact integer
   re-checks of `L13496(a)` and tail `200 (3 * 2^460)^(-1/20) < 25/2^20`.
4. **Dual independent exact-`Fraction` 8-multiplier certificates.**
   Builds the `J_MAX = 460`, `BARR_SPAN = 80` certificate over
   `M in {3, 9, 15, 21, 27, 33, 39, 45}` by two independent `min_o`
   routines (bisection vs. linear search), asserts exact agreement, and
   certifies `f = 24` (`< 2.75190 < 4 ln 2`, `sum eta_C < 0.99254 < 1`),
   `f = 68` (`< 0.41840`, `< 0.15091 < 4/25 < 1/6`), and `f = 71`
   (`< 0.37050`, `< 0.13363 < 1/7`). In `--quick`, runs `f = 24` by both
   constructions; full runs all three floors.
5. **Part 2 exponents and negative controls.** Exact rational checks of
   `beta = 9273/10000`, `eta = 727/10000`, `528529/92730000 > 1/176`,
   and `H_2(log_3 2) in (0.949955, 0.949956)`, plus controls verifying
   that the trivial cycle `{1, 2}` has margin `> 1/4` and the `3x - 1`
   cycles through `5` and `17` have negative margin `2^n < 3^K`.

**What the run cannot show.** `(H68)` and `(H71)` are external
hypotheses used only in clauses `(1b)` and `(1c)`, and Part 2 inherits
the non-effective threshold of `L13533` clause (c).
