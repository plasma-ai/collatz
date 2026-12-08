---
name: theory/spine_potential/L13678_effective_l13533_l13632_occupation_cascade
desc: |
  Flagship effective Route 4(a) occupation cascade from L13653 via L13677(a):
  100% effective L13533(a),(c)-(e), L13583 (beta = 9273/10000), flagship
  L13632(a)-(f) (beta = 9219/10000, eta = 781/10000, beating L980 by
  +0.028055...), L13503 and L13504(a) with L13635(a)-(b) parameterized by
  explicit residence-onset X_res, and upgraded effective 9219/10000
  L13626(a)-(b) and L13628(2a)-(2c) with flat-cycle decay > 1/152.
tags: []
sources: []
id: L13678
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13653).
  Let B(r, R, d, n) be the threshold function of L13653 and Lambda(r, R, S_0, delta, L)
  the hyperplane bound of L13677(a) with S_0 = {2, 3}. Every threshold and
  constant below is explicitly computable from L13653:
  (a) EFFECTIVE L13533(a),(c)-(e) AND SIMULTANEOUS BLOCK LENGTHS:
  (a1) For every integer d >= 1 and reals C, c > 0, L13533(a) holds for all
  X >= X_1(d, C, c) := exp((1 + B(d + 1, d + 2, 1, ceil(2*C/c))*(1 + ln 6))/c).
  (a2) For L13632's dual spectral menu (273 Base-2 pairs from L13630 and 11
  Base-3 triples from L13631), explicit simultaneous finite block lengths are
  b_2 = 4 * 10^9 and b_3 = 2 * 10^9, with piece-pair constant C* <= 2^(8 * 10^9)
  and Lipschitz constant Lambda' <= 3 in L13609(e).
  (a3) Given any finite dual menu (b_2, b_3, Z_2, Y_3, K, L, e) and regularity
  tuple (t, delta, P_0, D, N) satisfying L13533(4.1), L13533(c) and L13609(e)
  hold for every integer h >= h_0 := max(h_sub, h_elem) (explicitly determined
  from X_1(d_max, 3*L, t*rho/2) and elementary parameters). In particular,
  choosing t = 10^(-8), delta = 10^(-20), P_0 = 2 * 10^10, D = 8 * 10^30,
  N = 512 * 10^66 yields explicit thresholds h_0^(9219) for L13632, h_0^(9273)
  for L13583, and h_0^(L13533) for L13533(d)-(e) (giving explicit constants
  C_half^eff = max(168, 2^(2*h_0^(L13533)), 2^(3*10^9)) in L13533(d) and
  (8/5)^(2*h_0^(L13533)) in L13533(e)).
  (b) FLAGSHIP EFFECTIVE L13632(a)-(f) AND L13583: Put beta = 9219/10000,
  eta = 781/10000, and C_eff = 2^(h_0^(9219) + 9219/10000). Because the smooth
  Step-3 induction majorant M_9219(h) is strictly decreasing for h >= 20 and
  satisfies M_9219(150000) < 5024/10000 < 1, all six clauses L13632(a)-(f)
  hold with explicit constant C_eff (beating L980's effective eta* = 0.050044...
  by +0.028055...), including paid-excursion slope 781/9219 > 1/12 with
  explicit c_m^eff = ln((27/8)*B_m*C_eff^(10000/9219)). Similarly, all clauses
  of L13583 hold at beta = 9273/10000 with explicit C_eff^(9273) = 2^(h_0^(9273) + 9273/10000).
  (c) EFFECTIVE L13503, L13504(a), AND L13635(a)-(b): By L13677(a) at r = 2,
  R = 3, the two-variable separation lemma of L13503 Lemma 7.1 and L13504
  Lemma 6.1 holds for all X >= max(4^(2/c), (2*Lambda(2, 3, {2, 3}, c/(2*C), 0))^(1/c)),
  making all thresholds (X_0, z_0) of L13503(a)-(c) explicitly computable and
  making Y_0(R, eta) of L13504(a) (and L13504(b)-(c)) effectively computable.
  Consequently, for every fixed eps > 0 and every residence witness with
  explicit residence-onset threshold X_res beyond which D_0 <= delta_0(eps)*N,
  both clauses of L13635(a)-(b) (omega = 10000/19219 > 13/25,
  tau = 14219/19219 < 37/50) hold for all witness scales
  X >= X_0(eps, c, X_res) with effectively computable X_0(eps, c, X_res).
  (d) EFFECTIVE AND EXPONENT-UPGRADED 9219/10000 L13626(a)-(b) AND L13628(2a)-(2c):
  (d1) With explicit P_inf^eff = exp(C_eff * 2^(9219/10000) / (3*(1 - 2^(-781/10000)))),
  L13626(a)-(b) hold effectively at upgraded exponent 9219/10000:
  #T_{r, W}(n) <= C_eff * (n * P_inf^eff)^(9219/10000) * 2^((9219/10000)*(W - r + O(r)*log_2 3))
  and max_{0 <= k <= N} E(k) >= (10000/9219)*log_2((N + 1)/C_eff) - log_2(n * P_inf^eff).
  (d2) For the union P of all nontrivial positive T-cycles and F(V) = #(P cap [1, V]),
  the smooth majorant M_cyc(h) satisfies M_cyc(10^6) < 3385/10000 < 1/2 and
  2^((nu - beta)*10^6) < 10^(-19) < 1/2, so with explicit
  C_1^eff = 2^((781/10000)*h_0^(9219) + 9219/10000): F(V) <= C_1^eff * V^(9219/10000)
  for all V >= 1; sum_{z_C >= Z} eta_C <= (2500*C_1^eff / (781*ln 2)) * Z^(-781/10000)
  for all Z >= 1; and every flat nontrivial cycle C with K odd points satisfies
  eta_C <= (2500*(C_1^eff)^(10000/9219)/(781*ln 2))*(2*log_2(2*K)/K)^(609961/92190000),
  with 609961/92190000 = 0.0066163466... > 1/152. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13653, L13677, L118, L328, L980, L12950, L13496, L13503, L13504, L13528, L13531, L13533, L13583, L13595, L13609, L13617, L13626, L13628, L13630, L13631, L13632, L13635]
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T06:51:05Z
---

