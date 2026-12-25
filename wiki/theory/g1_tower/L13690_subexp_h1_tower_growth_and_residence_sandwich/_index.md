---
name: theory/g1_tower/L13690_subexp_h1_tower_growth_and_residence_sandwich
desc: |
  Quantitative sub-exponential H1 tower growth, dual super-logarithmic pd-anchor
  density, sharp all-windows depth rate, and two-sided L13633 running-orbit
  residence sandwich from L13653 via coarse-skip anchor merging and a convex
  stopping-time potential, with zero depth-rate assumption on H1.
tags: []
sources: []
id: L13690
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13653).
  Let T be the shortcut Collatz map, y_t = x_t + 1, h_t = log_2 y_t,
  alpha = log_2 3 = 1.5849625007..., and let B(r, R, 1, n) be the L13653
  singleBound threshold.
  (a) GENERALIZED AGGREGATE-STRETCH SINGLE-WINDOW COLLAPSE (ARBITRARY ANCHOR
  SUBSEQUENCES): Fix an integer k >= 2 and reals theta in (0, 1/alpha),
  lambda > 0, gamma > 0 with mu := 1 - 1/lambda - alpha*theta > 0. Put
  C_{gamma, lambda} := alpha + alpha/gamma + 1/lambda,
  n_win := ceil(C_{gamma, lambda} / mu),
  C_hop(k) := 1 + 4^(k+1)*(k+2)^2 / ln 2, and
  N_0(k, lambda, gamma, theta) := max(1000*(k+1)*log_2(2*k+2),
  (1000/(999*ln 2))*B(k+1, k+2, 1, n_win)*(1 + ln 6)). Let
  c'_0 < c'_1 < ... < c'_k be any strictly increasing sequence of (not
  necessarily consecutive) anchors on any positive integer T-orbit, with
  depths d'_i = v_2(x_{c'_i} + 1), banks m'_i = (x_{c'_i} + 1)/2^(d'_i),
  stretches G'_i = c'_{i+1} - (c'_i + d'_i) >= 1, hop lengths
  K'_i = G'_i + d'_{i+1} >= 2, and total hop length N' = sum_{i=0}^{k-1} K'_i.
  If sum_{i=0}^{k-1} G'_i <= theta*N', N' >= max(lambda*log_2 m'_0, gamma*d'_0),
  and N' > N_0(k, lambda, gamma, theta), then min_{0 <= i < k} K'_i <= C_hop(k).
  (b) SUB-EXPONENTIAL H1 TOWER CEILINGS, DUAL PD-ANCHOR COUNT, AND ALL-WINDOWS
  DEPTH RATE (ZERO DEPTH-RATE ASSUMPTION): Let x_t = T^t(x_0) be any divergent
  positive integer orbit satisfying H1, with successive present-dominated (pd)
  anchors c_0 < c_1 < ..., depths d_r -> infinity, stretches G_r, hop lengths
  K_r = G_r + d_{r+1}, and heights h_r := log_2(x_{c_r} + 1). Suppose
  limsup_{r -> infinity} G_r / K_r <= 1 - a_0 for some a_0 in [2/5, 1/alpha)
  (a_0 = 2/5 holds unconditionally on every H1 orbit by L13494 (P4)), and set
  lambda_*(a_0) := 1 / (1 - alpha*(1 - a_0)),
  Lambda_*(a_0) := 1 + (alpha - 1)*lambda_*(a_0)
  (at a_0 = 2/5: lambda_* = 20.398796..., Lambda_* = 12.932531... < 13). Then:
  (b1) For every fixed integer k >= 2, limsup_{r -> infinity} h_{r+k} / h_r
  <= Lambda_*(a_0) (at the unconditional H1 baseline a_0 = 2/5,
  conditionally on L13653: <= 12.932531... < 13).
  (b2) Both anchor height and anchor time obey the sub-exponential ceiling
  limsup_{r -> infinity} (ln h_r) / (r * ln ln r / ln r) <= 3*ln Lambda_*(a_0)
  and limsup_{r -> infinity} (ln c_r) / (r * ln ln r / ln r) <= 3*ln Lambda_*(a_0)
  (at a_0 = 2/5, conditionally on L13653: 3*ln Lambda_* = 7.679237... < 7.68).
  (b3) The pd-anchor counting function P(T) := #{r >= 0 : c_r <= T} obeys
  liminf_{T -> infinity} P(T) / ((ln T)*(ln ln T) / ln ln ln T)
  >= 1 / (3*ln Lambda_*(a_0)) (at a_0 = 2/5, conditionally on L13653:
  0.130221... > 1/8).
  (b4) For every epsilon in (0, 1), with delta := epsilon / (3*lambda_*(a_0))
  and k_r := floor((ln ln h_r) / ((3 + delta)*ln ln ln h_r)), every
  sufficiently late pd anchor c_r satisfies
  min_{1 <= j <= k_r} d_{r+j} < (3*lambda_*(a_0) + epsilon) * h_r * (ln ln ln h_r) / (ln ln h_r)
  (at a_0 = 2/5, conditionally on L13653: 3*lambda_* = 61.196389... < 61.2).
  (c) TWO-SIDED L13633 RUNNING-ORBIT RESIDENCE SANDWICH: Put
  H_r^orb := max_{0 <= t <= c_r} h_t.
  (c1) On every divergent positive H1 orbit (conditionally on L13653 at the
  unconditional L13494 (P4) baseline a_0 = 2/5, with the lower bound from
  L13633(b)/L13679), for every epsilon in (0, 10000/5711) and all
  sufficiently large r,
  (10000/5711 - epsilon)*log_2 r <= (10000/5711 - epsilon)*log_2 c_r
  <= H_r^orb <= exp((3*ln Lambda_* + epsilon) * r * (ln ln r) / ln r),
  where 10000/5711 = 1.751006... > 7/4 and 3*ln Lambda_* = 7.679237... < 7.68.
  (c2) If in addition limsup_{r -> infinity} G_r / d_{r+1} <= 709/541 = 1.310536...
  (corresponding to a_0 = 541/1250 = 0.4328, clearance Q_r >= (0.378927... + o(1))*d_{r+1}),
  then on any sequence of orbit rows (B_i, N_i) satisfying B_i = o(N_i) (in
  particular along maximizing residence rows whenever
  sigma := limsup_{X -> infinity} (log_2 R_n(X))/log_2 X > 0), the depth
  condition of L13611 holds at a_0 = 541/1250. Consequently, if either
  sigma = 0 or the maximizing residence rows (B_i, N_i) satisfy L13612's
  height hypothesis, then R_n(X) <= X^(4999/10000 + o(1)), and (conditionally
  on L13653) for every epsilon in (0, 10000/4999) and all sufficiently large
  r, the sandwich tightens simultaneously on both ends to
  (10000/4999 - epsilon)*log_2 r <= (10000/4999 - epsilon)*log_2 c_r
  <= H_r^orb <= exp((3*ln Lambda_*(541/1250) + epsilon) * r * (ln ln r) / ln r),
  where 10000/4999 = 2.000400... > 2 and 3*ln Lambda_*(541/1250) = 5.746872... < 5.75
  (fixed-k ratio <= 6.791176... < 6.8). [map: shortcut T]
status: proved
tier: 0
depends_on: [L13653, L13677, L13679, L13683, L577, L1453, L13493, L13494, L13495, L13611, L13612, L13622, L13633]
created: 2026-12-08T06:51:05Z
updated: 2026-12-24T10:51:36Z
---

# theory/g1_tower/L13690_subexp_h1_tower_growth_and_residence_sandwich

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13690_subexp_h1_tower_growth_and_residence_sandwich/_proof|_proof]]: Complete proof of L13690: coarse-skip single-window collapse on arbitrary
anchor subsequences, convex stopping-time potential Phi(y) = y ln y / ln ln y
for sub-exponential H1 height/time ceilings and dual pd-anchor density, sharp
all-windows depth rate 3*lambda_*, and two-sided L13633 residence sandwich.

