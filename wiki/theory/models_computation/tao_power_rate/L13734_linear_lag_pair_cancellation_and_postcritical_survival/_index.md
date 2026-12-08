---
name: theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival
desc: |
  Effective zero-Subspace-Theorem full-range shift-RMS word-state TV
  cancellation across all lambda < K_* - 1 with logarithmic defect sum
  O_K(p log(2k)) vs raw entropy asymp_K sqrt(k), pointwise linear-lag
  cancellation for lambda < (1/2) log_2 3, exact sharp postcritical
  survival k^(-1/2 - C^2/(2 C_*^2)) (nonsummable through C_* = 8.383067...),
  log-free O((1 + ell)^(-1/4)) fair gradient and TV = 1 local wall, and
  arbitrary-schedule fertile-head moment criteria for L315.
tags: []
sources: []
id: L13734
statement: |
  Use the shortcut map T_c(x) = x/2 (x even), (3x + c)/2 (x odd) on Z_(>= 1)
  (c in {+1, -1, +5}), sigma = log_2 3, alpha = sigma/2,
  K_* = (1 - alpha)^(-1) = 4.818841679306...,
  C_* = sigma sqrt(K_*) / (2 - sigma) = 8.383067881709..., and
  H(C) = floor(K_* k + C sqrt(k ln k)). Write s_t = (d_t, I_t) for the
  adjacent pair state, h_j(s) for fair balanced-fusion survival,
  a_j = h_j(0, -1), and D_(k, h, p) for the subprobability p-bit word-state
  TV defect on a length-2^k interval.
  (a) EFFECTIVE ZERO-SUBSPACE-THEOREM FULL-RANGE WORD-STATE TV CANCELLATION
  AND LOGARITHMIC DEFECT SUM: Relative to L1000, L1150, L1167, and the
  Vandehey-free entropy-route sections s02, s04, s07, s08, s14:
  (a1) For c = +-1, every fixed 1 < K < K_*, and E = {s_(floor(delta k)) != o}
  (small delta > 0), uniformly in the starting shift,
      H(s_h | E) asymp_K sqrt(k)   (k <= h <= K k),
      sum_(h = k)^(floor(K k)) (D_(k, h, p) / a_k)^2 <<_K p log(2k)   (1 <= p = o(k)).
  (a2) For c = +-1, 1 < K < K_*, k <= h <= K k, t = k - floor(rho_0 k),
  full-period shift lattice M_0 + 2^t v, and p log(2k) = o(k), uniformly in M_0,
      ||D_(k, h, p) / a_k||_(L^2_v) <<_K (p log(2k) / k)^(1/4),
  valid even for shift-dependent maximizing tests (and extending to c = +5
  with a_k = 1).
  (b) POINTWISE LINEAR-LAG CANCELLATION (EVERTSE-SCHLICKEWEI THM 9.2):
  For every fixed 0 < lambda < (1/2) log_2 3, pointwise linear-lag signed
  pair cancellation holds along the shifted pair kernel via published
  Evertse-Schlickewei (2002) Theorem 9.2.
  (c) EXACT SHARP POSTCRITICAL SURVIVAL, LOG-FREE FAIR GRADIENT, AND
  GROWING VERIFIED POOLS (ZERO SUBSPACE THEOREM):
  (c1) At postcritical horizon H(C), survival has exact sharp order
  k^(-1/2 - C^2 / (2 C_*^2)), nonsummable across k through C = C_*.
  (c2) For c = +-1, the uniform fair gradient obeys
      sup_s |h_ell(F_1 s) - h_ell(F_0 s)| << (1 + ell)^(-1/4),
  with diffusive lower bound >> ell^(-1/2) even at |d| asymp sqrt(ell),
  while from (d, 0) (d >= 2 j) the j-step conditional state laws from
  F_0(d, 0) and F_1(d, 0) have TV distance identically 1 (all c in {+1, -1, +5}).
  (c3) Whole-word stability |h_L(F_w s) - h_(L + j)(s)| << j/sqrt(1 + L)
  + (ln(2 + L)/(1 + L))^(1/4) (j <= sqrt(L)) extends post-entry signed-defect
  decay o(a_k) to growing verified pools whenever T_k = o(sqrt(L_k)).
  (d) ARBITRARY-SCHEDULE EXACT KERNEL AND FERTILE-HEAD L315 CRITERIA:
  For 0 < theta <= 1/16, R = {z odd : 3 nmid z, T^j z >= 2^(-theta j) z},
  and mu = sum_(z in R) z^(-1) delta_z:
  (d1) Every finite schedule {H_k} obeys the exact identity
  sum_(k >= 2) k^(-1/2) Pr_(I_k)(tau_1(n) > H_k) = sum_(z in R) Phi_H(z, tau_1(z))/z
  (zero-import); with no upper cap on H_k, the scalar moment
  int W_H(tau_1) d mu < infinity implies sum_k 2^(-k) U_(k, H_k) < infinity
  and hence full Collatz L315 (covering polynomial tau_1^(1/(2 gamma)),
  exponential sqrt(ln(2 + tau_1)), and any prescribed unbounded slowly
  varying psi(tau_1)).
  (d2) Unconditionally (zero-import at equality), int z^(delta_theta) d mu < infinity
  where delta_theta = 1 - H_2((1 - theta)/sigma) (delta_(1/16) = 0.024292...),
  giving int min(tau_(b(z))(z), z^q)^p d mu < infinity whenever q p <= delta_theta,
  alongside floor and near-minimum occupation moments and an explicit
  disjoint-chain static obstruction.
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L315
  - L1000
  - L1150
  - L1167
