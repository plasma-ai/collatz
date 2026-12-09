---
name: theory/spine_potential/L13608_global_l13533_base2_moment_ceiling
desc: |
  Global unconditional ceiling on the L13533 Base-2 block-moment
  occupation scheme across all block lengths b >= 1, order sets K,
  tilt menus Z, horizons L > 1, and thresholds p_0 <= theta:
  closed-form flat ceiling beta >= 922019/1000000 (eta < 0.0779803)
  and exact tilt-kink ceiling beta >= 9229/10000 (eta <= 771/10000 =
  0.0771).
tags: []
sources: []
id: L13608
statement: |
  Let alpha = log_2 3, theta = 1/alpha, H_2(p) = -p log_2 p -
  (1 - p) log_2(1 - p), c(p) = max(1, alpha p), omega(p) = min(1, 2 alpha p),
  and for any block length b >= 1, finite order set K subset (1, inf),
  finite tilt menu Z subset R_(>0), and horizon L > 1 (budget
  g_L = 2(1 - 1/L)), let A_(k,b)(z) = sum_(d mod 2^b) (sum_(x mod 2^b)
  z^(a_b(x) + a_b(x + d)))^k (where a_b(x) is the odd-step count in the
  first b shortcut Collatz steps of x mod 2^b), F_(k,b)(z) =
  (log_2 A_(k,b)(z))/(2 k b), S_1(p) = H_2(p), S_inf(p) = H_2(p)/2,
  S_k(p) = min(((k + 1)/(2 k)) H_2(p), min_(z in Z) [F_(k,b)(z) -
  p log_2 z]), V_k(p) = (1 - omega(p)) H_2(p) + omega(p) S_k(p),
  W_k(p) = c(p) omega(p) (1 - 1/k), psi_lambda(p) =
  min_(k in {1} union K union {inf}) [V_k(p) + lambda W_k(p)], and
  R_L(p_0) = sup_(mean(pi) >= p_0) V_(g_L)(pi).
  (a) TWO-BRANCH BASE-2 LOWER BOUND: for every b >= 1, k > 1, z > 0,
  and p in [0, 1], F_(k,b)(z) >= max(log_2(1 + z) - (k - 1)/(2 k),
  (1/2) log_2(1 + z^2)). Putting u = 1 - 1/k in (0, 1) and
  S^(2,lb)(p; u) = inf_(z > 0) [max(log_2(1 + z) - u/2,
  (1/2) log_2(1 + z^2)) - p log_2 z], one has
  S_k(p) >= min((1 - u/2) H_2(p), S^(2,lb)(p; u)) >=
  max(H_2(p)/2, H_2(p) - u/2), with explicit three-piece formula for
  S^(2,lb)(p; u) on p in [1/2, 1) that is nonincreasing in u.
  (b) HORIZON-INDEPENDENT DUALITY: for any profile pi = {(m_i, p_i)}
  with mean(pi) >= theta and any real lambda >= 0, every L > 1 and
  p_0 <= theta satisfy L R_L(p_0) >= 2 lambda + L (sum_i m_i
  psi_lambda(p_i) - 2 lambda).
  (c) GLOBAL BASE-2 CEILINGS (ALL b, K, Z, L > 1, p_0 <= theta):
  (1) Closed-form flat ceiling: for p_1 in [1/(2 alpha), theta),
  p_2 in (theta, 1) with m_1 = (p_2 - theta)/(p_2 - p_1),
  m_2 = (theta - p_1)/(p_2 - p_1), and
  lambda^* = (1/2)(m_1 H_2(p_1) + m_2 H_2(p_2)) /
  (2 - m_1 H_2(p_1) - m_2 alpha p_2 H_2(p_2)) satisfying
  lambda^* alpha p_2 <= 1/2, L R_L(p_0) >= 2 lambda^*; at p_1 = 23/40,
  p_2 = 679/1000, L R_L(p_0) >= 2 lambda^* = 0.92201973946191... >
  922019/1000000 (gain 1 - L R_L(p_0) < 0.0779803).
  (2) Certified tilt-kink ceiling: at p_1 = 289/500, p_2 = 337/500,
  and lambda_0 = 46145/100000, L R_L(p_0) >= 2 lambda_0 = 9229/10000 =
  0.9229 (gain 1 - L R_L(p_0) <= 771/10000 = 0.0771).
  [map: occupation exponent barriers]
status: proved
tier: 0
depends_on: []
created: 2026-12-07T09:42:30Z
updated: 2026-12-09T08:08:24Z
---

# theory/spine_potential/L13608_global_l13533_base2_moment_ceiling

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13608_global_l13533_base2_moment_ceiling/_proof|_proof]]: Self-contained proof of L13608: inline parity-word bijection,
two-branch Base-2 moment lower bound and exact three-piece kink
formula, horizon-independent fixed-point duality, and 256-bit arb
certification of beta >= 9229/10000.

[[theory/spine_potential/L13608_global_l13533_base2_moment_ceiling/evidence/_index|evidence/]]: Direct Base-2 moment checks and strictly decidable 256-bit arb
certification for L13608: Lemma (a) on b in {1, 2, 4, 6}, closed-form
flat ceiling (> 922019/1000000), and N = 4000 monotonicity-enclosure
certification of beta >= 9229/10000 (eta <= 771/10000).

