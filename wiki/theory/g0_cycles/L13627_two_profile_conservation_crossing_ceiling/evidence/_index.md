---
name: theory/g0_cycles/L13627_two_profile_conservation_crossing_ceiling/evidence
desc: |
  Exact integer, Fraction, and 256-bit flint.arb verification suite for
  L13627: 1 <= x <= 1024 peak check, closed-form constant enclosures
  (B = 7/4 and Remark b_e = 1), direct F(r) bounds through r = 500,
  (T1)-(T2) and L328 auxiliary bounds, crossing-vector and two-profile
  telescoping checks on 15 real orbit windows, separated-scale exact
  integer reverse-diagonal 2-adic determinants (s = 2, 3, 4) with
  singular control, and exact s = 2 certification of F_(9/4)(1) and
  psi(45) > 0 > psi(44).
tags: []
sources: []
created: 2026-12-07T10:45:41Z
updated: 2026-12-09T06:54:00Z
---

# theory/g0_cycles/L13627_two_profile_conservation_crossing_ceiling/evidence

[[theory/g0_cycles/L13627_two_profile_conservation_crossing_ceiling/_index|..]]

[[theory/g0_cycles/L13627_two_profile_conservation_crossing_ceiling/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13627_two_profile_conservation_crossing_ceiling/evidence/main.py

Exit status 0 means every check passed. Both default and `--quick` runs
complete in under one second under `python -O`. All crossing-vector
identities, the integer 3-adic bound `3^(e_0) <= 3^mu H`, and
separated-scale determinants use exact Python `int` and `Fraction`
arithmetic; the logarithmic 3-adic conservation inequality
`x_(s-2) <= 1 - mu_1 + log_2(s)/L_H + delta_om`, all logarithms, and
all real inequalities use 256-bit `flint.arb` ball arithmetic. The
program reads no external files and writes no files.

**What is checked.**

1. **Exhaustive `1 <= x <= 1024` check and `b_e = 5855/10000`.** Direct
   exact iteration confirms every `1 <= x <= 1024` reaches `1` under `T`
   with maximum iterate `125252 < 2^17`, and exact integer arithmetic
   verifies `1538^10000 < 1025^10000 * 2^5855`.
2. **Closed-form constants (`B = 7/4` and Remark `b_e = 1`).** 256-bit
   `flint.arb` enclosures verify `9.65524 < A < 9.65525`,
   `5.40322 < C < 5.40323`, `1/C > 0.18507`, realizable
   `R_2 + R_3 <= R_sum`, all auxiliary bounds, and the Remark constants
   at `b_e = 1` (`C(1) < 5.59`, `L_(H,hi)(1) * 7/4 < 4.87`, `2 C(1) + 1 < 13`).
3. **Analytic prefactor, `F(r)` through `r = 500`, and `(T1)`-`(T2)`.**
   Verifies `F(r) < (r + 1)^20 e^(A r + 98)` for `r = 2..500`
   (`r = 2..100` with `--quick`), cross-checking cumulative sums against
   direct sums for `r <= 15`, plus `(T1)`, `(T2)`, and `L328 -> h_0`
   auxiliary bounds.
4. **Real orbit windows and separated-scale determinants.** On 15 real
   Collatz orbit windows (both with and without omitted runs), verifies
   exact partial sums, exact 3-adic conservation `3^(e_0) <= 3^mu H` and
   `x_(s-2) <= 1 - mu_1 + log_2(s)/L_H + delta_om`, toll elimination,
   and full two-profile `u_(k,v) >= -d_(k,v)` and telescoping. On
   separated-scale nontrivial windows from `2^1500 + 27`, exact
   `Fraction` determinants for `s = 2, 3, 4` confirm nonzero determinant
   and exact reverse-diagonal 2-adic valuation, paired with a singular
   duplicate-row negative control.
5. **Exact `s = 2` (`B_2 = 9/4`, `q = 1`, 242 types) certification.**
   Certifies `F_(9/4)(1) < 2.18 * 10^18` and `psi(44) < 0 < 1.63 * 10^17 < psi(45)`.

**What the run cannot show.** The checks do not rerun Theorem 3.1 of
Evertse and Ferretti (2013) or `L328`; the theorem rests on the written
proof and those published inputs.
