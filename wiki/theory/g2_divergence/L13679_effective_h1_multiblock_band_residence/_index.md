---
name: theory/g2_divergence/L13679_effective_h1_multiblock_band_residence
desc: |
  Effective H1, multi-block, and width-8 band residence suite from L13653
  via L13677(a) and L13678(a1): 100% effective L13587 (explicit B_0),
  effective L13588 ((5/7) s* = 0.412036... < 1/2 with explicit B_sub) and
  orbit-modulus-effective L13613, 100% effective L13591 (width-8 shifted
  agreement gamma_shift(9/1000) = 0.499445... < 1/2), and effective L13611,
  L13612, and L13633 (5711/10000 unconditional > 7/4, 4999/10000 < 1/2 at
  a_0 = 541/1250).
tags: []
sources: []
id: L13679
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13653).
  Let Lambda(r, R, delta) := Lambda(r, R, {2, 3}, delta, 0) be the explicit
  hyperplane bound of L13677(a) over S_0 = {2, 3} with h(L) = 0, and let
  X_1(d, C, c) be the explicit L13533(a) threshold of L13678(a1).
  (a) EFFECTIVE L13587 (MULTI-BLOCK SUBSPACE SEPARATION): For every integer
  K >= 1 and reals C > 0, eps > 0, setting Lambda_k := Lambda(k + 1, k + 2, eps/(2*C))
  for 1 <= k <= K, L13587 holds with the explicit threshold
  B_0(K, C, eps) := max((log_2 K)/eps + 1, (2/eps)*(1 + eps/(2*C))*sum_{j=1}^K j*log_2(3*Lambda_j) + log_2(K*Lambda_K + 1)/eps + 2).
  (b) EFFECTIVE L13588 AND ORBIT-MODULUS-EFFECTIVE L13613:
  (b1) Fix K >= 1, beta in (0, 1), eps in (0, (1 - beta)/32), and let B_sub >= 1
  be an explicit onset modulus for the user-supplied sub-block sequence
  r_B = o(B) such that r_B <= eps*B for all B >= B_sub. Then L13588(a) holds
  for every B >= B_min(K, beta, eps, B_sub) := max(B_0(K, 6, eps/4), ceil(16/eps), B_sub).
  (b2) For every fixed cell count M >= 2, tolerance delta > 0, and
  user-supplied sequence r_B -> inf with r_B = o(B) equipped with an explicit
  upper modulus B_sub(eta) (r_B <= eta*B for B >= B_sub(eta)) and lower-growth
  modulus B_low(R_0) (r_B >= R_0 for B >= B_low(R_0)), L13588(b) holds with
  start count <= 2^(((5/7)*s* + delta)*B) for all
  B >= B_*(M, delta, B_sub, B_low) explicitly computable from
  B_min(M, 2/5, eps(M, delta), B_sub(eps(M, delta))), B_sub(eps(M, delta)/(16*M)),
  and B_low(ceil(16/eps(M, delta))), where (5/7)*s* = 0.412036... < 1/2.
  Similarly, for any K-block profile family satisfying L13588(c) equipped with
  explicit onset bounds B_sub(eps), B_fam(delta) (log_2 |F_B| <= (delta/3)*B),
  and B_word(delta) (log_2 W_max <= h*L + (delta/2)*B), L13588(c) holds with
  start count <= 2^((h/(1 + beta) + delta)*B) for all
  B >= B_*(K, beta, delta, B_sub, B_fam, B_word) :=
  max(B_min(K, beta, eps, B_sub(eps)), B_fam(delta), B_word(delta), ceil(18/delta)).
  (b3) For any sequence of orbit rows (B_i, N_i) supplied with explicit finite
  onset moduli (i_ht, i_run, i_dep) for its height, macroscopic-run, and H1-depth
  hypotheses, L13613(a)-(b) hold for all i >= i_eff(K, beta, c_0, delta, i_ht, i_run, i_dep)
  with 100% explicit threshold (vacuous under L13612 height-flatness; see Significance).
  (c) EFFECTIVE L13591 (WIDTH-8 SHIFTED-AGREEMENT PASS COUNT): For every
  eta in (0, 1], put eps = eta/4, eps_0 = eps/100 = eta/400,
  Lambda_eta = Lambda(3, 5, eta/20),
  C(eta) = 45*(2*Lambda_eta + 1)^2*(1 + 4*Lambda_eta) + 90, and
  n_0(eta) = max(ceil(log_3(C(eta) + 4*Lambda_eta + 1)/(48*eta/100)),
  ceil(log_3(4*Lambda_eta + 1)/(97*eps/100)), ceil(log_3(8)/(36*eps/100))).
  Then L13591(a) holds for every n >= n_0(eta), and substituting n_0(eta/6)
  makes L13591(b)-(c) 100% effective (gamma_shift(0) = 0.476702...,
  gamma_shift(9/1000) = 0.499445... < 1/2, with explicit witness threshold
  X_0(c, kappa)).
  (d) EFFECTIVE L13611, L13612, AND L13633:
  (d1) Unconditional finite-interval effectivity: substituting L13678(a1)'s
  explicit X_1(d, C, c) into L13611(b) and L13633(a) makes the finite-interval
  threshold h_0(b, Z, K_fin, L, e) (including L13633(a)'s 420-pair Base-2
  spectral menu from L13630) 100% explicit.
  (d2) Row-sequence and orbit-modulus effectivity:
  (i) For any supplied sequence of rows (B_i, N_i) equipped with explicit
  finite onset moduli for B_i -> inf, B_i = o(N_i), the H1-depth condition
  (i >= i_dep(d, eta)), and (where used) the height hypothesis (i >= i_ht(eps)),
  the effective row-level thresholds in L13611(c) (5728/10000 and 5719/10000),
  L13612(b) (5603/10000 at a_0 = 2/5, 4996/10000 < 1/2 at a_0 = 109/250,
  4835/10000 at a_0 = 89/200), and L13633(b)-(c) (row bounds 5711/10000
  unconditional, 557/1000 at a_0 = 2/5, 4999/10000 < 1/2 at a_0 = 541/1250,
  4773/10000 at a_0 = 89/200) are 100% explicit on the supplied rows.
  (ii) For any divergent H1 orbit equipped with an explicit orbit-wide upper
  bound C_pd(d) on the finite number of present-dominated times of depth < d
  (uniformly controlling every maximizing residence window at every
  sufficiently large height X), the orbit-wide residence threshold X_0(eps)
  for R_n(X) <= X^(sigma* + eps) in L13611(d) (sigma* = 5719/10000) and
  L13633(b) (sigma* = 5711/10000) is 100% explicit in Clause (d1)'s h_0 and
  C_pd(d); supplying in addition an explicit upper bound on R_n(X_0(eps))
  makes the window-maximum threshold M_0(eps) := R_n(X_0(eps)) (with exponent
  > 10000/5719 = 1.748557... in L13611(d) and > 10000/5711 = 1.751006... > 7/4
  in L13633(b)) 100% explicit for all M >= M_0(eps) and s >= 0. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13653, L13677, L13678, L13495, L13569, L13587, L13588, L13590, L13591, L13611, L13612, L13613, L13630, L13633]
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13679_effective_h1_multiblock_band_residence

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13679_effective_h1_multiblock_band_residence/_proof|_proof]]: Complete proof of L13679: effective L13587 closed-form B_0, effective
L13588 with explicit B_sub and orbit-modulus-effective L13613, effective
L13591 width-8 shifted agreement, and effective L13611, L13612, and L13633.

