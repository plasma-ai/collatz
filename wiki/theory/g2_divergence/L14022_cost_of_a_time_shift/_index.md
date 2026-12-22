---
name: theory/g2_divergence/L14022_cost_of_a_time_shift
desc: |
  Compare two starting intervals with a growing ratio.
  A time shift aligns the labels. Its gain detects each
  unfinished small input and has an exact limit.
tags: []
sources: []
id: L14022
statement: |
  Use positive shortcut T and binary logs. Let J_t count odd
  departures before t, n=5b, j=ceil(n/64), X=2^b and
  Y=(4/3)^j X for positive integers b. Take P,Q the laws
  of (T^n,J_n) on uniform integers in (X,2X], (Y,2Y].
  Use (T^(n+2j),J_(n+2j)-j) on the latter for Q'. Let
  R_b=TV(P,Q)-TV(P,Q'), with TV half the absolute sum.
  For large b, every x<=sqrt X with T^n x>2 forces
  R_b>=c/x for an absolute c>0. For positive integers z
  prime to three satisfying T^i z>=2^(-i/128) z for every
  i>=0 let H(U,t) sum 1/z on z<=U with T^t z>2.
  H(sqrt X,n)<<R_b<=Pr_Q(site>2)
  <<H(X^(1/32768),floor(b/100))+X^(-2^(-41)).
  Power decay in b is equivalent to a polynomial worst
  case first hitting time. Decay O(2^(-c b^a)) for some
  c>0 is equivalent to hitting in O((1+log x)^(1/a))
  steps for fixed 0<a<=1.
  TV(P,Q') tends to D, the TV distance of centered normals
  of variances 1 and 1+5 log(4/3)/64, also conditionally
  on any fixed meeting component. R_b tends to (1-D) times
  the density of inputs missing one. Vanishing lower limit
  is equivalent to convergence of every start.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13814, L13897, L13904, L14003, L14006]
created: 2026-12-16T19:28:46Z
updated: 2026-12-16T19:28:46Z
---

# theory/g2_divergence/L14022_cost_of_a_time_shift

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14022_cost_of_a_time_shift/_proof|_proof]]: Align the strict arrivals to one site. For the limit,
recover the initial count fluctuation from the final label.

[[theory/g2_divergence/L14022_cost_of_a_time_shift/evidence/_index|evidence/]]: Check the small inputs, the bounds on the constants,
the lift and the overlap accounting.

***

**The shifted comparison has a small cost even on the
component of one. Subtracting that cost leaves a signal
from every other component.**

## Statement

On positive integers use $T(2v)=v$, $T(2v+1)=3v+2$.
Write $J_t(x)$ for the number of odd sites before step $t$,
starting at time zero. Use $\log=\log_2$. Put
$$
 \theta=\log 3,\quad L=2-\theta,\quad \gamma=L/2,\quad
 n=5b,\quad j=\lceil n/64\rceil,\quad X=2^b,\quad Y=(4/3)^jX
$$
for integers $b\ge1$. Draw $x,y$ uniformly on the integers
in $(X,2X]$, $(Y,2Y]$ respectively. Write
$$
 P=\mathcal L(T^n x,J_n(x)),\quad Q=\mathcal L(T^n y,J_n(y)),
 \quad Q'=\mathcal L(T^{n+2j} y,J_{n+2j}(y)-j).
$$
Take $d$ to be total variation, half the sum of absolute
mass differences, and put $R_b=d(P,Q)-d(P,Q')$.

### Finite bounds

For all sufficiently large $b$, uniformly in positive $u$,
$$
      u\le\sqrt X,\quad T^n u>2\quad\Longrightarrow\quad
                           R_b\gg 1/u.                         \tag{1}
$$
Let $\mathcal H$ consist of positive $z$ with
$2^{i/128}T^i z\ge z$ for every $i\ge0$. Put
$$
 H(U,t)=\sum_{\substack{z\in\mathcal H,\ z\le U,\ 3\nmid z\\
                          T^t z>2}}\frac1z .
$$
Then for large $b$,
$$
 H(\sqrt X,n)\ll R_b\le \Pr(T^ny>2)
       \ll H(X^{1/32768},\lfloor b/100\rfloor)+X^{-2^{-41}}.  \tag{2}
$$
For some absolute $c>0$, $\sup_{s\ge500b}R_s\ll R_b+2^{-cb}$
over integer dates $s$. No contraction factor is asserted.

Write $\tau(x)$ for first entry into $\{1,2\}$, infinity
if absent. The following statements concern uniform bounds
on all positive inputs.
For each fixed $0<a\le1$,
$$
 \exists c>0:\ R_b\ll2^{-c b^a}
     \quad\Longleftrightarrow\quad
                   \tau(x)\ll(1+\log x)^{1/a}.                 \tag{3}
$$
Decay $R_b\ll b^{-c}$ for some $c>0$ is equivalent to
$\tau(x)\ll x^C$ for some $C>0$. Decay faster than every
inverse power of $b$ is equivalent to
$\tau(x)\ll_\epsilon x^\epsilon$ for every $\epsilon>0$.

### The cost of the shift

Let $\delta$ be the natural density missing one. With $\Phi$
the standard normal distribution function, set
$$
 V=1+5L/64,\quad a_*=\sqrt{V\ln V/(V-1)},\qquad
 D=d(\mathcal N(0,1),\mathcal N(0,V))
    =2(\Phi(a_*)-\Phi(a_*/\sqrt V)).
$$
Here $V$ is the variance and $0<D<1/100$. Then
$$
 \lim_b d(P,Q')=D,\quad \lim_b d(P,Q)=D+(1-D)\delta,
 \qquad \lim_b R_b=(1-D)\delta.                               \tag{4}
$$
The first limit holds also when conditioning both laws on
any fixed meeting component. Two starts are in the same
component when their paths meet, allowing unequal times.
Also $\Pr(T^ny>2)\to\delta$. Thus every start hits one
if and only if $\liminf_b R_b=0$, or equivalently if and
only if
$$
        \liminf_b\big(R_b-0.99\Pr(T^ny>2)\big)\le0.
$$

## Scope and standing

Author-recorded at tier 0. The input ratio grows with $b$.
The finite lower bound includes temporary delays. The limit
does not distinguish escape from entry to another cycle.
Neither decay nor the last inequality is proved.

**Dependency roles.**
The shifted label and the prefix argument come from
[[theory/models_computation/tao_power_rate/L13904_matching_two_intervals/_proof|L13904]].
For the limit we use the odd residue comparison in
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
and the component masses from
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]].
For (1) and (2) we use strict arrival counts and positivity from
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814]],
the duration comparison in
[[theory/g2_divergence/L14003_odd_and_shortcut_counts/_proof|L14003, Section 1]]
and its extension to periodic sites in
[[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006, Section 1]].

## How to verify

Check the disjointness at the tilted minimum, the duration
left after the lift and the comparison on each component.
Run the [[theory/g2_divergence/L14022_cost_of_a_time_shift/evidence/_index|finite checks]].

## Roadmap

- [ ] Bound the gain relative to the unfinished fraction at the same date.
