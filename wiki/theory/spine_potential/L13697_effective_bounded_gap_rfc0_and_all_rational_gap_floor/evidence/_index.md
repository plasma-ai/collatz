---
name: theory/spine_potential/L13697_effective_bounded_gap_rfc0_and_all_rational_gap_floor/evidence
desc: |
  Exact integer and Fraction verification suite (10 checks) for L13697:
  Master Elimination Lemma constants and L13653 Condition (1), inversion
  bounds for both 5 * Pi(rho) and 7 * Pi(rho), separated t = 0 merge
  regression checks for even rational starts, exact gap/even-step/terminal-gap
  identities across 9 rational families including L13582(3) witness
  32768/5921, and 1-circuit rational cycle optimality.
tags: []
sources: []
created: 2026-12-08T06:00:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/spine_potential/L13697_effective_bounded_gap_rfc0_and_all_rational_gap_floor/evidence

[[theory/spine_potential/L13697_effective_bounded_gap_rfc0_and_all_rational_gap_floor/_index|..]]

[[theory/spine_potential/L13697_effective_bounded_gap_rfc0_and_all_rational_gap_floor/evidence/main.py|main.py]]: Executable verification suite (10 checks) for `L13697`.

***

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/spine_potential/L13697_effective_bounded_gap_rfc0_and_all_rational_gap_floor/evidence/main.py

Exit status 0 means all 10 checks passed. Both the default run and `--quick`
complete in under one second using exact Python `int`, `Fraction`, and `math`
arithmetic. The program reads no external files and writes no files.

**What is checked.**

1. **Master Elimination Lemma constants and `L13653` Condition (1) (3 checks).**
   Verifies `(1 + ln 6) / ln 2 = 4.027657... < 4.03`,
   `(1 + log_3 2)(1 + ln 6) / ln 2 = 6.568826... < 7`, `sqrt(3) < 2`,
   `4^m (m + 1)^2 < B(m, m + 1, 1, 1)` for `m = 2..19`, and sum domination
   `N <= 5 * Pi(rho) * (1 + log_2 P_0)`.
2. **Double-exponential inversion for both `5 * Pi(rho)` and `7 * Pi(rho)` (1 check).**
   Verifies strict contradiction `< log_2 log_2 R` at `rho = floor(L / (7 log_2 L))`
   for `L` from `10^4` up to `10^15`.
3. **Separated `t = 0` merge regression checks for even starts (2 checks).**
   Verifies across 5 even rational starts (`e = 1` and `e >= 2`) that the
   individual-even-step merge at `(0, N - e)` produces `P_0 + q in (P_0, 2 P_0)`
   while dropping `|I_0|` from `e + 1` to `e`, and verifies the exact sum
   identity and rescue constant `< 4.03`.
4. **Exact gap, individual-even-step, and terminal-gap identities across 9 rational families (3 checks).**
   Tests `26847/5921` (`L13582(3)` witness `y_0 = 32768/5921`, `E_98 = 20`,
   ratio `1.0105...`), `4/7`, `1/5`, `1^41 0^24`, `2^10/(2^30 + 1)`, `27`,
   `31`, `5/3`, and `16/15` across multiple horizons `N`.
5. **1-circuit non-`(V2)` rational cycle optimality (1 check).** Verifies
   exact periodicity, reduced numerator `P_0 = 2^u (2^g - 1) / gcd(...)`,
   and `log_2 P_0 < n < (1 + alpha) log_2 P_0 + 1` across 6 1-circuit
   cycles (including `u = 2, g = 4` where `gcd = 5, P_0 = 12`).

**What the run cannot show.** The provisional statements-only import `L13653`
is assumed as a hypothesis for Lemma 1; this script verifies all algebraic
identities, merge branches, constant dominations, and inversion inequalities.
