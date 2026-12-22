---
name: theory/g2_divergence/L14021_first_crossing_curve
desc: |
  The first crossings of a product give a test at one date
  for both kinds of failure. A moving input cutoff produces
  a normal transition near one.
tags: []
sources: []
id: L14021
statement: |
  Use positive shortcut T. Write J_n for the odd count,
  D_n(x)=x 3^J_n/(2^n T^n x), W_n(t) for the sum of 1/x
  on 1<=x<=2^n with D_(n+1)<t<=D_n and B_n for its odd
  starts. Take b=floor(n/6). Let Q_n be the largest positive
  part of B_n(t)-B_n(t+2^(-n-b)) over adjacent grid points
  of that spacing in [2^(-b),1), zero for an empty grid.
  If all starts hit one then Q_n tends to zero. A fixed
  odd miss x forces Q_n>=1/x-O(2^(-epsilon n)) at all late
  odd departures and lower mean >=log_(10/3)(2)/x. Power
  decay of the mean is equivalent to a polynomial bound on
  first hitting times. These tests are elementary.
  Put c=ln(4/3)/2. At each fixed 0<t<1, W_n tends to
  c times the density entering cycles plus eta([0,t)),
  with eta atomless on a compact null set in [20/29,1],
  of mass c times escape density. Local uniformity holds
  iff there is no escape. When log_3(t/(1-t)) equals
  n/2+z sqrt(n)/2+o(sqrt(n)), the limit is c times the
  standard normal upper tail at z. On 0<t<20/29 keeping
  just T^n x>2 gives locally uniform limit c times the
  density entering extra cycles. For L14020 the sum of
  a_N(y)/y on one period starting at one has a limit.
  Subtracting a_N(y)/y from A_N(y) before summation on
  1<y<=V yields a limit uniformly over V. Any fixed miss m
  forces a limiting lower bound of order at least 1/m^2
  for every V>=2m. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13814, L13826, L13889, L14003, L14006, L14020]
created: 2026-12-16T18:17:26Z
updated: 2026-12-16T18:22:20Z
---

# theory/g2_divergence/L14021_first_crossing_curve

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14021_first_crossing_curve/_proof|_proof]]: Resolve single changes by their denominators. For the full
curve, keep the correction on each strict arrival.

[[theory/g2_divergence/L14021_first_crossing_curve/evidence/_index|evidence/]]: Check the signed grid changes, the input cutoff and the
strict predecessor loss by exact arithmetic.

***

**An odd departure changes the product. A halving leaves
it fixed. On a sufficiently fine grid the two ends of a
crossing have different arithmetic signs.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers and
count odd departures before date $n$ by $J_n(x)$. Put
$$
 D_n(x)=\frac{x3^{J_n(x)}}{2^n T^n x},\qquad H(x)=\lim_n D_n(x).
$$
Starting at $D_0=1$, the product is multiplied at an odd
departure from $u$ by $3u/(3u+1)$. For $0<t<1$ write
$$
 W_n(t)=\sum_{1\le x\le 2^n}\frac1x{\bf1}_{D_{n+1}(x)<t\le D_n(x)}
$$
and $B_n(t)$ for the same sum restricted to odd starts.
Each path contributes to any one threshold at most once.

### An elementary test

For $b=\lfloor n/6\rfloor$ and $d=2^{-n-b}$ take
$$
 Q_n=\max_t (B_n(t)-B_n(t+d))_+
$$
over consecutive points $t,t+d$ of $d\mathbb Z$ in
$[2^{-b},1)$. Take zero for any empty maximum. Let
$\overline Q_N=N^{-1}\sum_{n=1}^N Q_n$.

If all starts reach one then $Q_n\to0$. For any fixed positive
odd $x$ missing one, there is an absolute $\epsilon>0$ with
$$
 Q_n\ge 1/x-O(2^{-\epsilon n})\quad
    \text{at all sufficiently late dates with }T^n x\text{ odd},
 \qquad
 \liminf_N\overline Q_N\ge p/x,\qquad p=\log_{10/3}2.
$$
Thus zero lower limit of the means is equivalent to full
convergence. A bound $\overline Q_N=O(N^{-\eta})$ for some
$\eta>0$ is equivalent to an upper bound $C x^a$ on the
time to reach one for some $C,a>0$ and all $x$.

