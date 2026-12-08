---
name: theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks
desc: |
  Superpolynomial Krasikov-Lagarias deficit 1 - gamma_k << k^(-1) exp(-b (ln k)^2)
  (b < 1/(4 ln K_*)) vs zero-import collective lower bound
  k^(-7/2) e^(-I(sigma) k)/ln k (e^(-I(sigma)) = 0.946504576832...) and
  exact stationary overlap identity, live zero-float KL ladder k = 15..22
  (0.92032 < gamma_21 < 0.92033, gamma_22 > 0.92465), all 5 uniform fast
  clocks (0.79701..0.89468 zero-import; 0.90851..0.95878 via entropy route)
  plus clock-2 < 4/5 impossibility and finite-level pressure obstruction
  f <= gamma_L.
tags: []
sources: []
id: L13732
statement: |
  Use the shortcut map T on Z_(>= 1), sigma = log_2 3, K_* = (1 - sigma/2)^(-1)
  = 4.818841679306..., I(x) = x ln 2 - (x ln x - (x - 1) ln(x - 1)), and the
  Krasikov-Lagarias difference-inequality exponent gamma_k on 3^(k - 1) classes.
  (a) SUPERPOLYNOMIAL KL DEFICIT AND COLLECTIVE STATIONARY LOWER BOUND:
  (a1) Relative to L1000, L1159, L5432, L5441, and the Vandehey-free
  entropy-route sections s02, s04, s05, s07, s08, s14 (zero Subspace Theorem),
  for every fixed b < 1/(4 ln K_*) = 0.158979116626...,
      1 - gamma_k <<_b k^(-1) exp(-b (ln k)^2).
  (a2) Zero-import stationary overlap and collective lower bound: setting
  Y_k = sum_(i=1)^k 3^(i-1) 2^(-L_i) (Pr(g_i = l) = 2^(-l)),
  rho_k(x) = 3^k Pr(Y_k = x mod 3^k), f_k = rho_k - Lift rho_(k-1),
  U(x) = 4x + 1, and A f(x) = (3/4) sum_(j >= 0) 4^(-j) f(U^j x), we have
  ||f_(k+1)||_1 = ||A f_k||_1 <= (1 - 2 T_k / 5) ||f_k||_1, and with
  e^(-I(sigma)) = 0.946504576832584198...,
      omega(k) >> k^(-5/2) e^(-I(sigma) k),
      ||Delta V_k||_1 >> k^(-5/2) e^(-I(sigma) k) / ln k,
      1 - gamma_k >> k^(-7/2) e^(-I(sigma) k) / ln k.
  (b) LIVE ZERO-FLOAT EXACT-INTEGER KL LADDER (k = 15..22, ZERO-IMPORT):
  Exact unrounded integer certificates verify
      0.909437631 < gamma_19 < 0.909437632,
      0.92032 < gamma_21 < 0.92033,
      gamma_22 > 0.92465,
  with consecutive deficit ratio delta_22 / delta_21 < 7535/7967 < e^(-I(sigma)).
  (c) UNIFORM FAST CLOCKS, CLOCK-2 < 4/5 IMPOSSIBILITY, AND FINITE-LEVEL
  PRESSURE OBSTRUCTION:
  For every fertile odd positive b and X >= b (R = X/b), counting distinct
  fertile odd starts whose entire unshortened ordinary path lies in [1, X]
  and reaches b within tau log_2 R shortcut steps:
  (c1) Zero-import unbanded Gibbs floors: >= c_2 R^(0.79701) at clock 2
  (against exact averaged ceiling theta_max(2) = 0.7987626528... < 4/5,
  proving uniform exponent 4/5 impossible at clock 2), >= c_(9/4) R^(0.84759)
  at clock 9/4, >= c_(5/2) R^(0.8814) at clock 5/2, and >= c_tau R^(0.89468)
  at clocks 3, 7/2, 4; direct band 71/26 floor >= 2^(-63) R^(7/8).
  (c2) Entropy-route high-clock floors (zero Subspace Theorem):
  >= c'_3 R^(0.90851) at clock 3, >= c'_(7/2) R^(0.93365) at clock 7/2, and
  >= c'_4 R^(0.95878) at clock 4.
  (c3) Zero-import finite-level obstruction, typical targets, and quinary
  separation: every level-L minimum-over-lifts pressure certificate for
  uniform exponent f obeys f <= gamma_L (< 0.92033 through level 21); at
  tau in {3, 7/2} and f < theta_max(tau), exceptional fertile target density
  is O_f((ln ln R)^(-1/4)); for 5x + 1, ||Delta rho_k^(5)||_1 >= (8 ln(5/4))/(5 ln 5)
  for all k >= 1.
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L1000
  - L1159
  - L5432
  - L5441
created: 2026-12-08T15:00:00Z
updated: 2026-12-08T15:00:00Z
---

# theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks/_proof|_proof]]: Complete proof of L13732: superpolynomial KL deficit upper bound, stationary signed overlap identity and ballot-bridge collective lower bound k^(-7/2) e^(-I(sigma) k)/ln k, exact forced-row elimination for KL levels 19/21/22, unbanded Gibbs fast-clock pressure gates, finite-level obstruction f <= gamma_L, and typical-target / quinary controls.

[[theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks/evidence/_index|evidence/]]: Pure-Python 60-digit mpmath.iv and exact integer/Fraction verification suite for L13732 checking e^(-I(sigma)), 1/(4 ln K_*), clock-2 ceiling < 4/5 and clocks 9/4..4, 7535/7967 < e^(-I(sigma)), exact stationary overlap T_1..T_3, and small-level KL operator brackets.

***

**Proves superpolynomial decay of the Krasikov–Lagarias deficit
$1 - \gamma_k \ll_b k^{-1}\exp(-b(\ln k)^2)$ ($b < 1/(4\ln K_*)$) against
the sharp zero-import lower bound $k^{-7/2} e^{-I(\sigma) k}/\ln k$
($e^{-I(\sigma)} = 0.946504576832...$), delivers live zero-float exact-integer
KL certificates through level 22 (`0.92032 < \gamma_{21} < 0.92033`,
`\gamma_{22} > 0.92465`), improves all five uniform fast-clock floors
(`0.79701`..`0.89468` zero-import; `0.90851`..`0.95878` via entropy route),
and proves both clock-2 `< 4/5` impossibility and the exact finite-level
pressure obstruction $f \le \gamma_L$.**

## Statement

Use the shortcut map $T$ on $\mathbb{Z}_{\ge 1}$, $\sigma = \log_2 3$,
$K_* = (1 - \sigma/2)^{-1} = 4.818841679306...$,
$I(x) = x\ln 2 - (x\ln x - (x - 1)\ln(x - 1))$, and the Krasikov–Lagarias
difference-inequality exponent $\gamma_k$ on $3^{k - 1}$ classes.

- **(a) Superpolynomial KL deficit and collective stationary lower bound.**
  - *(a1) Superpolynomial upper bound:* Relative to
    [[theory/models_computation/L1000_fair_pair_absorption/_index|L1000]],
    [[theory/models_computation/tao_power_rate/L1159_stationary_collision_growth/_index|L1159]],
    [[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|L5432]],
    [[theory/models_computation/moving_scale_hubs/L5441_doubled_parity_horizon/_index|L5441]],
    and the Vandehey-free entropy-route sections
    [[research/g2_divergence/positive_density_constant/entropy_route/s02_offset_law_information|s02]],
    [[research/g2_divergence/positive_density_constant/entropy_route/s04_adaptive_entropy_tail|s04]],
    [[research/g2_divergence/positive_density_constant/entropy_route/s05_harmonic_recurrence|s05]],
    [[research/g2_divergence/positive_density_constant/entropy_route/s07_inverse_words_transport|s07]],
    [[research/g2_divergence/positive_density_constant/entropy_route/s08_fixed_length_prefixes|s08]],
    [[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|s14]]
    (zero Subspace Theorem), for every fixed
    $b < \frac{1}{4\ln K_*} = 0.158979116626...$,
    $1 - \gamma_k \ll_b k^{-1}\exp(-b(\ln k)^2)$.
  - *(a2) Zero-import stationary overlap & collective lower bound:* Setting
    $Y_k = \sum_{i=1}^k 3^{i-1} 2^{-L_i}$ ($\Pr(g_i = l) = 2^{-l}$),
    $\rho_k(x) = 3^k\Pr(Y_k \equiv x \bmod 3^k)$,
    $f_k = \rho_k - \operatorname{Lift}\rho_{k-1}$, $U(x) = 4x + 1$, and
    $A f(x) = \frac{3}{4}\sum_{j \ge 0} 4^{-j} f(U^j x)$, we have
    $\|f_{k+1}\|_1 = \|A f_k\|_1 \le (1 - 2 T_k/5)\|f_k\|_1$, and with
    $e^{-I(\sigma)} = 0.946504576832584198...$,

    $$
    \omega(k) \gg \frac{e^{-I(\sigma) k}}{k^{5/2}}, \qquad
    \|\Delta V_k\|_1 \gg \frac{e^{-I(\sigma) k}}{k^{5/2}\ln k}, \qquad
    1 - \gamma_k \gg \frac{e^{-I(\sigma) k}}{k^{7/2}\ln k}.
    $$

- **(b) Live zero-float exact-integer KL ladder ($k = 15..22$, zero-import).**
  Unrounded exact-integer certificates prove
  $0.909437631 < \gamma_{19} < 0.909437632$,
  $0.92032 < \gamma_{21} < 0.92033$, and $\gamma_{22} > 0.92465$, with
  $\delta_{22}/\delta_{21} < 7535/7967 < e^{-I(\sigma)}$.

