---
name: theory/g2_divergence/L13584_tilt_free_geom_and_l2_energy_bridges
desc: |
  Effective conditional bridges past L980's occupation exponent eta*: a
  self-contained Fejer majorant for Psi(L, M), a small-frequency L^2
  energy bridge, a tilt-free Geom(log_2 3) L^2-energy bridge accepting
  any exponential decay rate delta > 0 and any finite frequency exponent
  nu >= 0, exact Geom(log_2 3) filter dissipation and paired-cosine
  majorant, and compatibility with L1167's necessary ceiling.
tags: []
sources: []
id: L13584
statement: |
  T is the shortcut map on the positive integers: T(n) = n/2 for even n
  and T(n) = (3n + 1)/2 for odd n. Put alpha = log_2 3,
  theta = 1/alpha = log_3 2, h = H_2(theta), and eta* = 1 - h. For a
  divergent positive T-orbit (x_t)_(t>=0), A(V) = #{t >= 0 : x_t <= V}.
  Let mu_theta be the probability measure on Z_2 whose length-M parity
  words follow Bernoulli(theta)^M, Psi(L, M) = mu_theta{(x mod 2^M) < 2^L},
  and m_l(u) = sum_(0 <= x < 2^l) mu_theta(x + 2^l Z_2) e(u x / 2^l)
  with e(t) = exp(2 pi i t). Let b_1, b_2, ... >= 1 be i.i.d.
  Geom(theta) with Pr(b_i = b) = theta (1 - theta)^(b - 1),
  B_j = b_1 + ... + b_j, X_K = sum_(j=1)^K 3^(j-1) 2^(-B_j) (mod 3^K),
  c_K^(theta)(B; u) = E_theta[e(-u X_K / 3^K) 1_(B_K = B)],
  Phi_K^(theta)(u, tau) = sum_(B >= K) c_K^(theta)(B; u) exp(i tau B),
  and E_K^(theta)(u) = sum_(B >= K) |c_K^(theta)(B; u)|^2.
  (a) FEJER MAJORANT AND L^2-ENERGY BRIDGE:
  (a1) For all integers 1 <= L < M,
  Psi(L, M) <= 2 * 2^(L - M) (1 + 2 S(L, M)), where
  S(L, M) = sum_(l = L + 1)^M sum_(0 < u < 2^(l - L), u odd) |m_l(u)|.
  (a2) If reals a, beta in (0, 1), C_2 > 0, and an integer l_0 >= 1
  satisfy sum_(0 < u < 2^(a l), u odd) |m_l(u)|^2 <= C_2 2^(-beta l) for
  all l >= l_0, then for every eps in (0, eps_0] with
  eps_0 = min(a/(1 - a), beta/(1 - beta), 1/2) there is an explicit
  constant D_eps < infinity (depending only on a, beta, l_0, C_2, eps)
  such that every divergent positive T-orbit satisfies
  A(V) <= D_eps V^(1 - (1 + eps) eta*) for all V >= 1.
  (a3) If |m_l(u)| <= C_0 2^(-c l) for all l >= l_0 and odd
  0 < u < 2^(a l) with a, c in (0, 1), the same explicit bound holds for
  every eps in (0, min(a/(1 - a), c/(1 - c), 1/2)].
  (b) TILT-FREE GEOM(LOG_2 3) L^2-ENERGY BRIDGE: suppose C_1 >= 1,
  delta in (0, 1), and nu >= 0 satisfy
  sqrt(E_K^(theta)(u)) <= C_1 u^nu (1 - delta)^K for all K >= 1 and all
  odd positive u with 3 not dividing u. With explicit constants
  gamma_0 = D_KL(theta/2 || theta), Omega = theta/(3 - 4 theta),
  zeta = -log_2(1 - 2 theta / 3),
  c_1 = min(gamma_0, (theta/2) log_2(1/(1 - delta)), zeta),
  nu_*(c_1) = log_3(theta / (2^(-c_1) - (1 - theta))) < 1,
  nu_max = max(nu, 1), a = c_1 / (1 + nu_max) in (0, 3/20), and
  C_2 = 1 + 2 pi Omega + C_1 / (delta sqrt(theta (2 - theta))):
  |m_l(u)| <= C_2 |u|^(nu_max) 2^(-c_1 l) for all l >= 0 and odd u != 0;
  hence |m_l(u)| <= C_2 2^(-a l) for all odd 0 < |u| <= 2^(a l), and
  there is an explicit constant D < infinity such that every divergent
  positive T-orbit satisfies A(V) <= D V^(1 - eta*/(1 - a)) for all
  V >= 1. In particular, this hypothesis follows (with explicit
  constants) from: uniform-in-tau decay |Phi_K^(theta)(u, tau)| <=
  C_1 u^nu (1 - delta)^K; fixed-height uniform composition character
  decay |f_(K,B)(u)| <= C_1 u^nu (1 - delta)^K on |B/K - alpha| <= eta_0;
  or paired-cosine majorant decay C_K^(theta)(u) <= C_1 u^nu (1 - delta)^K.
  (c) FILTER ENERGY DISSIPATION AND PAIRED-COSINE MAJORANT: for fixed
  K >= 1 and u in Z, with c_j(A) = E_theta[e(-u X_j^(K) / 3^K) 1_(B_j = A)],
  E_j = sum_A |c_j(A)|^2, d_j = S_theta c_(j-1),
  g_j(A) = e(-u 2^(-A) / 3^(K - j + 1)), and (D v)(A) = v(A + 1) - v(A):
  E_(j-1) - E_j = ((1 - theta) / theta^2) ||D d_j||_2^2 for 1 <= j <= K,
  and sum_A |1 - g_j(A + 1)|^2 |c_j(A + 1)|^2 <=
  (((2 - theta)^2 + theta^2) / (1 - theta)) (E_(j-1) - E_(j+1)) for
  1 <= j < K. Moreover, for all K >= 1, odd u > 0 with 3 not dividing u,
  and real tau, |Phi_K^(theta)(u, tau)| <= C_K^(theta)(u) =
  E_theta[prod_(1 <= j <= floor(K/2), b_(2j-1)+b_(2j)=3) |cos(pi
  theta_K(j, B_(2j)))|], where theta_K(j, y) is the centered fractional
  part of u 2^(1-y) / 3^(K - 2j + 2) mod 1.
  (d) COMPATIBILITY WITH L1167: under Geom(theta), no uniform-in-xi
  exponential bound sup_(3 not dividing xi) sqrt(E_K^(theta)(xi)) <=
  C (1 - delta)^K holds for any delta > 0, and any bound
  sqrt(E_K^(theta)(u)) <= C_1 u^nu (1 - delta)^K over all odd positive u
  prime to 3 requires nu >= -log(1 - delta)/log 3. Because clause (b)
  imposes no upper bound on nu and no lower bound on delta > 0, every
  pair (delta, nu) with 0 < delta < 1 and nu >= -log(1 - delta)/log 3
  yields an effective occupation exponent strictly exceeding eta*.
  Clauses (a)-(b) use L980 and clause (d) uses L1167. None of the
  conditional decay hypotheses is established here. [map: shortcut T]
