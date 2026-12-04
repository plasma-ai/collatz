---
name: theory/g2_divergence/L13516_one_ratio_digit_hypothesis
desc: |
  One unconditional inequality bounds the transform of L13506 at the
  shifted endpoint of an orbit from below by the number of even steps;
  so decay exp(-a (ln m)^beta) of the transform gives a floor
  t^beta / ln t on even steps. The hypothesis (T), that m (2/3)^j is
  far from the integers for at least c ln m indices j, is equivalent to
  a bound on paths of the map x -> (3x + a)/2 with few non-zero a, to
  a bound on 2-adic valuations, and to power Fourier decay for biased
  digits at ratio 2/3. It implies a floor of order sqrt(t) on even
  steps, uniform in the seed, and it follows from power decay of the
  transform. Neither hypothesis is proved.
tags: []
sources: []
id: L13516
statement: |
  T is the shortcut map on the positive integers: T(x) = x/2 for even x
  and T(x) = (3x + 1)/2 for odd x. For n >= 1 and t >= 0, E_t(n) is the
  number of even terms among n, T(n), ..., T^(t-1)(n), and
  y_t = T^t(n) + 1. phi is the transform of L13506 (d): b_0, b_1, ...
  are independent with values 2, 3, 4 and probabilities 1/4, 1/2, 1/4,
  g(z) = (3 + cos(2 pi z))/4, z_0 = u, z_(i+1) = 8 z_i / 3^(b_i) and
  phi(u) = E prod_(i>=0) g(z_i). (F) is: there are C, gamma > 0 with
  phi(m) <= C m^(-gamma) for every integer m >= 1. Put q = 2/3,
  lambda = ln(3/2), ||u|| the distance from u to the nearest integer,
  and for real x >= 1 and eps > 0 let D_eps(x) be the number of
  integers j >= 0 with x q^j >= 1 and ||x q^j|| >= eps. (T) is: there
  are 0 < eps <= 1/10, c > 0 and C >= 0 with D_eps(m) >= c ln m - C for
  every integer m >= 1. Neither (F) nor (T) is proved.
  (a) For every n >= 1 and N >= 0, with e = E_(3N)(n),
  -ln phi(y_(3N)) <= (3/2)(e + 1) ln(2 + N/(e + 1)) + B' e + C_0
  + C_1 ln(1 + y_0), where C_0 = ln 2 + 81 pi^2/17,
  C_1 = ln 2 / ln(9/8) and B' = ln 8 + pi^2 (6 ln 2 + 1) + C_1 ln 3.
  (b) If C >= 1, a > 0 and 0 < beta <= 1 are such that
  phi(m) <= C exp(-a (ln m)^beta) for every integer m >= 2, then there
  are c, C' > 0, depending only on C, a and beta, with
  E_t(n) >= c t^beta / ln(t + 2) - C' (1 + ln(n + 2)) for all n >= 1
  and t >= 0.
  (c) (T) is equivalent to each of: (T) for every 0 < eps <= 1/10;
  there is H > 0 such that every finite sequence of positive integers
  x_0 = 1, ..., x_J with 2 x_(i+1) = 3 x_i + a_(i+1) and
  |a_(i+1)| <= 2 has J <= H (k + 1), k being the number of non-zero
  a_i; there is H' > 0 such that
  v_2(2 + sum_(i=1..r) a_i q^(e_i)) <= H' (r + 1) for all r >= 0, all
  integers 0 < e_1 < ... < e_r and all a_i in {-2, -1, 1, 2}.
  (d) For 0 < p < 1 let nu_p be the law of sum_(j>=0) X_j q^j with
  independent X_j equal to 1 with probability p and to 0 otherwise. If
  p is not 1/2, (T) holds if and only if there are C_p, gamma_p > 0
  with |nu_p^(xi)| <= C_p |xi|^(-gamma_p) for every real |xi| >= 1. If
  p = 1/2, (T) implies such a bound.
  (e) Let 0 < eps <= 1/10 and let psi be a non-decreasing real function
  on [0, infinity) with D_eps(m) >= psi(ln m) for every integer
  m >= 1. Then for all n >= 1 and t >= 0, with e = E_t(n),
  3.3 e^2 + 0.87 e >= eps (psi(t lambda) - 1 - log_(3/2)(n + 1 + 3^e)).
  In particular (T) gives c', C' > 0 with
  E_t(n) >= c' sqrt(t) - C' sqrt(1 + ln(n + 2)) for all n >= 1, t >= 0.
  (f) (F) implies (T): if A > 1 and the maximum M_k of the game of
  L13506 has M_k <= A^(k+1) for every k >= 0, then
  D_(1/100)(m) >= ln m / (2 ln A) - 3/2 for every integer m >= 1.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13506, L982]
