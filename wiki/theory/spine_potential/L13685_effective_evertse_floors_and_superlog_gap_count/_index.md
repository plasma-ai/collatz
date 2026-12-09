---
name: theory/spine_potential/L13685_effective_evertse_floors_and_superlog_gap_count
desc: |
  Conditional on provisional Alpoge statements L13653, L13637, and
  L13674 (via L13677), makes L13511, L13512, and L13521 effective with
  quantitative super-logarithmic rates, proves the first all-window gap
  floor at entrance C = 2 and first super-logarithmic all-orbit gap
  count breaking the Theta(log_2 t) barrier, and establishes sharp
  scaling obstructions against L13534, trivariate (MG_2), and (G2).
tags: []
sources: []
id: L13685
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13653, L13637, L13674).
  Let T(x) = x/2 (x even), (3x + 1)/2 (x odd) be the shortcut Collatz
  map on Z_(>=1), b(n) = floor(log_2 n) + 1, E_t(n) the count of even
  terms among n, T(n), ..., T^(t-1)(n), and rho_N(n) the count of
  maximal consecutive blocks of even terms (gaps) among the first N
  terms. Let L_eff(R, S_0, eps) be the effective Evertse constant of
  L13677(b).
  (a) EFFECTIVE AND QUANTITATIVE-RATE L13511, L13512, AND L13521 (from
  L13677(b), L13511, L13512, L13521):
  (a1) For q >= 2, finite nonempty P subset Z_(>q) coprime to q with
  a = min P, b = max P, D >= 1, h = D/(a - q), h_+ = max(h, 1),
  R in Z_(>=0), eta > 0, S_0 = {p prime : p | q prod_(s in P) s}, and
  theta = (eta ln q) / (ln q + (1 + eta) ln b), every chain
  q x_(i+1) = m_i x_i + d_i (m_i in P, |d_i| <= D, x_i >= 1) with at
  most R nonzero defects satisfies
  L <= (1 + eta) log_q(x_0 + 2) + C_chain(q, P, D, R, eta),
  with explicit C_chain <= C_large(R) + (R + 1)(log_q h_+ + 1 +
  (1 + eta)((log_q b) log_q h_+ + log_q(b + D + 2))) and
  C_large(R) = (L_eff(R, S_0, theta) + R ln D + theta ln 2) /
  (ln q - theta ln b).
  (a2) Specializing to q = 8, P = {9}, D = 54 k 4^k + 1, R = k makes
  L13521 effective with explicit constant
  C_L13521(k, eta) = (1 + eta)(k + 1) log_2 3 +
  3 C_chain(8, {9}, 54 k 4^k + 1, k, eta) + 2 k.
  (a3) Optimizing R(k) = floor((ln k)/(4 ln ln k)) in L13511 Prop. 3.1
  and L13512 (q = 8, P = {9, 27, 81}, D = 44, eta = 1,
  rho = 1 + 2 ln(81/8)/ln 8) yields explicit constants k_0, t_0, C_0 > 0
  such that ln ln(M_k + 2) <= (5 ln rho) (k ln ln k) / ln k for all
  k >= k_0 and
  E_t(n) >= (1 / (6 ln rho)) ((ln t)(ln ln t) / ln ln ln t) -
  ceil(log_10(n + 1)) - C_0 for all n >= 1, t >= t_0, together with the
  corresponding quantitative rates for L13511(c) (DC_eps(x; p/q) >=
  c_{p,q} (ln ln x)(ln ln ln x)/(ln ln ln ln x) for x >= x_0(p, q)) and
  L13511(d) (|hat nu(xi)| <= C exp(-c' (ln ln |xi|)(ln ln ln |xi|)/(ln ln ln ln |xi|))).
  (b) FIRST ALL-WINDOW GAP FLOOR AT ENTRANCE C = 2 AND SUPER-LOGARITHMIC
  ALL-ORBIT GAP COUNT (from L13677(b)):
  (b1) Put N_0 = 2^(2^(10^4)). For every integer a >= 1 and every
  integer N >= max(N_0, 2(1 + b(a))) (with no restriction on the number
  or length of long gaps),
  rho_N(a) >= (1/7) (log_2 log_2 N) / (log_2 log_2 log_2 N),
  and asymptotically >= (1/6 - o(1)) (log_2 log_2 N)/(log_2 log_2 log_2 N).
  (b2) Effective k-block removal: partition [0, N) into maximal odd runs
  and maximal even gaps ("blocks"). For every integer a >= 1, every
  integer k >= 0, every real eps in (0, 1/2], and every integer
  N >= N_*(k, eps) := max(2^100, ceil(36*(k + 1)^2 / eps^2),
  ceil((6 / (eps * ln 2)) * L_eff(k + 1, {2, 3}, eps/10))), if
  rho_N(a) <= (log_2 N)/100, then removing any k blocks from [0, N) leaves
  N <= b(a) + (log_2 3) O_* + E_* + eps N, where O_* (resp. E_*) counts
  the odd (resp. even) terms of [0, N) outside the removed k blocks.
  (b3) Put U(n) = max(N_0, 4(2 + b(n))). For every integer n >= 1 and
  every t >= 16 U(n),
  rho_t(n) >= (1/19) ((log_2 t)(log_2 log_2 t)) / (log_2 log_2 log_2 t) -
  (1/18) (log_2 U(n) + 2) (log_2 log_2 t) / (log_2 log_2 log_2 t),
  strictly breaking the Theta(log_2 t) all-orbit gap barrier.
  (c) SHARP SCALING OBSTRUCTIONS (from L13653, L13637, L13674, L13534,
  L13601):
  (c1) Any chain bound with ln ln C_chain(R) >= c R ln R caps L13512 at
  E_t(n) = O((ln t)(ln ln t) / ln ln ln t) << (log_2 t)^2 / 400
  (L13534) (with Theta when ln ln C_chain(R) ~ c R ln R). Surpassing
  L13534's asymptotic order Theta((log_2 t)^2) via L13512 requires
  liminf_{R -> inf} (ln C_chain(R))/R = 0 (while beating the constant
  1/400 at linear growth ln C_chain(R) = c R requires
  c < 100 (ln 2)^2 / ln rho = 41.0146...).
  (c2) On trivariate Pade (MG_2) (L13601(c), r <= 15), beating the
  unkept tail 2^(-N/(Lambda m)) requires precision t' >= 10 Lambda m,
  which under L13653's t'^6 (log t')^7 scaling caps m = O((log_2 N)^(1/6))
  and Dirichlet-grid alignment at rho = O(log_2 log_2 N) (strictly below
  Omega(log_2 N / log_2 log_2 N); L13637 and L13674 are weaker at
  tower 3 in 1/eps).
  (c3) The infinite family of non-integer periodic rational orbits
  x_h = (3^h - 2^h)/(2^p - 3^h) (p = ceil(alpha*h), 4/3 < 2^p / 3^h < 7/5,
  h >= 7, h -> inf, obeying 2 < x_h < 3 and Step-1 gap multiplier < 2)
  satisfies over 11 periods N_h = 11*p >= 10*(1 + ceil(log_2 H_h)) -> inf
  with fixed rho_(N_h)(x_h) = 11 < c*log_2 N_h for any c > 0 once h is
  large (explicit member in the broader 1 < 2^p/3^h < 3/2 family:
  (h, p) = (41, 65) on 1^41 0^24 with N = 715 >= 10*(1 + ceil(log_2 H)) = 660
  and rho = 11), blocking every rational-blind proof of asymptotic (G2)
  at entrance 10; Clause (b) clears both 4/7 (Step 1 gap multiplier < 2)
  and the x_h family (Step 3 denominator integrality Q = 1), but L13653's
  (16 r)^(3 r) scaling caps the rate at (log_2 log_2 N)/(log_2 log_2 log_2 N). [map: shortcut T]
status: proved
tier: 0
depends_on: [L13511, L13512, L13521, L13534, L13601, L13637, L13653, L13674, L13677]
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/spine_potential/L13685_effective_evertse_floors_and_superlog_gap_count

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13685_effective_evertse_floors_and_superlog_gap_count/_proof|_proof]]: Proof of L13685: effective L13511/L13512/L13521 chain and game-rate
bounds, first all-window gap floor at entrance C = 2 via (2*rho+1)-term
L13677(b) Effective Evertse Theorem 2, disjoint-starts octave cascade
for super-logarithmic all-orbit gap counts, and sharp L13534/(MG_2)/(G2)
scaling obstructions.

[[theory/spine_potential/L13685_effective_evertse_floors_and_superlog_gap_count/evidence/_index|evidence/]]: Exact int, Fraction, and asymptotic verification suite (24 checks)
for L13685: L13512 parameters and optimal R(k) domination, L13521
block transitions, small-start (b/q)^s recursion, (2*rho + 1)-term
gap identity, (k + 1)-group k-block removal, dual integrality controls
(4/7 and infinite x_h family), disjoint-starts octave cascade (> 1/19),
and L13534/(MG_2) ceilings.

***

**Conditional on provisional Alpöge statements `L13653`, `L13637`, and `L13674`, this card delivers effective quantitative rates for `L13511`–`L13521`, proves the first all-window gap floor at entrance $C = 2$ and first super-logarithmic all-orbit gap count breaking the $\Theta(\log_2 t)$ barrier, and maps the exact scaling ceilings against `L13534`, `(MG_2)`, and `(G2)`.**

## Significance and scope

Unconditionally in the corpus,
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534]]
gives a squared-logarithmic floor on *even steps*
($E_t \ge (\log_2 t)^2/400$), whereas all-orbit *gap* counts
$\rho_t(n)$ (counting maximal consecutive blocks of even terms) were
capped at $\Omega(\log_2 t)$ because a single long gap can consume two
octaves. Clause (b) breaks this $\Theta(\log_2 t)$ barrier for every
positive integer orbit simultaneously: applying the effective Evertse
engine
[[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]]
Clause (b) directly to the exact $(2\rho + 1)$-term gap-summand orbit
identity gives the first growing-with-$N$ all-window gap floor at
entrance $C = 2$ with zero restriction on the number or length of long
gaps, and a disjoint-starts octave cascade lifts it to
$\rho_t(n) \ge \frac{1}{19} \frac{(\log_2 t)(\log_2\log_2 t)}{\log_2\log_2\log_2 t} - \frac{1}{18}(\log_2 U(n) + 2)\frac{\log_2\log_2 t}{\log_2\log_2\log_2 t}$.

