---
name: theory/g2_divergence/L14037_powers_of_endpoint_losses
desc: |
  Fractional powers of the loss at unrestricted shortcut
  endpoints detect escape. Powers above one outside the
  ordinary cycle detect extra cycles. Two conditions
  give the exact boundary at half power.
tags: []
sources: []
id: L14037
statement: |
  On positive shortcut T, J_n counts odd departures.
  For T^n x=y sum (1-x 3^J_n(x)/(2^n y))/x over all
  positive x to get Delta_n(y). Use L14040 at f(u)=1-u,
  with escape coefficients b_E, c=ln(4/3)/2 and p_C
  the density of a cycle basin of least period |C|.
  For 1/2<p<1, sum_y Delta_n(y)^p/n tends to sum_E b_E^p.
  For 0<p<=1/2 the sum diverges at every n>=1.
  For s>1, sum_{y>2} Delta_n(y)^s/n^s tends to
  sum_{extra C} (c p_C)^s |C|^(1-s).
  L=sum_E sqrt(b_E) is finite. For p_n>1/2 tending
  to 1/2, sum_y Delta_n(y)^p_n/n tends to L iff
  n(2p_n-1) tends to infinity. For positive integers
  M_n with M_n/n tending to infinity, the sum of the
  M_n largest sqrt(Delta_n(y)) divided by n tends to L
  iff log M_n=o(n). All coefficient sums on the right are finite.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13814, L14006, L14021, L14040]
created: 2026-12-17T06:38:18Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14037_powers_of_endpoint_losses

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14037_powers_of_endpoint_losses/_proof|_proof]]: Use the first tilted minimum and the minimum on
each suffix before summing powers. Count short
durations on each octave and append one odd step
to obtain a uniform lower bound.

***

**The fractional power detects escape. The square outside the
ordinary cycle detects additional cycles. Both limits allow
infinitely many components and unbounded cycle lengths.**

## Statement

On positive integers use $T(2v)=v$ and $T(2v+1)=3v+2$.
Let $J_n(x)$ count odd departures at dates $0\le i<n$. Put
$$
 D_n(x)=\frac{x3^{J_n(x)}}{2^nT^nx},\qquad
 D_\infty(x)=\lim_n D_n(x),\qquad
 \Delta_n(y)=\sum_{T^nx=y}\frac{1-D_n(x)}x .
$$
Each odd departure at $v$ multiplies $D$ by $3v/(3v+1)$.
Halvings preserve it. Thus the limit exists and the loss is
nonnegative. Count every positive start, including those that
visited $y$ earlier.

Two starts belong to one component if their paths intersect,
allowing different dates. A component without a cycle is escaping,
since each path visits distinct positive integers. Write $p_C$
for the natural density of the entire basin of a cycle $C$,
$|C|$ for its least shortcut period and $c=\ln(4/3)/2$.

Use the coefficients of
[[theory/g2_divergence/L14040_marked_endpoint_maxima/_index|L14040]]
at $f(u)=1-u$. Explicitly, set $\sigma=1/128$ and
$$
 \mathcal D=\{z\ge1:2^{\sigma i}T^iz\ge z\text{ for all }i\ge0\}.
$$
An arrival $T^kx=z$ is strict if
$T^ix>2^{\sigma(k-i)}z$ for every $0\le i<k$. Give mass $1/x$
at $D_k(x)$ to each such arrival, including the empty path at
$k=0$. Write $\mu_{z,k}$ for this measure and $\mu_z$ for its
weak limit. For an escaping component $E$ put
$$
 b_E=\sum_{z\in E\cap\mathcal D}
       \int_{[0,1]}(1-uD_\infty(z))\,d\mu_z(u).
$$

For every fixed $1/2<p<1$,
$$
 \lim_{n\to\infty}\frac1n\sum_{y\ge1}\Delta_n(y)^p
             =\sum_{E\ {\rm escaping}} b_E^p<\infty.          \tag{1}
$$
For $0<p\le1/2$ the unrestricted sum diverges at every $n\ge1$.
For the square, counting each additional cycle once,
$$
 \lim_{n\to\infty}\frac1{n^2}\sum_{y>2}\Delta_n(y)^2
             =\sum_{C\ne\{1,2\}}\frac{(cp_C)^2}{|C|}<\infty. \tag{2}
$$
Empty sums are zero. The first limit vanishes exactly when every
orbit is eventually periodic. The second vanishes exactly when
there is no additional cycle.

## The boundary of the loss moments

For the lower bound also use
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]].
Let $a_n^*(k)$ be the decreasing rearrangement of
$\sqrt{\Delta_n(y)}$ on all positive endpoints, counting multiplicity.
It exists by summability of $\Delta_n$. Then
$L=\sum_E\sqrt{b_E}$ over escaping components is finite.

* If $p_n>1/2$ and $p_n\to1/2$, then
  $n^{-1}\sum_y\Delta_n(y)^{p_n}\to L$ if and only if
  $n(2p_n-1)\to\infty$.
* If $M_n$ are positive integers with $M_n/n\to\infty$, then
  $n^{-1}\sum_{k\le M_n}a_n^*(k)\to L$ if and only if
  $\log M_n=o(n)$.
* For each fixed $s>1$,
  $n^{-s}\sum_{y>2}\Delta_n(y)^s\to
  \sum_{C\ne\{1,2\}}(c p_C)^s |C|^{1-s}$.

## Roadmap

These are limits for a given map. The statements allow $L=0$.
