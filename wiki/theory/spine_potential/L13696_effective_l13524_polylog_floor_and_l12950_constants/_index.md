---
name: theory/spine_potential/L13696_effective_l13524_polylog_floor_and_l12950_constants
desc: |
  Conditional on provisional Alpoge statement L13653, slashes the L13524(d)
  polylogarithmic floor exponent c_A by more than 35.9% to
  (A + 2) / eta_nu = 12.793541...(A + 2) with zero +1 additive bit loss and
  a 100% effective constant, derives a > 2.80x sharper Stieltjes reciprocal
  tail and explicit N^(13/12) threshold for L13632, gives orbit-independent
  explicit constants for L12950 (both unconditional and conditional),
  parameterizes L13495 by its H1-modulus c_r, and completes a 15-card
  effective-upgrade sweep audit.
tags: []
sources: []
id: L13696
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13653).
  (a) EFFECTIVE SHARPENED L13524(d) POLYLOGARITHMIC FLOOR (from L13653,
  L13678, L13524, L13528, L13533, L13609, L13632):
  Let h_0^(9219) >= 200 be the explicit integer threshold of L13678 for the
  certified L13632 dual menu (L = 44/25, p_0 = 15773/25000, e = 10^(-6),
  nu = 5761472256199 / 6250000000000 = 0.92183556099184 < 9219/10000), and
  set eta_nu := 1 - nu = 488527743801 / 6250000000000 = 0.07816443900816 >
  781/10000. For every real kappa > 0 and A > 0, define
  c_A^new := (A + 2) / eta_nu = 12.793541...(A + 2) < 10000(A + 2)/781,
  lambda_kappa := (25 * eta_nu * ln 2 / 176) * kappa,
  H_0(A, kappa) := max(2^(ceil(h_0^(9219) / c_A^new)) + 1,
  ceil((88 / (25 * kappa * ln 2)) * (h_0^(9219) + 2) + 2), 5),
  K_1(A, kappa) := 24 * 2^(A + 2) / (1 - 2^(-eta_nu)) +
  12 * ((A + 3) / (e * lambda_kappa * ln 2))^(A + 3), and
  C_L13524(d)^eff(A, kappa) := 2^(H_0(A, kappa)) / min(2 * (ln 2)^(-A),
  (e / A)^A) + 4 * K_1(A, kappa) * ((2 A / e)^A + (2 ln 2)^A).
  Then for every real X >= 2, the number N_(kappa, A)^high(X) of integers
  1 <= n <= X admitting an L13524 witness (s, y) (0 <= s <= 10.46 log n,
  y = C^s(n) >= 3, C^k(y) >= y for 1 <= k <= kappa log n) with
  C^i(n) >= (log_2 n)^(c_A^new) for all 0 <= i <= s satisfies
  N_(kappa, A)^high(X) <= C_L13524(d)^eff(A, kappa) * X * (log X)^(-A),
  eliminating the +1 additive bit loss and reducing c_A by 35.97...% from
  unconditional (A + 2) / eta_Terras + 1 = 19.982226...(A + 2) + 1.
  (b) EXPLICIT STIELTJES TAIL AND N^(13/12) THRESHOLD FOR L13632 (from
  L13653, L13678, L13632):
  With beta = 9219/10000, eta = 781/10000, and
  C_eff = 2^(h_0^(9219) + 9219/10000) from L13678, every pairwise-distinct
  positive shortcut T-orbit segment (x_0, ..., x_M) (or infinite divergent
  orbit (x_t)_(t >= 0)) satisfies, for every real s > beta and V >= 1,
  sum_(t >= 0) x_t^(-s) <= (s / (s - beta)) * C_eff and
  sum_(t >= 0, x_t > V) x_t^(-s) <= (s / (s - beta)) * C_eff * V^(-(s - beta))
  (giving 10000/781 * C_eff at s = 1, > 2.80x sharper than dyadic summation),
  and for every s >= 0 and N >= N_(13/12) := ceil(C_eff^(40000/51)) (with
  s + N <= M on a finite segment of length M),
  max_(s <= t <= s + N) x_t >= ((N + 1) / C_eff)^(10000/9219) >= N^(13/12).
  (c) EXPLICIT ORBIT-INDEPENDENT CONSTANTS FOR L12950 AND L13495
  H1-MODULUS PARAMETERIZATION (from L13653, L13678, L6000, L12950, L13495):
  (c1) Unconditionally (without L13653), at alpha = 17/27, theta = 20/21,
  and C_(20/21) := 2^(1481 + 20/21), every positive coefficient survivor of
  source m in L12950 satisfies B_m <= m * exp(7 * C_(20/21)) and
  Pi_m(H) >= (1/20) log(H + 1) - c_(m, 20/21)^uncond for all H >= 0 with
  c_(m, 20/21)^uncond := log((27/8) * m * C_(20/21)^(21/20)) + 7 * C_(20/21).
  (c2) Conditional on L13653, at beta = 9219/10000 (slope 781/9219 > 1/12),
  B_m <= m * exp((10000/2343) * C_eff) and
  Pi_m(H) >= (781/9219) log(H + 1) - c_m^eff for all H >= 0 with
  c_m^eff := log((27/8) * m * C_eff^(10000/9219)) + (10000/2343) * C_eff.
  (c3) Unconditionally, set p := 1 / log_2 3, q := (p - 2/5) / (3/5),
  l_1 := -log_2 q, l_0 := -log_2(1 - q), s^* := (3/5) H_2(q) =
  0.5768506779..., and K_H1 := p (l_1 - l_0) + (3/5) l_1. For any divergent
  positive shortcut orbit satisfying H1 and every real eps > 0 with r :=
  ceil(2 / eps) and explicit modulus c_r := #{t >= 0 : t is pd and d_t < r},
  both clauses of L13495 hold at s^* with explicit thresholds
  X_0(eps, c_r) := 2^(L_X(eps, c_r)) and
  L_0(eps, c_r) := floor(X_0(eps, c_r)^(s^* + eps)), where
  L_X(eps, c_r) := max(200, 4 (A_eps + 1) / eps,
  (4 / s^*) log_2 max(2, 32 (K_H1 + l_1 c_r + r + 2))) and
  A_eps := 1 + (2 + r)(s^* + eps/2).
  (d) 15-CARD EFFECTIVE-UPGRADE SWEEP AUDIT (covering L13524, L12950,
  L13632, L13495, L13580, L13581, L13582, L13567, L13553, L13555, L13564,
  L13522, L13506, L13516, L13535):
  Classifies which effective upgrades succeed under L13653 (Clauses (a)-(c)
  and hypothesis removal for L13580-L13582 via L13697), which cards are
  already 100% effective unconditionally (L13580-L13582, L13567, L13553,
  L13555, L13564, L13522), and the exact walls (3x - 1 finite positive
  cycles at d = 3 / log(4/3) = 10.4281... on L13524(c), open H1 modulus
  c_r on L13495, and the growing-dimension double-exponential wall of
  L13653 on L13506, L13516, L13535).
