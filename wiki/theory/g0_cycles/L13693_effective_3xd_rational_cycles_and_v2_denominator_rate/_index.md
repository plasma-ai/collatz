---
name: theory/g0_cycles/L13693_effective_3xd_rational_cycles_and_v2_denominator_rate
desc: |
  Radical-aware effective 3x + d and bounded-denominator rational few-circuit
  cycle ceilings from L13653 (linear in 1 + ln rad(S_0), no (V2) needed), exact
  (V2) double-exponential denominator rate ln log_2 3 = 0.4605607... on L13578,
  and conditional audit of L13505, L13496, and L13628 under L13637, L13653,
  and L13655.
tags: []
sources: []
id: L13693
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13653, L13637, L13655).
  Set b := log_2(3/2), alpha := log_2 3 = 1.5849625007..., and
  Q := 1 + 2*b = 2*log_2 3 - 1.
  (a) LINEAR-IN-(1 + ln rad(S_0)) GENERALIZED S_0-UNIT EFFECTIVE EVERTSE THEOREM 2
  (FROM L13653): For any finite prime set S_0 containing {2, 3} with
  rad(S_0) := prod_{p in S_0} p >= 6 and S_0-free part
  [u]_{S_0} := |u|_inf * prod_{p in S_0} |u|_p, put
  B_0(r, n; S_0) := (1 + ln rad(S_0)) * singleBound(r, r + 1, 1, n) for r >= 2
  (and 0 for r = 1). Then for every r >= 1, epsilon in (0, 1], and
  x = (x_0, ..., x_{r-1}) in Z^r with no vanishing nonempty subsum,
  P_{S_0}(x) := (prod_{k=0}^{r-1} [x_k]_{S_0}) * |sum x_k|_2 / max_k |x_k|_2
  >= 2^(-c_0(r, epsilon; S_0)) * ||x||_inf^(-epsilon) with
  c_0(r, epsilon; S_0) <= (2 / ln 2) * B_0(r, ceil(1/epsilon); S_0).
  (b) EFFECTIVE 3x + d r-RUN AND BOUNDED-DENOMINATOR RATIONAL CYCLE CEILINGS
  (NO (V2) REQUIRED, FROM L13653 + L328): For any odd d >= 1, put
  T_d(y) = y/2 (y even), (3*y + d)/2 (y odd), h_d(y) := log_2(y + d),
  S_d := {2, 3} union {p | d}, and
  eps_{r, lam} := (lam - 1) / (r + (1 + (r + 1)*b)*lam) for r >= 2, lam > 1.
  Then for every odd integer y >= 1, the odd count D_r^(d)(y) of the first r
  maximal odd runs obeys
  D_r^(d)(y) < lam * h_d(y) + C_d(r, lam) with
  C_d(r, lam) := ((r + (1 + (r + 1)*b)*lam) / (r + 1 + (r + 1)*b)) * (2 / ln 2) *
  (1 + ln rad(6*d)) * singleBound(r, r + 1, 1, ceil(1/eps_{r, lam})).
  Putting A_0 := 143*Q / (10*b*ln 2),
  B_0(d, r) := (Q / b)*(log_2 d + 7.45 + (1/2)*C_d(r, 2)), and the monotone
  majorant B_bar_0(Q_den, r) replacing rad(6*d) by 6*Q_den and log_2 d by
  log_2 Q_den, every positive T_d-cycle (equivalently every positive rational
  T-cycle of odd denominator q | d, without (V2)) with K odd elements and m
  circuits satisfies K < 8*A_0^2 * Q^(2*m/r) + 2*B_0(d, r) * Q^(m/r) for all
  r >= 2; uniformly for all odd q <= Q_den and m < c*ln K (c > 0), with
  r_c := max(2, ceil(4*c*ln Q)), K < (8*A_0^2 + 2*B_bar_0(Q_den, r_c))^2.
  (c) EXACT (V2) DOUBLE-EXPONENTIAL DENOMINATOR RATE (FROM L13653 + L13581):
  For any sequence of (V2) positive rational T-cycles with m circuits, K_m odd
  elements, and reduced odd denominator q_m >= 1, if K_m >= c_0 * theta^m
  (c_0 > 0, theta > 1) then liminf_{m -> infinity} (ln log_2 q_m) / m >= ln theta.
  On every family attaining L13578(b)'s Simons-de Weger growth K_m >= c_0*alpha^m,
  combining with L13581(1) pins the exact rate
  lim_{m -> infinity} (ln log_2 q_m) / m = ln log_2 3 = 0.4605607...
  (d) CONDITIONAL AUDIT OF L13505, L13496, AND L13628 (UNDER L13637, L13653,
  L13655): Neither L13637 nor L13653 improves L13505(a)-(b) (exponential
  2^(-eps*n) loses to polynomial 2^(-53)*K^(-25/6)), and L13655 (RH) affects
  only the prime-counting factor in Lemma 4.1 (where Schoenfeld's RH error
  bound (1/(8*pi))*sqrt(h)*(ln h)^2 ~= 0.0121*h is weaker at h = 2^18 than
  both Dusart's unconditional 1 + 1/36260 and Schoenfeld's unconditional
  1.000081, and even deleting the entire PNT error shifts 25/6 by < 10^(-3)),
  without moving the 5/2 spread barrier. For L13496/L13628, L13653 upgrades
  asymptotic
  exponents (1/20 -> 781/10000 on sum eta_C, 1/380 -> 609961/92190000 > 1/152
  on flat cycles via L13678), while L13496(b)'s finite (H68) ceiling remains
  strictly owned by elementary L13496(a). [map: shortcut T]