created: 2026-11-30T22:50:00Z
updated: 2026-12-04T02:20:51Z
---

# theory/g2_divergence/L13516_one_ratio_digit_hypothesis

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13516_one_ratio_digit_hypothesis/_proof|_proof]]: Proofs of one unconditional inequality between the transform of
L13506 at the shifted endpoint of an orbit and the number of even
steps, of the floor it gives under stretched decay, and of the
results on the hypothesis (T) for the ratio 2/3: its three equivalent
forms, its Fourier form for biased digits, the square-root floor on
even steps that it implies, and its derivation from power decay of
the transform. The setting, the six proofs, where the hypotheses are
needed, and what is not proved.

[[theory/g2_divergence/L13516_one_ratio_digit_hypothesis/evidence/_index|evidence/]]: Checks of the constructions behind the endpoint inequality and the
results on the hypothesis (T): the reversed orbit, the queue and the
bridges of section 2, the paths and polynomials of section 4, the
bounds on the sum of squared distances of section 5, the integer
shadow of section 6 on orbits, and the rounded division of section
7. The hypotheses are open and no floor is tested.

***

## Statement

**The map.** On the positive integers, `T(x) = x/2` for even x and
`T(x) = (3x + 1)/2` for odd x. For a seed `n >= 1`, `E_t(n)` counts the
even terms among `n, T(n), ..., T^(t-1)(n)`, and `y_t = T^t(n) + 1`.

**The transform**, as in
[[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|L13506 (d)]]:
`b_0, b_1, ...` are independent with values 2, 3, 4 and probabilities
`1/4, 1/2, 1/4`, `g(z) = (3 + cos(2 pi z))/4`, `z_0 = u`,
`z_(i+1) = 8 z_i / 3^(b_i)` and `phi(u) = E prod_(i>=0) g(z_i)`.

**Two open hypotheses.** Put `q = 2/3` and `lambda = ln(3/2)`, and let
`||u||` be the distance from u to the nearest integer.

- **(F):** there are `C, gamma > 0` with `phi(m) <= C m^(-gamma)` for
  every integer `m >= 1`. This is assertion (i) of L13506 (d).
- **(T):** there are `0 < eps <= 1/10`, `c > 0` and `C >= 0` with
  `D_eps(m) >= c ln m - C` for every integer `m >= 1`, where for real
  `x >= 1` the count `D_eps(x)` is the number of integers `j >= 0` with
  `x q^j >= 1` and `||x q^j|| >= eps`.

**Claim.**

- **(a), the transform at the endpoint of an orbit.** For every
  `n >= 1` and `N >= 0`, with `e = E_(3N)(n)`,
  `-ln phi(y_(3N)) <= (3/2)(e + 1) ln(2 + N/(e + 1)) + B' e + C_0 + C_1 ln(1 + y_0)`,
  where `C_0 = ln 2 + 81 pi^2/17`, `C_1 = ln 2 / ln(9/8)` and
  `B' = ln 8 + pi^2 (6 ln 2 + 1) + C_1 ln 3`. This clause is
  unconditional.
- **(b), stretched decay gives a floor.** If `C >= 1`, `a > 0` and
  `0 < beta <= 1` are such that `phi(m) <= C exp(-a (ln m)^beta)` for
  every integer `m >= 2`, then there are `c, C' > 0`, depending only on
  C, a and `beta`, with
  `E_t(n) >= c t^beta / ln(t + 2) - C' (1 + ln(n + 2))` for all
  `n >= 1` and `t >= 0`.
- **(c), three forms of (T).** (T) is equivalent to each of the
  following. First, (T) for every `0 < eps <= 1/10`. Second, there is
  `H > 0` such that every finite sequence of positive integers
  `x_0 = 1, ..., x_J` with `2 x_(i+1) = 3 x_i + a_(i+1)` and
  `|a_(i+1)| <= 2` has `J <= H (k + 1)`, where k is the number of
  non-zero `a_i`. Third, there is `H' > 0` such that
  `v_2(2 + sum_(i=1..r) a_i q^(e_i)) <= H' (r + 1)` for all `r >= 0`,
  all integers `0 < e_1 < ... < e_r` and all `a_i` in
  `{-2, -1, 1, 2}`.
