---
name: theory/g2_divergence/L13635_spectral_fixed_lag_return_9219/_proof
desc: |
  Proof of L13635: instantiation of L13617 clause (a) with L13632's
  unconditional occupation exponent beta = 9219/10000, breaking omega > 13/25
  and tau < 37/50 simultaneously, together with the L328 lower lag bound
  50000/2556127 and L13504 upper lag bound d_8 omega.
tags: []
sources: []
created: 2026-12-07T12:19:40Z
updated: 2026-12-07T12:46:38Z
---

# theory/g2_divergence/L13635_spectral_fixed_lag_return_9219/_proof

[[theory/g2_divergence/L13635_spectral_fixed_lag_return_9219/_index|..]]

***

## Proof of clause (a)

Every odd iterate $z_t = O^t(z_0)$ of a divergent odd-Collatz orbit is a
term of the corresponding divergent shortcut orbit $(x_m)_{m \ge 0}$ under
$T(x) = x/2$ ($x$ even), $T(x) = (3x + 1)/2$ ($x$ odd), and distinct odd
iterates correspond to distinct terms of $(x_m)$. By
[[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632]]
clause (b), there exists an absolute constant $C \ge 1$ (non-effective)
such that

$$
A(V) = \#\{t \ge 0 : z_t \le V\}
\le \#\{m \ge 0 : x_m \le V\}
\le C V^\beta \qquad \text{for every real } V \ge 1,
$$

with $\beta = \frac{9219}{10000} \in (0, 1)$.

Applying
[[theory/g2_divergence/L13617_parametric_fixed_lag_return/_index|L13617]]
clause (a) directly with $C_0 = C$ and $\beta = \frac{9219}{10000}$ yields
clause (a) for every fixed $\omega' \in (0, \omega]$, where

$$
\omega = \frac{1}{1 + \beta} = \frac{10000}{19219},
\qquad
\tau = 1 - \frac{\omega}{2} = \frac{14219}{19219}.
$$

Comparing exact rational numerators verifies both threshold crossings:

- $\omega > \frac{13}{25}$ because $10000 \cdot 25 = 250000 > 249847 = 13 \cdot 19219$
  (and `10000/19219 = 0.5203184348...`),
- $\tau < \frac{37}{50}$ because $14219 \cdot 50 = 710950 < 711103 = 37 \cdot 19219$
  (and `14219/19219 = 0.7398407825...`).

## Proof of clause (b)

Restrict centers to good windows of radius $\lceil K n \rceil$ ($K \ge 2$,
$n = \lceil \log_3(8 Y) \rceil$) as in `L13617` clause (b). At
$\omega' = \omega = \frac{10000}{19219}$:

1. **Lower lag bound via `L328`.** Since $h \ge 1$ and $s \le 2 h$,
   [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
   ($\kappa = \frac{133}{10}$) gives
   $|h \alpha - s| \ge c_R (2 h)^{-\kappa}$, while clause (a) gives
   $|h \alpha - s| \le N^{-\omega + o(1)} \le Y^{-\omega/2 + o(1)}$.
   Comparing both sides yields $h \ge Y^{\omega/(2\kappa) - o(1)}$, with
   exact rational exponent
   $$
   \frac{\omega}{2 \kappa}
   = \frac{10000}{19219} \cdot \frac{5}{133}
   = \frac{50000}{2556127}
   = 0.0195608434\dots
   $$

2. **Upper lag bound via `L13504`.** Every good-window center at scale $Y$
   ends an admissible width-8 path in
   [[theory/g2_divergence/L13504_wide_band_endpoint_count/_index|L13504]]
   clause (a), so at most $Y^{d_8 + o(1)}$ such centers exist at scale $Y$,
   where $d_8 = \frac{354}{360\alpha} = 0.6204142576\dots$. Since clause (a)
   produces at least $N^{1 - o(1)}$ distinct centers at scale $Y$, we have
   $N \le Y^{d_8 + o(1)}$ and hence
   $h \le N^{\omega + o(1)} \le Y^{d_8 \omega + o(1)}$, where 256-bit
   `flint.arb` ball arithmetic (`evidence/main.py`) certifies
   $d_8 \omega \in (0.3228129755, 0.3228129756)$. $\square$