Clause (a) simultaneously makes
[[theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/_index|L13511]],
[[theory/g2_divergence/L13512_uniform_seed_even_step_floor/_index|L13512]],
and
[[theory/models_computation/tao_power_rate/L13521_low_depth_stretch_defect_bound/_index|L13521]]
effective with explicit small-start $(b/q)^s$ recursion and quantitative
super-logarithmic rates, while Clause (c) establishes why neither
`L13653`, `L13637`, nor `L13674` can beat `L13534` via `L13512` or
reach $\Omega(\log_2 N)$ on `(MG_2)` or `(G2)`.

## Dependency roles

- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]]
  and [[../library/alpoge_2026_diophantine_statements/effective_subspace|effective_subspace]]:
  supplies the underlying effective Subspace Theorem `singleBound`
  consumed via `L13677(b)` in Clauses (a)–(b) and analyzed for scaling
  ceilings in Clause (c).
- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13637_abc_inequality_rationals/_index|L13637]]
  and [[../library/alpoge_2026_diophantine_statements/abc_inequality_rationals|abc_inequality_rationals]]:
  supplies the `tower 3` explicit $abc$ scaling benchmark in Clause (c).
- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13674_vojta_conjecture/_index|L13674]]
  and [[../library/alpoge_2026_diophantine_statements/vojta_conjecture|vojta_conjecture]]:
  supplies the `tower 5` / `threeFold` Vojta scaling benchmark in
  Clause (c).