- **(d), the Fourier form.** For `0 < p < 1` let `nu_p` be the law of
  `sum_(j>=0) X_j q^j` with independent `X_j` equal to 1 with
  probability p and to 0 otherwise. If p is not `1/2`, (T) holds if
  and only if there are `C_p, gamma_p > 0` with
  `|nu_p^(xi)| <= C_p |xi|^(-gamma_p)` for every real `|xi| >= 1`. If
  `p = 1/2`, (T) implies such a bound.
- **(e), a square-root floor.** Let `0 < eps <= 1/10` and let `psi` be
  a non-decreasing real function on `[0, infinity)` with
  `D_eps(m) >= psi(ln m)` for every integer `m >= 1`. Then for all
  `n >= 1` and `t >= 0`, with `e = E_t(n)`,
  `3.3 e^2 + 0.87 e >= eps (psi(t lambda) - 1 - log_(3/2)(n + 1 + 3^e))`.
  In particular (T) gives `c', C' > 0` with
  `E_t(n) >= c' sqrt(t) - C' sqrt(1 + ln(n + 2))` for all `n >= 1` and
  `t >= 0`.
- **(f), (F) implies (T).** If `A > 1` and the maximum `M_k` of the
  game of L13506 has `M_k <= A^(k+1)` for every `k >= 0`, then
  `D_(1/100)(m) >= ln m / (2 ln A) - 3/2` for every integer `m >= 1`.

## Standing

Proved, tier 0: author-recorded. No independent review is filed, and no
Lean declaration covers the claim. Clause (a) is unconditional. Clauses
(b), (e) and (f) are implications from open hypotheses, and clauses (c)
and (d) are equivalences between open statements. What stands behind
each part:

- **Derived again by hand for this card:** every proof of the
  [proof page](_proof.md).
- **Checked by program** (the [evidence](evidence/_index.md)): the
  constructions of each proof on orbits and on sampled integers. No
  bound of the claim can be tested by computation.
- **On record:** one adversarial reading of the argument, made on
  2026-11-30, accepted clauses (a), (b), (e) and (f), and accepted
  clauses (c) and (d) in the form stated here, which is narrower than
  the form first proposed: the equivalence of clause (c) is for the
  sequences with `|a| <= 2`, and that of clause (d) is for `p` other
  than `1/2`. The reader wrote its own checkers. That reading is not a
  filed review, so it gives no tier.

**Dependency roles.**

- [[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|L13506 supplies the transform and, in its clause (d), the equivalence of (F) with the bound M_k <= A^(k+1)]],
  which clause (f) uses.
- [[theory/g2_divergence/L982_growth_exponent_odd_density/_index|L982 supplies, in its clause (i), the growth of an orbit with few even steps]],
  which clauses (b) and (e) use.

**What it says.** An orbit with few even steps is nearly a geometric
progression of ratio `3/2`. Read backwards from its endpoint, it is
close to the sequence `m (2/3)^j`, and each even step moves it away
from that sequence by a bounded amount. So the phases `m (2/3)^j` are
close to integers at all but about `e^2` indices, where e is the number
of even steps: that is clause (e). If phases of every integer must be
far from the integers at `c ln m` indices, which is (T), then
`e^2 >= c t`, a floor of order `sqrt(t)`.

Clause (c) says that (T) is a statement about a single map: how long a
sequence `x -> (3x + a)/2` from 1 can be when only k of the `a` are
non-zero. It is the question of L13515 (b) with one ratio in place of
three.

Clause (d) says that (T) is also the statement that the Bernoulli
convolution of ratio `2/3` with a biased coin has power Fourier decay.

Clause (a) relates the transform of L13506 to orbits directly, with no
game: the transform at the shifted endpoint is at least
`exp(-O(e ln(t/e)))`. So any decay of the transform at integers gives a
floor on even steps; clause (b) makes this explicit for decay
`exp(-a (ln m)^beta)`.

**Relation to the corpus.**

- [[theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/_index|L13511 (c) proves D_eps(x) >= A ln ln x - C_A for every A]],
  the unconditional weak form of (T), and L13511 (d) the corresponding
  decay of `nu_p`, faster than every power of the logarithm. (T) asks
  for `ln x` in place of `ln ln x`, and clause (d) for a power of
  `|xi|`.
