---
name: theory/spine_potential/L13697_effective_bounded_gap_rfc0_and_all_rational_gap_floor
desc: |
  Conditional on provisional Alpoge statement L13653, absorbs (P_0, q) into
  a single linear form L_sum at fixed n = 1 to prove effective bounded-gap
  and bounded-even-step (RF_(c_0)) for every positive rational x_0 = a_0 / q
  with arbitrary odd denominator q (no (V2) hypothesis, no denominator cap),
  the first non-(V2) all-rational growing gap floor
  (1/7) * log_2 log_2 R / log_2 log_2 log_2 R, an optimal linear-in-log_2 P_0
  non-(V2) rational cycle period ceiling, and a critical-density dichotomy
  upgrading L13582(1).
tags: []
sources: []
id: L13697
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13653).
  Let x_0 = a_0 / q > 0 be any positive rational with odd denominator
  (a_0, q >= 1, q odd, gcd(a_0, q) = 1), put y_0 = x_0 + 1 = P_0 / q
  (P_0 = a_0 + q > q >= 1), alpha = log_2 3, and c_0 = 1 - log_3 2. Using
  the L13653 singleBound B(r, R, d, n) at fixed d = 1, n = 1, define for
  every integer m >= 0 and e >= 0 (with empty products equal to 1)
  Pi^*(m) := prod_(r=2)^(2 m) (B(r, r + 1, 1, 1) + 2),
  Pi(m) := prod_(r=2)^(2 m + 1) (B(r, r + 1, 1, 1) + 2), and
  Pi_even(e) := prod_(r=2)^(e + 1) (B(r, r + 1, 1, 1) + 2).
  For every integer horizon N >= 1, let e := E_N(x_0) be the even-step
  count and rho := rho_N(x_0) the maximal-gap count among
  x_0, ..., T^(N - 1)(x_0), with y_N = T^N(x_0) + 1 = P_N / q. Then:
  (a) EFFECTIVE BOUNDED-GAP AND BOUNDED-EVEN-STEP (RF_(c_0)) FOR ALL
  POSITIVE RATIONALS (NO (V2), NO DENOMINATOR CAP):
  c_0 N - E_N(x_0) <= 7 * min(Pi(rho), Pi_even(e)) * (1 + log_2 P_0) and
  P_N <= (2^(4.03 * min(Pi(rho), Pi_even(e)) * (1 + log_2 P_0)))^(1 + alpha).
  In particular, (RF_(c_0)) holds with explicit finite constant
  B_RF(m) := 7 * Pi(m) on every bounded-gap class {rho_N(x_0) <= m} and
  7 * Pi_even(E) on {E_N(x_0) <= E} across arbitrary odd denominators q.
  (b) INDIVIDUAL GAP-LENGTH, ODD-RUN-LENGTH, AND TOTAL HORIZON CEILINGS:
  Writing the alternating maximal odd runs and gaps of [0, N) as
  u_0, g_1, u_1, ..., g_rho, u_rho (u_0, u_rho >= 0, g_gamma >= 1), we have
  u_0 <= log_2 P_0 and, for every 1 <= gamma <= rho,
  g_gamma <= 4.03 * Pi^*(gamma) * (1 + log_2 P_0),
  u_gamma <= 4.03 * Pi(gamma) * (1 + log_2 P_0), and
  N <= 5 * Pi(rho) * (1 + log_2 P_0).
  (c) NON-(V2) ALL-RATIONAL GROWING GAP FLOOR AND RATIONAL CYCLE PERIOD
  CEILING:
  Set R := N / (1 + log_2 P_0) and R_0 := 2^(2^(10^4)). For every positive
  rational x_0 = a_0 / q > 0 and every N with R >= R_0,
  rho_N(x_0) >= (1 / 7) * (log_2 log_2 R) / (log_2 log_2 log_2 R).
  Consequently, every non-(V2) positive rational cycle of period n and m
  gaps per period (started at its least element x_0 = x_min, which is odd)
  satisfies n <= 5 * Pi(m) * (1 + log_2 P_0), matching the linear-in-log_2 P_0
  scaling of 1-circuit cycles x = (3^u - 2^u) / (2^(u + g) - 3^u) where
  log_2 P_0 < n < (1 + alpha) log_2 P_0 + 1.
  (d) ALL-RATIONAL CRITICAL-DENSITY DICHOTOMY (upgrading L13582(1)):
  For every positive rational x_0 = a_0 / q > 0 and every real Delta > 0
  with R_Delta := Delta / (1 + log_2 P_0) >= R_0, either
  E_N(x_0) >= c_0 N - Delta or
  rho_N(x_0) >= (1 / 7) * (log_2 log_2 R_Delta) / (log_2 log_2 log_2 R_Delta).