status: proved
tier: 0
depends_on: [L980, L1167]
created: 2026-12-07T08:47:43Z
updated: 2026-12-07T09:02:03Z
---

# theory/g2_divergence/L13584_tilt_free_geom_and_l2_energy_bridges

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13584_tilt_free_geom_and_l2_energy_bridges/_proof|_proof]]: Proof of L13584: exact C = 1 Fejer majorant for Psi(L, M), Cauchy-Schwarz
L^2-energy bridge and self-contained L980 charging recursion to A(V),
exact tilt-free Geom(log_2 3) duality identity, remainder bound, and
stopped-walk splitting propagation, filter energy dissipation and
paired-cosine majorant, and L1167 dyadic-lift necessity bound.

[[theory/g2_divergence/L13584_tilt_free_geom_and_l2_energy_bridges/evidence/_index|evidence/]]: 50-digit mpmath constant checks and float64/complex128 finite identity
checks for L13584: Fejer majorant and Psi(L, M) bound (M <= 12), exact
tilt-free duality, closed-form omega_l, and first-bit splitting
(l <= 10), Geom(log_2 3) filter dissipation and paired-cosine majorant
(K <= 20 / 12), and the L1167 dyadic lift u_K = 3^K - 2^floor(1.4 K)
(K <= 40).