[[theory/g2_divergence/L13679_effective_h1_multiblock_band_residence/evidence/_index|evidence/]]: Verification suite for L13679 checking L13587 recursion multipliers and
singleBound monotonicity, L13588 (5/7) s* and Steps 1-4 inequalities with
explicit B_sub, L13591 plane-count constant C(eta) and gamma_shift(9/1000)
< 1/2, and L13611/L13633 window-maximum exponents.

***

## Significance and scope

While `L13678` effectivizes the Route 4(a) occupation and fixed-lag return cascade, `L13679` eliminates every remaining Subspace-theorem ineffectivity across the multi-block `H1` and width-8 band-residence suite (`L13587`, `L13588`, `L13613`, `L13591`, `L13611`, `L13612`, `L13633`):

- **Unconditional finite-interval effectivity:** `L13587`, `L13591(a)-(c)`, `L13611(b)`, and `L13633(a)` become 100% explicit with zero external hypotheses beyond provisional `L13653`.
- **User/orbit-modulus effectivity:** In `L13588`, `L13613`, `L13611(c)-(d)`, `L13612(b)`, and `L13633(b)-(c)`, all Diophantine ineffectivity is eliminated; the only remaining onset inputs are the user-supplied moduli (`B_sub`, `B_low`, `B_fam`, `B_word`, `i_dep`, `i_ht`, `i_run` on supplied row sequences, and for orbit-wide residence and window maxima in `L13611(d)` and `L13633(b)` an orbit-wide bound `C_pd(d)` on the finite count of shallow pd times together with a bound on `R_n(X_0)`).
- **Vacuousness scope note on Clause (b3):** Clause (b1)–(b2)'s effective `L13588` sawtooth bounds remain completely non-vacuous, whereas Clause (b3)'s fixed-$K$ orbit specialization inherits `L13613`'s vacuousness under `L13612`'s $\forall\varepsilon > 0$ height-flatness hypothesis. The diagonalized growing-$K(B) \to \infty$ sawtooth Fejér theorem [[theory/g2_divergence/L13731_sublinear_sawtooth_fejer_band_residence_and_fixed_pattern_floor/_index|L13731]] removes the fixed-$K$ height obstruction for this structured start count (attaining the same $(5/7) s^* = 0.4120361985... < 1/2$ upper-bound exponent unconditionally with an ineffective diagonalized growth rate $K(B) \to \infty$); an orbit-residence conclusion would require a separate positive-share hypothesis or theorem.