status: proved
tier: 0
depends_on: [L118, L328, L6000, L12950, L13495, L13506, L13516, L13522, L13524, L13528, L13533, L13535, L13553, L13555, L13564, L13567, L13580, L13581, L13582, L13609, L13632, L13653, L13677, L13678, L13697]
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/spine_potential/L13696_effective_l13524_polylog_floor_and_l12950_constants

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13696_effective_l13524_polylog_floor_and_l12950_constants/_proof|_proof]]: Proof of L13696: Regime I and Regime II effective L13524(d) sharpening,
Tonelli/Stieltjes reciprocal tail and N^(13/12) threshold for L13632,
unconditional and conditional explicit L12950 constants, L13495
H1-modulus parameterization, and 15-card effective-upgrade sweep audit.

[[theory/spine_potential/L13696_effective_l13524_polylog_floor_and_l12950_constants/evidence/_index|evidence/]]: Exact Fraction and floating-point verification suite (12 checks) for
L13696: exact eta_nu = 488527743801/6250000000000, > 35.9% c_A reduction,
Regime I/II L13528(a) and absorption bounds, Stieltjes vs. dyadic tail
ratio (> 2.80x), N^(13/12) exponent 40000/51, unconditional L12950
k_0 = 1481 induction, L13495 H1-modulus grid, and 3x - 1 wall checks.

***

**Conditional on provisional Alpöge statement `L13653`, this card slashes the `L13524(d)` polylogarithmic floor exponent $c_A$ by $35.97\dots\%$ with a 100% effective constant, sharpens `L13632` reciprocal tails by $> 2.80\times$ with an explicit $N^{13/12}$ threshold, eliminates all orbit-dependent constants in `L12950` (both unconditionally and conditionally), parameterizes `L13495` by its `H1` modulus $c_r$, and audits 15 downstream cards for effective-upgrade reach and sharp walls.**

## Significance and scope