- [[theory/g2_divergence/L13543_signed_two_order_walk_floor/_index|L13543 (d) proves D_eps(m) >= (ln ln m)^2/(1600 (ln 2)^2) - 1000404/800 for every integer m >= 4, with explicit constants, and L13543 (c) bounds the walks of clause (c) here: k paid edges allow at most 2^(2 + sqrt(400 k + 10^6)) edges]].
  That is the square of `ln ln m` where (T) asks for `ln m`.
- [[theory/g2_divergence/L13545_path_cost_negative_base_weight/_index|L13545 (e) gives a fourth form of (T): every integer m has at least c ln m - C non-zero digits in base -3/2, because the cost of a path to m and that digit count differ by a factor between 1 and 5]].
  Remark 4.2 of the proof page concerns the division in base `3/2`,
  for which no such comparison is known.
- [[theory/g2_divergence/L13512_uniform_seed_even_step_floor/_index|L13512 proves the floor A ln t for every A, uniformly in the seed]].
  Clause (e) with the bound of L13511 (c) for `psi` gives only
  `sqrt(ln t)`. The floors of clauses (b) and (e) are conditional and
  much stronger.
- [[theory/g2_divergence/L13515_game_bound_digit_forms/_index|L13515 gives the corresponding forms for the three-ratio game]].
  By clause (f), the exponential bound there implies (T); the converse
  is not known.
- [[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984 is open]],
  and neither (T) nor clause (b) with `beta < 1` gives it: their floors
  are below linear.

**What must not be concluded.**

- **No unconditional floor.** (F) and (T) are open. Clause (a) is
  unconditional, and with what is proved about `phi` it gives nothing
  beyond L13512.
- **Not (T) implies (F).** Clause (f) is one-way.
- **Not the converse of clause (d) at `p = 1/2`.** Power decay of the
  unbiased convolution is not shown to give (T).
- **Not the form of (T) for the canonical division.** The bound for
  the division by nearest integers to `2x/3`, whose digits are 0 and
  `+-1`, follows from (T). The converse is not proved; Remark 4.2 of
  the proof page says why the natural argument fails.
- **The exponent `1/2` is not shown to be best possible.**
- **Nothing for seeds that are not positive integers, or for other
  maps.** Section 8 of the proof page has the examples.

**How to verify.** Read the [proof page](_proof.md); sections 2 to 7
are independent of one another after section 1. Then rerun the
evidence from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13516_one_ratio_digit_hypothesis/evidence/main.py

The [evidence page](evidence/_index.md) says what the checks can and
cannot show.

## Roadmap

No gap is known. The claim stands at tier 0 until an independent review
of the proof page is filed. What stays open:

- (T), in any of its forms;
- whether (T) implies (F);
- whether the bound for the canonical division implies (T).

*Reported, not checked here: where (T) stands in print.* By clause
(d), (T) is a power of the frequency for `nu_p`, p not `1/2`, at every
real frequency. A reading of the literature looked for that statement
and found no theorem that gives it; a search cannot prove absence. It
reports four things as in print.

- **A power of the logarithm at every frequency**, for the biased law:
  the count of far phases in the proof of Proposition 2.5 of Dai
  (Advances in Mathematics, 2012), used in the inequality of Theorem
  1.5 of Varjú and Yu (Analysis and PDE, 2022).
- **A power of the frequency outside a small set.** Mosquera and
  Shmerkin (2018), Proposition 2.3: the frequencies of absolute value
  at most T at which the transform is at least `T^(-eps)` lie in
  `O(T^delta)` intervals of length one, with `delta` tending to 0
  with `eps`. The reading notes that the exceptional intervals may
  contain integers.
- **A power of the frequency at the ratio 2/3 for other digit laws**:
  integer digits with equal mass in the three classes modulo 3 (Dai,
  Feng and Wang, 2007, Theorem 1.2 and Corollary 1.3; Streck,
  arXiv:2303.07785, Theorems 1.2 and 1.3). The reading argues that
  such a bound does not pass to the law with two digits, whose mask
  has no zero on the unit circle.
- **The question, posed.** Bufetov and Solomyak (arXiv:2111.01109,
  section 5.1) ask for which ratios and which p the transform has
  power decay. Problem 2.7 of Sahlsten's survey (arXiv:2311.00585)
  asks, for the fair law, which ratios give decay faster than every
  power of the logarithm.

The library holds no card for any of these papers, so no statement of
this paragraph was checked against a source here, and no second reader
has checked the reading.
[[theory/models_computation/tao_power_rate/L13511_rational_ratio_every_log_power/_proof|Section 8 of the proof page of L13511 names several of the same sources for decay faster than every power of the logarithm, which is proved there]].
