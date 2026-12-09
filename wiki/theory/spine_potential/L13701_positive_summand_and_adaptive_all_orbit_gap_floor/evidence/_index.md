---
name: theory/spine_potential/L13701_positive_summand_and_adaptive_all_orbit_gap_floor/evidence
desc: |
  Exact integer, Fraction, and floating-point verification suite for L13701:
  positive-summand (rho + 1)-term orbit identity and bounds on 44 real
  windows, C = 3 (3/10) threshold at N_0 = 2^(2^(10^4)), exact coefficient
  0.0623351... > 1/17, adaptive all-orbit constant 0.3521880375... > 7/20
  and finite threshold T_0(n), and three-site positive-integrality/+1-sign
  negative controls.
tags: []
sources: []
created: 2026-12-08T06:30:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/spine_potential/L13701_positive_summand_and_adaptive_all_orbit_gap_floor/evidence

[[theory/spine_potential/L13701_positive_summand_and_adaptive_all_orbit_gap_floor/_index|..]]

[[theory/spine_potential/L13701_positive_summand_and_adaptive_all_orbit_gap_floor/evidence/main.py|main.py]]: Executable verification suite (4 checks) for `L13701`.

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/spine_potential/L13701_positive_summand_and_adaptive_all_orbit_gap_floor/evidence/main.py

Exit status 0 means all checks passed. Both the default run and `--quick`
complete in under one second using exact Python integer, `Fraction`, and
`math` arithmetic. The program reads no external files and writes no files.

**What is checked.**

1. **Clause (a) positive-summand $(\rho + 1)$-term identity (1 check).**
   Verifies $2^N(x_N + 1) = X_0 + \sum_{j=1}^\rho X_j$ with every $X_j > 0$,
   the `(E1)` upper bound on $E_N$, $\|X\|_\infty \le 3^N(a + 1)$,
   $\prod_{j=1}^\rho [X_j]_{\{2,3\}} < 2^{E_N}$, and
   $b(x_N) < b(a) + (\alpha - 1) N + 1$ across 44 windows (11 seeds, up to
   40-bit integers).
2. **Clauses (b)–(c) finite thresholds and adaptive all-orbit rate (2 checks).**
   Verifies exact `(2 - alpha)/3 - (alpha^2 + alpha/3)/40 = 0.0623351... > 1/17`,
   the $C = 3$ rate `3/10` at `N_0 = 2^(2^(10^4))` across
   $\log_2\log_2 N \in [10^4, 10^9]$, the asymptotic all-orbit constant
   `1 / (3 log_2(1 + alpha^2 - alpha)) = 0.3521880375... > 7/20`, the floor
   height ratio `< 0.972`, and the finite threshold
   `T_0(n) = max(b(n)^(10^4), 2^(2^(10^7)))`.
3. **Clause (d) optimality and negative controls (1 check).** Verifies exact
   `4/7 -> 2/7 -> 1/7` multiplier `32/11 > 2`, the exact period-65 rational
   cycle `1^41 0^24` of denominator `Q = 2^65 - 3^41`, and the `3x - 1` cycle
   `{5, 7, 10}`.

**What the run cannot show.** The provisional statements-only import `L13653`
(via `L13677`) is assumed as a hypothesis for Clauses (a)–(c); this script
verifies the exact orbit identities, finite threshold inequalities, adaptive
partition ratios, and negative controls.
