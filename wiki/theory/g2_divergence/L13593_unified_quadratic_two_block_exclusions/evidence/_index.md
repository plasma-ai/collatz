---
name: theory/g2_divergence/L13593_unified_quadratic_two_block_exclusions/evidence
desc: |
  Exact integer/Fraction and 256-bit flint.arb verification for L13593:
  block maps, fixed points, K_Delta, v_*, L1206 y = 2(x + 5) transform,
  the unified 2-adic series identity mod 2^250 in both minority
  directions, and certified height-floor slopes for L1206, L9960, and
  L9400.
tags: []
sources: []
created: 2026-12-07T09:15:13Z
updated: 2026-12-07T09:15:13Z
---

# theory/g2_divergence/L13593_unified_quadratic_two_block_exclusions/evidence

[[theory/g2_divergence/L13593_unified_quadratic_two_block_exclusions/_index|..]]

[[theory/g2_divergence/L13593_unified_quadratic_two_block_exclusions/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13593_unified_quadratic_two_block_exclusions/evidence/main.py

Exit status 0 means every check passed. Both default and `--quick` runs
take under one second. All block maps, fixed points, invariants, and
2-adic series checks run in exact Python `int`/`Fraction` arithmetic;
slope bounds are certified in 256-bit `flint.arb` ball arithmetic. The
program reads no external files and writes no files.

**What is checked.**

1. **Exact block maps and invariants.** Computes `(O_a, L_a, C_a)`,
   `D_a > 0`, `x^*_a`, `K_Delta`, and `v_*` directly from the binary
   block words of `L1206`, `L9960`, and `L9400`, verifies all table
   values and `x^*_0 != x^*_1`, and checks the `L1206` coordinate
   identity `2(B_a(x) + 5) = (3^(O_a)/2^(L_a)) * 2(x + 5) + 3`.
2. **Master 2-adic series identity in both directions.** Compares exact
   backward block composition against (2.1) modulo `2^250` (`2^120`
   with `--quick`) on the quadratic sequence `{k^2 + 1}` for `L1206`,
   `L9960`, and `L9400` in both `B_0`-majority and `B_1`-majority
   orientations.
3. **256-bit `flint.arb` height-floor slopes.** Certifies
   `(8/5) L_a > O_a log_2 3` and the printed `(p, s) = (2, 1)` slopes
   (`> 0.359` and `> 0.356` for `L1206`, `> 0.339` for `L9960`,
   `> 0.292` for `L9400`).

**What the run cannot show.** Irrationality and asymptotic height
floors rest on the written proof and `L13592`; finite modular checks
confirm the block parameters, 2-adic series identity, and slope
constants.