***

**Tilt-free `Geom(log_2 3)` $L^2$-energy or small-frequency $L^2$-energy
decay at any positive exponential rate and any finite frequency exponent
implies an effective divergent occupation exponent strictly exceeding
`L980`'s `eta* = 1 - H_2(log_3 2)`.**

## Statement

With the shortcut map `T`, `alpha = log_2 3`, `theta = log_3 2`,
`h = H_2(theta) = 0.9499555...`, `eta* = 1 - h = 0.0500444...`, the
2-adic Bernoulli measure `mu_theta`, tilted interval mass `Psi(L, M)`,
level-`l` Fourier coefficients `m_l(u)`, and the i.i.d. `Geom(theta)`
reversed-Syracuse walk `(B_K, X_K)` with slices `c_K^(theta)(B; u)`,
characteristic function `Phi_K^(theta)(u, tau)`, and `L^2`-energy
`E_K^(theta)(u) = sum_(B>=K) |c_K^(theta)(B; u)|^2`:

- **(a) Self-contained Fejer majorant and small-frequency `L^2`-energy
  bridge.**
  - *(a1)* `Psi(L, M) <= 2 * 2^(L-M) (1 + 2 S(L, M))` for all integers
    `1 <= L < M`, where `S(L, M)` sums `|m_l(u)|` over `L < l <= M` and
    odd `0 < u < 2^(l - L)`.
  - *(a2)* If `sum_(0 < u < 2^(a l), u odd) |m_l(u)|^2 <= C_2 2^(-beta l)`
    for all `l >= l_0` (`a, beta in (0, 1)`), then for every
    `eps in (0, eps_0]` with
    `eps_0 = min(a/(1 - a), beta/(1 - beta), 1/2)` there is an explicit
    `D_eps < infinity` such that `A(V) <= D_eps V^(1 - (1 + eps) eta*)`
    for all `V >= 1` on every divergent positive `T`-orbit.
  - *(a3)* Under the pointwise bound `|m_l(u)| <= C_0 2^(-c l)` for odd
    `0 < u < 2^(a l)` (`a, c in (0, 1)`), the same explicit bound holds
    for every `eps in (0, min(a/(1 - a), c/(1 - c), 1/2)]`.
- **(b) Tilt-free `Geom(log_2 3)` `L^2`-energy bridge.** Suppose
  `sqrt(E_K^(theta)(u)) <= C_1 u^nu (1 - delta)^K` for all `K >= 1` and
  all odd positive `u` prime to `3`, for *any* `delta in (0, 1)` and
  *any* `nu >= 0`. Then with explicit constants
  `gamma_0 = D_KL(theta/2 || theta) = 0.29461276...`,
  `Omega = theta/(3 - 4 theta) = 1.32470069...`,
  `zeta = -log_2(1 - 2 theta / 3) = 0.78741780...`,
  `c_1 = min(gamma_0, (theta/2) log_2(1/(1 - delta)), zeta)`,
  `nu_max = max(nu, 1)` (since `nu_*(c_1) <= nu_*(gamma_0) = 0.315289... < 1`),
  and `a = c_1 / (1 + nu_max) in (0, 3/20)`:
  `|m_l(u)| <= C_2 |u|^(nu_max) 2^(-c_1 l)` for all `l >= 0` and odd
  `u != 0`, whence `|m_l(u)| <= C_2 2^(-a l)` for `0 < |u| <= 2^(a l)`
  and `A(V) <= D V^(1 - eta*/(1 - a))` for all `V >= 1` with explicit
  `D < infinity`. Sufficient inputs (with explicit constants) are:
  uniform-in-`tau` decay of `|Phi_K^(theta)(u, tau)|`; fixed-height
  composition-character decay `|f_(K,B)(u)| <= C_1 u^nu (1 - delta)^K`
  on `|B/K - alpha| <= eta_0`; or paired-cosine majorant decay
  `C_K^(theta)(u) <= C_1 u^nu (1 - delta)^K`.
