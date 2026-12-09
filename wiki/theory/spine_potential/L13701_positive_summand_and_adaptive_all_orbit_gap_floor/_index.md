---
name: theory/spine_potential/L13701_positive_summand_and_adaptive_all_orbit_gap_floor
desc: |
  Conditional on provisional Alpoge statement L13653 (via L13677), halves the
  Evertse dimension of L13685 from 2 rho + 1 to rho + 1 via strictly positive
  gap summands (zero vanishing subsums, zero small-gap cut), doubling the
  all-window gap floor to (1/3 - o(1)) (log_2 log_2 N) / (log_2 log_2 log_2 N)
  (3/10 at C = 3 and N_0 = 2^(2^(10^4)), sub-2 non-contracting entrance
  alpha + 2 eps), and introduces an adaptive contracting-height stopping-time
  partition proving the all-orbit (zero H1) gap floor
  1 / (3 log_2(1 + alpha^2 - alpha)) = 0.3521880375... > 7/20 (6.7x L13685,
  3.90x H1-only L13690 in matched log base).
tags: []
sources: []
id: L13701
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13653).
  Let T(x) = x/2 (x even), (3x + 1)/2 (x odd) on Z_(>=1), alpha := log_2 3 =
  1.5849625007..., b(n) := floor(log_2 n) + 1, rho_N(a) the count of maximal
  consecutive blocks of even steps ("gaps") among a, T(a), ..., T^(N-1)(a),
  and L_eff(n, {2, 3}, delta) := 6 n (1 + ln 6) B(n + 1, n + 2, 1, t')
  (t' := max(0, ceil(1/delta) - 1)) the effective {2, 3}-unit height bound of
  L13677 (from L13653, where affineHeight = h_proj, relativeLogHeight = H_K,
  and singleBound(r, R, d, t') takes dimension r first).
  (a) HEIGHT-COUPLED (rho + 1)-TERM MASTER GAP ENGINE (from L13653, L13677):
  Every window [0, N) on Z_(>=1) with rho := rho_N(a) >= 1 satisfies the
  strictly positive-summand identity 2^N (T^N(a) + 1) = X_0 + sum_(j=1)^rho X_j
  with X_0 := 3^(O_N) (a + 1) >= 2 and X_j := 2^(s_j) 3^(O_N - o(s_j)) (2^(g_j) - 1) >= 1,
  so every nonempty subsum is strictly positive (eliminating small-gap cuts
  and halving L13685's dimension 2 rho + 1 to rho + 1). For every a >= 1,
  N >= 1 with rho >= 1, and delta in (0, 1],
  (1 - alpha^2 delta) N + log_2(T^N(a) + 1) - (1 + alpha + alpha delta) log_2(a + 1)
  <= rho + alpha (log_2 e) L_eff(rho, {2, 3}, delta),
  and in bit-lengths,
  (1 - alpha^2 delta) N + b(T^N(a)) - 1 - (1 + alpha + alpha delta) b(a)
  < rho + alpha (log_2 e) L_eff(rho, {2, 3}, delta).
  Consequently, for every eps in (0, 1) and eta in (0, 1/3), there is an
  explicit threshold N_0(eps, eta) such that for every a >= 1 and every
  N >= N_0(eps, eta) obeying N + b(T^N(a)) >= (1 + alpha + eps) b(a),
  rho_N(a) >= (1/3 - eta) (log_2 log_2 N) / (log_2 log_2 log_2 N).
  (b) CONCRETE FIXED-ENTRANCE AND SUB-2 SPECIALIZATIONS (from Clause (a),
  upgrading L13685):
  (b1) At fixed entrance C = 3 and L13685's exact threshold N_0 = 2^(2^(10^4))
  (using delta = 1/40, t' = 39, coefficient
  (2 - alpha)/3 - (alpha^2 + alpha/3)/40 = 0.0623351... > 1/17), every
  a >= 1 and every N >= max(2^(2^(10^4)), 3 b(a)) satisfy
  rho_N(a) >= (3/10) (log_2 log_2 N) / (log_2 log_2 log_2 N)
  (2.1x L13685's 1/7 at the same N_0).
  (b2) At sub-2 non-contracting entrance C = alpha + 2 eps = 1.5849625... + 2 eps,
  whenever N >= max(N_0(eps, eta), (alpha + 2 eps) b(a)) and
  b(T^N(a)) >= (1 - eps) b(a), the height-coupled hypothesis holds
  automatically and rho_N(a) >= (1/3 - eta) (log_2 log_2 N) / (log_2 log_2 log_2 N).
  (c) ADAPTIVE CONTRACTING-HEIGHT ALL-ORBIT GAP COUNT WITH ZERO H1 ASSUMPTION
  (from Clauses (a)-(b), upgrading L13685 and L13690):
  Set gamma_alpha := 1 + alpha^2 - alpha = 1.9271436279..., so
  log_2(gamma_alpha) = 0.9464640981... < 1. For every positive integer n >= 1
  (with zero H1 assumption),
  liminf_(t -> inf) rho_t(n) / ((log_2 t) (log_2 log_2 t) / (log_2 log_2 log_2 t))
  >= 1 / (3 log_2(1 + alpha^2 - alpha)) = 0.3521880375... > 7/20
  (6.7x L13685's 1/19 and 3.90x L13690's H1-only 0.090262... in base-2 logs,
  equivalently 0.508100... vs 0.130221... in natural logs).
  Explicitly, at eps_0 = delta_0 = eta_0 = 10^(-4), for every n >= 1 and every
  t >= T_0(n) := max(b(n)^(10^4), 2^(2^(10^7))),
  rho_t(n) >= (7/20) (log_2 t) (log_2 log_2 t) / (log_2 log_2 log_2 t).
  (d) OPTIMALITY AND POSITIVE-INTEGRALITY / +1-SIGN CONTROLS (unconditional,
  contrasting L13697):
  (d1) Among contracting-height adaptive rules N_j = c b_j firing when
  b_(j+1) >= lambda b_j (requiring c + lambda >= 1 + alpha and lambda < 1),
  c > alpha is necessary and gamma_c = 1 + (alpha - 1) c is minimized strictly
  as c -> alpha^+.
  (d2) Positive integrality (Q = 1, x_s >= 1) and the +1 sign are genuinely
  used at three independent sites: (i) B_(s+g)/B_s < 2 fails on the rational
  gap 4/7 -> 2/7 -> 1/7 (exact multiplier 32/11 > 2); (ii) [X_j]_({2,3}) < 2^(g_j)
  uses Q = 1 and breaks on the period-65 rational cycle 1^41 0^24 of
  denominator Q = 2^65 - 3^41; (iii) strict positivity X_j > 0 uses the +1
  sign and fails by subtraction cancellation on the 3x - 1 cycle {5, 7, 10}.
  All-rational orbits remain covered by the complementary (2 rho + 1)-term
  theorem L13697.
status: proved
tier: 0
depends_on: [L13653, L13677, L13685, L13690, L13697]
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/spine_potential/L13701_positive_summand_and_adaptive_all_orbit_gap_floor

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13701_positive_summand_and_adaptive_all_orbit_gap_floor/_proof|_proof]]: Proof of L13701: strictly positive-summand (rho + 1)-term master inequality
via L13653/L13677, convex-combination reduction to rate 1/3 (3/10 at C = 3
and N_0 = 2^(2^(10^4)), sub-2 non-contracting entrance alpha + 2 eps),
adaptive contracting-height stopping-time partition yielding 0.3521880375...
> 7/20 for all positive orbits without H1, and optimality plus three-site
positive-integrality/+1-sign controls.

[[theory/spine_potential/L13701_positive_summand_and_adaptive_all_orbit_gap_floor/evidence/_index|evidence/]]: Exact integer, Fraction, and floating-point verification suite for L13701:
positive-summand (rho + 1)-term orbit identity and bounds on 44 real
windows, C = 3 (3/10) threshold at N_0 = 2^(2^(10^4)), exact coefficient
0.0623351... > 1/17, adaptive all-orbit constant 0.3521880375... > 7/20
and finite threshold T_0(n), and three-site positive-integrality/+1-sign
negative controls.

***

**Conditional on provisional Alpöge statement `L13653` (via `L13677`), this card halves the Evertse dimension of `L13685` from $2\rho + 1$ to $\rho + 1$ via strictly positive gap summands, doubling the all-window gap floor to $(\frac{1}{3} - o(1))\frac{\log_2\log_2 N}{\log_2\log_2\log_2 N}$ ($3/10$ at $C = 3$ and $N_0 = 2^{2^{10^4}}$, and sub-$2$ non-contracting entrance $\alpha + 2\varepsilon$), and introduces an adaptive contracting-height stopping-time partition yielding an all-orbit (zero `H1`!) gap floor of $\frac{1}{3\log_2(1 + \alpha^2 - \alpha)} = 0.3521880375... > 7/20$ ($6.7\times$ `L13685`, $3.90\times$ `L13690` in matched log base).**

## Significance and scope

In `L13685`, splitting each gap factor $(2^{g_j} - 1)$ into two signed
$\{2, 3\}$-units produced $2\rho + 1$ summands, required a small-gap cut to
prevent vanishing subsums, capped the all-window gap rate at
$(\frac{1}{6} - o(1))\frac{\log_2\log_2 N}{\log_2\log_2\log_2 N}$ (`1/7` at
$C = 3, N_0 = 2^{2^{10^4}}$), and used fixed $4^j$-octave windows to obtain an
all-orbit rate of `1/19`.

Clause (a) observes that on $\mathbb{Z}_{\ge 1}$ under the $+1$ map, keeping
each gap summand $X_j = 2^{s_j} 3^{O_N - o(s_j)} (2^{g_j} - 1) \ge 1$ intact
yields $\rho + 1$ **strictly positive** integers whose nonempty subsums never
vanish. This eliminates the small-gap cut, halves the `L13653` ambient
dimension to $\rho + 1$, couples the window length $N$ directly with the end
bit-length $b(T^N(a))$ via $N + b(T^N(a)) \ge (1 + \alpha + \varepsilon) b(a)$,
and doubles the asymptotic all-window rate to $1/3$.

Clause (b) gives two concrete specializations: `3/10` at `L13685`'s exact
threshold $N_0 = 2^{2^{10^4}}$ and $C = 3$ (exact $2.1\times$ `L13685`'s
`1/7`), and sub-$2$ entrance $C = \alpha + 2\varepsilon = 1.5849625... + 2\varepsilon$
on every non-contracting window $b(T^N(a)) \ge (1 - \varepsilon) b(a)$.
Clause (c) exploits that sub-$2$ entrance inside an adaptive
contracting-height stopping-time partition: non-firing windows strictly
contract height by $(1 - \varepsilon)$ and sum as a geometric series, while
firing windows grow height by at most
$\gamma_\alpha = 1 + \alpha^2 - \alpha = 1.9271436279... < 2$, yielding
$\liminf \ge 0.3521880375... > 7/20$ for every positive integer orbit with
zero `H1` hypothesis (beating `L13685` by $6.7\times$ and `L13690`'s
`H1`-conditional `0.090262...` in base-2 logs — `0.130221...` in natural
logs — by $3.90\times$). Linear `(LF)` and `L529`
remain open behind `L13653`'s double-exponential $(16(\rho + 1))^{3\rho}$
dimension cap.

Clause (d) records the optimality of $c \to \alpha^+$ among contracting-height
partitions and verifies three independent negative controls showing how
positive integrality ($Q = 1$, $x_s \ge 1$) and the $+1$ sign separate this
card cleanly from the complementary all-rational theorem `L13697`.

## Dependency roles

- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]]
  and [[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]]:
  supply the effective $\{2, 3\}$-unit lower bound `L_eff(n, {2, 3}, delta)`
  powering Clause (a) (with `affineHeight = h_proj`,
  `relativeLogHeight = H_K`, and `singleBound(r, R, d, t')` strictly
  respected).
- [[theory/spine_potential/L13685_effective_evertse_floors_and_superlog_gap_count/_index|L13685]]:
  supplies the baseline $(2\rho + 1)$-term all-window (`1/6`, `1/7` at
  $N_0 = 2^{2^{10^4}}$) and all-orbit (`1/19`) benchmarks strictly upgraded by
  Clauses (a)–(c).
- [[theory/g1_tower/L13690_subexp_h1_tower_growth_and_residence_sandwich/_index|L13690]]:
  supplies the `H1`-conditional `0.130221...` natural-log (`0.090262...`
  base-2) pd-anchor gap-rate benchmark surpassed unconditionally-on-`H1` by
  $3.90\times$ in Clause (c).
- [[theory/spine_potential/L13697_effective_bounded_gap_rfc0_and_all_rational_gap_floor/_index|L13697]]:
  supplies the complementary all-rational $(2\rho + 1)$-term gap floor
  contrasted against Clause (d)'s positive-integrality controls.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root:

```sh
uv run --no-sync python -O wiki/theory/spine_potential/L13701_positive_summand_and_adaptive_all_orbit_gap_floor/evidence/main.py
```

Both the default run and `--quick` complete in under one second.

## Current standing

Proved conditionally, tier 0. Clauses (a)–(c) carry **provisional conditional
standing** on the statements-only import `L13653` (from
`https://alpo.ge/statements_only.tar.gz`, SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`, proofs
unreleased), while the positive-summand orbit identity, height bounds, and
Clause (d)'s optimality and negative controls hold unconditionally.

## Roadmap

- [ ] Re-evaluate conditional standing once proofs for `L13653` are publicly
      released and audited.
- [ ] Determine whether any dimension-free mechanism can lift the all-orbit
      gap floor past $(\log_2 t)(\log_2\log_2 t)/\log_2\log_2\log_2 t$ toward
      $(\log_2 t)^2$ or linear `(LF)`.
