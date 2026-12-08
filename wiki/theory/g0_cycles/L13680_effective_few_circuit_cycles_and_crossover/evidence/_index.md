---
name: theory/g0_cycles/L13680_effective_few_circuit_cycles_and_crossover/evidence
desc: |
  Exact int/Fraction and 256-bit flint.arb verification suite for L13680:
  r = 2 constant comparison (L13637 vs L13653, >10^114 gap), explicit M_c
  bound, optimal growing-m leading constant 6 ln Q in (4.6481, 4.6482),
  L13638 G_0 non-cancellation witness, and rational m = 2 negative control.
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T06:51:05Z
---

# theory/g0_cycles/L13680_effective_few_circuit_cycles_and_crossover/evidence

[[theory/g0_cycles/L13680_effective_few_circuit_cycles_and_crossover/_index|..]]

[[theory/g0_cycles/L13680_effective_few_circuit_cycles_and_crossover/evidence/main.py|main.py]]: Executable verification suite for `L13680`.

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/g0_cycles/L13680_effective_few_circuit_cycles_and_crossover/evidence/main.py

Exit status 0 means every check passed. Both default and `--quick` runs complete in under 2 seconds.

**What is checked.**

1. **`r = 2` constant comparison (`L13637` vs `L13653`):** Certifies in 256-bit `flint.arb` that `L13637` at `n = 6` achieves `lam_abc < 2`, `L13653` at `n = 8` achieves `lam_sub < 2`, and `log_10 E(2, 3, 1, 8) - 162 log_10 2 > 114`.
2. **Explicit `M_c` inequality:** Verifies `4 c ln m <= m/2 + 4 c ln(8 c) - 4 c` across `(c, m)` grid points.
3. **Growing-`m` leading constant:** Certifies `6 ln(2 log_2 3 - 1) in (4.648155, 4.648156)` in 256-bit `flint.arb`.
4. **Controls:** Verifies the `L13638` `SlopeTwoExplicit` `G_0 = 101` non-cancellation witness `3 a_0 + (2^101 - 1) = 2^102` and the rational `m = 2` negative control (`1^20 0 1 0^13`, `K = 21`, `x_0 < 2`).

**What the run cannot show.** The provisional statements-only imports `L13653`, `L13637`, `L13638`, `L13647`, `L13649`, and `L13674` have unreleased proofs and are assumed as premises.
