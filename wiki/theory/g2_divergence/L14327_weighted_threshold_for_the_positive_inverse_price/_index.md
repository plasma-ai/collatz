---
name: theory/g2_divergence/L14327_weighted_threshold_for_the_positive_inverse_price
desc: |
  At the critical power of the positive inverse price, a sum over
  shortcut starts tests each logarithmic weight, including the
  boundary. The least cost of one start gives the exact supremum.
  The minimizing start may change with the duration.
tags: []
sources: []
id: L14327
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers and count even
  inputs E_t(y) in the first t steps from y. Take independent
  positive integer gaps d_i of mass Pr(d_i=k)=2/3^k, appended
  on the right. Put G_i=sum_(j=1)^i d_j. Let A_n be the odd
  representative in (0,2*3^n) of sum_(i=1)^n 3^(i-1)2^(-G_i)
  modulo 3^n, A_0=1. Set s=log_2 3, alpha=1/s, C=3^s/2,
  Z_n=C^n/A_n, W=sum_(n>=0) Z_n, B_n=E[Z_n^alpha],
  lambda=(s-alpha)ln 2, kappa=ln(2C/3),
  F_t=sum_(1<=y<2^t) y^(-alpha) exp(-lambda E_t(y)) and
  g_mu(t)=min_(y>=1) (alpha ln y+mu E_t(y)) over integers.
  (1) For every real b>=0 put w_t=exp(b(ln(kappa t))^2).
  Finiteness of E[W^alpha exp(b(ln ln(10+W))^2)] is equivalent
  both to sum_(n>=1) w_n B_n<infinity and to sum_(t>=1)
  w_t F_t<infinity. It implies that g_lambda(t)-ln w_t-ln t
  +ln ln t tends to positive infinity.
  (2) The supremum of b>=0 giving finite expectation in (1)
  equals all three lower limits of -ln B_t, -ln F_t and
  g_lambda(t), each divided by (ln t)^2 as t tends to infinity,
  allowing positive infinity.
  (3) For fixed M>=1 put R=ceil(M(ln t)^2), q=2^(-alpha)+1/3.
  For some delta_t=(ln s+o_M(1))/ln ln t,
  F_t=O_M((ln t)^13 exp(-g_(lambda-delta_t)(t-3R))+q^R).
  (4) Using the uniform rounded covering bound of L13719(a)
  with coefficient c, the supremum is at least
  c(s-alpha)/ln 2 > 6639/100000.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13719, L14107]
created: 2026-12-23T00:38:52Z
updated: 2026-12-23T01:03:31Z
---

# theory/g2_divergence/L14327_weighted_threshold_for_the_positive_inverse_price

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14327_weighted_threshold_for_the_positive_inverse_price/_proof|_proof]]: Decode one depth at a time and use the last exceedance for
the joint law. Recover an intermediate state from a short
parity word. A minimum before that state bounds how many
starts can merge without losing the initial height coefficient.

***

**The least cost over starts at each duration determines the
threshold. The series test also covers the boundary whenever
the threshold is finite.**

## Statement

Write $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. Let
$E_t(y)$ count even inputs among $y,Ty,\ldots,T^{t-1}y$.
Use the positive inverse price of
[[theory/g2_divergence/L14107_moments_of_inverse_prices/_index|L14107]].
Take independent gaps with $\Pr(d_i=k)=2/3^k$ for integers $k\ge1$,
appending each new gap on the right. Put $G_i=\sum_{j=1}^i d_j$.
Let $A_n$ be the unique odd representative in $(0,2\cdot3^n)$ of
$$
 \sum_{i=1}^n 3^{i-1}2^{-G_i}\pmod{3^n},\qquad A_0=1.
$$
Set
$$
 s=\log_2 3,\quad \alpha=1/s,\quad C=3^s/2,\quad
 Z_n=C^n/A_n,\quad W=\sum_{n\ge0}Z_n,\quad B_n=\mathbb E Z_n^\alpha .
$$
Use natural logarithms except where a base is shown. Write
$\lambda=(s-\alpha)\ln2$, $\kappa=\ln(2C/3)$ and for real $\mu$ set
$$
 F_t=\sum_{1\le y<2^t} y^{-\alpha}e^{-\lambda E_t(y)},\qquad
 g_\mu(t)=\min_{y\ge1}\{\alpha\ln y+\mu E_t(y)\}.
$$
The minimum runs over all positive integers and exists since
$0\le E_t(y)\le t$.

**Series test.** For each real $b\ge0$ put
$\Phi_b(u)=u^\alpha\exp(b(\ln\ln(10+u))^2)$ and
$w_t=\exp(b(\ln(\kappa t))^2)$ for $t\ge1$. Then
$$
 \mathbb E\Phi_b(W)<\infty
 \quad\Longleftrightarrow\quad \sum_{n\ge1}w_n B_n<\infty
 \quad\Longleftrightarrow\quad \sum_{t\ge1}w_t F_t<\infty .       \tag{1}