- **(c) Uniform fast clocks, clock-2 `< 4/5` impossibility, and finite-level obstruction.**
  For every fertile odd positive $b$ and $X \ge b$ ($R = X / b$), counting
  distinct fertile odd starts whose entire unshortened ordinary path lies
  in $[1, X]$ and reaches $b$ within $\tau\log_2 R$ shortcut steps:
  - *(c1) Zero-import unbanded Gibbs floors:* $\ge c_2 R^{0.79701}$ at
    clock $2$ (against exact averaged ceiling
    $\theta_{\max}(2) = 0.7987626528... < 4/5$, proving uniform $4/5$
    impossible at clock $2$), $\ge c_{9/4} R^{0.84759}$ at clock $9/4$,
    $\ge c_{5/2} R^{0.8814}$ at clock $5/2$, and $\ge c_\tau R^{0.89468}$
    at clocks $3, 7/2, 4$; plus direct band $71/26$ floor
    $\ge 2^{-63} R^{7/8}$.
  - *(c2) Entropy-route high-clock floors (zero Subspace Theorem):*
    $\ge c'_3 R^{0.90851}$ at clock $3$, $\ge c'_{7/2} R^{0.93365}$ at
    clock $7/2$, and $\ge c'_4 R^{0.95878}$ at clock $4$.
  - *(c3) Zero-import finite-level obstruction, typical targets, and quinary
    separation:* Every level-$L$ minimum-over-lifts pressure certificate for
    uniform exponent $f$ obeys $f \le \gamma_L$ ($< 0.92033$ through level
    $21$); at $\tau \in \{3, 7/2\}$ and $f < \theta_{\max}(\tau)$, the
    relative natural density of fertile targets failing $R^f$ is
    $O_f((\ln\ln R)^{-1/4})$; for $5x + 1$,
    $\|\Delta\rho_k^{(5)}\|_1 \ge \frac{8\ln(5/4)}{5\ln 5}$ for all $k \ge 1$.

The complete proof is on [the proof page](_proof.md).

## What it says

**Prior-art context on KL levels.** Corpus-recorded unrefereed 2026
preprints in `wiki/problems/collatz/collatz_conjecture/claims/` report
higher single-sided KL computations (Allikvere 2026-08-01 level 20
`0.9145`, Ni–Yang 2026-08-29 level 23 `0.9294`, Müller 2026-07-28 level 25
`0.93756`). The certificates in Clause (b) are the highest independently
live-replayed zero-float exact-integer two-sided brackets in the
repository (`0.92032 < \gamma_{21} < 0.92033`, `\gamma_{22} > 0.92465`),
paired with the analytic superpolynomial deficit upper bound and sharp
$e^{-I(\sigma) k}$ lower bound (Clause (a)) and the exact finite-level
pressure obstruction $f \le \gamma_L$ unifying the KL ladder with fast
clocks (Clause (c)).

## What it does not give

- Does not prove exponential decay $1 - \gamma_k \ll \rho^k$ ($\rho < 1$),
  which remains open between $e^{-b(\ln k)^2}$ and $e^{-I(\sigma) k}$.

## What was on file and what is new

- **On file:** `L1000`, `L1159`, `L5432`, `L5441`, and
  [[../library/krasikov_lagarias_2003_bounds_difference_inequalities/_index|Krasikov–Lagarias (2003)]]
  provided the difference-inequality framework and boxed-floor controls.
- **New here:** superpolynomial KL deficit upper bound
  $k^{-1}\exp(-b(\ln k)^2)$, stationary overlap identity and collective
  lower bound $k^{-7/2} e^{-I(\sigma) k}/\ln k$, zero-float KL ladder
  $15..22$, all five improved uniform fast-clock floors, clock-2 `< 4/5`
  impossibility, finite-level pressure obstruction $f \le \gamma_L$,
  typical-target high clocks, and quinary separation.

## Standing

Proved, tier 0 (author-recorded). Clauses (a2), (b), (c1), and (c3) are
**100% zero-import**; Clauses (a1) and (c2) use corpus cards `L1000`,
`L1159`, `L5432`, `L5441` and the Vandehey-free entropy-route sections
`s02/s04/s05/s07/s08/s14` (**zero Subspace Theorem, zero `L13548`/`L13549`,
zero Alpöge premises**).

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks/evidence/main.py
```

## Roadmap

- [ ] Independent adversarial verification for tier-1 promotion.
- [ ] Establish a positive lower bound $T_k \ge c\ln k / k$ or $c k^{\beta - 1}$
  in Clause (a2)'s overlap identity to push $1 - \gamma_k$ to
  stretched-exponential decay.