- **(c) `Geom(log_2 3)` filter energy dissipation and paired-cosine
  majorant.** Exact step dissipation
  `E_(j-1) - E_j = ((1 - theta) / theta^2) ||D d_j||_2^2` (`1 <= j <= K`),
  weighted phase bound
  `W_j^+ <= (((2 - theta)^2 + theta^2) / (1 - theta)) (E_(j-1) - E_(j+1))`
  (`1 <= j < K`, constant `6.15716307...`), and the exact paired-cosine
  positive majorant `|Phi_K^(theta)(u, tau)| <= C_K^(theta)(u)` for all
  `K >= 1`, odd `u > 0` prime to `3`, and `tau in R`.
- **(d) Compatibility with `L1167`.** Under `Geom(theta)`, no
  uniform-in-`xi` exponential bound on `sqrt(E_K^(theta)(xi))` holds
  for any `delta > 0`, and any bound
  `sqrt(E_K^(theta)(u)) <= C_1 u^nu (1 - delta)^K` over odd positive `u`
  prime to `3` forces `nu >= -log(1 - delta)/log 3`. Because clause (b)
  imposes no upper bound on `nu` and no lower bound on `delta > 0`, the
  entire admissible half-strip `{0 < delta < 1, nu >= -log(1 - delta)/log 3}`
  beats `L980` effectively.

The complete proof is on [the proof page](_proof.md).

## What it says

In the `Geom(2)` route of
[[research/g2_divergence/occupation_exponent_l980/_index|the occupation-exponent research page]]
Step 3b(vii), changing measure from `Geom(2)` to `mu_theta` introduces
an exponential tilt penalty, forcing the open input
[[theory/models_computation/tao_power_rate/L1162_uniform_odd_core_decay/_index|L1162]]
to demand a tight fixed decay rate `rho = log_2 3 - 1 = 0.5849625...`
within the narrow core-exponent window `0.43803 <= kappa < 0.48808`
left by
[[theory/models_computation/tao_power_rate/L1167_joint_fourier_rate_ceiling/_index|L1167]].
Working directly under the critically-tilted law `Geom(log_2 3)`
eliminates that tilt penalty completely: in the exact duality identity
for `m_l(u)`, the `mu_theta` weight factors into
`(1 - theta)^(l - B) Pr_theta(b_1, ..., b_K)` with no exponential
overhead. Consequently, *any* exponential decay `(1 - delta)^K`
(`delta > 0`) and *any* polynomial frequency growth `u^nu` (`nu >= 0`)
for `sqrt(E_K^(theta)(u))` propagates via the exact first-bit splitting
recursion to `(D_(a,a))` and yields an **effective** occupation exponent
strictly above `eta*`. Clause (a1) also replaces the Selberg majorant
reference in Step 3b(v) with a ten-line self-contained Fejer majorant.

## What it does not give

- **No unconditional effective exponent past `eta*`.** None of the
  conditional inputs — `(L2_(a,beta))`, `(D_(a,c))`, `(E_theta(nu, delta))`,
  `f_(K,B)` decay, or `C_K^(theta)(u)` decay — is established here. For an
  unconditional (non-effective) exponent strictly above `eta*`, see
  [[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_index|L13583]].