status: proved
tier: 0
depends_on: [L13580, L13581, L13582, L13653, L13677, L13685]
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/spine_potential/L13697_effective_bounded_gap_rfc0_and_all_rational_gap_floor

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13697_effective_bounded_gap_rfc0_and_all_rational_gap_floor/_proof|_proof]]: Proof of L13697: fixed-n = 1 pure-{2, 3}-unit linear-form Master
Elimination Lemma, separated t = 0 merge analysis for gap and
individual-even-step identities, Clauses (a)-(d), and negative/sign-twin
controls.

[[theory/spine_potential/L13697_effective_bounded_gap_rfc0_and_all_rational_gap_floor/evidence/_index|evidence/]]: Exact integer and Fraction verification suite (10 checks) for L13697:
Master Elimination Lemma constants and L13653 Condition (1), inversion
bounds for both 5 * Pi(rho) and 7 * Pi(rho), separated t = 0 merge
regression checks for even rational starts, exact gap/even-step/terminal-gap
identities across 9 rational families including L13582(3) witness
32768/5921, and 1-circuit rational cycle optimality.

***

**Conditional on provisional Alpöge statement `L13653`, this card absorbs $(P_0, q)$ into a single linear form $L_{\mathrm{sum}}$ over pure $\{2, 3\}$-unit vectors to establish effective bounded-gap `(RF_{c_0})`, the first non-`(V2)` all-rational growing gap floor, an optimal linear-in-$\log_2 P_0$ non-`(V2)` rational cycle period ceiling, and an all-rational critical-density dichotomy upgrading `L13582(1)`.**

## Significance and scope

In `L13580`–`L13582`, every rational gap or even-step floor either requires
the 2-adic valuation hypothesis `(V2)` (`L13580`, `L13581`) or restricts the
odd denominator to $\log_2 q \le 0.0033 N$ (`L13582`), while uniform
`(RF_{c_0})` remains open (`L13582(3)` certified $y_0 = 32768/5921$ crossing
ratio $1.0105\dots > 1$). Placing $q$ inside the $S$-unit vector itself
incurs a fatal $q^{2\rho}$ blowup in $\prod [X_i]_{\{2, 3\}}$.

This card resolves that obstruction by keeping the variable vector
$\mathbf{x}'$ a **pure $\{2, 3\}$-unit vector** and placing $(P_0, q, \dots, q)$
into the **single linear form** $L_{\mathrm{sum}}$ of affine height
$h_{\mathrm{aff}}(L_{\mathrm{sum}}) \le \log P_0$. That eliminates the
$q^{2\rho}$ factor completely and allows fixed-$n = 1$ `L13653` hyperplane
elimination over every positive rational $x_0 = a_0/q > 0$ with arbitrary
odd denominator $q$ (including $3 \mid q$, $1 < y_0 < 2$, and even starts
$t_1 = 0$).

## Dependency roles

- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]]
  and [[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]]:
  supply `EffectiveSubspace.Statement` at $d = 1, n = 1, T = \{2, 3\}$
  driving the Master Elimination Lemma.
- [[theory/spine_potential/L13685_effective_evertse_floors_and_superlog_gap_count/_index|L13685]]:
  establishes the integer and bounded-$q$ `L13653` floors extended here
  to arbitrary non-`(V2)` positive rationals without denominator cap.
- [[theory/g2_divergence/L13580_v2_subexponential_gap_floor/_index|L13580]],
  [[theory/g2_divergence/L13581_v2_cycle_full_period_gap_floor/_index|L13581]],
  and [[theory/g2_divergence/L13582_rational_long_gap_floors_and_rf_c0_witness/_index|L13582]]:
  supply the rational gap and terminal-gap identities, the `(V2)` baselines,
  and the `32768/5921` `(RF_{c_0})` witness.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root:

```sh
uv run --no-sync python -O wiki/theory/spine_potential/L13697_effective_bounded_gap_rfc0_and_all_rational_gap_floor/evidence/main.py
```

Both the default run and `--quick` execute all 10 checks in under one second.

## Current standing

Proved conditionally, tier 0. This card carries **provisional conditional
standing** on the statements-only import `L13653`. The exact rational gap,
individual-even-step, and terminal-gap identities, together with the
1-circuit optimality and $3x - 1$ sign-twin controls, hold unconditionally.

## Roadmap

- [ ] Re-evaluate conditional standing once proofs for `L13653` are publicly
      released and audited.
- [ ] Track whether any sharper $r$-dependence in effective Subspace Theory
      can push the growing-gap floor beyond $\log\log / \log\log\log$.
