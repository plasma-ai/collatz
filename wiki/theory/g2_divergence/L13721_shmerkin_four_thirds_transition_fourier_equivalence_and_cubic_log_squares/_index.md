---
name: theory/g2_divergence/L13721_shmerkin_four_thirds_transition_fourier_equivalence_and_cubic_log_squares
desc: |
  Sharp 4/3 subset-sum multiplicity phase transition in L13565
  (crossing at tau_cross = 1/log_2(3/2) = 1.70951129..., sparse-layer
  M_N = 2^(o(N)), and pointwise fixed-E minimax base < 4/3); cubic-log
  (log b)^3 floor for >= b/16 individual squares (m + h)^2 in every
  short block and exact scalar equivalence U(V) asymp F_(1/6)(V) and
  U(m, H) asymp w(m^2) + D_(1/(24 H))(2 m) + log H (H >= 3); Fourier
  equivalence between (T) and power decay of the Collatz observable
  mu_(2/3) (with Frostman exponent 1 via Shmerkin 2019 Thm 1.11) and
  exact Mahler continuation threshold c_* > theta; plus unrestricted
  polynomial-doubling run floor B_N >> (ln N ln ln N)^(1/eta) (via
  Evertse-Ferretti 2013 Thm 3.1) and zero-import sharp harmonic-height
  and band-harmonic run floors.
