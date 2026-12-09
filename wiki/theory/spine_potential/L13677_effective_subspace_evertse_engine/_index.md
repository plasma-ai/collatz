---
name: theory/spine_potential/L13677_effective_subspace_evertse_engine
desc: |
  Master effective Diophantine engine from L13653 (EffectiveSubspace) with
  L13637 comparison: universal primitive-scaling hyperplane drop-in lemma,
  general Effective Evertse (1984) Theorem 2 and Corollary 1 over Q,
  strictly-linear-in-log-rad weighted Effective Evertse Theorem 1 and
  {2, 3}-unit specialization U(M), and 1-call effective L4770 and L4771
  with exact L13653 vs L13637 crossover at n_eps = 40.
tags: []
sources: []
id: L13677
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13653, L13637).
  For integers r >= 2, R >= r, d >= 1, t >= 0, let
  E(r, R, d, t) = (16*(r + R + 1))^(3*r + 70) * (d + 1)^7 * (t + 1)^6 * (floor(log_2((d + 1)*(t + 1))) + 1)^7
  and B(r, R, d, t) = 2^(E(r, R, d, t)) be the threshold exponent of L13653.
  For a finite set S_0 of rational primes, put S = {inf} union S_0,
  |S| = |S_0| + 1, P_{S_0} = sum_{p in S_0} ln p,
  B_0(r, R, S_0, t) = B(r, R, 1, t) * (1 + P_{S_0}), and for nonzero integer v
  let [v]_{S_0} = |v| * prod_{p in S_0} |v|_p be its S_0-free part.
  (a) MASTER PRIMITIVE-SCALING DROP-IN LEMMA (from L13653): Fix r >= 2,
  R >= r, a finite set S_0 of primes, R rational linear forms L : Fin R -> Q^r
  of affine list height h(L), linearly independent frames (f_I, f_F) at S,
  and real delta > 0. Put n_delta = ceil(1/delta),
  B_0(r, R, S_0, n_delta, L) = B(r, R, 1, n_delta) * (1 + h(L) + P_{S_0}),
  and Lambda(r, R, S_0, delta, L) = exp(B_0(r, R, S_0, n_delta, L)). Then for
  every x in Z^r \ {0} (not required to be primitive) satisfying
  prod_{v in S} prod_{i < r} |L_{f(v,i)} . x|_v <= ||x||_inf^(-delta), there
  exists a primitive integer vector beta in Z^r \ {0} with beta . x = 0 and
  ||beta||_inf <= Lambda(r, R, S_0, delta, L). Moreover, when r = 2, writing
  x = g x' with x' primitive in Z^2, the large-height branch
  h_proj(x') > B_0(2, R, S_0, n_delta, L) is impossible, so
  ||x'||_inf <= Lambda(2, R, S_0, delta, L) directly.
  (b) GENERAL EFFECTIVE EVERTSE (1984) THEOREM 2 AND COROLLARY 1 OVER Q
  (from L13653): For every finite set S_0 of rational primes, integer n >= 0,
  and real eps in (0, 1], put t' = max(0, ceil(1/eps) - 1),
  L_eff(0, S_0, eps) = 0,
  L_eff(n, S_0, eps) = 2 * n * |S| * B_0(n + 1, n + 2, S_0, t') for n >= 1,
  and C_eff(n, S_0, eps) = exp(-L_eff(n, S_0, eps)).
  (b1) For every nonempty T subset S and every x = (x_0, ..., x_n) in
  (Z \ {0})^(n + 1) with no nonempty vanishing subsum,
  (prod_{k=0}^n [x_k]_{S_0}) * prod_{v in T} |sum_{k=0}^n x_k|_v >=
  C_eff(n, S_0, eps) * (prod_{v in T} ||x||_v) * ||x||_inf^(-eps).
  (b2) For every integer m >= 2 and every primitive tuple
  u = (u_0, ..., u_{m-1}) in (Z \ {0})^m with sum_{k=0}^{m-1} u_k = 0 and no
  proper nonempty vanishing subsum,
  prod_{k=0}^{m-1} [u_k]_{S_0} >= C_eff(m - 2, S_0, eps) * ||u||_inf^(1 - eps).
  (c) WEIGHTED EFFECTIVE EVERTSE (1984) THEOREM 1 STRICTLY LINEAR IN
  ln rad_T AND {2, 3}-UNIT HEIGHT BOUND U(M) (from L13653):
  (c1) Define recursively for real A >= 1:
  E_wt(2, A) = max(3 ln(2 A), B(2, 3, 1, 1)*(1 + ln A) + ln(2 A^2)), and for
  r >= 3 with A'(r, A) = 2 A exp(4^r (r + 1)^2 (1 + ln A)),
  E_wt(r, A) = max(B(r, r + 1, 1, 1)*(1 + ln A) + ln(r A^2) + 2 ln A,
  2 r E_wt(r - 1, A'(r, A))). For every finite set T of primes, r >= 2,
  nonzero integers a_0, ..., a_r with max_i |a_i| <= A, and primitive tuple
  (x_0, ..., x_r) in (Z \ {0})^(r + 1) of T-units satisfying
  sum_{i=0}^r a_i x_i = 0 with no proper nonempty vanishing subsum,
  ln max_{0 <= i <= r} |x_i| <= E_wt(r, A) * (1 + sum_{p in T} ln p).
  (c2) Define recursively U(2) = 1 and for M >= 3,
  U(M) = max(2 M + 3 + ln M + B(M - 1, M, 1, 1)*(1 + ln 6),
  U(M - 1)*(1 + ln M + 2 M^2 U(M - 1)*(2 + 4^(M - 1) M^2))). For every M >= 2,
  real H_0 >= 1, and nondegenerate {2, 3}-unit equation sum_{s=1}^M A_s u_s = 0
  with u_1 = 1, u_s in <2, 3>_{Q^x}, A_s in Z \ {0}, max_s |A_s| <= H_0,
  h_proj(u_1, ..., u_M) <= U(M) * (1 + ln H_0).
  (d) EFFECTIVE L4770 AND L4771 WITH EXACT L13653 VS L13637 CROSSOVER:
  For every eps > 0, put n_eps = max(0, ceil(1/eps) - 1),
  C_eps^Sub = 1 + (log_2 e)*(1 + ln 6)*B(2, 3, 1, n_eps) (from L13653),
  C_eps^abc = 1 + log_2 6 + ((n_eps + 1)/(n_eps + 2)) * 2^(2^(12*n_eps + 90))
  (from L13637), and C_eps^min = min(C_eps^Sub, C_eps^abc). Then for all
  nonzero integers X, Y with X + Y != 0 and kappa(h) = [h]_{{2, 3}},
  v_2(X + Y) - v_2(X) <= log_2 kappa(X) + log_2 kappa(Y) +
  eps log_2 max(|X|, |Y|) + C_eps, holding with C_eps = C_eps^Sub under
  L13653 alone, with C_eps = C_eps^abc under L13637 alone, and with
  C_eps = C_eps^min under both. Comparing log_2 log_2 C_eps^Sub =
  log_2 E(2, 3, 1, n_eps) + o(1) (514.457... at n_eps = 0, growing
  logarithmically in n_eps) against log_2 log_2 C_eps^abc =
  12*n_eps + 90 + o(1) (90 at n_eps = 0, growing linearly in n_eps) gives
  the exact crossover at n_eps = 40: C_eps^abc < C_eps^Sub for all
  0 <= n_eps <= 39 (eps >= 1/40, including n_eps = 0 with 90 vs 514.457...,
  L4771's eps = 1/10 at n_eps = 9 with 198 vs 543.642..., and n_eps = 39
  with 558 vs 559.040...), whereas C_eps^Sub < C_eps^abc for all n_eps >= 40
  (eps < 1/40, starting at 559.253... < 570 for n_eps = 40).
  Substituting C_eps^Sub (from L13653 alone) or C_eps^min (from both) into
  L4771 makes (P2) effective with 0 extra slack, makes (Z) effective with
  slack -1 + log_2(1281) + eps log_2 183 (at most 11 for eps <= 1/10), and
  gives an explicit bound on a + T_W + T_U for the finite accepted class of
  L4771.
status: proved
tier: 0
depends_on: [L13653, L13637, L4770, L4771]
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/spine_potential/L13677_effective_subspace_evertse_engine

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13677_effective_subspace_evertse_engine/_proof|_proof]]: Complete proof of L13677: primitive-scaling L13653 hyperplane drop-in
lemma, Effective Evertse Theorem 2 and Corollary 1 over Q, weighted
strictly-linear-in-log-rad Effective Evertse Theorem 1 and {2, 3}-unit
height bound U(M), and 1-call effective L4770 and L4771.

[[theory/spine_potential/L13677_effective_subspace_evertse_engine/evidence/_index|evidence/]]: Verification suite for L13677 checking L13653 top-node monotonicity,
inductive closure of Effective Evertse L_eff across |S_0| in {0, 1, 2, 5, 20},
dual-prime (K, J') partition, weighted Evertse recursion E_wt and U(M),
L13653 vs L13637 crossover at n_eps = 40 on L4770, and L4771 Z_a non-vacuity.

***

## Significance and scope

This card is the shared effective Diophantine foundation engine consumed by all downstream `L13653`-based conditional Collatz theorems. Rather than repeating primitive scaling or Effective Evertse inductions in each application, `L13677` packages four reusable deductions from the provisional statements-only import `L13653` (`EffectiveSubspace`):

- **Clause (a) (Master primitive-scaling drop-in lemma):** Bridges the exact `L13653` statement (respecting its naming quirks: `affineHeight` is projective `h_proj(x)` and `relativeLogHeight` is multiplicative `H_K(x)`) to non-primitive integer vectors `x in Z^r \ {0}` in a single unified hyperplane bound `||beta||_inf <= exp(B_0)`, with automatic large-height exclusion at `r = 2`.
- **Clause (b) (General Effective Evertse Theorem 2 and Corollary 1 over `Q`):** Uses a disjoint index partition `K union J'` and place partition `T = T_keep union T_drop` with zero `g_S`-loss and zero `S_0`-free squaring, closing in closed form with `L_eff(n, S_0, eps) = 2 n |S| B_0(n + 1, n + 2, S_0, t')`.
- **Clause (c) (Weighted Effective Evertse Theorem 1 strictly linear in `ln rad_T` and `{2, 3}`-unit bound `U(M)`):** Uses a connected-hypergraph path-sum bound to eliminate any extraneous `|T|` factor in the `ln rad_T` dependence, plus the fixed-`{2, 3}` rational-unit specialization `U(M)` for sparse subset-sum collisions.
- **Clause (d) (Effective `L4770` and `L4771`):** Derives both the pure-`L13653` constant `C_eps^Sub` and the `L13637` constant `C_eps^abc`, pins down their exact crossover at `n_eps = 40` (`C_eps^abc < C_eps^Sub` for `0 <= n_eps <= 39`, `C_eps^Sub < C_eps^abc` for `n_eps >= 40`), combines them via `C_eps^min = min(C_eps^Sub, C_eps^abc)`, and immediately effectivizes `L4771`.

## Dependency roles

- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]] ([[../library/alpoge_2026_diophantine_statements/effective_subspace|library result page]]) supplies the provisional effective Schmidt Subspace Theorem with threshold `B(r, R, d, n)` and hyperplane height bound `4^r (r + 1)^2 (1 + h(L))` used in all four clauses `(a)`–`(d)`.
- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13637_abc_inequality_rationals/_index|L13637]] ([[../library/alpoge_2026_diophantine_statements/abc_inequality_rationals|library result page]]) supplies the provisional rational abc inequality (`tower(3, 12 n + 90)`) compared explicitly against `L13653` in Clause `(d)`.
- [[theory/g2_divergence/L4770_paid_two_coordinate_valuation/_index|L4770]] and [[theory/g2_divergence/L4771_charged_periodic_power_bound/_index|L4771]] supply the qualitative two-coordinate valuation bound and charged periodic power framework effectivized in Clause `(d)`.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/L13677_effective_subspace_evertse_engine/evidence/main.py
```

Pass `--quick` for a fast subset check; both full and `--quick` runs complete in under 2 seconds.

## Current standing

Proved, tier 0 — **provisional conditional theorem**. Every clause depends on the unreleased statements-only imports `L13653` (and `L13637` for the Clause `(d)` comparison) from `statements_only.tar.gz`, which are treated as proved for conditional research while their proofs remain unreleased. The mathematical deductions from `L13653` and `L13637` in this card have survived independent fresh-context hostile verification.

## Roadmap

- [ ] Upgrade standing if and when proofs for `L13653` and `L13637` are released and independently verified.
- [ ] Formalize the primitive-scaling reduction and inductive closure of `L_eff` and `E_wt` in Lean 4 on top of `L13653`.
