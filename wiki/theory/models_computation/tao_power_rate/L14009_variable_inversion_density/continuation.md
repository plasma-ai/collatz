---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/continuation
title: "From the starting table to the continuation tests"
desc: |
  A table of starting deficits and the eighteen-class transfer give
  165 continuation bounds on the same receiver family.
tags: []
sources: []
created: 2026-12-22T16:10:05Z
updated: 2026-12-22T20:57:32Z
---

# From the starting table to the continuation tests

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

## Receiver and starting hypotheses

Use [the eighteen-class recurrence](eighteen.md) with its support,
expansion, correction and capacity hypotheses. Use a common family
of accepted unit classes at $q_0=2230,2260,2280,2300,2340,2400$ trits.
Each class stands for **all** its extensions. The score threshold
is $4.352$ on the [revised calendar](early.md). Write $F$ for the
union lifted to 2400 trits. For $(l,C)$ let $X(l,C)$ bound from
below minus the binary log of the failure fraction on each unit
digit. Success means that one legal inverse word of length $C$
with $l-q_0$ marks works on every lift to reach an accepted class
at some $q_0$.

Assume $X(l,C)\ge e/65536$ for the 20848 triples $(l,C,e)$ in
the [starting table](evidence/assets/starts.txt). The following
description gives the origin of this input. The [replay](evidence/_index.md)
propagates the table and verifies all 165 entries used by the
[adaptive proof](adaptive.md). It does not derive the starting
table from the forecast.

Use the [native preparation](native.md) with the address and
left endpoint replaced together by
$$
 r=10830434162935295963\bmod3^{41},\qquad
 a_*=\frac{90224075338043912439}{2^{67}},\qquad
 (a_*,a_*+2^{-67}].
$$
The spacing argument uses the width of the strip. Translation
changes the head phase and preserves the suffix frequencies. The
high coordinate is still $\lfloor t/3^{41}\rfloor\bmod3^{2359}$.
The upper displacement bound uses $a_*<59/64$. On the late
calendar use upper endpoint $a_*+2^{-67}+2^{-77}-2^{-78-j}$
at date $j$. Its successive increments are $2^{-79-j}$.

## A weighted Parseval bound

Use the seven preparations below and the [projection notation](coarse.md).
In particular $m$ now denotes **coarse receiver precision**,
$H$ is the preparation cut and $A_h$ retains the offset restrictions
through position $h$. Let $Y_h=\theta L(A_h)$ before the forecast
operator $\mathcal D$. Write $P_j$ for conditional expectation on
the first $j$ trits of the native cylinder and $D_j=P_j-P_{j-1}$.


For each conductor $m<j\le600$ distribute it over cuts indexed by
$u=\min(600,j+s)$, with $0\le s\le17$. Use weights
$$
 w_s=(.89)^s/\sum_{a=0}^{17}(.89)^a,
 \qquad \alpha_{u,j}=\sum_{s:\,\min(600,j+s)=u}w_s .
$$
Take
$$
 h_u=\max(H,70+\lceil1.585u\rceil),\qquad
 Z_j=\sum_{u=j}^{600}\alpha_{u,j}D_jY_{h_u}.
$$
The $Z_j$ are orthogonal and have zero conditional mean at precision
$m$. Jensen's inequality gives
$$
 \sum_{j=m+1}^{600}\|Z_j\|_2^2
 \le \sum_{u=m+1}^{600}\sum_{j=m+1}^u
                \alpha_{u,j}\|D_jY_{h_u}\|_2^2 .                 \tag{1}
$$
The gain is that each histogram at a fixed cut only pays its
centered variance once for all these terms.

At cut $u$ set $h=h_u$ and form the head histogram $R_i$ at precision
$u$ on count $i$, with mean $\mu_i$. Use the enlarged cap
$$
 \gamma_u=\max\left(.751,
 K(2^{-67}+2^{-79}+3^u2^{-h})\right),\qquad K=3\cdot 2^{65}.
$$
The strip spacing proof applies at this cut as it counts the
number of integers in an interval on a given progression.
The initial strip at $H$ gives $\mu_i\le .751 B_i\le\gamma_u B_i$.
For the bound below take $M$ to be an upper bound on
$\sum_i p_i\mu_i$ in the normalization of the head histograms.
Here $p_i=p(h,i)$ and $B_i$ uses $h-H$ independent bits,
as in the [head calculation](coarse.md). The new trit
precision only affects the histogram cap.

Let $z_{u,i,j}$ be the suffix amplitude bound for conductor $j$
from the [Fourier prices](coarse.md),
capped by $p_i$. Use the same first arc row throughout the range
$j\le600$. In its formula the reduced conductor is $j-i$, so below
20 one simply uses $p_i$. Define
$$
 z_{u,i}=\max_{m<j\le u}\sqrt{\alpha_{u,j}}\,z_{u,i,j}.
$$
Taking the triangle inequality over counts in the direct sum of
the weighted detail spaces gives
$$
 \begin{aligned}
 \left(\sum_{j=m+1}^u\alpha_{u,j}\|D_jY_h\|_2^2\right)^{1/2}
 &\le\sum_i z_{u,i}
                \left(\sum_{j=m+1}^u\|D_j R_i\|_2^2\right)^{1/2}\\
 &\le\sum_i z_{u,i}\sqrt{\mu_i(\gamma_u-\mu_i)} .
 \end{aligned}
