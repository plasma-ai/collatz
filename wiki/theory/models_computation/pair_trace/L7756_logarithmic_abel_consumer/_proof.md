---
name: theory/models_computation/pair_trace/L7756_logarithmic_abel_consumer/_proof
desc: "A shifted carry, the finite integer rank census, and an analytic geometric estimate prove the logarithmic Abel consumer."
tags: []
sources: []
created: 2026-10-27T11:25:00Z
updated: 2026-10-27T11:25:00Z
---

# theory/models_computation/pair_trace/L7756_logarithmic_abel_consumer/_proof

***

Use the notation of the [statement](_index.md). Two one-step substitutions give

$$
x_u+1=\lambda_u\Gamma_u,\qquad
\Gamma_u=m+1+\sum_{v<u,\ x_v\text{ even}}\lambda_v^{-1}. \tag{1}
$$

At an odd input $x+1$ multiplies by $3/2$; at an even input it maps to
$(x+1)/2+1/2$. Thus $\Gamma_u$ is nondecreasing.
If $\sigma=\infty$, L6001 gives a distinct divergent orbit. Write
$\log(x_u/m)=\log\lambda_u+e_u$, where
$e_u=\sum_{v<u,\ x_v\text{ odd}}\log(1+1/(3x_v))$.
L6000 bounds this nondecreasing sum. Hence
$x_u/\lambda_u=m\exp(e_u)$ has a finite limit. Also
$\lambda_u\to\infty$ by the same identity and divergence, so
$\Gamma_u=x_u/\lambda_u+1/\lambda_u$ has a finite positive limit.

Put $\alpha=39/40$ and $\beta=1/\alpha$. For any finite distinct
prefix and real $X\ge1$, choosing $k=\lceil\log_2X\rceil$ in L6000 gives

$$
\#\{u<H:x_u\le X\}\le 8X^\alpha. \tag{2}
$$

Sort the $H$ coefficient values increasingly as
$\lambda_{(1)},\ldots,\lambda_{(H)}$. If $k$ values are at most $L$,
their distinct integer states are at most $\Gamma_\infty L$ by (1).
Thus (2) gives

$$
\lambda_{(k)}\ge\frac{(k/8)^\beta}{\Gamma_\infty}.
$$

For a finite distinct live prefix the same proof uses the largest
$\Gamma_u$ in that prefix. Summing the logarithms proves

$$
\sum_{u<H}s_u\ge\beta\log(H!)-H C_\gamma,
\qquad C_\gamma=\log\Gamma_\infty+\beta\log8. \tag{3}
$$

For $0<z<1$, let $Y$ be positive geometric with
$\Pr(Y=k)=(1-z)z^{k-1}$, and $\mu=(1-z)^{-1}$. For $0<t<1$, let $j$
be the largest nonnegative integer strictly below $t\mu$. Bernoulli's
inequality gives

$$
\Pr(Y/\mu<t)=1-z^j\le j(1-z)\le t.
$$

Integrating the negative part of $\log(Y/\mu)$ yields

$$
\mathbb E[(-\log(Y/\mu))_+]
\le\int_0^\infty e^{-r}\,dr=1,
\qquad \mathbb E\log Y\ge\log\mu-1. \tag{4}
$$

On an infinite survivor all $s_u\ge0$. Decreasing Abel weights are
minimized by arranging a finite prefix of heights in increasing order:
swapping a larger height at a larger weight changes the sum by the
nonnegative product of the two differences. The rank estimate therefore
gives, for each prefix length $H$,

$$
(1-z)\sum_{u<H}z^u s_u
\ge (1-z)\sum_{k=1}^H z^{k-1}(\beta\log k-C_\gamma).
$$

Let $H$ increase. The left side increases and the comparison series is
absolutely convergent. Equation (4) proves

$$
B_m(z)\ge\beta\log\frac1{1-z}-\beta-C_\gamma. \tag{5}
$$

An upper bound with logarithmic coefficient $\theta_m<\beta$ contradicts
(5) as $z\uparrow1$. Conversely finite $\sigma$ makes the killed sum a
finite polynomial times $1-z$, bounded on $(0,1)$; take $\theta_m=0$.

There is also a prefix version. Define the killed sum
$A_m(H)=\sum_{u<H}1_{\sigma>u}s_u$ for every positive $H$.
An upper bound $A_m(H)\le\theta_m H\log H+C_mH$, with
$\theta_m<\beta$, on an unbounded sequence of $H$ contradicts (3)
if $\sigma=\infty$, since $\log(H!)\ge H\log H-H$.
The all-horizon killed definition matters: requiring infinitely many
$H\le\sigma$ would fail when $\sigma$ is finite.

## Integrality and controls

The rank census counts distinct ordinary positive integers of one orbit.
It is not a density assertion. A repeated $3x-1$ cycle has no such rank
bound; for $5x+1$ the exponent $39/40$ is not supplied by L6000.
Its proof requires an odd-density threshold between $1/2$ and
$\log_3 2$, whereas the corresponding interval for multiplier five is
empty. Neither control is excluded by this consumer.