created: 2026-12-08T15:00:00Z
updated: 2026-12-08T15:00:00Z
---

# theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/_proof|_proof]]: Complete proof of L13734: dual-partition logarithmic defect sum and effective full-range shift-RMS word-state TV cancellation (zero Subspace Theorem), pointwise linear-lag cancellation via Evertse-Schlickewei Thm 9.2, postcritical survival order k^(-1/2 - C^2/(2 C_*^2)), dyadic maximal-Azuma log-free gradient O((1 + ell)^(-1/4)) and TV = 1 local wall, and arbitrary-schedule fertile-head L315 criteria.

[[theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/evidence/_index|evidence/]]: Pure-Python 60-digit mpmath.iv and exact integer/Fraction verification suite for L13734 checking K_* - 1, C_*, delta_(1/16), exact fair gradient maxima for ell = 1..12, large-d coupling identity, TV = 1 local wall for j = 1..4, and exact marginal arrival-time kernel identity.

***

**Establishes effective zero-Subspace-Theorem full-range shift-RMS
word-state TV cancellation $\|D_{k, h, p}/a_k\|_{L^2_v} \ll_K (p\log(2k)/k)^{1/4}$
across ALL $\lambda < K_* - 1 = 3.818841679306...$ via a sharp logarithmic
time-averaged defect sum $O_K(p\log(2k))$ (vs. raw entropy $\asymp_K \sqrt{k}$),
pointwise linear-lag cancellation for $\lambda < \frac{1}{2}\log_2 3$
(Evertse–Schlickewei Thm 9.2), exact sharp postcritical survival
$k^{-1/2 - C^2/(2 C_*^2)}$ (nonsummable through $C_* = 8.383067881709...$),
log-free uniform fair gradient $O((1 + \ell)^{-1/4})$ with exact TV $= 1$
local wall, and cap-free arbitrary-schedule fertile-head moment criteria
for [[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315]].**

## Statement

Use the shortcut map $T_c(x) = x/2$ ($x$ even), $(3x + c)/2$ ($x$ odd) on
$\mathbb{Z}_{\ge 1}$ ($c \in \{+1, -1, +5\}$), $\sigma = \log_2 3$,
$\alpha = \sigma/2$, $K_* = (1 - \alpha)^{-1} = 4.818841679306...$,
$C_* = \sigma\sqrt{K_*}/(2 - \sigma) = 8.383067881709...$, and
$H(C) = \lfloor K_* k + C\sqrt{k\ln k} \rfloor$. Write $s_t = (d_t, I_t)$
for the adjacent pair state, $h_j(s)$ for fair balanced-fusion survival,
$a_j = h_j(0, -1)$, and $D_{k, h, p}$ for the subprobability $p$-bit
word-state TV defect on a length-$2^k$ interval.

