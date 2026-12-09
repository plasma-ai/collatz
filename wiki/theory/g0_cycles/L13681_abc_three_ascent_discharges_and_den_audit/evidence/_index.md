---
name: theory/g0_cycles/L13681_abc_three_ascent_discharges_and_den_audit/evidence
desc: |
  Exact int/Fraction and 256-bit flint.arb verification suite for L13681:
  L10347 exponent algebra and 4-way optimality hierarchy, L10321 minimal
  n = 5 slack and explicit box constants (< 80, < 121), concrete L10321
  tuple check, and DEN(c, C) negative controls (prime conductor |Delta|=139
  and shallow r_j = 1 abc vacuity).
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/g0_cycles/L13681_abc_three_ascent_discharges_and_den_audit/evidence

[[theory/g0_cycles/L13681_abc_three_ascent_discharges_and_den_audit/_index|..]]

[[theory/g0_cycles/L13681_abc_three_ascent_discharges_and_den_audit/evidence/main.py|main.py]]: Executable verification suite for `L13681`.

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/g0_cycles/L13681_abc_three_ascent_discharges_and_den_audit/evidence/main.py

Exit status 0 means every check passed. Both default and `--quick` runs complete in under 2 seconds.

**What is checked.**

1. **Clause (a) (`L10347` & 4-way optimality):** Verifies exact integer exponent algebra (`2634, -18, -525, 265, 720`, `1584/18 = 88`, `720/18 = 40`) and the strict 4-way `log_2(kappa)` hierarchy across `L13637`, `L13669`, `L13638`, and `L13636`.
2. **Clause (b) (`L10321` minimal `n = 5` box):** Certifies in 256-bit `flint.arb` that `n = 4` fails (`s_{b,4} < 0`), `n = 5` gives `s_{b,5} > 0.009398`, `s_{c,5} > s_{b,5}`, `(3/4)/s_{b,5} < 80`, and `-(C_tot + 1/2)/s_{b,5} < 121`, plus a concrete tuple check `(a, b, c, e, f) = (1, 2, 2, 2, 2)`.
3. **Clause (c) (`DEN(c, C)` controls):** Verifies prime conductor `|Delta| = 139` with `rho(w_17) = 17 * 139` (`q = 1`) on `3x - 1`, exact shallow `r_j = 1` radical witness `s = 5, y = 11, z = 1` (`rad(32 * 1 * 33) = 66 > 33`), and exact `L13653` thresholds `E(2, 2, 1, 0) > 7e148` and `E(2, 3, 1, 0) > 7e154`.

**What the run cannot show.** The provisional statements-only imports listed in `L13681` have unreleased proofs and are assumed as premises.