$$
The first inequality uses the Fourier multiplication for the
head and suffix at exactly the indicated conductors. The second
uses Parseval and the histogram cap. For any $\lambda\ge0$ an
upper bound for the last sum is
$$
 \lambda M+\sum_i\max_{0\le x\le .751 B_i}
 \left(z_{u,i}\sqrt{x(\gamma_u-x)}-\lambda p_i x\right).
$$
Indeed subtract $\lambda p_i\mu_i$ in each summand and add back
at most $\lambda M$. Multiply the result by
$.88521066643466$ for $\mathcal D$. Keep the old bands above 600
unchanged.

### Remainder

To compare with $Y_{4223}$, telescope over the nested families in
order of the cuts. For the cuts through 600 the coefficient of
a successive loss $Y_{h_u}-Y_{h_{u+1}}$ in detail $j$ is
$\sum_{v\le u}\alpha_{v,j}$. Here the next cut after 600 is the
first ordinary band cut. This coefficient is nonincreasing in
$j$ because $\min(600,j+s)$ increases with $j$ for every $s$.
It vanishes for details beyond that cut's upper trit endpoint.
At the later ordinary cuts the coefficients are just indicators
of initial intervals. The same description covers the last
difference to $Y_{4223}$.

Thus the operator on each loss is a convex combination of
$P_b-P_m$, allowing $b=m$. Its $L^1$ norm is at most two.
Nonnegativity of all the losses lets us sum their norms by
telescoping. Repeated cut positions give zero losses.
The previous bound $\eta=3\cdot10^{-9}$ on the total remainder
still applies after $\mathcal D$ and the change to the test
family. Projection to any of the test precisions is contractive.

The calculation of the input table uses the same upward-rounded
amplitudes and the same $2^{96}$ units. It rounds the square roots
of the weights up before forming the maxima and rounds the products
up as well. It uses the exact fraction $\gamma_u$ in the dual.
The reported preparation data are below. The table does not
specify each preparation cut $H$, its mark range or the
normalization needed to bound $M$ and fix $\theta$. These numbers
describe the calculation behind the assumed starting table.
The deduction from that table does not use the seven rows as
verified estimates.

| Coarse trits | Prepared mass | Detail norm |
|---:|---:|---:|
|410|9.966|.089565|
|456|10.567|.074666|
|500|10.384|.058316|
|525|10.458|.051264|
|550|10.455|.045427|
|576|10.512|.041891|
|600|10.642|.039603|

## Keeping the cap inside the quantile estimate

Use the [coarse transfer setup](quantiles.md). Let $f$ be
the probability of missing the test conditional on the coarse class,
$M(y)$ its coarse score, $b$ its conditional detail second moment
and $r$ its conditional mean absolute remainder. Let $s$ be the test
threshold, $c=A_0-s>0$ with $A_0$ the coarse cap, and choose
$L>0$. Put $U=3000000$. For $f\ge1/U$, the centered indicator
bound gives
$$
 a=(M(y)-s-Ur)_+\le\sqrt{b(1/f-1)},\qquad a\le c.
$$
Consequently $M(y)-s\le Lb+Ur+c g(f)$ where
$$
 c g(f)=\max_{0\le x\le c}\left(x-\frac{Lx^2}{1/f-1}\right)
$$
for $1/U\le f<1$. Use $g(1)=0$, and $g(f)=1$ below $1/U$ by
the cap alone. This is decreasing. Its expectation is at least
$$
 \rho_L=\frac{m_0-s-L\sigma^2-U\eta}{c},
$$
where $m_0$ is the lower bound on the mean score.

Put $H=4Lc$ and $v=g(f)$. Without the truncation below $1/U$,
inverting the quadratic maximum gives $f=(1+Hv)^{-1}$ on
$0\le v\le1/2$. For $v\ge1/2$ it gives
$f=(1-v)/(Lc+1-v)$, a concave function. The latter lies under
its tangent at $1/2$, which is also the tangent to the first
branch there. Therefore $f\le T(g(f))$ with the decreasing convex
majorant
$$
 T(v)=\max\left(1/U,
 \begin{cases}
 (1+Hv)^{-1},& 0\le v\le1/2,\\
 (1+H(1-v))/(1+H/2)^2,&1/2\le v\le1 .
 \end{cases}\right)
$$
Use this function in [the nested quantile argument](quantiles.md).
The same vertex maximization is valid because it uses only
monotonicity, convexity and the lower mean bound for $g(f)$.
The table calculation evaluates the rational expression with a
common denominator for $H$ and $10000H\rho_L$, rounding each output
up on the $2^{52}$ grid.


Combine the available bounds by maxima at identical cells.
Omit any row already supplied by the 31-step padding with
zero through twelve extra marks.

## A second bound on the first window

In the [18-class recurrence](eighteen.md) write the
input before the initial five doublings as $i+3Z$ on its digit.
The [seven-mark comparison](interval.md) gives
$$
 P_{26}(2^5 Z)\le 3(\delta-X(l-7,C-31))+.000060 .
$$
Indeed the chosen law is supported on failures, so every allowed
31-step prefix must lead to failures on the remaining group.
This bounds the deficit drop in the comparison by the difference
on the right. The discarded term $\delta_7$ is nonnegative.
In [the transfer](evidence/util/whole.cpp) this adds an alternative first-window
bound, rounding $.000060$ up to $4/65536$. Both choices hold for
all trial deficits, so selection using any one trial value is valid.