- **(a) Effective zero-Subspace-Theorem full-range word-state TV cancellation.**
  Relative to
  [[theory/models_computation/L1000_fair_pair_absorption/_index|L1000]],
  [[theory/models_computation/tao_power_rate/L1150_twisted_mixing_power_density/_index|L1150]],
  [[theory/models_computation/tao_power_rate/L1167_joint_fourier_rate_ceiling/_index|L1167]],
  and the Vandehey-free entropy-route sections
  [[research/g2_divergence/positive_density_constant/entropy_route/s02_offset_law_information|s02]],
  [[research/g2_divergence/positive_density_constant/entropy_route/s04_adaptive_entropy_tail|s04]],
  [[research/g2_divergence/positive_density_constant/entropy_route/s07_inverse_words_transport|s07]],
  [[research/g2_divergence/positive_density_constant/entropy_route/s08_fixed_length_prefixes|s08]],
  [[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|s14]]:
  - *(a1)* For $c = \pm 1$, every fixed $1 < K < K_*$, and
    $E = \{s_{\lfloor \delta k \rfloor} \ne o\}$ (small $\delta > 0$),
    uniformly in the starting shift,

    $$
    \mathrm{H}(s_h \mid E) \asymp_K \sqrt{k} \quad (k \le h \le K k),
    \qquad
    \sum_{h = k}^{\lfloor K k \rfloor} \left(\frac{D_{k, h, p}}{a_k}\right)^2
    \ll_K p\log(2 k) \quad (1 \le p = o(k)).
    $$

  - *(a2)* For $c = \pm 1$, $1 < K < K_*$, $k \le h \le K k$,
    $t = k - \lfloor \rho_0 k \rfloor$, full-period shift lattice
    $M_0 + 2^t v$, and $p\log(2 k) = o(k)$, uniformly in $M_0$,

    $$
    \|D_{k, h, p} / a_k\|_{L^2_v} \ll_K \left(\frac{p\log(2 k)}{k}\right)^{1/4},
    $$

    valid even for shift-dependent maximizing tests (and extending to
    $c = +5$ with $a_k = 1$).

- **(b) Pointwise linear-lag cancellation (published Subspace Theorem).**
  For every fixed $0 < \lambda < \frac{1}{2}\log_2 3$, pointwise linear-lag
  signed pair cancellation holds along the shifted pair kernel via carded
  [[../library/evertse_schlickewei_2002_quantitative_absolute_subspace/_index|Evertse–Schlickewei (2002), Theorem 9.2]].

- **(c) Postcritical survival, log-free fair gradient, and growing verified pools (zero Subspace Theorem).**
  - *(c1)* At postcritical horizon $H(C)$, survival has exact sharp order
    $k^{-1/2 - C^2/(2 C_*^2)}$, nonsummable across $k$ through $C = C_*$.
  - *(c2)* For $c = \pm 1$,
    $\sup_s |h_\ell(F_1 s) - h_\ell(F_0 s)| \ll (1 + \ell)^{-1/4}$
    (diffusive lower bound $\gg \ell^{-1/2}$ even at $|d| \asymp \sqrt{\ell}$),
    while from $(d, 0)$ ($d \ge 2 j$) the $j$-step conditional state laws
    from $F_0(d, 0)$ and $F_1(d, 0)$ have TV distance identically $1$
    (zero-import, all $c \in \{+1, -1, +5\}$).
  - *(c3)* Whole-word stability
    $|h_L(F_w s) - h_{L + j}(s)| \ll j/\sqrt{1 + L} + (\ln(2 + L)/(1 + L))^{1/4}$
    ($j \le \sqrt{L}$) extends post-entry signed-defect decay $o(a_k)$ to
    growing verified pools whenever $T_k = o(\sqrt{L_k})$.

