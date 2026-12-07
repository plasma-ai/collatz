---
name: theory/g2_divergence/L13592_golden_ratio_rectangular_tschakaloff_pade/evidence
desc: |
  256-bit flint.arb threshold enclosures and exact Fraction/integer
  verification of the rectangular Tschakaloff-Pade construction of
  L13592: vanishing range, exact 2-adic remainder valuation V_k,
  clearing multiplier Lambda_k, oddness of Q_hat_k, and norm bounds
  across seven parameter families including q = 2/3 and sub-unit 49/50.
tags: []
sources: []
created: 2026-12-07T09:15:13Z
updated: 2026-12-07T09:15:13Z
---

# theory/g2_divergence/L13592_golden_ratio_rectangular_tschakaloff_pade/evidence

[[theory/g2_divergence/L13592_golden_ratio_rectangular_tschakaloff_pade/_index|..]]

[[theory/g2_divergence/L13592_golden_ratio_rectangular_tschakaloff_pade/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13592_golden_ratio_rectangular_tschakaloff_pade/evidence/main.py

Exit status 0 means every check passed. Both default and `--quick` runs
take under two seconds. Threshold inequalities are certified in 256-bit
`flint.arb` ball arithmetic; all Padé polynomials, convolutions,
2-adic valuations, denominator clearing, oddness checks, and archimedean
bounds use exact Python `int`/`Fraction` and `flint.arb` arithmetic.
The program reads no external files and writes no files.

**What is checked.**

1. **Golden-ratio thresholds (256-bit `flint.arb`).** Certifies
   `0.979560696 < (log_2 3)/phi < 0.979560697`, `8/5 > log_2 3`
   (so `(p, s) = (2, 1)` works for all `alpha >= b`), and
   `144/89 > log_2 3` (at `(p, s) = (8, 5)` for `alpha/b = 49/50`).
2. **Exact rectangular Padé verification.** Across seven parameter
   families (`q = 2/3` at `(2, 1)` and `(3, 2)`, `q = 4/9`, `L1206`
   `2^17/3^11`, `L9960` `8/9`, `L9400` `128/243`, and sub-unit
   `alpha/b = 49/50` at `(8, 5)` — reduced `max_k` in `--quick`):
   verifies `Delta(p, s; alpha, b) > 0`, exact vanishing of
   `Q_(m,n) * T_q` at degrees `m + 1 <= l <= m + n`, exact valuation
   `V_k` at degree `m + n + 1`, strictly increasing valuations on the
   next three terms, exact integer clearing by `Lambda_k`, oddness of
   `Q_hat_k`, and certified `flint.arb` archimedean bounds using a
   rigorous lower bound on `c_q = (q; q)_infty`.

**What the run cannot show.** Irrationality and the asymptotic height
floor hold for all `k >= 1` by the written proof; finite checks verify
the algebraic Padé identities and bounds at small orders `k`.