## Dependency roles

- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]] ([[../library/alpoge_2026_diophantine_statements/effective_subspace|library result page]]), [[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]] (Clause (a)), and [[theory/spine_potential/L13678_effective_l13533_l13632_occupation_cascade/_index|L13678]] (Clause (a1)) supply the effective Subspace hyperplane bound `Lambda(r, R, delta)` and effective `L13533(a)` threshold `X_1(d, C, c)`.
- [[theory/g2_divergence/L13587_multiblock_subspace_separation/_index|L13587]], [[theory/g2_divergence/L13588_multiblock_l2_h1_start_count/_index|L13588]], and [[theory/g2_divergence/L13613_orbit_macroscopic_run_subhalf_residence/_index|L13613]] supply the multi-block `L^2` separation and sub-`1/2` macroscopic-run residence framework in Clauses (a)–(b).
- [[theory/g2_divergence/L13590_width8_separate_moment_lp_wall/_index|L13590]], [[theory/g2_divergence/L13591_width8_shifted_agreement_pass_count/_index|L13591]], and [[theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts/_index|L13569]] supply the width-8 shifted-agreement framework in Clause (c).
- [[theory/g1_tower/L13495_h1_residence_exponent/_index|L13495]], [[theory/spine_potential/L13630_base2_spectral_transfer_operator/_index|L13630]], [[theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/_index|L13611]], [[theory/g2_divergence/L13612_height_horizon_sublinear_h1_residence/_index|L13612]], and [[theory/g2_divergence/L13633_spectral_h1_band_residence/_index|L13633]] supply the `H1` joint-projection and spectral band-residence bounds in Clause (d).

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g2_divergence/L13679_effective_h1_multiblock_band_residence/evidence/main.py
```

Both default and `--quick` runs complete in under 2 seconds.

## Current standing

Proved, tier 0 — **provisional conditional theorem**. Depends on the unreleased statements-only import `L13653` from `statements_only.tar.gz`, treated as proved for conditional research while its proof remains unreleased. The deduction from `L13653` via `L13677(a)` and `L13678(a1)` survived independent fresh-context hostile verification.

## Roadmap

- [ ] Upgrade standing if and when proofs for `L13653` are released and independently verified.
- [ ] Extend effective width-8 residence below `1/2` unconditionally (without `a_0 = 0.4328` height conditioning) if a new non-separated spectral/carry mechanism becomes available.
