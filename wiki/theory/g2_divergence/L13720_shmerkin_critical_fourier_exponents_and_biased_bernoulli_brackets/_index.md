---
name: theory/g2_divergence/L13720_shmerkin_critical_fourier_exponents_and_biased_bernoulli_brackets
desc: |
  Exact sharp critical Fourier moment exponent theta_*(mu_(2/3)) =
  0.6285604205100511081018240... and two-sided exceptional count
  Q_X(gamma) = X^(theta_* gamma + o(1)) for the 2/3-Cantor/Collatz
  measure; exact even-integer Fourier moments chi_p(2 m) and collapsed
  physical critical-exponent brackets 1.668270112300 < theta_*(1/4) <
  1.683993121 and 1.219047923783 < theta_*(1/3) < 1.294994024 via
  claims-checked Shmerkin (2019) Theorem 1.11; exponential obstruction to
  positive-Fourier minorants at s >= 331/200; and zero-import depth-34 joint
  per-digit sequence (0.263, 0.0718), dyadic-neighbor defect law, and
  zero-entropy saturation upper bound.
tags: []
sources: []
id: L13720
statement: |
  Put q = 2/3 and g = ln(3/2). Let mu = mu_(2/3) be the self-similar
  measure with |hat(mu)(v)| = prod_(j >= 1) (1 + 8 sin^2(pi q^j v))^(-1/2),
  and for 0 < p < 1 let nu_p be the biased q = 2/3 Bernoulli convolution
  with |hat(nu_p)(v)| = prod_(j >= 1) (1 - 4 p (1 - p) sin^2(pi q^j v))^(1/2).
  Define the positive triadic transfer operators
    (T_s h)(x) = (1/3) sum_(r=0)^2 W_s((2 x + r)/3) h((2 x + r)/3)
  with W_s(t) = (1 + 8 sin^2(pi t))^(-s/2) (spectral radius P(s)) and
  analogously T_(p, s) with W_(p, s)(t) = (1 - 4 p (1 - p) sin^2(pi t))^(s/2)
  (spectral radius P_p(s)). Put
    chi_p(s) = limsup_(X -> infinity) (ln sum_(|v| <= X) |hat(nu_p)(v)|^s) / ln X,
    theta_*(p) = inf { s > 0 : chi_p(s) = 0 }.
  (a) EXACT CRITICAL EXPONENT FOR mu_(2/3): let theta_* > 0 be the unique
  root of P(theta_*) = 2/3 and chi(s) = max(0, 1 + ln P(s) / g). Then
    p_* / 10^25 < theta_* < (p_* + 1) / 10^25,
    p_* = 6285604205100511081018240  (theta_* = 0.6285604205100511081018240...).
  For every s > 0, lim_(X -> infinity) (ln sum_(|v| <= X) |hat(mu)(v)|^s) / ln X
  = chi(s), with uniform translated upper bound
  sup_(a in Z) sum_(|v - a| <= X) |hat(mu)(v)|^s <<_(s, eps) X^(chi(s) + eps).
  For Q_X(gamma) = #{1 <= v <= X : -ln|hat(mu)(v)| <= gamma ln X},
    Q_X(gamma) = X^(theta_* gamma + o(1))  for every 0 < gamma <= 29/20.
  (The upper moment bound uses claims-checked Shmerkin (2019, Ann. Math.
  189, Thm 1.11) at q = 2; the matching lower bound and 25-place
  exact-integer Collatz-Wielandt certificate are wholly zero-import.)
  (b) EXACT EVEN MOMENTS AND STRONG-BIAS LAW FOR nu_p: using claims-checked
  Shmerkin (2019, Thm 1.11) for upper bounds and zero-import Fejer
  summation for lower bounds, for every integer m >= 1 and 0 < p < 1,
    lim_(X -> infinity) (ln sum_(|v| <= X) |hat(nu_p)(v)|^(2 m)) / ln X
      = max(0, 1 + ln P_p(2 m) / g),
  so D_2(nu_p) = min(1, -ln(p^2 + (1 - p)^2) / g) (equal to 1 at p = 1/4).
  For each m >= 1 there is a unique a_m = 4 p (1 - p) in (0, 1) with
  theta_*(p) = 2 m exactly (a_1 = 2/3, a_2 = (4 - 2 sqrt(2))/3). As
  p -> 0+, lim_(p -> 0+) 2 p theta_*(p) = Lambda = 0.914349086057416551255808...
  with |theta_*(p) - sigma_p| <= exp(-c p^(-1) ln(1/p)), where
  P_p(sigma_p) = 2/3 (sigma_(1/4) = 1.668466335019566065728097...,
  sigma_(1/3) = 1.220800354379518159701226...).
  (c) COLLAPSED BIASED BRACKETS, WIENER PRESSURE BOUND, AND MINORANT WALL:
  using claims-checked Shmerkin (2019, Thm 1.11) via normalized positive-
  Fourier continuum majorants (for upper bounds) and perturbed-clipped digit
  laws (for fractional lower bounds at p = 1/4, 1/3),
    1.668270112300 < theta_*(1/4) < 1.683993121,
    1.219047923783 < theta_*(1/3) < 1.294994024,
    3/5 < theta_*(1/2) < 1.064995086,
  and chi_(1/4)(s) <= 1 + ln P_(1/4)(s) / g for all real 0 < s <= 8/5.
  Wholly zero-import: theta_*(1/4) > 204/125, theta_*(1/3) > 11/10,
  theta_*(1/2) > 3/5; and for every s >= 331/200, every sequence of
  nonnegative-Fourier block minorants m_n <= e^(o(n)) F_(n, s) satisfies
  limsup (int m_n)^(1/n) < 2/3 (exponential minorant obstruction).
  (d) ZERO-IMPORT JOINT PER-DIGIT SEQUENCE, DYADIC-NEIGHBOR LAW, AND
  ZERO-ENTROPY SATURATION: for S(v) = sum_(j >= 0) ||q^j v||^2,
  L_(1/4)(v) = sum_(j >= 0) psi_(1/4)(q^j v), M_inf(v) = #{j >= 0 : d_j != 0}
  (d_j = 3 round(q^(j+1) v) - 2 round(q^j v)), R(v) = #{j >= 0 : d_(j+1) != -d_j},
  N_2(v) = #{j >= 0 : |d_j| = 2}, and J_0(v) = R(v) + N_2(v):
  (i) there exists a single unbounded integer sequence v -> infinity
  with limsup L_(1/4)(v)/M_inf(v) <= 263/1000 and limsup S(v)/M_inf(v) <= 359/5000,
  plus an explicit 1,753-digit witness (M_inf = 7,119) with L_(1/4)/M_inf < 0.20565020
  and S/M_inf < 0.05574900;
  (ii) for every integer v >= 1, J_0(v) + J_0(2 v) >= (M_inf(v) + M_inf(2 v))/2;
  (iii) for any eps(X) -> 0, #{v <= X : S(v)/M_inf(v) <= 1/25 + eps(X)} <= X^(o(1))
  (equivalently, log(1 + #{...}) = o(log X)).
  Exact equality theta_*(1/4) = sigma_(1/4) and saturation liminf L_(1/4)/M_inf =
  psi_(1/4)(1/5) = 0.14995737853394870625... remain open.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13534]
created: 2026-12-08T14:38:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13720_shmerkin_critical_fourier_exponents_and_biased_bernoulli_brackets

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13720_shmerkin_critical_fourier_exponents_and_biased_bernoulli_brackets/_proof|_proof]]: Complete proof of L13720: exact critical Fourier moment exponent
theta_*(mu_(2/3)) via truncated negative-binomial reference measures
and claims-checked Shmerkin (2019) Thm 1.11, exact even moments chi_p(2 m)
and collapsed brackets for biased Bernoulli convolutions via Shmerkin (2019)
Thm 1.11, exponential minorant obstruction at s >= 331/200, depth-34 joint
per-digit sequence, dyadic-neighbor defect law, and zero-entropy saturation
upper bound.

