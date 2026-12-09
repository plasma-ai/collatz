---
name: theory/models_computation/tao_power_rate/L13702_effective_tao_crossing_budget_stopping_and_modp_affine
desc: |
  Conditional on provisional Alpoge statements L13653, L13637, L13655,
  L13639, and L13645, makes L1151 and L1153 §1 100% effective with
  C_0(r) = floor(4^r (r + 1)^2 / ln 2) + 1 (C_0(2) = 208) and parameterized
  top-height constant B_0 (worked example B_0 = 20), proves quantitative
  fixed-R excess O_(R,B)(n (ln ln n)^(7/6) / (ln n)^(1/6)) and growing-R(n)
  uniform exponential decay via L1153 §2 (O), records the sharp L1152/Tao
  dimension chasm, establishes the linear-slope alpha / ln 2 = 2.286617...
  bounded-gap stopping-time ceiling and witness gap floors, and proves
  zero-entanglement mod-p Collatz affine expansion density 0.6975013584...
  alongside the 3x - 1 sign-twin group identity and finite cycle census.
tags: []
sources: []
id: L13702
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13653, L13637, L13655,
  L13639, L13645).
  (a) 100% EFFECTIVE L1151 AND L1153 §1 BLACK-TRIANGLE CROSSING BUDGET (from
  L13653, L13637, L1151, L1153):
  Follow L1151 notation for r >= 2 black-triangle corners with normalized top
  heights 0 = D_1 < ... < D_r <= B n, conductors 1 <= N_i <= n, odd 3-coprime
  numerators |rho_i| <= eps 3^(N_i) e^(-s_i), and x_i = 2^(D_i) rho_i equiv
  xi_0 (mod 3^(N_i)). Set C_0(r) := floor(4^r (r + 1)^2 / ln 2) + 1
  (C_0(2) = 208), t'(B, eta) := ceil((B ln 2 + ln 3) / eta), and
  n_0(r, B, eta) := ceil(((r - 1) / eta) (B(r, 2 r - 1, 1, t'(B, eta))
  (1 + ln 6) + ln 2)).
  (a1) For every r >= 2, B > 0, eta > 0, and n >= n_0(r, B, eta), any r
  separated corners (D_(i+1) - D_i >= C_0(r)) satisfy
  sum_(i=1)^r s_i <= (max_i N_i) ln 3 + eta n (with the small-height branch
  closed unconditionally via h_proj(x') > eta n / (r - 1) - ln 2).
  (a2) For every R >= 2, B > 0, eta > 0, and n >= n_0(R, B, eta/2), every
  stopped marked chain of <= R triangles and top-height span <= B n obeys
  sum_(i=1)^r (l_i - e_i) ln 2 <= n ln 3 + eta n. Consequently, for any
  sufficiently large top-height constant B_0 > 0 in L1153 §1 (with worked
  specialization B_0 = 20, eta = (ln 2)/1000, zeta = 1/1000, supermartingale
  ratio 1.588 / 4 = 0.3970 < 1/2), L1153 §1's fixed-R exponential
  twisted-mixing bound (F) holds with explicit threshold
  n_0(R, B_0, (ln 2)/2000).
  (a3) At r = 2 (L1151 §1 (A)), setting u := (B ln 2 + ln 3) / eta,
  t' := ceil(u), and n_abc := max(0, ceil(2 u) - 2), L13637 gives the derived
  crossing threshold n_0^abc(2, B, eta) := ceil(C_abc(n_abc) / eta) with
  C_abc(n_abc) := 2 (((n_abc + 1) / (n_abc + 2)) (ln 2) 2^(2^(12 n_abc + 90))
  + ln 12), whereas L13653 gives n_0(2, B, eta) = ceil(C_sub(t') / eta) with
  C_sub(t') := B(2, 3, 1, t') (1 + ln 6) + ln 2. For the unscaled constants,
  log_2 log_2 C_abc(n_abc) = 12 n_abc + 90 + O(2^(-90)) and
  log_2 log_2 C_sub(t') = 514.457... + 6 log_2(t' + 1) +
  7 log_2((floor(log_2(2 (t' + 1))) + 1) / 2) + O(2^(-500)), with
  C_abc(n_abc) < C_sub(t') for all u <= 20 and C_sub(t') < C_abc(n_abc) for
  all u > 20. Consequently, for all B > 0 and eta > 0,
  n_0^abc(2, B, eta) <= n_0(2, B, eta) when u <= 20 and
  n_0(2, B, eta) <= n_0^abc(2, B, eta) when u > 20 (ties occur after ceiling
  rounding when eta >= max(C_abc(n_abc), C_sub(t')), where both thresholds
  equal 1; strict inequality holds whenever the larger threshold exceeds 1).
  On the domain where both thresholds exceed 2 with eta <= 1 (where
  0 <= log_2(1/eta) < log_2 u is negligible), the same double-logarithmic
  asymptotics hold for log_2 log_2 n_0^abc(2, B, eta) and
  log_2 log_2 n_0(2, B, eta), with strict inequalities (e.g., 114 vs
  528.06... at B = 1, eta = 1, and 621.84... vs 518106 at B = 20,
  eta = (ln 2)/1000).
  (b) QUANTITATIVE FIXED-R EXCESS, GROWING R(n) UNIFORM EXPONENTIAL DECAY,
  AND SHARP L1152/TAO CHASM (from L13653, L1151, L1153, L1155):
  (b1) For fixed R >= 2 and B > 0, setting M_R := 2^8 (48 R)^(3 R + 70) and
  eta_(R,B)(n) := 2 (B ln 2 + ln 3) M_R^(1/6) (log_2 log_2 n)^(7/6) /
  (log_2 n)^(1/6), there is an explicit n_1(R, B) such that for all
  n >= n_1(R, B), every stopped marked chain of <= R triangles and span <= B n
  satisfies sum_(i=1)^r (l_i - e_i) ln 2 <= n ln 3 + eta_(R,B)(n) n =
  n ln 3 + O_(R,B)(n (ln ln n)^(7/6) / (ln n)^(1/6)) (bracketing L1155's
  Omega(log_2 n) lower excess).
  (b2) For every B > 0, eta > 0, and delta > 0, there is an explicit
  n_*(B, eta, delta) such that for all n >= n_*(B, eta, delta), the crossing
  budget holds uniformly for all stopped marked chains of span <= B n and at
  most R(n) := floor((ln ln n) / ((3 + delta) ln ln ln n)) entries (delta = 1
  gives floor((ln ln n) / (4 ln ln ln n)), with gap separation
  eta n / (2 R(n) ln 2) >> C_0(R(n)) satisfied automatically). Pairing this
  at any admissible L1153 §1 top-height constant B_0 (worked example B_0 = 20,
  eta = (ln 2)/1000, zeta = 1/1000) with L1153 §2's unconditional overshoot
  exponential moment (O) (zero L1152 hypothesis) and L1153 §1's R-independent
  predictable supermartingales yields uniform (R-independent) exponential
  decay P(W_n <= c_1 n, R_n <= R(n)) <= C exp(-c_2 n) on {R_n <= R(n)}.
  (b3) Substituting R(n) into L1153 §2 (M) gives only
  exp(-c' (ln ln n) / (ln ln ln n)) >> n^(-A) for every A > 0; beating Tao's
  unconditional O_A(n^(-A)) requires n_0(R) = e^(o(R)) and closing L1152
  requires linear n_0(R) = O(R), whereas L13653 has n_0(R) >= 2^((48 R)^(3 R + 70)).
  (c) LINEAR-SLOPE BOUNDED-GAP STOPPING CEILING AND WITNESS GAP FLOORS (from
  L13653, L13677, L13701, L934, L939, L13524, L13527):
  For eps in (0, 1), delta_eps := eps / (2 alpha (alpha + 1) (1 + alpha + eps)),
  and C_stop(rho, eps) := (2 (1 + alpha + eps) / eps) (2 + rho + alpha (log_2 e)
  L_eff(rho, {2, 3}, delta_eps)), every a >= 1 whose shortcut stopping-time
  prefix [0, sigma(a)) has at most rho gaps satisfies sigma(a) < inf and
  sigma(a) <= 1 + max((alpha + eps) b(a), C_stop(rho, eps)), with natural-log
  slope (alpha + eps) / ln 2 = 2.286617... + O(eps) independent of rho
  (bounding the first-descent stopping time sigma(a) = inf{N >= 1 : T^N(a) < a},
  distinct from the total stopping time sigma_inf to 1 in L934/L939). Moreover,
  every stopping-time witness N < sigma(a) and every L13524 finite-horizon
  witness shortcut horizon N_T above max(N_0(eps, eta), (alpha + eps) b(y))
  has at least (1/3 - eta) (log_2 log_2 N) / (log_2 log_2 log_2 N) gaps, and
  every L13527 EXC core of length j >= 32 b(y) with b(y) >= 2^(2^(10^4)) / 32
  contains at least (3/10) (log_2 log_2(32 b(y))) / (log_2 log_2 log_2(32 b(y)))
  gaps.
  (d) MOD-p COLLATZ BACKWARD-TREE AFFINE EXPANSION AND 3x - 1 SIGN-TWIN
  GROUP IDENTITY (from L13655, L13639, L13645, L13687):
  Unconditionally, for every prime p >= 5, the mod-p Collatz affine group
  G_p = <f_0, f_1> <= Aff(F_p) equals F_p rtimes <2, 3>, and for every
  squarefree n >= 1 the Kummer field F_n = Q(zeta_n, 2^(1/n), 3^(1/n)) has
  zero quadratic entanglement: [F_n : Q] = n^2 phi(n). Conditionally on
  L13655 + L13639 + L13645 (via Cangelmi-Pappalardi / Moree-Stevenhagen
  Thm 4.6 with Hooley/Serre four-range GRH error via L13687),
  #{5 <= p <= x : G_p = Aff(F_p)} = delta_Aff li(x) + O(x log log x / (log x)^2)
  with delta_Aff = prod_q (1 - 1 / (q^2 (q - 1))) = 0.6975013584... .
  Unconditionally, the 3x - 1 sign-twin generates the identical group
  G_p^- = G_p = F_p rtimes <2, 3> for all p >= 5 (hence shares the identical
  full-expansion prime set and conditional density 0.6975013584...) while
  admitting nontrivial positive cycles {5, 7, 10} and {17, 25, ...} (verified
  to capture 6756 of the first 10000 positive integers, 0.6756, in non-1
  cycles; no asymptotic density claim is made).
status: proved
tier: 0
depends_on: [L13653, L13637, L13655, L13639, L13645, L13677, L13687, L13701, L1151, L1153, L1155, L934, L939, L13524, L13527]
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/models_computation/tao_power_rate/L13702_effective_tao_crossing_budget_stopping_and_modp_affine

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13702_effective_tao_crossing_budget_stopping_and_modp_affine/_proof|_proof]]: Proof of L13702: 100% effective L1151 and L1153 §1 crossing budget with
parameterized top-height constant B_0 (worked example B_0 = 20),
quantitative fixed-R sublinear excess, growing-R(n) uniform exponential
decay via L1153 §2 (O), sharp L1152/Tao dimension chasm, linear-slope
bounded-gap stopping ceiling and witness gap floors, and zero-entanglement
mod-p affine expansion density 0.6975013584... with 3x - 1 sign-twin group
identity and finite cycle census.

[[theory/models_computation/tao_power_rate/L13702_effective_tao_crossing_budget_stopping_and_modp_affine/evidence/_index|evidence/]]: Exact Fraction, matrix-determinant, sieve, and orbit verification suite for
L13702: unitriangular 3-adic frame determinants (r = 2..12), primitive
3^(N_j) height floor, C_0(2) = 208, worked B_0 = 20 growing R(n) + L1153
§2 (O) supermartingale ratio 0.3970 < 1/2, quantitative fixed-R excess,
r = 2 L13653 vs L13637 crossover comparison, stopping-time slope 2.286617...,
mod-p affine commutators (+ and -), rank-2 Artin density 0.6975013584...,
and verified 3x - 1 finite census (6756/10000 at X = 10000).

***

**Conditional on provisional Alpöge statements `L13653`, `L13637`, `L13655`, `L13639`, and `L13645`, this card makes the Tao black-triangle crossing budget (`L1151` and `L1153` §1) 100% effective, proves the first quantitative fixed-$R$ sublinear excess $O_{R,B}(n(\ln\ln n)^{7/6}/(\ln n)^{1/6})$ and growing-$R(n)$ uniform exponential decay via `L1153` §2 `(O)`, isolates the sharp dimension chasm separating `L13653` from `L1152` and Tao's $O_A(n^{-A})$, proves a linear-slope $\alpha/\ln 2 = 2.286617...$ bounded-gap stopping-time ceiling with witness gap floors, and establishes the exact zero-entanglement mod-$p$ Collatz backward-tree affine expansion density `0.6975013584...` alongside the `3x - 1` sign-twin group identity and finite cycle census.**

## Significance and scope

Clauses (a)–(b) engage the Tao power-rate lane (`L1151`, `L1153`, `L1155`,
and open `L1152`). In `L1151`, the crossing budget relied on an ineffective
application of the $p$-adic Subspace Theorem at fixed crossing count $R$.
Using `L13653` with the exact hyperplane bound $h_{\mathrm{proj}}(c) \le 4^r(r + 1)^2$
and an unconditional $3^{N_j}$-divisibility lower bound closing the
small-height branch, Clause (a) gives explicit separation
$C_0(r) = \lfloor 4^r(r + 1)^2/\ln 2 \rfloor + 1$ ($C_0(2) = 208$) and
explicit threshold $n_0(R, B_0, (\ln 2)/2000)$ for any admissible `L1153` §1
top-height constant $B_0$ (with worked example $B_0 = 20$, $\eta = (\ln 2)/1000$,
$\zeta = 1/1000$, supermartingale ratio $1.588/4 = 0.3970 < 1/2$).

Clause (b) pushes past fixed-$R$ qualitative $o(n)$ to both a quantitative
sublinear excess $O_{R, B}(n(\ln\ln n)^{7/6}/(\ln n)^{1/6})$ (bracketing
`L1155`'s $\Omega(\log_2 n)$ lower excess) and a growing crossing count
$R(n) = \lfloor \frac{\ln\ln n}{(3 + \delta)\ln\ln\ln n} \rfloor$. Crucially,
pairing this growing $R(n)$ with `L1153` §2's unconditional overshoot
exponential moment `(O)` (rather than §1's $R \cdot \max L_k$ bound) yields
genuine **uniform ($R$-independent) exponential decay**
$\mathbb{P}(W_n \le c_1 n,\, R_n \le R(n)) \le C \exp(-c_2 n)$ on
$\{R_n \le R(n)\}$ with zero `L1152` hypothesis. At the same time, Clause (b3)
quantifies the exact barrier against `L1152` and Tao (2019) Proposition 1.17:
`L1153` `(M)` yields only $\exp(-c'\frac{\ln\ln n}{\ln\ln\ln n}) \gg n^{-A}$,
so beating Tao requires $n_0(R) = e^{o(R)}$ and closing `L1152` requires
linear $n_0(R) = O(R)$, far below `L13653`'s $2^{(48 R)^{3R + 70}}$.

Clause (c) couples `L13701` with stopping-time witnesses (`L934`, `L939`),
`L13524` finite-horizon witnesses, and `L13527` `EXC` cores, proving a
$\rho$-independent linear slope $\alpha/\ln 2 = 2.286617...$ on bounded-gap
first-descent stopping times $\sigma(a) = \inf\{N \ge 1 : T^N(a) < a\}$
(distinct from total stopping times $\sigma_\infty(a)$ in `L934`/`L939`).
Clause (d) proves unconditionally that the mod-$p$ Collatz backward-tree
affine group is $G_p = \mathbb{F}_p \rtimes \langle 2, 3 \rangle$ for all
$p \ge 5$ with zero-entanglement Kummer degree $[F_n : \mathbb{Q}] = n^2 \varphi(n)$,
deducing exact full $2$-transitive expansion density
$\delta_{\mathrm{Aff}} = 0.6975013584...$ (via Cangelmi–Pappalardi /
Moree–Stevenhagen Theorem 4.6, matching `L13705`'s rank-2 hit-lattice
covolume density $\mathcal{M}_{2,3}$) while recording the unconditional `3x - 1`
sign-twin group identity ($G_p^- = G_p$ for all $p \ge 5$, while `3x - 1`
admits nontrivial positive cycles $\{5, 7, 10\}$ and $\{17, 25, \dots\}$
capturing `6,756` of the first `10,000` positive integers in non-$1$ cycles).

## Dependency roles

- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]],
  [[theory/spine_potential/alpoge_2026_diophantine_statements/L13637_abc_inequality_rationals/_index|L13637]],
  [[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]],
  and [[theory/spine_potential/L13701_positive_summand_and_adaptive_all_orbit_gap_floor/_index|L13701]]:
  supply the effective Subspace bound, $r = 2$ `abc` comparison, and
  height-coupled positive-summand gap engine powering Clauses (a)–(c).
- [[theory/models_computation/tao_power_rate/L1151_fixed_crossing_depth_budget/_index|L1151]],
  [[theory/models_computation/tao_power_rate/L1153_sparse_crossing_mixing_bridge/_index|L1153]],
  and [[theory/models_computation/tao_power_rate/L1155_two_crossing_resonance/_index|L1155]]:
  supply the black-triangle crossing framework, §1 predictable
  supermartingales, §2 unconditional overshoot moment `(O)`, and $\Omega(\log_2 n)$
  lower excess bracketed in Clauses (a)–(b).
- [[theory/g0_cycles/L934_inverse_rate_basin_stopping_time/_index|L934]],
  [[theory/g0_cycles/L939_polynomial_inverse_rate_stopping_time/_index|L939]],
  [[theory/g2_divergence/L13524_finite_horizon_criterion/_index|L13524]],
  and [[theory/spine_potential/L13527_exceptional_starts_logarithmic_density/_index|L13527]]:
  supply the stopping-time, finite-horizon witness, and `EXC` core frameworks
  upgraded in Clause (c).
- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13655_extended_riemann_hypothesis/_index|L13655]],
  [[theory/spine_potential/alpoge_2026_diophantine_statements/L13639_artin_holomorphy/_index|L13639]],
  [[theory/spine_potential/alpoge_2026_diophantine_statements/L13645_dedekind_conjecture/_index|L13645]],
  and [[theory/g2_divergence/L13687_kummer_erh_artin_dedekind_suite_and_boundaries/_index|L13687]]:
  supply the ERH + Artin + Dedekind Kummer-field machinery powering Clause (d).

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/tao_power_rate/L13702_effective_tao_crossing_budget_stopping_and_modp_affine/evidence/main.py
```

The default run completes in under 2 seconds and `--quick` in under 1 second.

## Current standing

Proved conditionally, tier 0. Clauses (a)–(c) carry **provisional conditional
standing** on `L13653` (and `L13637` for the $r = 2$ comparison), and the
rank-$2$ Artin density in Clause (d) carries **provisional conditional standing** on
`L13655` + `L13639` + `L13645` (all from `https://alpo.ge/statements_only.tar.gz`,
SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`,
proofs unreleased). The unconditional small-height floor, unitriangular
$3$-adic frame, `L1152`/Tao chasm analysis, affine group $G_p = G_p^- = \mathbb{F}_p \rtimes \langle 2, 3 \rangle$,
zero-entanglement degree $[F_n : \mathbb{Q}] = n^2 \varphi(n)$, and `3x - 1`
twin witness hold unconditionally.

## Roadmap

- [ ] Re-evaluate conditional standing once proofs for `L13653`, `L13637`,
      `L13655`, `L13639`, and `L13645` are publicly released and audited.
- [ ] Investigate whether any sub-exponential or linear-dimension mechanism
      can bridge the chasm from `L13653`'s $2^{(48 R)^{3R + 70}}$ to
      `L1152`'s $n_0(R) = O(R)$.
