---
name: theory/g2_divergence/L14040_marked_endpoint_maxima
desc: |
  A maximum of reciprocal input sums on one interval of
  ratio three separates the contributions of escaping
  components and cycles. The unrestricted sum has the
  same separation with two dates or one lower cutoff.
  The values of the component densities remain open.
tags: []
sources: []
id: L14040
statement: |
  On positive shortcut T let J_n count odd departures,
  D_n(x)=x 3^J_n(x)/(2^n T^n x), D_infty its limit,
  L=ln 3, c=ln(4/3)/2. Use continuous f on [0,1] with
  0<=f<=1=f(0). For T^n x=y sum f(D_n(x))/x to get
  W_n(y). Write W_n(y;I) with x restricted to I. For
  an escaping component E put b_E equal to the sum over
  its tilted heads z of the integral of f(u D_infty(z))
  against the marked strict arrival measure of L14021.
  Set b=sup_E b_E. For cycles C other than {1,2} set
  R=sup_C c p_C max(C)/length(C) with p_C the basin
  density. Empty suprema and maxima are zero. Fix s>=0,
  X=exp(cn+s sqrt(n)), I=(X/3,X]. The maximum over
  3<=y<=3 sqrt(n)/2 of min(y,sqrt(n)) W_n(y;I)
  tends to max((L/c) PhiBar(2s/L) R, sqrt(2/pi)
  exp(-2s^2/L^2) b), with PhiBar the standard normal
  upper tail. For any integers a_n tending to infinity
  the maximum over 3<=y<=2n of min(1,y/n) times
  min(W_n(y),W_(n+a_n)(y)) tends to max(R,b).
  So does the same maximum with just W_n(y;(h_n,infty))
  if h_n tends to infinity and ln h_n=o(n). Choose
  one ray v_(E,j) from date j=0 per escaping E and
  put B_n=sup_E b_E max({v_(E,j): j<=n, v_(E,j)<=n})/n.
  The liminf of max_(3<=y<=n) y W_n(y)/n equals
  max(R,liminf B_n). For f=1 or f(u)=1-u each limit
  is zero iff every start reaches one. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L14006, L14021]
created: 2026-12-17T02:43:48Z
updated: 2026-12-17T02:43:48Z
---

# theory/g2_divergence/L14040_marked_endpoint_maxima

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14040_marked_endpoint_maxima/_proof|_proof]]: Split at the first tilted minimum. A finite list of paths
suffices at large nonperiodic sites. A binomial comparison
with a summable error also controls repeated visits to
a cycle whose period varies.

***

**The largest weighted mass arriving at a site above two
on a fixed date detects both ways of missing one. The inputs
can be restricted to one interval of ratio three.**

## Statement

Use the shortcut $T(2x)=x,\ T(2x+1)=3x+2$ on positive integers.
Write $J_n(x)$ for the number of odd departures through $n$
steps, $L=\ln3$ and $c=\ln(4/3)/2$. Put
$$
 D_n(x)=\frac{x3^{J_n(x)}}{2^nT^n x},\qquad
 D_\infty(x)=\lim_nD_n(x).
$$
Each odd departure at $v$ multiplies the product by
$3v/(3v+1)$, and each even departure preserves it.
Take continuous $f:[0,1]\to[0,1]$ with $f(0)=1$ and write
$$
 W_n(y;I)=\sum_{\substack{T^nx=y\\x\in I}}\frac{f(D_n(x))}x ,
 \qquad W_n(y)=W_n(y;(0,\infty)).
$$
All sums use positive integer starts. Components group
paths that eventually meet, allowing unequal dates.
Write $p_E$ for the density of a component and $p_C$ for
the density of the basin of a cycle $C$.

Let $D$ consist of sites $z$ with $2^{i/128}T^iz\ge z$
for every $i\ge0$. At duration $k$, give mass $1/x$ at
$D_k(x)$ to starts with $T^kx=z$ and
$T^ix>2^{(k-i)/128}z$ for all $0\le i<k$. Denote this
measure by $\mu_{z,k}$ and its weak limit by $\mu_z$.
For escaping components $E$ set
$$
 b_E=\sum_{z\in E\cap D}\int f(uD_\infty(z))\,d\mu_z(u),
 \qquad b=\sup_E b_E,\qquad
 R=\sup_{C\ne\{1,2\}}c p_C\frac{\max C}{|C|}.
$$
Use zero for empty maxima and suprema. Allow $R=\infty$.

1. For fixed $s\ge0$ let $X=\exp(cn+s\sqrt n)$.
   Write $\overline\Phi$ for the standard normal upper tail.
   Then
   $$
   \begin{aligned}
    &\lim_n\max_{3\le y\le3\sqrt n/2}\min(y,\sqrt n) W_n(y;(X/3,X])\\
    &\quad=\max\left\{\frac Lc\overline\Phi(2s/L)R,\
                        \sqrt{2/\pi}\,e^{-2s^2/L^2}b\right\}.
   \end{aligned}
   $$
2. For any positive integers $a_n\to\infty$,
   $$
    \lim_n\max_{3\le y\le2n}\min(1,y/n)
          \min\{W_n(y),W_{n+a_n}(y)\}=\max\{R,b\}.
   $$
   The limit is the same on replacing the inner minimum by
   $W_n(y;(h_n,\infty))$ for $h_n\to\infty$, $\ln h_n=o(n)$.
3. Choose any forward ray $(v_{E,j})_{j\ge0}$ in each
   escaping component. Set
   $B_n=\sup_E (b_E/n)\max\{v_{E,j}:0\le j\le n,\ v_{E,j}\le n\}$.
   Then
   $$
      \liminf_n\max_{3\le y\le n}(y/n)W_n(y)
                         =\max\{R,\liminf_n B_n\}.
   $$

For either $f=1$ or $f(u)=1-u$ each displayed limit or
lower limit vanishes exactly when all starts reach one.

## What it says

In the first case $b_E=cp_E$. In the second the sum
counts the loss in replacing an input reciprocal by the
linear multiplier divided by the endpoint. Every escaping
component has a strictly positive loss. On a cycle the
product tends to zero, so the cycle coefficient is unchanged.
No bound on the number of cycles is needed.

## What it does not give

The formulas do not bound the displayed maxima by a quantity
tending to zero. The first formula uses a whole interval of
logarithmic length $\ln3$. A shorter interval can select
different parts of the mark distribution.

## Related results

[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|The first-visit law in L13817]] considers first visits
to sparse targets. Here every visit is counted, even on
cycles, and the product is retained. [[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|The harmonic endpoint
law in L13901]] averages along component paths in
total variation. The maxima here depend on the individual
weights at growing sites.

## Standing

Tier 0. [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]] gives the tilted minimum law and
component densities. [[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006, Sections 1–3]] supplies
the summable strict arrival errors, the bound on origins
and the count in an octave. [[theory/g2_divergence/L14021_first_crossing_curve/_proof|L14021, Section 2]]
supplies the strict arrival measures with the product mark.

## How to verify

Check the truncation over heads before taking a maximum.
At a growing cycle sum over a progression including all
repeated visits. For the interval formula check the integer
selected by each mark and the summable error when moving
the Gaussian center.

## Roadmap

A uniform upper bound on any one of the four maxima along
a subsequence would suffice if the bound tends to zero.
In the interval formula the endpoints of interest have
size at most a constant times the square root of the date.