Separate the cells according as their left point lies below
$(2n+1)^{-1/5}$ or at least that high. The low maximum tends
to zero if there are no extra cycles and has positive lower
limit otherwise. The high maximum tends to zero if there is
no escape. For every odd escaping $x$ the high maximum has
lower mean at least $(\log_3 2)/x$.

### Pointwise and moving thresholds

Write $c=\ln(4/3)/2$ and $\delta_e,\delta_c$ for the
natural densities of escape and entry to a cycle other than
$\{1,2\}$, respectively. At every fixed $0<t<1$,
$$
 W_n(t)\to W(t)=c(1-\delta_e)+\eta([0,t)).
$$
Here $\eta$ is a nonnegative atomless measure of mass
$c\delta_e$ supported on a compact null subset of
$[20/29,1]$. Thus $W$ is continuous and locally constant
off this set. For $0<t<20/29$ restricting to $T^n x>2$
gives the locally uniform limit $c\delta_c$. Keeping
$T^n x=1$ gives $c(1-\delta_e-\delta_c)$ on this interval.

For each $a\in(0,1)$ and $\epsilon>0$, choose a fixed finite
set $F$ of escaping starts. It can be chosen to contain any
prescribed finite set of escaping starts. Let $R_n^F(t)$
count only $F$ in $W_n(t)$. With $Z_n$ binomial of parameters
$n,1/2$, the choice gives, for all sufficiently large $n$,
$$
 \sup_{a\le t<1}
 \left|W_n(t)-W(t)+c\Pr(3^{Z_n}<t/(1-t))-R_n^F(t)\right|
 \le\epsilon .
$$
Thus local uniform convergence on $(0,1)$ holds exactly when
there is no escape. If $\log_3(t/(1-t))$ equals
$n/2+z\sqrt n/2+o(\sqrt n)$ for fixed real $z$, the limit
of $W_n(t)$ is $c(1-\Phi(z))$, with $\Phi$ the standard
normal distribution function.

The largest positive part of $B_n(t)-B_{n+1}(t)$ over
$t=i/2^n$ in $[1/2,1)$ tends to zero when there is no
escape. For an odd escaping $x$ its lower mean over dates
is $\gg 1/(x^2\delta_e)$.

### First minimum at the middle date

Use the arrays of
[[theory/g2_divergence/L14020_middle_minimum/_index|L14020]].
In particular $A_N(y)$ sums $1/x$ on paths with $T^Nx=y$
whose first minimum through date $2N$ occurs at $N$.
The weighted sum $\sum_{1\le y\le6^N}a_N(y)/y$ has a limit
comparable to $\delta_e$. For $1\le V\le\infty$ the sums
$$
           \sum_{1<y\le V}(A_N(y)-a_N(y)/y)
$$
converge uniformly in $V$ after termwise subtraction.
For fixed $V$ the limit is positive exactly when some
positive integer prime to three through $V$ misses one.
For every fixed positive miss $m$ and every sequence with
$V_N\ge2m$ eventually, the lower limit is $\gg m^{-2}$,
or $\gg m^{-1}$ if $m$ enters a cycle. These constants
are absolute. There is no uniform onset in $m$ asserted here.

## Scope and standing

Author-recorded at tier 0. The elementary test does not
use the density laws. It bounds the contribution from large
starts. A fixed exceptional start would still contribute.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives the tilted head law.
[[theory/g2_divergence/L14003_odd_and_shortcut_counts/_proof|L14003, Section 1]]
and [[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006, Section 1]]
supply the strict word comparison used with a product mark.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814]]
supplies the extra digit estimate and the strict count.
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
bounds distinct products and
[[theory/models_computation/tao_power_rate/L13826_null_inverse_sections/_index|L13826]]
gives the null support. L14020 supplies the middle-date cut
and its large-site correction.

For comparison, integrating the crossing indicators gives
product losses of the kind used in
[[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_proof|L13797]].
Here the endpoints of each interval are retained.

## How to verify

Check the two valuations in the elementary test, the
discontinuous mark in the strict comparison, and the
lattice spacing after conditioning on the last odd bit.
Run the [[theory/g2_divergence/L14021_first_crossing_curve/evidence/_index|finite checks]].

## Roadmap

- [ ] Prove that the lower mean of the adjacent drops is zero.