[[theory/g2_divergence/L13720_shmerkin_critical_fourier_exponents_and_biased_bernoulli_brackets/evidence/_index|evidence/]]: Exact integer, rational, and 120-dps mpmath interval verification for L13720:
384-bit exact-integer Collatz-Wielandt proof of theta_*(mu_(2/3)) and
P(16/25) < 33109/50000, exact even-moment roots a_1 and a_2, 384-bit minorant
obstruction at s = 331/200, 111-subinterval Wiener sweep, Z = 2^54 continuum
majorants, zero-import lower bounds, 1,753-digit witness, depth-34 joint
induction, Gram saturation identity, curvature bounds, and dyadic-neighbor
law.

***

**Determines the exact sharp critical Fourier moment exponent
`theta_*(mu_(2/3)) = 0.6285604205100511081018240...`, solves all even-integer
Fourier moments `chi_p(2 m)` for biased `q = 2/3` Bernoulli convolutions,
collapses the physical critical exponent at `p = 1/4` to
`1.668270112300 < theta_*(1/4) < 1.683993121` (within `0.000197` of
`sigma_(1/4)`), establishes an exponential obstruction to positive-Fourier
block minorants at `s >= 331/200`, and proves a zero-import depth-34 joint
per-digit sequence (`0.263`, `0.0718`) alongside an exact linear
dyadic-neighbor defect law.**