# theory/spine_potential/L13678_effective_l13533_l13632_occupation_cascade

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13678_effective_l13533_l13632_occupation_cascade/_proof|_proof]]: Complete proof of L13678: effective L13533(a),(c)-(e), explicit b_2, b_3,
C*, Lambda', and h_0, flagship effective L13632(a)-(f) and L13583,
effective L13503/L13504(a)/L13635(a)-(b), and effective upgraded
9219/10000 L13626(a)-(b) and L13628(2a)-(2c).

[[theory/spine_potential/L13678_effective_l13533_l13632_occupation_cascade/evidence/_index|evidence/]]: Verification suite for L13678 checking primitive scaling and Z[1/5] control,
explicit b_2, b_3, C*, Lambda', L13533(4.1) across L13632, L13583, and
L13533(d)-(e), smooth induction majorants M_9219 and M_cyc, exact rational
exponents, L13635 thresholds, and 3x - 1 finite-cycle controls.

***

## Significance and scope

Unconditionally, the Route 4(a) occupation exponent cascade (`L13533` -> `L13583` -> `L13632` -> `L13635` / `L13626` / `L13628(2)`) inherited a single non-effective Subspace-theorem call in `L13533(a)` (plus a 2-variable Subspace call in `L13503`/`L13504`), leaving the sharpest effective occupation exponent stuck at `L980`'s `1 - H_2(log_3 2) = 0.050044...`. By feeding `L13677(a)` (from provisional `L13653`) into `L13533(a)` and `L13503`/`L13504`, and making every previously existential finite block length (`b_2, b_3`), piece constant (`C*`), regularity threshold (`h_0`), and induction threshold (`150000`, `10^6`) completely explicit, `L13678` renders the entire Route 4(a) cascade 100% effective:

- **Flagship effective occupation exponent:** `beta = 9219/10000`, `eta = 781/10000`, improving the best effective occupation saving over `L980` by `+0.028055...`.
- **Upgraded effective union-of-cycles and tame-count bounds:** Lifts `9219/10000` effectively to both `L13626(a)-(b)` and `L13628(2a)-(2c)`, raising the effective flat-cycle decay exponent to `609961/92190000 > 1/152`.
- **Honest scope:** Because `d_max = D^N P_0` has tower-4 scale, `h_0^(9219)` proves effective computability rather than brute-force numerical exhaustibility; `L13635(a)-(b)` remains parameterized by the user-supplied residence-onset threshold `X_res` when `D_0 = o(N)`.

## Dependency roles

- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]] ([[../library/alpoge_2026_diophantine_statements/effective_subspace|library result page]]) and [[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]] (Clause (a)) supply the effective Subspace hyperplane bound replacing the ineffective Corvaja-Zannier calls in `L13533(a)`, `L13503`, and `L13504`.
- [[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533]], [[theory/spine_potential/L13609_base3_dual_submultiplicative_moments/_index|L13609]], [[theory/spine_potential/L13630_base2_spectral_transfer_operator/_index|L13630]], [[theory/spine_potential/L13631_base3_spectral_transfer_operator/_index|L13631]], [[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_index|L13583]], and [[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632]] supply the dual-spectral regularity and Step-3 occupation framework (alongside [[theory/g0_cycles/L118_joint_local_blindness/_index|L118]], [[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980]], [[theory/spine_potential/paid_excursion/L12950_entropy_visit_bound/_index|L12950]], [[theory/spine_potential/L13528_starts_above_floor_counts/_index|L13528]], [[theory/spine_potential/L13531_two_parity_windows_half_floor/_index|L13531]], and [[theory/spine_potential/L13595_face_freeze_collapse_and_l528_equivalences/_index|L13595]]).
- [[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index|L13503]], [[theory/g2_divergence/L13504_wide_band_endpoint_count/_index|L13504]], [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]], [[theory/g2_divergence/L13617_parametric_fixed_lag_return/_index|L13617]], and [[theory/g2_divergence/L13635_spectral_fixed_lag_return_9219/_index|L13635]] supply the band-endpoint and fixed-lag return framework in Clause (c).
- [[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496]], [[theory/spine_potential/L13626_quantitative_tame_count_and_adaptive_obstruction/_index|L13626]], and [[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628]] supply the tame-count and union-of-cycles arguments upgraded to `9219/10000` in Clause (d).

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/L13678_effective_l13533_l13632_occupation_cascade/evidence/main.py
```

Both default and `--quick` runs complete in under 2 seconds.

## Current standing

Proved, tier 0 — **provisional conditional theorem**. Depends on the unreleased statements-only import `L13653` from `statements_only.tar.gz`, treated as proved for conditional research while its proof remains unreleased. The deduction from `L13653` via `L13677(a)` survived independent fresh-context hostile verification.

## Roadmap

- [ ] Upgrade standing if and when proofs for `L13653` are released and independently verified.
- [ ] Investigate whether any finite-dimension effective refinement can narrow the regularity parameter `d_max` while preserving `beta = 9219/10000`.
