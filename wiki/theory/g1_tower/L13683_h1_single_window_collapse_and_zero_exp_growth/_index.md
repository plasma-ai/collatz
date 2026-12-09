---
name: theory/g1_tower/L13683_h1_single_window_collapse_and_zero_exp_growth
desc: |
  Single-window hop collapse from L13653 upgrading L13493 and L13494 from
  liminf to uniform all-late-anchor limsup <= 20.398796..., proving zero
  exponential anchor-height growth lim (log h_{c_r})/r = 0 and
  limsup h_{c_{r+k}}/h_{c_r} <= 13.517493... on every divergent positive
  H1 orbit, all-windows depth-ratio rate, and exact conditional scaling
  barrier for full L527.
tags: []
sources: []
id: L13683
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13653).
  Let T be the shortcut Collatz map, alpha = log_2 3, B(r, R, d, n) the
  threshold function of L13653, and use the L13493 anchor coordinates
  d_i = v_2(x_{c_i} + 1), G_i = c_{i+1} - (c_i + d_i), K_i = G_i + d_{i+1},
  N = sum_{i=0}^{k-1} K_i, and h = log_2(x_{c_0} + 1). Put
  lam_* := (1 - 3*alpha/5)^(-1) = 20.398796...
  (a) SINGLE-WINDOW MIN-HOP COLLAPSE: Fix integer k >= 2 and real lam > lam_*.
  Set eta := (1/2)*(1 - 3*alpha/5 - 1/lam) > 0 (e.g., eta(100) > 1/100 and
  eta(21) > 1/1500 with ceil(1/eta(21)) = 1426 <= 1500), n_lam := ceil(1/eta),
  and N_0(k, lam) := max(1000*(k + 1)*log_2(2*k + 2),
  (1000/(999*ln 2))*B(k + 1, k + 2, 1, n_lam)*(1 + ln 6)). Then every single
  k-hop window c_0 < ... < c_k on any positive integer T-orbit satisfying
  2*G_i < 3*d_{i+1} (0 <= i < k), N >= lam*h, and N > N_0(k, lam) obeys
  min_{0 <= i < k} K_i <= 1 + 4^(k + 1)*(k + 2)^2 / ln 2.
  (b) UNIFORM ALL-LATE-ANCHOR LIMSUP UPGRADE OF L13493 AND L13494: On every
  divergent positive integer T-orbit satisfying H1 (all pd depths a_t -> inf
  over all pd times, equivalently Q_r -> inf along successive pd anchors
  c_0 < c_1 < ..., forcing d_r -> inf and 2*G_r < 3*d_{r+1} by L577(E), L1453,
  and L13494), for every fixed k >= 2,
  limsup_{r -> inf} (K_r + K_{r+1} + ... + K_{r+k-1}) / h_{c_r} <= lam_* = 20.398796...
  (c) ZERO EXPONENTIAL ANCHOR-HEIGHT GROWTH AND ALL-WINDOWS DEPTH RATE ON
  EVERY H1 ORBIT: On every divergent positive H1 orbit:
  (c1) For every fixed k >= 2,
  limsup_{r -> inf} h_{c_{r+k}} / h_{c_r} <= alpha + (alpha - 1)*lam_* = 13.517493... < 14,
  and consequently lim_{r -> inf} (log h_{c_r}) / r = 0 (no divergent positive
  H1 orbit can have h_{c_r} >= c^r along any subsequence for any c > 1).
  (c2) Putting k_r := floor((ln ln h_{c_r}) / (10 * ln ln ln h_{c_r})), for
  every sufficiently late pd anchor c_r,
  min_{1 <= j <= k_r} d_{r+j} < 21 * h_{c_r} / k_r = O(h_{c_r} * ln ln ln h_{c_r} / ln ln h_{c_r}).
  (d) EXACT L13653 SCALING BARRIER ON THE LOG-DEPTH FAMILY: On the log-depth
  family (d_j = floor(log_2(j + 1)) + 6, h_{c_r} = Theta(r), plateau length
  M_d = 2^(d - 6), ln rad(m_r) = Theta(r)), Clauses (a)-(c) hold with
  exponential slack (lim (log h_{c_r})/r = 0 and d_r ~ log_2 r << h_{c_r}/ln ln h_{c_r}),
  while L13653's double-exponential singleBound
  B(r, R, 1, n) >= 2^((16*(2*r + 1))^(3*r + 70)) caps direct k-hop S-unit
  elimination rank at k <= O((ln ln N)/(ln ln ln N)) << M_d (already at
  k = 10, r = 11, n = 99, log_2 log_2 B(11, 12, 1, 99) > 952). [map: shortcut T]
