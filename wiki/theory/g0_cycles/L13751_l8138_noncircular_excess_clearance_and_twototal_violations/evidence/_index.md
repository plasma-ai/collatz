---
name: theory/g0_cycles/L13751_l8138_noncircular_excess_clearance_and_twototal_violations/evidence
desc: |
  Zero-assert exact integer, Fraction, 256-bit flint.arb, and C++17
  verification suite for L13751 certifying all analytic exponents, 3x - 1
  pumping, congruence collapse, prime-P rational counterfamily, corrected
  3811/29 anchored run 18, y >= 2^319 threshold, exhaustive 1,370-trial global
  first floor violation (61, 34, 63), deep 14.106-bit witness
  (5, 582, 3743559068799), and exhaustive 2^32 C++17 empty-strip horizons
  across six endpoints.
tags: []
sources: []
created: 2026-12-10T01:26:00Z
updated: 2026-12-10T01:26:00Z
---

# theory/g0_cycles/L13751_l8138_noncircular_excess_clearance_and_twototal_violations/evidence

[[theory/g0_cycles/L13751_l8138_noncircular_excess_clearance_and_twototal_violations/_index|..]]

[[theory/g0_cycles/L13751_l8138_noncircular_excess_clearance_and_twototal_violations/evidence/main.py|main.py]]: Zero-assert exact integer, Fraction, 256-bit flint.arb, and C++17 verification driver for L13751.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g0_cycles/L13751_l8138_noncircular_excess_clearance_and_twototal_violations/evidence/main.py
```

Exit status 0 means every check passed. Default (full) mode finishes in under
ten seconds, and `--quick` finishes in under two seconds, using exact Python
integers, `Fraction`, 256-bit `flint.arb` arithmetic, and the two C++17 assets
in `assets/` compiled in a temporary directory.

**What is checked.**

1. **Non-circular word & clearance constants (Clauses `(a)`–`(b)`).** Certifies
   in 256-bit `flint.arb` the exponents $h = H_2(1/s) = 0.949955...$,
   $1/h = 1.0526808586...$, $\nu = 46363840400337/50000000000000$,
   $1/\nu = 1.0784266266...$, and $3(1/\nu - 1) = 0.2352798798... > 0.23527$,
   plus the $3 x - 1$ sign-contrast pumping construction into $0 < d < 2$ at
   $y = 5$ ($10 \le k \le 40$) and $y = 17$ ($200 \le k \le 230$).
2. **Congruence collapse, rational counterfamily, restricted-head count, and `3811/29` anchored run `18` (Clause `(c)`).**
   Verifies $R_r = 2^{a_r} R_{r + 1}$ across eight rational and signed cycle
   controls, verifies the balanced prime-$P$ rational counterfamily
   $y \eta > P / 6$ across all rotations for $P \in \{5, 7, 11, 13, 17, 31, 61\}$,
   certifies the restricted-head exponents $5/3 - s = 0.081704...$ and
   $5/3 - s + 15/1024 < 0.09636$ alongside $\binom{2 \ell}{\ell} \le 4^\ell$,
   checks the octave separation $(6 y + 1)/4 < (3 y + 1)/2$, and computes the
   exact `3811/29` anchored runs at $M = 8192$ ($D_{13} = 8.597059$), confirming
   longest anchored run `18` (laps `200..220`) and `73` anchored candidates
   (laps `200..272`).
3. **All-cycle pair exponent (Clause `(d)`).** Verifies the exact rational
   exponent $25 \nu / 6 = 3.86365336669475$ and the strong-induction contraction
   $(q + 1) 2^{\nu(\rho_0 h + 3 - h)} < 1/2$ at large $h$.
4. **Unconditional two-total core (Clause `(e)`).** Certifies the effective
   $y \ge 2^{319}$ credit bound ($L \ge 320 \implies K_y$ numerator
   $< 0.507813 < 1 < 3 \ln 2$), runs the exhaustive integer-bisection global
   first-violation search over $1 \le k \le 34$ (`1,370` source trials,
   `ymax(34) = 146`, unique hit `(61, 34, 63)`), replays `(61, 34, 63)`,
   `(23, 35, 31)`, `(23, 37, 27)`, `(5, 37, 47)` (confirming first violation
   at $y = 5$), and the deep `14.106`-bit violation `(5, 582, 3743559068799)`
   (`583` odd steps / `1549` ordinary steps to $1$), checks exact $2^{25}$ and
   $2^{32}$ horizon and lattice-suffix transitions for all six endpoints, and
   (in full mode) compiles and executes `assets/census.cpp` and
   `assets/descent.cpp` to certify zero strip hits across all six horizons
   through $2^{32}$ (`471`-step max halving time, $2^{32} - 2^{25}$ integers
   covered).

**What the run cannot show.** In `--quick` mode, `assets/census.cpp` and
`assets/descent.cpp` are compile-checked without executing the $2^{25}$ /
$2^{32}$ scans; run default (full) mode for the complete $2^{32}$ empty-strip
certificate. Asymptotic and universal quantifiers and the cited claims
(`L328`, `L13505`, `L13533`, `L13583`, `L13628`) rest on
[the proof page](../_proof.md) and the cited pages.