[[theory/g1_tower/L13690_subexp_h1_tower_growth_and_residence_sandwich/evidence/_index|evidence/]]: Verification suite for L13690 checking sharp H1 constants at a_0 = 2/5 and
541/1250, non-consecutive coarse-skip telescoping and prefix sums on real
orbits, Case-A/Case-B stopping-time algebra, convex Lyapunov potential Phi(y),
dual pd-anchor inversion, delta = eps/(3*lambda_*) closure, and seed=47 control.

***

## Significance and scope

`L13683` established fixed-$k$ ratio $\alpha + (\alpha - 1)\lambda_* = 13.517493\dots$ and qualitative zero exponential growth $\lim_{r \to \infty} (\ln h_{c_r})/r = 0$ on divergent `H1` orbits. Introducing coarse-skip anchor merging and the horizon-capped convex stopping-time potential $\Phi(y) = y \ln y / \ln\ln y$ yields four strictly stronger quantitative ceilings with zero depth-rate assumption on $d_r \to \infty$:

- **Sharpened fixed-$k$ ratio (`12.932531... < 13`):** Separates $\log_2 m_0 = h_0 - d_0$ from $d_0$, cutting `L13683`'s `13.517493...` down to $\Lambda_* = 1 + (\alpha - 1)\lambda_*$.
- **Zero-extra-depth-rate sub-exponential height and time ceiling on `H1` (`7.679237... < 7.68`, conditional on `L13653` at the unconditional `a_0 = 2/5` baseline):** Rules out every `H1` tower with $h_{c_r} \ge \exp(r / (\ln r)^\gamma)$ ($\gamma \in [0, 1)$), and inverts to a super-logarithmic pd-anchor count $P(T) \ge (0.130221\dots - o(1))\frac{(\ln T)(\ln\ln T)}{\ln\ln\ln T} > 1/8$.
- **Sharp all-windows depth rate (`61.196389... < 61.2`) and two-sided `L13633` sandwich:** Cuts the all-windows constant from `210` down to $3\lambda_*$ and pairs the upper ceiling with the effective `L13679`/`L13633` lower bound on $H_r^{\mathrm{orb}} = \max_{0 \le t \le c_r} h_t$, tightening both ends simultaneously at $a_0 = 541/1250 = 0.4328$.
- **Honest scope on `L527` and `log_depth_case`:** Linear-height log-depth towers ($H_r^{\mathrm{orb}} = \Theta(r)$) still sit strictly inside $[2.0004\log_2 r,\; \exp(5.75\, r\ln\ln r / \ln r)]$ with residence $R_n(X) \approx (\log X)^2 \ll X^{4999/10000}$ and exponentially decaying `L13622(c)` even-step drift; closing `L527` on polynomial-growth towers requires a dimension-free mechanism beyond `L13653`.