tags: []
sources: []
id: L13721
statement: |
  Let T(x) = x/2 (even), (3x + 1)/2 (odd) be the shortcut Collatz map
  on Z_(>= 1), with E_N(n) even steps, O_N(n) = N - E_N(n), gamma_i =
  3^(O_i(n)) / 2^i, B_N maximal even runs, C_N = {0} union {p_r - e_r}
  compressed run-start set, D_N = |C_N + C_N|/|C_N|, h(t) = log_2(T^t(n) + 1),
  H_N = sum_(t < N) 1/h(t), alpha = log_2 3, delta = alpha - 1, q = 2/3,
  rho = 3/2, and b(m) = 1 + floor(log_2 m).
  (a) SHARP 4/3 TRANSITION IN L13565: for y_i = T^i(n) + 1 and
  M_N(n) = max_s #{eps in {0, 1}^N : sum_(i < N) eps_i y_i = s},
  (i) deterministically, for every real a,
  M_N(n) <= 1 + floor(2^(N-1) sum_(i < N) |gamma_i - a y_i|);
  (ii) on the dyadic shell n in [2^L, 2^(L+1)), E[M_L(n)] <= 1 + L(L-1)/16,
  and for every fixed 0 < tau <= 2/(2 - alpha) = 4.81884167... with
  N = floor(tau L), (log_2 M_N(n))/L -> (tau - 1)_+ in probability
  (crossing per-step base 4/3 at tau_cross = 1/log_2(3/2) = 1.70951129...);
  (iii) on any sparse parity layer with min(E, N - E) -> infinity,
  sup_(n = r mod 2^N, n >= 1) M_N(n) = 2^(o(N)) in probability;
  (iv) for every fixed E >= 0 and every q_0 in (4/3, 2) (gamma_q = log_2 q_0),
  there exists C_(q_0, E) > 0 such that E_N(n) <= E implies
    M_N(n) <= C_(q_0, E) (2^(gamma_q (1 - gamma_q^E)/(1 - gamma_q^(E+1))))^N;
  in particular, for each fixed E >= 0, choosing q_0 > 4/3 sufficiently
  close to 4/3 yields a pointwise exponential base strictly below 4/3
  (via L13565(b)).
  (b) CUBIC-LOG FLOOR FOR INDIVIDUAL SQUARES AND U(V) EQUIVALENCE:
  with base-(-3/2) digit map delta_(-3/2)(v) = 2 v - 3 floor(2 v / 3)
  and G(v) = -floor(2 v / 3) from L13545, let U(V) = #{j >= 0 : exists
  v in V with delta_(-3/2)(G^j v) != 0} and F_a(V) = #{j >= 0 :
  max_(v in V) ||q^j v|| >= a} for finite V subset Z_(>= 1), and let
  D_eps(x) = #{j >= 0 : x q^j >= 1, ||x q^j|| >= eps}.
  (i) For every large real x > 0 (B = floor(log_rho x)) and integer
  1 <= l <= B^(1/5), at least ((l + 1)/1400)(log_2 B)^2 indices
  j in [B/3, B] satisfy ||x q^j|| >= 1/(4 * 3^(2 l));
  (ii) for every sufficiently large integer m (b = b(m)), at least b/16
  integers 0 <= h < b satisfy simultaneously
    D_(1/10)((m + h)^2), d((m + h)^2), w((m + h)^2) >> (log b)^3
  (and on blocks H = floor(exp(b^eta)) with 0 < eta < 1/5, at least
  H/16 squares satisfy >>_eta b^eta (log b)^2);
  (iii) for every finite V subset Z_(>= 1), F_(1/6)(V) <= 5 U(V) and
  U(V) <= 6 F_(1/6)(V), yielding for all m >= 1 and H >= 3
    U(m, H) asymp w(m^2) + D_(1/(24 H))(2 m) + log H.
  (c) COLLATZ OBSERVABLE FOURIER EQUIVALENCE AND MAHLER THRESHOLD:
  for H_u(n) = sum_(j >= 0) u^(E_j(n)) and mu_u = law(sum_(k >= 0) u^k W_k)
  (i.i.d. Pr(W_k = l) = 2^(-l)), W_1(law_(1 <= n <= Y) H_u(n), mu_u)
  <<_u log(2 Y) Y^(-gamma) (gamma = -log_2((1 + u)/2)). At u = 2/3,
    |hat(nu_(1/3))(xi)|^9 <= |hat(mu_(2/3))(xi)| <= |hat(nu_(1/3))(xi)|,
  so (T) of L13516 holds iff mu_(2/3) has power Fourier decay, and
  mu_(2/3) has Frostman exponent 1 unconditionally (via claims-checked
  Shmerkin 2019 Thm 1.11). Moreover, let c_* = sup { c >= 0 : exists B,
  E_j(n) >= c j - B(1 + b(n)) for all n >= 1, j >= 0 }, chi(y) = 2 if
  3 | y else -1, S_j(u) = sum_(n >= 1) u^(E_j(n)) (n + 1)^(-3/2),
  D_j(u) = sum_(n >= 1) chi(n + 1) u^(E_j(n)) (n + 1)^(-3/2),
  p(u) = 49/80 + (3/8) u, Lambda_(t, theta) the coefficient sum over
  deg <= theta t, d_(theta, t) = Lambda_(t, theta) sum_(j < t) p(u)^(t-1-j) D_j(u),
  D_theta(z) = sum_(t >= 1) (d_(theta, t) / (t + 1)^2) z^t, and
  G_z(X) = sum_(j >= 0) z^j sum_(n >= 1) u^(E_j(n)) X^(n + 1).
  For every 0 < theta < 1/2, D_theta(z) continues meromorphically across
  z = 1 iff c_* > theta, and G_z(X) has |X| = 1 as a natural boundary
  for every rational 0 < u < 1 and 0 < |z| <= 1.
  (d) UNRESTRICTED POLYNOMIAL-DOUBLING AND HARMONIC-HEIGHT RUN FLOORS:
  for any positive integer seed n >= 1 and eta > 0,
  (i) using claims-checked Evertse-Ferretti (2013, Thm 3.1), eventual
  D_N = O(B_N^eta) (with NO bound on the longest even run m_*(N))
  implies B_N >>_(n, eta, C) (ln N ln ln N)^(1/eta);
  (ii) wholly zero-import: H_N <= (1 + 1/alpha)(B_N + 1) + ln h(0)/(alpha ln alpha)
  (asymptotically sharp on 1 <-> 2), and for any height set E subset [1, infinity)
  with W(E) = sup_(u >= 1) int_u^(alpha u) 1_(dist(y, E) <= 1) dy/y,
    sum_(t < N, h(t) in E) 1/h(t) <= ((alpha + 1)/delta)(B_N + 1) W(E) + ln h(0)/delta.
  Full uniform (LF), single-root polynomial lower bounds in L13545(f),
  and power Fourier decay of mu_(2/3) remain open.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L118, L13500, L13516, L13523, L13534, L13543, L13545, L13565]