In `L13524(d)`, the unconditional proof stops at Terras horizon $h - 1$ via
`L118`, capping the entropy saving at
$\eta_{\mathrm{Terras}} = 1 - H_2(1/\log_2 3) = 0.05004447281\dots$ and
forcing $c_A = (A + 2)/\eta_{\mathrm{Terras}} + 1 = 19.982226\dots(A + 2) + 1$
with an ineffective $O_{A, \kappa}(\cdot)$ constant. Because `L13524(d)`
enforces $m \ge (\log_2 n)^{c_A} \to \infty$, it excludes all finite positive
cycles of $3x - 1$, allowing `L118` to be replaced by `L13678`'s effective
`L13533(c)` + `L13609(e)` bound at horizon $L = 44/25$ on every consecutive
$2^h$-block. This simultaneously eliminates the $+1$ additive bit loss,
reduces $c_A$ to $12.793541\dots(A + 2)$ (dropping $c_1$ from
$60.946680\dots$ to $38.380624\dots$), and yields a closed-form effective
constant $C_{L13524(d)}^{\mathrm{eff}}(A, \kappa)$.

Clauses (b) and (c) close every remaining ineffective constant across
`L13632`, `L12950`, and `L13495`: Tonelli/Stieltjes integration cuts the
`L13632(d)` reciprocal-sum constant from dyadic $35.9538\dots C_{\mathrm{eff}}$
to exact $\frac{10000}{781} C_{\mathrm{eff}} = 12.804097\dots C_{\mathrm{eff}}$,
gives the explicit $N^{13/12}$ threshold $N_{13/12} = \lceil C_{\mathrm{eff}}^{40000/51} \rceil$,
and removes all orbit-dependent `L6000` carry constants $B_m$ in `L12950`
both unconditionally (at $\theta = 20/21$, $k_0 = 1481$) and conditionally
(at $\beta = 9219/10000$, slope $781/9219 > 1/12$). On `L13495`, the
explicit formula $X_0(\varepsilon, c_r)$ shows that non-effectivity stems
purely from the open `H1` horn (`L527`), not from Diophantine ineffectivity.

## Dependency roles

- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]],
  [[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]],
  and [[theory/spine_potential/L13678_effective_l13533_l13632_occupation_cascade/_index|L13678]]:
  supply the explicit threshold $h_0^{(9219)} \ge 200$ and effective
  constant $C_{\mathrm{eff}} = 2^{h_0^{(9219)} + 9219/10000}$ for
  `L13533(c)`, `L13609(e)`, and `L13632`.
- [[theory/g2_divergence/L13524_finite_horizon_criterion/_index|L13524]],
  [[theory/spine_potential/L13528_starts_above_floor_counts/_index|L13528]],
  [[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533]],
  [[theory/spine_potential/L13609_base3_dual_submultiplicative_moments/_index|L13609]],
  [[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632]],
  and [[theory/g0_cycles/L118_joint_local_blindness/_index|L118]]:
  provide the finite-horizon witness framework, starts-above-floor counts,
  and dual spectral menu upgraded in Clauses (a)–(b).
- [[theory/spine_potential/paid_excursion/L12950_entropy_visit_bound/_index|L12950]],
  [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]],
  and [[theory/g1_tower/L13495_h1_residence_exponent/_index|L13495]]:
  supply the paid-excursion carry product and `H1` residence propositions
  made explicit in Clause (c).
- [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]],
  [[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|L13506]],
  [[theory/g2_divergence/L13516_one_ratio_digit_hypothesis/_index|L13516]],
  [[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522]],
  [[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|L13535]],
  [[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|L13553]],
  [[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555]],
  [[theory/g2_divergence/L13564_terminal_gap_even_step_floor/_index|L13564]],
  [[theory/g2_divergence/L13567_least_violation_suffix_and_matched_orbits/_index|L13567]],
  [[theory/g2_divergence/L13580_v2_subexponential_gap_floor/_index|L13580]],
  [[theory/g2_divergence/L13581_v2_cycle_full_period_gap_floor/_index|L13581]],
  [[theory/g2_divergence/L13582_rational_long_gap_floors_and_rf_c0_witness/_index|L13582]],
  and [[theory/spine_potential/L13697_effective_bounded_gap_rfc0_and_all_rational_gap_floor/_index|L13697]]:
  audited in Clause (d) (with `L13697` conditionally removing the `(V2)` and denominator-cap hypotheses of `L13580`–`L13582`).

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root:

```sh
uv run --no-sync python -O wiki/theory/spine_potential/L13696_effective_l13524_polylog_floor_and_l12950_constants/evidence/main.py
```

Both the default run and `--quick` execute all 12 checks in under one second.

## Current standing

Proved conditionally, tier 0. Clauses (a), (b), and (c2) carry **provisional
conditional standing** on the statements-only import `L13653` (via `L13678`),
while Clauses (c1), (c3), and the barrier classifications of Clause (d) hold
unconditionally.

## Roadmap

- [ ] Re-evaluate conditional standing once proofs for `L13653` are publicly
      released and audited.
- [ ] Replace $h_0^{(9219)}$ with any sharper effective `L13533(c)` threshold
      if a smaller dual-menu exponent $\nu$ is certified.