**Residence below `1/2` without the height hypothesis:** [[theory/g1_tower/L15009_clearance_rate_quadratic_residence/_index|L15009 (tier 0)]] proves in its clause (d) that a divergent `H1` orbit with $\limsup G_r / d_{r+1}$ below `1.2141918...` has residence exponent below `1/2`, with no height hypothesis and no Subspace theorem (it writes $b_{r+1}$ for $d_{r+1}$). Clause (c2) allows the larger ratio `709/541 = 1.310536...`, but its exponent `4999/10000` needs `L13612`'s height hypothesis when $\sigma > 0$. The depth step and the residence bound of (c2) do not use `L13653`; the upper end of its sandwich does.

## Dependency roles

- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]] ([[../library/alpoge_2026_diophantine_statements/effective_subspace|library result page]]) and [[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]] supply the effective Subspace threshold `B(k+1, k+2, 1, n_win)`.
- [[theory/g1_tower/L13683_h1_single_window_collapse_and_zero_exp_growth/_index|L13683]] and [[theory/g2_divergence/L13679_effective_h1_multiblock_band_residence/_index|L13679]] supply the single-window collapse and effective `H1` band-residence baseline.
- [[theory/g1_tower/L13493_increasing_hop_window_count/_index|L13493]], [[theory/g1_tower/L13494_pd_depth_lnln_rate/_index|L13494]], [[theory/g1_tower/L13495_h1_residence_exponent/_index|L13495]], [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]], and [[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453]] supply the window vector identities, `2 G_r < 3 d_{r+1}`, and boundary depth bounds (`L13495` Lemma 3(i)).
- [[theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/_index|L13611]], [[theory/g2_divergence/L13612_height_horizon_sublinear_h1_residence/_index|L13612]], [[theory/g1_tower/L13622_lyapunov_clearance_density_and_drift/_index|L13622]], and [[theory/g2_divergence/L13633_spectral_h1_band_residence/_index|L13633]] supply the row-level depth-to-residence exponents `5711/10000` and `4999/10000` and the `log_depth_case` drift comparison.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13690_subexp_h1_tower_growth_and_residence_sandwich/evidence/main.py
```

Both default and `--quick` runs complete in under 2 seconds.

## Current standing

Proved, tier 0 — **provisional conditional theorem**. Depends on the unreleased statements-only import `L13653`, treated as proved for conditional research while its proof remains unreleased.

## Roadmap

- [ ] Upgrade standing if and when the proof of `L13653` is released and independently verified.
- [ ] Investigate dimension-free mechanisms capable of closing polynomial-growth `log_depth_case` towers ($H_r^{\mathrm{orb}} = \Theta(r)$) inside the two-sided sandwich.