- **No claim of strict logical weakening over Collatz.** Over Collatz,
  `(exists a, beta) (L2_(a,beta))` is equivalent to
  `(exists a, c) (D_(a,c))`; what clause (a2) adds is an explicit
  quantitative exponent `eps_0` from `L^2` averages without needing a
  pointwise bound first. `L1162` implies `(E_theta(kappa, 1 - 2(1 - theta)))`
  in three lines (Remark 2.2 of the proof page), whereas the paired-cosine
  input `C_K^(theta)(u)` is incomparable with `L1162`.
- **Untwisted `tau = 0` decay is not excluded by clause (d).** Clause (d)
  rules out uniform-in-`xi` exponential decay of `sqrt(E_K^(theta)(xi))`
  (and hence of `sup_tau |Phi_K^(theta)(xi, tau)|`), not untwisted
  `Phi_K^(theta)(xi, 0)` decay.

## What was on file and what is new

On [[research/g2_divergence/occupation_exponent_l980/_index|the occupation-exponent research page]],
Step 3b(v) reported a conditional bridge from `(D_(a,c))` resting on an
unaudited Selberg majorant, and Step 3b(vii) reported a bridge from the
open `Geom(2)` claim `L1162` with fixed rate `rho = log_2 3 - 1` and
ceiling `0.0709208...`. This claim files a completely self-contained
Fejer majorant (clause (a1)), extends the bridge to small-frequency
`L^2`-energy (clause (a2)) and tilt-free `Geom(log_2 3)` `L^2`-energy
with arbitrary `(delta, nu)` (clause (b)), proves the `Geom(log_2 3)`
counterpart of `L1168`'s filter dissipation together with an exact
paired-cosine positive majorant (clause (c)), and establishes the exact
`L1167` lower bound `nu >= -log(1 - delta)/log 3` under `Geom(theta)`
(clause (d)). For the phase-free two-copy collision and exceptional-set
extensions built directly on this claim, see
[[theory/g2_divergence/L13585_two_copy_collision_and_exceptional_set_bridges/_index|L13585]].

## Standing

Proved, tier 0: author-recorded by Plasma AI. No independent review is
filed under the verification contract, and no Lean declaration covers
the claim.

**Area frame.**
[[theory/g2_divergence/_index|The g2_divergence chapter frames effective and non-effective occupation exponents past L980]].

**Dependency roles.**

- [[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980 (tier 0) supplies the divergent occupation count `A(V)`, Terras's parity-vector bijection (Lemma 1), the affine cap (Lemma 2), and the one-step charging recursion over powers of `3` with `A(V) = 0` for `V < 3`]],
  consumed in clauses (a) and (b).
- [[theory/models_computation/tao_power_rate/L1167_joint_fourier_rate_ceiling/_index|L1167 (tier 0) supplies the uniform composition-tail limit `overline(psi(1/s))` and local holomorphy with `psi(1) = 1 != 0` (Sections 1-3 of its proof)]],
  consumed in clause (d).

**Comparison-only references.** `L1162`,
[[theory/models_computation/tao_power_rate/L1168_reached_energy_observation/_index|L1168 (the `theta = 1/2` special case of clause (c) with dissipation constant `5`)]],
and `L13583` are cited for comparison only; no proof step consumes them.

## How to verify

Read [the proof page](_proof.md), then run the finite check suite from
the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13584_tilt_free_geom_and_l2_energy_bridges/evidence/main.py
```

The default run takes a few seconds (`--quick` takes about one second)
and checks 50-digit `mpmath` constants, the Fejer majorant and
`Psi(L, M)` bound up to `M = 12`, the exact duality identity, closed-form
`omega_l`, and first-bit splitting up to `l = 10`, filter energy
dissipation and the paired-cosine majorant up to `K = 20` / `K = 12`,
and the `L1167` dyadic lift up to `K = 40`.

## Roadmap

- [ ] Independent fresh-context adversarial verification (tier 1)
- [ ] Prove any one of the conditional effective inputs of clause (b)
      (or of [[theory/g2_divergence/L13585_two_copy_collision_and_exceptional_set_bridges/_index|L13585]])
      to obtain an unconditional effective exponent strictly above `eta*`