- **(d) Arbitrary-schedule exact kernel and fertile-head `L315` criteria.**
  For $0 < \theta \le 1/16$,
  $R = \{z \text{ odd} : 3 \nmid z,\; T^j z \ge 2^{-\theta j} z\;\forall j \ge 0\}$,
  and $\mu = \sum_{z \in R} z^{-1}\delta_z$:
  - *(d1)* Every finite schedule $\{H_k\}$ obeys
    $\sum_{k \ge 2} k^{-1/2}\Pr_{I_k}(\tau_1(n) > H_k) = \sum_{z \in R} \Phi_H(z, \tau_1(z))/z$
    (zero-import); with no upper cap on $H_k$,
    $\int W_H(\tau_1)\, d\mu < \infty \implies \sum_k 2^{-k} U_{k, H_k} < \infty \implies$
    [[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315]]
    (exact for polynomial $\tau_1^{1/(2\gamma)}$, exponential
    $\sqrt{\ln(2 + \tau_1)}$, and any prescribed unbounded slowly varying
    $\psi(\tau_1)$).
  - *(d2)* Unconditionally (zero-import at equality),
    $\int z^{\delta_\theta}\, d\mu < \infty$ where
    $\delta_\theta = 1 - H_2((1 - \theta)/\sigma)$
    ($\delta_{1/16} = 0.024292...$), giving
    $\int \min(\tau_{b(z)}(z), z^q)^p\, d\mu < \infty$ whenever
    $q p \le \delta_\theta$, alongside floor and near-minimum occupation
    moments and an explicit disjoint-chain static obstruction.

The complete proof is on [the proof page](_proof.md).

## What it says

Resolves the subcritical pair-kernel cancellation problem across the entire
subcritical range $\lambda < K_* - 1 = 3.818841...$ effectively and without
the Subspace Theorem (Clause (a)), slashing the time-averaged word-state TV
defect sum from $O_K(\sqrt{k})$ to $O_K(p\log(2 k))$ despite the sharp
$\asymp_K \sqrt{k}$ raw state entropy. Clauses (c)–(d) remove the
logarithmic factor from the uniform fair gradient, pin exact postcritical
nonsummability through $C_* = 8.383067...$, and turn any cap-free scalar
fertile-head moment $\int W_H(\tau_1)\, d\mu < \infty$ into full Collatz
`L315`.

## What it does not give

- Critical and postcritical signed-defect cancellation between
  $(1 + \lambda) k$ and verified-pool entry remains open, as does any
  positive power moment of unrestricted $T_F = \tau_{F(z)}(z)$.

## What was on file and what is new

- **On file:** `L1000`, `L1150`, `L1167`, and `L315` established the fair
  pair-absorption model, twisted mixing, and the reaching-one equivalence.
- **New here:** effective zero-Subspace-Theorem full-range shift-RMS
  word-state TV cancellation across all $\lambda < K_* - 1$; logarithmic
  defect sum $O_K(p\log(2k))$ vs. sharp $\sqrt{k}$ entropy; pointwise
  linear-lag cancellation ($\lambda < \frac{1}{2}\log_2 3$); sharp
  postcritical survival $k^{-1/2 - C^2/(2 C_*^2)}$; log-free
  $O((1 + \ell)^{-1/4})$ gradient and exact TV $= 1$ local wall; and
  cap-free arbitrary-schedule fertile-head `L315` criteria.

## Standing

Proved, tier 0 (author-recorded). Zero Alpöge premises, zero `L13548`/`L13549`
imports. Clauses (a), (c), and (d) are **zero-Subspace-Theorem** (with
Clause (c2)'s TV $= 1$ wall and Clause (d1)'s kernel / (d2)'s
$\delta_\theta$ equality 100% zero-import); only Clause (b) uses carded
[[../library/evertse_schlickewei_2002_quantitative_absolute_subspace/_index|Evertse–Schlickewei (2002), Theorem 9.2]].

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/evidence/main.py
```

## Roadmap

- [ ] Independent adversarial verification for tier-1 promotion.
- [ ] Narrow the uniform fair-gradient exponent from $[1/4, 1/2]$ and
  attack the critical-to-pool signed defect gap.