## Statement

Let `q = 2/3`, `g = ln(3/2)`, `mu = mu_(2/3)`, and `nu_p` (`0 < p < 1`)
be the `q = 2/3` measures with Fourier transforms
`|hat(mu)(v)| = prod_(j >= 1) (1 + 8 sin^2(pi q^j v))^(-1/2)` and
`|hat(nu_p)(v)| = prod_(j >= 1) (1 - 4 p (1 - p) sin^2(pi q^j v))^(1/2)`.
Let `P(s)` and `P_p(s)` be the spectral radii of the positive triadic
transfer operators `T_s` and `T_(p, s)`, and set
`chi_p(s) = limsup_(X -> infinity) (ln sum_(|v| <= X) |hat(nu_p)(v)|^s) / ln X`
and `theta_*(p) = inf { s > 0 : chi_p(s) = 0 }`.

- **(a) Exact critical exponent for `mu_(2/3)`.** The unique root
  `theta_*` of `P(theta_*) = 2/3` satisfies
  `0.6285604205100511081018240 < theta_* < 0.6285604205100511081018241`,
  and `lim_(X -> infinity) (ln sum_(|v| <= X) |hat(mu)(v)|^s) / ln X = max(0, 1 + ln P(s) / g)`
  for every `s > 0`, with matching uniform translated upper bounds and
  exact two-sided exceptional count `Q_X(gamma) = X^(theta_* gamma + o(1))`
  for all `0 < gamma <= 29/20`.
- **(b) Exact even-integer moments and strong-bias law for `nu_p`.**
  For every integer `m >= 1` and `0 < p < 1`,
  `lim_(X -> infinity) (ln sum_(|v| <= X) |hat(nu_p)(v)|^(2 m)) / ln X = max(0, 1 + ln P_p(2 m) / g)`,
  with `D_2(nu_p) = min(1, -ln(p^2 + (1 - p)^2) / g)` (`= 1` at `p = 1/4`).
  For each `m >= 1`, `theta_*(p) = 2 m` holds at a unique
  `a_m = 4 p (1 - p) in (0, 1)` (`a_1 = 2/3`, `a_2 = (4 - 2 sqrt(2))/3`),
  and as `p -> 0+`, `2 p theta_*(p) -> Lambda = 0.914349086057416551255808...`
  with `|theta_*(p) - sigma_p| <= exp(-c p^(-1) ln(1/p))`.
- **(c) Collapsed biased brackets, Wiener pressure bound, and minorant
  obstruction.** Using claims-checked Shmerkin (2019, Theorem 1.11),
  `1.668270112300 < theta_*(1/4) < 1.683993121`,
  `1.219047923783 < theta_*(1/3) < 1.294994024`, and
  `3/5 < theta_*(1/2) < 1.064995086`, while
  `chi_(1/4)(s) <= 1 + ln P_(1/4)(s) / g` for all `0 < s <= 8/5`.
  Wholly zero-import: `theta_*(1/4) > 204/125`, `theta_*(1/3) > 11/10`,
  `theta_*(1/2) > 3/5`, and for every `s >= 331/200` every sequence of
  nonnegative-Fourier block minorants satisfies
  `limsup (int m_n)^(1/n) < 2/3`.
- **(d) Joint per-digit sequence, dyadic-neighbor defect law, and
  zero-entropy saturation.** There is a single unbounded integer
  sequence with `limsup L_(1/4)(v)/M_inf(v) <= 263/1000` and
  `limsup S(v)/M_inf(v) <= 359/5000`, plus an explicit 1,753-digit witness
  (`M_inf = 7,119`) with `L_(1/4)/M_inf < 0.20565020` and
  `S/M_inf < 0.05574900`. For every integer `v >= 1`,
  `J_0(v) + J_0(2 v) >= (M_inf(v) + M_inf(2 v)) / 2`, and the count of
  integers `v <= X` with `S(v)/M_inf(v) <= 1/25 + eps(X)` (`eps(X) -> 0`)
  is `<= X^(o(1))` (i.e. `log(1 + #{...}) = o(log X)`).

The complete proof is on [the proof page](_proof.md).

## What it says