***

**Global unconditional ceiling on the `L13533` Base-2 block-moment
scheme across all block lengths `b >= 1`, order sets `K`, tilt menus
`Z`, and horizons `L > 1`: `L R_L(p_0) >= 9229/10000 = 0.9229`
(occupation gain `eta <= 771/10000 = 0.0771`), with a five-line
closed-form flat ceiling `L R_L(p_0) > 922019/1000000`.**

## Statement

With the Base-2 block-moment quantities `A_(k,b)(z)`, `F_(k,b)(z)`,
`S_k(p)`, `V_k(p)`, `W_k(p)`, `psi_lambda(p)`, and `R_L(p_0)` of
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533]]
(restated in full in the frontmatter):

- **(a) Unconditional two-branch Base-2 moment lower bound.** For every
  `b >= 1`, `k > 1`, `z > 0`, and `p in [0, 1]`,
  `F_(k,b)(z) >= max(log_2(1 + z) - (k - 1)/(2 k), (1/2) log_2(1 + z^2))`.
  With `u = 1 - 1/k`, `S_k(p) >= min((1 - u/2) H_2(p), S^(2,lb)(p; u)) >= max(H_2(p)/2, H_2(p) - u/2)`,
  and `S^(2,lb)(p; u)` admits an explicit three-piece closed form on
  `p in [1/2, 1)` that is nonincreasing in `u`.
- **(b) Horizon-independent fixed-point duality.** For any profile
  `pi = {(m_i, p_i)}` with `mean(pi) >= theta` and any real
  `lambda >= 0`, every `L > 1` and `p_0 <= theta` satisfy
  `L R_L(p_0) >= 2 lambda + L (sum_i m_i psi_lambda(p_i) - 2 lambda)`.
  In particular, `sum_i m_i psi_lambda(p_i) >= 2 lambda` forces
  `L R_L(p_0) >= 2 lambda` uniformly over all `L > 1` and `p_0 <= theta`.
- **(c) Global Base-2 ceilings (all `b >= 1`, `K`, `Z`, `L > 1`,
  `p_0 <= theta`).**
  1. *(Closed-form flat ceiling)* Taking `p_1 = 23/40` and
     `p_2 = 679/1000` yields
     `L R_L(p_0) >= 2 lambda^* = 0.92201973946191... > 922019/1000000`
     (`1 - L R_L(p_0) < 0.0779803`).
  2. *(Certified tilt-kink ceiling)* Taking `p_1 = 289/500`,
     `p_2 = 337/500`, and `lambda_0 = 46145/100000` yields
     `L R_L(p_0) >= 2 lambda_0 = 9229/10000 = 0.9229`
     (`1 - L R_L(p_0) <= 771/10000 = 0.0771`).

The complete proof is on [the proof page](_proof.md).

## What it says

No choice of Base-2 block length `b` (even arbitrarily large), order
set `K`, tilt menu `Z`, or horizon `L > 1` within `L13533`'s modulo-`2^b` moment
framework can push the occupation gain above `0.0771`. Setting
`p_1 = p_2 = theta` in clause (c.1) recovers
`2 lambda^*(theta) = h/(2 - h) = beta_FH` from
[[theory/spine_potential/L13607_separated_fourier_holder_occupation_wall/_index|L13607]];
the gap between `0.0771` and `0.095318...` arises precisely because at
`p_2 > theta` the Subspace Theorem width budget scales as
`c(p_2) = alpha p_2 > 1` while Base-2 dispersion modulo `2^u` caps at
`1` bit per step. The dual Base-3 moment construction designed to
recover those missing `alpha p - 1` bits per step is developed on
[[theory/spine_potential/L13609_base3_dual_submultiplicative_moments/_index|L13609]].

## Standing

**Proved, tier 0.** Completely self-contained (`depends_on: []`; the
parity-word bijection `Z/2^b Z -> {0, 1}^b` is proved inline and only
the definitions from `L13533` are referenced).

## Scope

Caps the Base-2 mod-`2^u` block-moment scheme of `L13533` across all
parameters. Does not cap extensions that add non-Base-2 pair-moment
bounds such as `L13609`'s Base-3 dual moments (which are still bounded
by `L13607`'s `0.095318...` ceiling while using separated `L^2`
Fourier–Hölder).

## Evidence

[The evidence script](evidence/main.py) verifies clause (a) directly
against exact Base-2 moments `A_(k,b)(z)` (`b in {1, 2, 4, 6}`),
certifies clause (c.1) in 256-bit `flint.arb`, and certifies clause
(c.2) using strictly decidable 256-bit `flint.arb` monotonicity
enclosures (`N = 4000` subintervals, sound `min_lb.min(cand)` minima).

## Roadmap

- [ ] Independent adversarial verification under `docs/verification.md` for tier-1 promotion (zero-import).
- [ ] Surpass the Base-2 block-moment ceiling via non-Base-2 pair moments such as [[theory/spine_potential/L13609_base3_dual_submultiplicative_moments/_index|L13609]]'s Base-3 dual construction.