created: 2026-12-08T14:42:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13721_shmerkin_four_thirds_transition_fourier_equivalence_and_cubic_log_squares

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13721_shmerkin_four_thirds_transition_fourier_equivalence_and_cubic_log_squares/_proof|_proof]]: Complete proof of L13721: global binary separation and sharp 4/3
phase transition in L13565, clustered L13543(a) phase thickening and
(log b)^3 floor for individual squares, exact U(V) asymp F_(1/6)(V)
and U(m, H) equivalence (H >= 3), Collatz observable H_(2/3) Fourier
sandwich and Frostman exponent 1 via Shmerkin (2019) Thm 1.11, exact
Mahler continuation threshold c_* > theta with full pole removal and
Vivanti-Pringsheim proof, complete EF13 fixed-system proof of the
unrestricted polynomial-doubling run floor, and zero-import sharp
harmonic-height and band-harmonic run floors.

[[theory/g2_divergence/L13721_shmerkin_four_thirds_transition_fourier_equivalence_and_cubic_log_squares/evidence/_index|evidence/]]: Exact rational and 110-dps mpmath interval verification for L13721:
4/3 transition constants, actual q_0 > 4/3 fixed-E minimax bases and
orbit binary separation, clustered L13543(a) margins, exact L13545
base-(-3/2) digit checks for U(V) <-> F_(1/6)(V) and AP tail identity,
H_(2/3) Fourier sandwich, Shmerkin L^q inequality, Mahler slack and
n <= 15 step bounds, crossing-vector hop identities, and sharp 1 <-> 2
harmonic-height and band-harmonic orbit checks.

***

**Establishes the exact `4/3` subset-sum phase transition in `L13565`
(crossing at `tau_cross = 1/log_2(3/2) = 1.70951129...`), breaks the
`(log b)^2` barrier to an unconditional `(log b)^3` floor on at least
`b / 16` individual squares `(m + h)^2` in every short block, proves
Fourier equivalence between `(T)` and the genuine Collatz observable
`H_(2/3)(n)` (with Frostman exponent `1`), pins the exact Mahler
continuation threshold `c_* > theta`, and lifts unrestricted
polynomial-doubling run floors to `B_N >> (ln N ln ln N)^(1/eta)`
alongside sharp zero-import harmonic-height and band-harmonic floors.**

## Statement

Let `T` be the shortcut Collatz map on positive integers with even-step
count `E_N(n)`, odd-step count `O_N(n) = N - E_N(n)`, `gamma_i = 3^(O_i(n))/2^i`,
maximal even-run count `B_N`, compressed run-start set
`C_N = {0} union {p_r - e_r}`, doubling `D_N = |C_N + C_N| / |C_N|`,
height `h(t) = log_2(T^t(n) + 1)`, and `H_N = sum_(t < N) 1 / h(t)`.

- **(a) Exact `4/3` transition in `L13565`.** Deterministically for any
  real `a`, `M_N(n) <= 1 + floor(2^(N-1) sum_(i < N) |gamma_i - a y_i|)`.
  On dyadic shells `[2^L, 2^(L+1))`, `E[M_L(n)] <= 1 + L(L - 1) / 16`,
  and for every `0 < tau <= 2/(2 - alpha) = 4.81884167...` with
  `N = floor(tau L)`, `(log_2 M_N(n)) / L -> (tau - 1)_+` in probability
  (crossing per-step base `4/3` at `tau_cross = 1/log_2(3/2) = 1.70951129...`).
  On sparse parity layers with `min(E, N - E) -> infinity`,
  `sup_(n = r mod 2^N, n >= 1) M_N(n) = 2^(o(N))` in probability. For
  every fixed `E >= 0` and `q_0 in (4/3, 2)`, `E_N(n) <= E` implies
  `M_N(n) <= C_(q_0, E) (2^(gamma_q (1 - gamma_q^E)/(1 - gamma_q^(E+1))))^N`;
  choosing `q_0 > 4/3` sufficiently close to `4/3` (after fixing `E`)
  yields a pointwise exponential base strictly below `4/3`.