status: proved
tier: 0
depends_on: [L13653, L577, L593, L599, L1453, L13493, L13494, L13622]
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/g1_tower/L13683_h1_single_window_collapse_and_zero_exp_growth

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13683_h1_single_window_collapse_and_zero_exp_growth/_proof|_proof]]: Complete proof of L13683: single-window summation-by-parts hop collapse
from L13653, uniform all-late-anchor limsup <= 20.398796..., zero
exponential anchor-height growth lim (log h_{c_r})/r = 0, all-windows
depth-ratio rate, and exact conditional scaling barrier for full L527.

[[theory/g1_tower/L13683_h1_single_window_collapse_and_zero_exp_growth/evidence/_index|evidence/]]: Verification suite for L13683 checking sharp constants lambda_* = 20.398796...
and height ratio 13.517493..., real-orbit L13493 prefix sums, summation by
parts, and K_{i*} <= v_2(y_{i*} - y_{i*+1}), lambda = 21 margin > 1/750,
3x - 1 cycle negative control, and k = 10 double-exponential dimension barrier.

***

## Significance and scope

Unconditionally, `L13493` and `L13494` used Evertse–Schlickewei subspace-counting (`exp(1000 k)` exceptional subspaces) to obtain only `liminf` bounds along a subsequence of pd anchors. Conditionally on provisional `L13653`, each admissible `k`-hop window yields a single explicit hyperplane whose summation-by-parts 2-adic valuation collapses `min_{i < k} K_i`:

- **Kills ALL exponential-height `H1` towers:** Upgrades `L13493` and `L13494` from `liminf` to uniform all-late-anchor `limsup <= 20.398796...` for every fixed `k >= 2`, forcing `limsup h_{c_{r+k}}/h_{c_r} <= 13.517493... < 14` and hence `lim_{r -> inf} (log h_{c_r})/r = 0`.
- **All-windows depth-ratio rate:** Upgrades `L13494`'s `liminf` depth-ratio rate to every sufficiently late pd anchor window of length `k_r = floor((ln ln h_{c_r})/(10 ln ln ln h_{c_r}))`.
- **Sharp barrier on the log-depth family:** Confirms that `log_depth_case` (`h_{c_r} = Theta(r)`, `d_r ~ log_2 r`) survives Clauses (a)–(c) effortlessly and that direct `k`-hop `L13653` elimination is capped at `k <= O((ln ln N)/(ln ln ln N)) << M_d`; for the broader inventory across all 41 provisional Alpöge statements, see [[theory/wall/L13706_alpoge_41_statement_coverage_and_global_pillar_obstructions/_index|L13706]].

## Dependency roles

- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]] ([[../library/alpoge_2026_diophantine_statements/effective_subspace|library result page]]) supplies the effective hyperplane bound at dimension `r = k + 1` in Clause (a).
- [[theory/g1_tower/L13493_increasing_hop_window_count/_index|L13493]] and [[theory/g1_tower/L13494_pd_depth_lnln_rate/_index|L13494]] (Clauses `(P3)–(P4)`), together with [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] and [[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453]], supply the elementary window vector `z`, prefix-sum 2-adic identity `v_2(P_i) = S_i`, and `H1` pd-anchor inequality `2 G_r < 3 d_{r+1}`.
- [[theory/g1_tower/L593_first_attainer_financing_law/_index|L593]], [[theory/g1_tower/L599_record_skeleton_package/_index|L599]], and [[theory/g1_tower/L13622_lyapunov_clearance_density_and_drift/_index|L13622]] supply the financing and drift context audited in the Clause (d) scaling barrier.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13683_h1_single_window_collapse_and_zero_exp_growth/evidence/main.py
```

Both default and `--quick` runs complete in under 2 seconds.

## Current standing

Proved, tier 0 — **provisional conditional theorem**. Depends on the unreleased statements-only import `L13653` from `statements_only.tar.gz`, treated as proved for conditional research while its proof remains unreleased. The deductions in this card survived independent fresh-context hostile verification.

## Roadmap

- [ ] Upgrade standing if and when proofs for `L13653` are released and independently verified.
- [ ] Attack the remaining linear-height `log_depth_case` regime (`h_{c_r} = Theta(r)`) via dimension-free carry cancellation rather than growing-rank `L13653`.