- [[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]]:
  supplies Effective Evertse Theorem 2 and Corollary 1 (`L_eff(n, S_0, eps)`)
  in Clause (b) of `L13677`, directly powering Clauses (a) and (b) here.
- [[theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/_index|L13511]],
  [[theory/g2_divergence/L13512_uniform_seed_even_step_floor/_index|L13512]],
  and [[theory/models_computation/tao_power_rate/L13521_low_depth_stretch_defect_bound/_index|L13521]]:
  supply the chain lemma, paid-move game, low-depth stretch reduction,
  and Bernoulli convolution framework upgraded to effective quantitative
  form in Clause (a).
- [[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534]]
  and [[theory/g2_divergence/L13601_multi_gap_octave_cascade_and_trivariate_obstructions/_index|L13601]]:
  supply the $(\log_2 t)^2/400$ benchmark and trivariate Padé `(MG_2)`
  obstruction architecture analyzed in Clause (c).

## How to verify

Read [the proof page](_proof.md), then run the verification suite from
the repository root:

```sh
uv run --no-sync python -O wiki/theory/spine_potential/L13685_effective_evertse_floors_and_superlog_gap_count/evidence/main.py
```

Both the default run and `--quick` execute all 24 checks in under one
second.

## Current standing

Proved conditionally, tier 0. This card has **provisional conditional
standing**: its conclusions depend on the unreleased statements-only
imports `L13653`, `L13637`, and `L13674` (from `statements_only.tar.gz`,
treated as proved for now pending release of their proofs). The
deduction from those imports (via `L13677(b)`) to Clauses (a)–(c) has
survived independent fresh-context hostile verification, including
regression checks on the restored small-start $(b/q)^s$ recursion, the
dual positive-integrality controls (`4/7` and `1^41 0^24`), and the
disjoint-starts octave cascade constant `> 1/19`.

## Roadmap

- [ ] Re-evaluate conditional standing once proofs for `L13653`,
      `L13637`, and `L13674` are publicly released and audited.
- [ ] Determine whether a sharper dependence on dimension $r$ in
      effective $S$-unit bounds can push all-window gap counts beyond
      $(\log_2\log_2 N)/(\log_2\log_2\log_2 N)$.