Clause (a) resolves the uniform Fourier moment problem for `mu_(2/3)`
completely: the positive triadic transfer operator `T_s` governs both
upper and lower moment exponents, pinning `theta_*(mu_(2/3))` to 25
decimal places via a 384-bit exact-integer Collatz–Wielandt proof and
ruling out every `s < theta_*` (including `s = 1/2`) already on centered
intervals `[-X, X]`.

Clauses (b) and (c) extend the transfer-operator analysis to biased
`q = 2/3` Bernoulli convolutions `nu_p` using only claims-checked
Theorem 1.11 of Shmerkin (2019). Deleting `d` initial factors in each
`k`-block makes the integer digit support narrower than `3^k`, yielding
automatic exponential separation and exact even moments `chi_p(2 m)`.
At fractional `s`, using normalized positive-Fourier majorants directly
as digit laws (with rational block dilution and `q -> infinity` in
Theorem 1.11) and pairing them with perturbed-and-clipped digit-law lower
bounds (also using Theorem 1.11 on the auxiliary squared-mask laws)
collapses `theta_*(1/4)` to `(1.668270112300, 1.683993121)`, within
`0.000197` of `sigma_(1/4) = 1.668466335019566065728097...`. Meanwhile,
the 384-bit minorant obstruction at `s >= 331/200` proves that
nonnegative-Fourier block minorants cannot reach `theta_*(1/4)`.

Clause (d) records the sharpest zero-import per-digit bounds on integer
frequencies `v`, together with the structural dyadic-neighbor law
showing that `v` and `2 v` cannot both saturate the fifths minimum
`psi_(1/4)(1/5) = 0.14995737853394870625...`.

## What it does not give

- **Exact fractional equality `theta_*(1/4) = sigma_(1/4)`.** The
  remaining upper gap of `0.0155` between `sigma_(1/4)` and
  `1.683993121` stays open.
- **Single-frequency saturation at `1/5`.** Whether
  `liminf L_(1/4)(v)/M_inf(v) = psi_(1/4)(1/5)` or is strictly larger
  remains open.

## What was on file and what is new

[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534]]
provides the baseline `2/3`-orbit floor context. This card establishes
the exact critical Fourier exponent `theta_*(mu_(2/3))`, exact even
moments `chi_p(2 m)` for all biases, the collapsed `(1.668270112300, 1.683993121)`
bracket for `theta_*(1/4)`, the `s >= 331/200` positive-Fourier
minorant wall, and the depth-34 joint sequence and dyadic-neighbor law.

## Standing

Proved, tier 0: author-recorded by Plasma AI. No independent review is
filed under the verification contract, and no Lean declaration covers
the claim.

**Area frame.**
[[theory/g2_divergence/_index|The g2_divergence chapter frames Fourier-analytic and 2/3-scale obstructions for Collatz orbits]].

**Dependency roles.**

- [[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534]]
  provides the base `2/3`-scale orbit setting.
- **Published peer-reviewed theorem (*claims checked*):** Clause (a)
  upper moment bound, Clause (b) upper moment bounds, and Clause (c)
  upper majorant bounds, Wiener pressure bound, and clipped-law
  fractional lower bounds (`1.668270112300` and `1.219047923783`) all
  invoke **Shmerkin (2019, *Ann. of Math.* 189, Theorem 1.11)**, which
  is recorded at read status *claims checked* in
  [[../library/shmerkin_2019_furstenberg_intersection_lq_norms/_index|the local Shmerkin (2019) library card]].
- **Wholly zero-import elementary:** Clause (a) lower bound and 25-place
  Collatz–Wielandt certificate, Clause (b) lower bounds, Clause (c)
  elementary lowers (`204/125`, `11/10`, `3/5`) and `s >= 331/200`
  minorant obstruction, and all of Clause (d).

## How to verify

Read [the proof page](_proof.md), then run the verification driver from
the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13720_shmerkin_critical_fourier_exponents_and_biased_bernoulli_brackets/evidence/main.py
```

Default mode replays the 384-bit Collatz–Wielandt certificates, 384-bit
minorant ceiling, 111-subinterval Wiener sweep, zero-import lower bounds,
1,753-digit witness, Gram saturation identity, curvature bounds, and
dyadic-neighbor law in under 20 seconds (`--quick` runs in under two
seconds; `--all-heavy` also replays the three $Z = 2^{54}$ FFT continuum
majorants and the full depth-34 joint interval induction live).

## Roadmap

- [ ] Independent fresh-context adversarial verification (tier 1)
- [ ] Close the remaining `0.0155` upper gap between `sigma_(1/4)` and
      `1.683993121`