status: proved
tier: 0
depends_on: [L13653, L13637, L13655, L13677, L13678, L13680, L328, L13496, L13499, L13505, L13578, L13581, L13628]
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/g0_cycles/L13693_effective_3xd_rational_cycles_and_v2_denominator_rate

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13693_effective_3xd_rational_cycles_and_v2_denominator_rate/_proof|_proof]]: Complete proof of L13693: linear-in-(1 + ln rad(S_0)) S_0-unit Effective
Evertse Theorem 2, effective 3x + d r-run and few-circuit cycle ceilings via
monotone majorant B_bar_0(Q_den, r), exact (V2) denominator rate ln log_2 3,
and conditional audit of L13505, L13496, and L13628.

[[theory/g0_cycles/L13693_effective_3xd_rational_cycles_and_v2_denominator_rate/evidence/_index|evidence/]]: Verification suite for L13693 checking 3x + d telescoping r-run identities and
d-cancellation in [Z_k]_{S_d}, high-precision epsilon algebra, sharp 3x + d
controls (d = 2^100 - 3 and d = 2^100 - 3^50), cycle-resolution inequalities,
exact (V2) rate ln log_2 3 = 0.4605607..., monotone rad(6q) majorant, and
L13505 / L13496 / L13628 comparisons.

***

## Significance and scope

`L13680` established effective few-circuit cycle ceilings for $3x + 1$ ($d = 1$). Specializing a self-contained Effective Evertse induction to the single distinguished place $T = \{2\}$ over an arbitrary finite prime set $S_0 \supseteq \{2, 3\}$ avoids the extra $(r - 1)(|S_0| + 1)$ factor of general-subset `L13677(b)`, keeping `L13653`'s hyperplane height ceiling completely independent of $S_0$ and canceling $1 + \ln\operatorname{rad}(S_0)$ identically in root dominance:

- **Arbitrary $3x + d$ and bounded-$q$ rational cycles (no `(V2)` needed):** Setting $S_d = \{2, 3\} \cup \{p \mid d\}$ eliminates $d$ identically from every toll $[Z_{i+1}]_{S_d} \le 2^{G_i} - 1$, yielding explicit few-circuit cycle ceilings linear in $1 + \ln\operatorname{rad}(6 d)$ (and monotone in $Q_{\mathrm{den}}$ via $\overline{B}_0(Q_{\mathrm{den}}, r)$), sharp against the 1-circuit family $d = 2^{2K} - 3^K$.
- **Exact `(V2)` double-exponential denominator rate (`0.4605607...`):** Pairing the $3x + q_m$ ceiling with `L13581(1)` pins $\lim_{m \to \infty} (\ln \log_2 q_m) / m = \ln \log_2 3 = 0.4605607\dots$ on every `L13578(b)` Simons–de Weger sharpness family.
- **Exact audit of `L13505` and `L13496`/`L13628`:** Clarifies why neither `L13637`, `L13653`, nor `L13655` (ERH) moves `L13505`'s $5/2$ spread barrier or `L13496(b)`'s finite `(H68)` bound, while `L13653` via `L13678` more than doubles the asymptotic flat-cycle exponent to `609961/92190000 > 1/152`.

## Dependency roles

- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]], [[theory/spine_potential/alpoge_2026_diophantine_statements/L13637_abc_inequality_rationals/_index|L13637]], and [[theory/spine_potential/alpoge_2026_diophantine_statements/L13655_extended_riemann_hypothesis/_index|L13655]] are the provisional statements-only imports, consumed via [[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]], [[theory/spine_potential/L13678_effective_l13533_l13632_occupation_cascade/_index|L13678]], and [[theory/g0_cycles/L13680_effective_few_circuit_cycles_and_crossover/_index|L13680]].
- [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] and [[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499]] supply the Rhin irrationality measure and few-circuit block recursion; [[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_index|L13578]] and [[theory/g2_divergence/L13581_v2_cycle_full_period_gap_floor/_index|L13581]] supply the `(V2)` Simons–de Weger family and `log_2 q_m < 273 m alpha^m` upper bound; [[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505]], [[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496]], and [[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628]] are the audited cycle-margin cards.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g0_cycles/L13693_effective_3xd_rational_cycles_and_v2_denominator_rate/evidence/main.py
```

Both default and `--quick` runs complete in under 2 seconds.

## Current standing

Proved, tier 0 — **provisional conditional theorem**. Depends on the unreleased statements-only imports `L13653`, `L13637`, and `L13655`, treated as proved for conditional research while their proofs remain unreleased.

## Roadmap

- [ ] Upgrade standing if and when proofs for `L13653`, `L13637`, and `L13655` are released and independently verified.