- **(b) Cubic-logarithm floor for individual squares and `U(V)`
  equivalence.** Clustered `L13543(a)` plus two-sided phase thickening
  yields `>= ((l + 1)/1400)(log_2 B)^2` indices `j in [B/3, B]` with
  `||x q^j|| >= 1/(4 * 3^(2 l))` for all `1 <= l <= B^(1/5)`. For
  every large `m` (`b = b(m)`), at least `b / 16` integers `0 <= h < b`
  satisfy `D_(1/10)((m + h)^2), d((m + h)^2), w((m + h)^2) >> (log b)^3`.
  For every finite `V subset Z_(>= 1)`, `F_(1/6)(V) <= 5 U(V)` and
  `U(V) <= 6 F_(1/6)(V)`, giving for all `m >= 1` and `H >= 3`
  `U(m, H) asymp w(m^2) + D_(1/(24 H))(2 m) + log H`.
- **(c) Collatz observable Fourier equivalence and Mahler threshold.**
  The observable `H_u(n) = sum_(j >= 0) u^(E_j(n))` converges in
  Wasserstein-1 distance at rate `O_u(log(2 Y) Y^(-gamma))` to `mu_u`.
  At `u = 2/3`, `|hat(nu_(1/3))(xi)|^9 <= |hat(mu_(2/3))(xi)| <= |hat(nu_(1/3))(xi)|`,
  so `(T)` of `L13516` is equivalent to power Fourier decay of `mu_(2/3)`,
  and `mu_(2/3)` has Frostman exponent `1` unconditionally. For every
  `0 < theta < 1/2`, the Mahler series `D_theta(z)` continues
  meromorphically across `z = 1` iff `c_* > theta`, and the spatial
  resolvent `G_z(X)` has `|X| = 1` as a natural boundary for every
  rational `0 < u < 1` and `0 < |z| <= 1`.
- **(d) Unrestricted polynomial-doubling and harmonic-height run
  floors.** With no cap on the longest even run `m_*(N)`, eventual
  `D_N = O(B_N^eta)` implies `B_N >>_(n, eta, C) (ln N ln ln N)^(1/eta)`.
  Wholly zero-import: `H_N <= (1 + 1/alpha)(B_N + 1) + ln h(0)/(alpha ln alpha)`
  (sharp on `1 <-> 2`), and for any height set `E subset [1, infinity)`,
  `sum_(t < N, h(t) in E) 1/h(t) <= ((alpha + 1)/delta)(B_N + 1) W(E) + ln h(0)/delta`.

The complete proof is on [the proof page](_proof.md).

## What it says

Clause (a) locates the exact statistical transition in the subset-sum
multiplicity formulation of `(LF)` (`L13565`): binary separation beats
the `4/3` threshold on dyadic shells all the way up to
`tau_cross = 1.70951129...` and keeps `M_N = 2^(o(N))` across sparse
parity layers, while simplex minimax gives a pointwise base `< 4/3`
for every fixed even count `E` once `q_0 > 4/3` is chosen sufficiently
close to `4/3`.

Clause (b) breaks past the `(log b)^2` barrier of `L13543` and `log b`
barrier of `L13545(d)` by thickening separated `1/10`-far indices into
disjoint `(l + 1)`-blocks of `tau_l`-far indices and averaging over
short square blocks `(m + h)^2`, producing `>> (log b)^3` base-`-3/2` weight
on at least `b / 16` individual squares, and characterizes `U(m, H)`
(for `H >= 3`) up to absolute constants by `w(m^2) + D_(1/(24 H))(2 m) + log H`.

Clause (c) connects `(T)` directly to the Fourier decay of the natural
Collatz observable `H_(2/3)(n)` (whose limit law `mu_(2/3)` has
Frostman exponent `1`) and pins down the exact meromorphic continuation
boundary `c_* > theta` (ruling out a pole at `z = 1` via uniform
boundedness on the closed unit disk and Vivanti–Pringsheim on a
corrected nonnegative series) and the unit-circle natural boundary of
the Mahler resolvent `G_z(X)`.

