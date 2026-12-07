---
name: theory/g0_cycles/L13629_circular_factor_complexity_cycle_ceilings/evidence
desc: |
  Exact Fraction/integer and 256-bit flint.arb verification suite for
  L13629: Part 1 checks on positive rational Sturmian cycles (21, 13)
  and (241, 152), 3x - 1 twin control cycles through 5 and 17,
  hypothesis-necessity controls for delta >= 0 and kappa >= 1, and
  256-bit arb certification of the four unconditional cycle ceilings
  K <= 180, 2745, 1043, 9482 < 12276.
tags: []
sources: []
created: 2026-12-07T10:45:41Z
updated: 2026-12-07T10:45:41Z
---

# theory/g0_cycles/L13629_circular_factor_complexity_cycle_ceilings/evidence

[[theory/g0_cycles/L13629_circular_factor_complexity_cycle_ceilings/_index|..]]

[[theory/g0_cycles/L13629_circular_factor_complexity_cycle_ceilings/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13629_circular_factor_complexity_cycle_ceilings/evidence/main.py

Exit status 0 means every check passed. Both default and `--quick` runs
complete in under one second under `python -O`. Rational and `3x - 1`
cycle checks use exact Python `int` and `Fraction` arithmetic; all four
effective `K` ceilings and derivative checks use 256-bit `flint.arb`
ball arithmetic. The program reads no external files and writes no files.

**What is checked.**

1. **Positive rational Sturmian cycle controls `(21, 13)` and `(241, 152)`.**
   Builds the exact rational cycle from the balanced (Christoffel) word,
   verifies `p_w^circ(m) = m + 1` for `m in {1, 2, 5, n - 2}`, and
   confirms exact 2-adic divisibility `2^m | D_cyc (x_j - x_u)` on
   repeated factors (showing how integrality is the load-bearing input
   of Part 1).
2. **`3x - 1` twin cycle controls.** Replays the exact cycles through
   `5` (`n = 3, K = 2`) and `17` (`n = 11, K = 7`), verifying
   `2^n < 3^K` (negative margin) and `K <= 7 < 180`.
3. **Hypothesis-necessity controls.** Demonstrates explicit witness
   tuples showing why `delta >= 0` (else `delta k <= delta p` reverses
   at `k = 0`) and `kappa >= 1` (else `m = floor((n - 1 - C_0)/kappa)`
   can reach `n`, exiting `1 <= m < n`) are required in Part 2.
4. **256-bit `flint.arb` certification of all four Part 2 ceilings.**
   Certifies `LHS(K_max) < RHS(K_max)`, `LHS(K_max + 1) > RHS(K_max + 1)`,
   strictly positive derivative `(LHS - RHS)' > 0` for all `K >= K_max + 1`,
   `theta * 12276 > kappa + C_0 + 1`, and `K_max < 12276` for all four
   classes (`K_max = 180, 2745, 1043, 9482`).

**What the run cannot show.** Part 2 inherits `L328`, `L13496` Lemma
4.1(i), and `L13628` Part 1's unconditional floor `K >= 12276`.