$$
Finiteness implies
$g_\lambda(t)-\ln w_t-\ln t+\ln\ln t\to+\infty$.

**Threshold.** With $b_*=\sup\{b\ge0\mid\mathbb E\Phi_b(W)<\infty\}$,
allowing $+\infty$, one has
$$
 b_*=\liminf_{n\to\infty}\frac{-\ln B_n}{(\ln n)^2}
     =\liminf_{t\to\infty}\frac{-\ln F_t}{(\ln t)^2}
     =\liminf_{t\to\infty}\frac{g_\lambda(t)}{(\ln t)^2}.        \tag{2}
$$
For fixed $M\ge1$ set $R=\lceil M(\ln t)^2\rceil$ and
$q=2^{-\alpha}+1/3<1$. For some
$\delta_t=(\ln s+o_M(1))/\ln\ln t$ one has
$$
 F_t\ll_M(\ln t)^{13}e^{-g_{\lambda-\delta_t}(t-3R)}+q^R.       \tag{3}
$$
With the uniform rounded covering coefficient $c$ of L13719(a),
$$
                 b_*\ge c(s-\alpha)/\ln2>6639/100000 .          \tag{4}
$$

## What it says

In (1) the depth $n$ counts complete odd returns. The duration $t$
counts shortcut steps, allowing initial halvings and an unfinished
last gap. Keeping $\kappa$ matters since
$w_t/e^{b(\ln t)^2}=e^{b(\ln\kappa)^2}t^{2b\ln\kappa}$.

Even when many paths merge, (3) preserves the full coefficient
$\alpha$ of $\ln y$. The loss in the coefficient of the even count
tends to zero. This suffices for (2).

## What it does not give

The integer minimizing the cost may depend on $t$. If $b_*$ is finite,
(2) alone does not decide finiteness at $b_*$. The test gives no
higher power by direct comparison, since $\Phi_b(u)=o(u^{\alpha+\epsilon})$
for every fixed $b$ and every $\epsilon>0$.

## What was on file and what is new

L14107 gives summability at $b=0$ and tests whether any higher
power has finite expectation.
[[theory/models_computation/tao_power_rate/L13846_harmonic_law_of_ternary_representatives/_index|L13846]]
uses the same representative with gap mass $2^{-k}$ and reciprocal
real error. Here the series test uses the joint law across depths
at gap mass $2/3^k$.

[[theory/g2_divergence/L13536_few_even_steps_counts_and_fibers/_index|L13536(b,c)]]
counts starts with few even steps and allows exponential multiplicity
in the even count at a common endpoint.
[[theory/g2_divergence/L13721_shmerkin_four_thirds_transition_fourier_equivalence_and_cubic_log_squares/_index|L13721(c)]]
uses the summable source weights $(y+1)^{-3/2}$ to test a linear
even-step bound. Here the weight $y^{-\alpha}$ alone has divergent
sum. Comparing each group of merging paths at a minimum along one
of them gives the squared logarithm threshold.

**The search behind “new”.** A search on 2026-12-23 covered the
claim ledger, research and theory pages and library cards for
“inverse price”, “weighted positive moment”, “few even steps”,
$C^n/A_n$, $2/3^g$ and $\ln\ln(10+W)$. The comparison concerns
the corpus only. No literature search was made.

## Standing

Proved at tier 0, recorded by Plasma AI. The statement and proof
come from working notes on weighted inverse prices and merging
starts. Two Astra readers independent of the original writer and
the card author checked the argument, one by reconstruction and
one by looking for counterexamples. The card author derived the
series test, the multiplicity bound, the threshold and the transfer
in (4). These readings confer no independent verification tier.

**Dependency roles.**
[[theory/g2_divergence/L14107_moments_of_inverse_prices/_index|L14107]]
supplies summability of $B_n$ at the unweighted endpoint.
[[theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/_index|L13719(a)]]
supplies only the rounded covering bound for (4). Both inputs are
tier 0. The covering coefficient is taken as stated. Its numerical
certificate was not rerun. The proof repeats the elementary
reciprocal sum argument from L14075. All other claims cited
serve for comparison only.

## How to verify

In the [[theory/g2_divergence/L14327_weighted_threshold_for_the_positive_inverse_price/_proof|proof]],
check the extra odd input in the change of duration and the
conditional probability after a change of representative. For (3)
fix the total even count before counting intermediate states.
Check the group bound at a largest summand, allowing the minimum
date to vary within the group. In (4) check the extra diameter
before applying the uniform estimate.

## Roadmap

To decide the boundary case from the minimum alone would require
finer control of the contributions of other starts. The
[[research/g2_divergence/growth_ceiling_l984/counting_methods|counts beyond the starting bit length]]
describe the related difficulty for the linear even-step bound.