Clause (d) removes every `m_*(N)` cap from polynomial-doubling run
floors via the explicit crossing-vector construction and fixed system of
`L13500` / Evertse–Ferretti (2013, Theorem 3.1), and supplies sharp
zero-import harmonic-height and band-harmonic run floors.

## What it does not give

- **No unconditional uniform linear floor `(LF)`.** Clause (a) leaves
  adversarial sparse words with small least representative `r` open;
  Clause (c) leaves power Fourier decay of `mu_(2/3)` open.
- **No single-root `(log b)^3` transfer.** Rescaling `D_tau(m)` back
  to a single prescribed root loses the `log b` factor gained by
  two-sided phase thickening.

## What was on file and what is new

[[theory/g2_divergence/L13565_subset_sum_multiplicity_form_of_linear_floor/_index|L13565]]
formulated `(LF)` via subset-sum multiplicity `M_N`,
[[theory/g2_divergence/L13543_signed_two_order_walk_floor/_index|L13543]]
gave a `(log b)^2` floor,
[[theory/g2_divergence/L13545_path_cost_negative_base_weight/_index|L13545]]
gave a `log b` floor for square blocks, and
[[theory/g0_cycles/L13500_fast_height_crossing_count/_index|L13500]]
built the crossing-vector framework for fast crossings. This card adds
the exact `4/3` transition, the `(log b)^3` individual-square floor and
`U(m, H)` equivalence, the `H_(2/3)` Fourier equivalence and `c_* > theta`
Mahler threshold, the unrestricted `(ln N ln ln N)^(1/eta)` run floor,
and the sharp zero-import harmonic-height and band-harmonic floors.

## Standing

Proved, tier 0: author-recorded by Plasma AI. No independent review is
filed under the verification contract, and no Lean declaration covers
the claim.

**Area frame.**
[[theory/g2_divergence/_index|The g2_divergence chapter frames subset-sum, base-(-3/2), and run-count obstructions for Collatz orbits]].

**Dependency roles.**

- [[theory/g0_cycles/L118_joint_local_blindness/_index|L118]] supplies
  exact dyadic-shell parity uniformity.
- [[theory/g0_cycles/L13500_fast_height_crossing_count/_index|L13500]]
  supplies the crossing-vector EF13 framework mirrored in Clause (d)(i).
- [[theory/g2_divergence/L13516_one_ratio_digit_hypothesis/_index|L13516]]
  supplies clause (d) connecting `(T)` to power Fourier decay of `nu_(1/3)`
  and section 4's `D_(1/10)(v) <= 8 d(v) + 3` bound.
- [[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523]]
  supplies the typical descent estimate in Clause (a)(ii).
- [[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534]]
  supplies the tail bound ensuring finiteness of `H_u(n)`.
- [[theory/g2_divergence/L13543_signed_two_order_walk_floor/_index|L13543]]
  supplies clause (a) for the clustered two-order local floor.
- [[theory/g2_divergence/L13545_path_cost_negative_base_weight/_index|L13545]]
  supplies Lemmas 1.2 and 2.3 and clauses (a) and (d) for `U(V)`, `U(m, H)`,
  and `w(m)`.
- [[theory/g2_divergence/L13565_subset_sum_multiplicity_form_of_linear_floor/_index|L13565]]
  supplies Lemma 3.1 and clause (b) for the fixed-`E` minimax bound.
- External peer-reviewed theorems (both *claims checked* in `library/`):
  [[../library/shmerkin_2019_furstenberg_intersection_lq_norms/_index|Shmerkin (2019, Theorem 1.11)]]
  for Frostman exponent `1` in Clause (c), and
  [[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1|Evertse-Ferretti (2013, Theorem 3.1)]]
  for the unrestricted polynomial-doubling run floor in Clause (d)(i).

## How to verify

Read [the proof page](_proof.md), then run the verification driver from
the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13721_shmerkin_four_thirds_transition_fourier_equivalence_and_cubic_log_squares/evidence/main.py
```

Both default and `--quick` runs complete in under two seconds.

## Roadmap

- [ ] Independent fresh-context adversarial verification (tier 1)
- [ ] Attack finite-sum Fourier cancellation of `H_(2/3)(n)` or
      shrinking-resolution `D_(1/(24 b))(2 m)` on divisible roots
