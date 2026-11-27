---
name: theory/g1_tower/L3199_moving_pd_window_bound/_proof
desc: The fixed-term arithmetic constant is applied at each actual moving bank; the window limits retain their quantifier order.
tags: []
sources: []
created: 2026-10-26T22:50:00Z
updated: 2026-10-26T22:50:00Z
---

# theory/g1_tower/L3199_moving_pd_window_bound/_proof

***

Put $w=\log_2 3$, $\epsilon=1/100$, and
$\delta=1-3w/5-\epsilon w=1-61w/100$.
For a fixed $k$, set
$N=e_{i+k}-e_i$ and $F=\sum_{j=1}^k d_{i+j}$.
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|The complete-gap estimate]]
gives $F>(2/5)N$ for consecutive sufficiently late pd anchors. All shallow
runs between those anchors are included in $N$.

Apply [[theory/g1_tower/L1452_fixed_term_run_concentration/_index|the fixed-term inequality]]
with its starting anchor equal to the actual $c_i$:

$$
wF-(w-1)N
\le \epsilon w(N+d_i)+(1+\epsilon)\log_2m_i+c(k,\epsilon).
$$

The constant is independent of the orbit and the selected anchors. Thus

$$
\delta N<\epsilon w d_i+(1+\epsilon)\log_2m_i+c(k,\epsilon).
$$

The integer certificate $3^{306}<2^{485}$ gives
$\delta>203/6120>0$ and
$(1+\epsilon)/\delta<30.45$.
Since $\epsilon w<1+\epsilon$ and
$d_i+\log_2m_i=\log_2y_i$, the exit-window bound follows, with an
additive constant depending only on $k$.

For the start-window bound, put $L=c_{i+k}-c_i$.
Then $N=L+d_{i+k}-d_i$, so the sharper preceding inequality gives

$$
\delta L
< (1-3w/5)d_i+(1+\epsilon)\log_2m_i
  +c(k,\epsilon)-\delta d_{i+k}
\le (1+\epsilon)\log_2y_i+c(k,\epsilon).
$$

This proves the same coefficient $30.45$ for $L$. A positive integer
divergent orbit has $y_i\to\infty$, so for each fixed $k$ the additive
constant is eventually absorbed by $0.55\log_2y_i$. Hence its next $k$
pd anchors lie in the stated window. Taking each fixed $k$ in turn proves
that the number in the window tends to infinity.

Every intervening gap has nonnegative length, so
$N\ge F\ge k\min_{1\le j\le k}d_{i+j}$. This yields

$$
\log_2y_i\ge
\frac{k}{30.45}\min_{1\le j\le k}d_{i+j}-O_k(1).
$$

Under eventual monotonicity the minimum is $d_{i+1}$ for every $k$;
H1 makes this depth tend to infinity. Taking arbitrarily large fixed $k$
therefore gives $\log_2y_i/d_{i+1}\to\infty$. For arbitrary irregular
depths the minimizing window changes with $k$, so this conclusion is
not asserted.

If $\log_2y_i\le\gamma\log_2c_i$, dividing the preceding bound by
$\log_2c_i\to\infty$ gives, for each fixed $k$,

$$
\limsup_{i\to\infty}
\frac{\min_{1\le j\le k}d_{i+j}}{\log_2c_i}
\le \frac{30.45\gamma}{k}.
$$

Nonnegativity proves the stated double limit. It does not imply
a zero limit for any one fixed $k$.

## Integrality and controls

The bank $m_i$ is a positive odd integer of this same orbit.
It is the coordinate whose arithmetic height is charged in L1452.
Choosing a separate finite integer realizer at each anchor supplies no
such fixed trajectory or bounded initial data.

The multiplier-three margin is $\delta>0$. Substituting multiplier five
makes $1-(61/100)\log_2 5<0$. The minus-offset map does not have L1452's
positive-offset height envelope. The standard control cycles have bounded
depth and fail H1. No affine root is removed in this argument; in
particular the form $9(M-7)/4096$ still vanishes at the actual seed seven.
