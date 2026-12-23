---
name: theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits
desc: |
  Center first visits at the time from the least start with
  each first target. The joint estimate for time and odd count
  is then uniform over sets obeying the sharp dyadic criterion.
  A power bound on the number of targets also allows the exact
  minimum through entry. The estimate leaves the target masses open.
tags: []
sources: []
id: L14199
statement: |
  On positive integers use T(2u)=u, T(2u+1)=3u+2 and binary log.
  For a target set A, let H(x) be the first time h>=0 with
  T^h x in A, infinite on a miss. For hits put Z(x)=T^(H(x)) x.
  Let F_z(h,j) sum 1/x over starts first hitting A at z at
  time h with j odd departures before h, zero for impossible
  indices. Put r_z=H(min{x: Z(x)=z}). Write theta=log 3,
  g=1-theta/2, sigma=theta/(2g), c=g ln(2), phi the standard
  normal density. Define E_L(z,r,F,u) as the supremum over all
  integer h,j with b=log z+h-theta j>=L of
  abs(sqrt(b/g) F(h,j)-2c u phi((h-r-b/g)/(sigma sqrt(b/g)))).
  In each [2^a,2^(a+1)), integer a>=0, fix one class modulo
  2^(d_a), a quota m_a and optionally a class modulo 3^e,
  with integers d_a>=0, 0<=m_a<=2^a and fixed e>=1. Allow A
  obeying the classes and quotas. Put t_a=2^(-d_a),
  q_a=min(t_a,m_a/2^a), s_a=sqrt(t_a q_a) except s_a=q_a
  if the ternary class forces divisibility by three.
  If sum_a sqrt(1+a) s_a is finite, for each A the law of Z
  including a miss label for uniform starts through X converges
  in total variation as X tends to infinity, with masses mu_z,
  and sup_A sum_(z in A) E_L(z,r_z,F_z,mu_z) tends to zero
  as L tends to infinity. On divergence some allowed A has a
  limiting law but infinite error sum for every L>0. For the
  family of all singletons the limit with r_z replaced by zero
  holds iff every positive orbit is bounded.
  Separately allow all A with at most C X^(1-d) targets through
  each X>=1 for fixed C>=1 and 0<d<=1. Mark each hit by the
  minimum w from time zero through H(x) inclusive. The mark
  law including misses has a total variation limit for each A,
  with masses nu_w. For each possible w put tau_w=H(w), y_w=Z(w)
  and let G_w(h,j) count the same reciprocal mass by mark
  instead of target. Then sup_A sum_w E_L(y_w,tau_w,G_w,nu_w)
  tends to zero as L tends to infinity, and sum_(w>=D) nu_w
  is O_(C,d)(D^(-eta)) for some eta=eta(C,d)>0 and all D>=1.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13807, L14006, L14114]
created: 2026-12-22T23:02:28Z
updated: 2026-12-22T23:07:18Z
---

# theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_proof|_proof]]: Bound the signed source uniformly at large heights. At small
heights only finitely many starts occur, so their first dates
to common sites differ by a bounded amount. Shift the binomial
comparison and use a second target set to recover the minimum.

***

**Measuring the delay from the least start with each first
target makes the joint local limit uniform even when the
target set changes with the cutoff.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers.
Write $\log$ for the binary logarithm. Given a set $A$ of
positive integers, let $H(x)$ be the first time $h\ge0$ with
$T^h x\in A$, or infinity on a miss. Write $Z(x)=T^{H(x)}x$
on a hit and give all misses a separate label. Let $J_h(x)$
count odd $T^i x$ for $0\le i<h$. For each $z\in A$ put
$$
 F_z(h,j)=\sum_{\substack{Z(x)=z,\ H(x)=h\\J_h(x)=j}}\frac1x,
 \qquad x_z=\min\{x\mid Z(x)=z\},\qquad r_z=H(x_z).
$$
The least visitor $x_z$ exists since $z$ itself qualifies.
All arrays use zero for impossible integer pairs.

Set $\theta=\log 3$, $\gamma=1-\theta/2$,
$\sigma=\theta/(2\gamma)$, $c=\gamma\ln 2$, and let $\phi$
be the standard normal density. For $L>0$ write
$$
 \mathcal E_L(z,r,F,u)=
 \sup_{\substack{h,j\in\mathbb Z\\ b=\log z+h-\theta j\ge L}}
 \left|\sqrt{b/\gamma}\,F(h,j)
 -2cu\,\phi\left(\frac{h-r-b/\gamma}{\sigma\sqrt{b/\gamma}}\right)
 \right|.
$$

**Moving targets.** For each $I_a=[2^a,2^{a+1})$, integer
$a\ge0$, prescribe one residue modulo $2^{d_a}$ and a quota
$m_a$ with integers $d_a\ge0$, $0\le m_a\le2^a$. Optionally
prescribe one residue modulo $3^e$ in that interval, for a
fixed integer $e\ge1$. The residues, widths $d_a$ and quotas
may vary with $a$. Let $\mathcal A$ consist of all sets $A$
with at most $m_a$ targets in each $I_a$, all in the prescribed
classes. Put $t_a=2^{-d_a}$, $q_a=\min(t_a,2^{-a}m_a)$ and
$$
 s_a=\begin{cases}
 q_a & \text{if the ternary class requires a multiple of three},\\
 \sqrt{t_a q_a} & \text{otherwise}.
 \end{cases}
$$
Suppose
$$
                    \sum_{a\ge0}\sqrt{1+a}\,s_a<\infty .         \tag{1}
$$
For each $A\in\mathcal A$ the law of $Z(x)$ for uniform
starts through $X$ converges in total variation as $X\to\infty$.
Write $\mu_z$ for the limiting mass of $z$. Then
$$
 \lim_{L\to\infty}\sup_{A\in\mathcal A}
        \sum_{z\in A}\mathcal E_L(z,r_z,F_z,\mu_z)=0 .           \tag{2}
$$
If (1) diverges, one allowed $A$ has a limiting label law
but infinite error sum at every $L>0$.

For the family of all singletons, (2) with every $r_z$
replaced by zero holds if and only if all positive orbits
are bounded.

**Exact minimum.** Fix $C\ge1$, $0<d\le1$. Now take all $A$
with $\#(A\cap[1,X])\le CX^{1-d}$ for every $X\ge1$.
On a hit mark the path by
$$
                    w=\min_{0\le i\le H(x)}T^i x .
$$
Let $W_A$ be the set of possible marks. For $w\in W_A$ put
$\tau_w=H(w)$ and $y_w=Z(w)$. Every hit with mark $w$ ends at
$y_w$. Let $G_w(h,j)$ sum $1/x$ over these hits with
$H(x)=h$, $J_h(x)=j$. For each $A$ the law of the mark,
including a separate label for misses, has a total variation
limit on uniform starts through $X$ as $X\to\infty$. Write
$\nu_w$ for its mass at $w$. For some $\eta=\eta(C,d)>0$,
$$
 \lim_{L\to\infty}\sup_A
      \sum_{w\in W_A}\mathcal E_L(y_w,\tau_w,G_w,\nu_w)=0,
 \qquad
 \sup_A\sum_{\substack{w\in W_A\\ w\ge D}}\nu_w
                \ll_{C,d}D^{-\eta}\quad(D\ge1).                 \tag{3}
$$

## What it says

The time and odd count in (2) may be chosen separately for
each target. The set is common to the entire sum. Its limiting
masses and delays refer to that set. When no classes
are prescribed, (1) reads $\sum_a\sqrt{(1+a)m_a/2^a}<\infty$.
In (3) multiple minima can lead to the same target. Each has
its own delay, the remaining time from that minimum to entry.

## What it does not give

The dyadic data in (2) are fixed. A common bound on the value
of the series alone fails, as the proof shows. The estimate
gives no rate for convergence of the label law and no upper
bound forcing the mass of a moving singleton to vanish.
It excludes neither escape nor an additional cycle.

## Comparison

[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_index|L13807 (2)]]
and [[theory/models_computation/tao_power_rate/L14114_joint_arrivals_in_prescribed_classes/_index|L14114 (2)]]
keep both counts for each fixed set.
[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|L13817 (1)]]
allows moving sparse sets and a mixture of delays for one
time coordinate on a prescribed starting interval.
[[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]]
counts a subset of arrivals satisfying strict height inequalities
in a central window.
[[theory/models_computation/tao_power_rate/L14159_rate_of_first_entrance_into_a_finite_set/_index|L14159]]
estimates the first label law for finite sets without the
two counts. Here one delay per target suffices for
the full reciprocal sums at both counts. The same estimate
applies after labeling by the minimum, with no restriction
on the number of targets that can later merge.

## Standing

Proved, tier 0, recorded by Plasma AI. The argument comes
from working notes on moving first visits and exact minima.
A separate Astra reading checked the source tails, the change
of center and the minimum argument. The
[[theory/models_computation/tao_power_rate/L14199_recentered_joint_law_of_first_visits/_proof|proof]]
derives the uniform estimates and the singleton criterion
from the inputs below. Their underlying estimates are used
at tier 0 without rederivation. No formal verification is claimed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_index|L13807]]
supplies the height bound, the strip comparison for the signed
source and its binomial convolution and normalization.
[[theory/models_computation/tao_power_rate/L14114_joint_arrivals_in_prescribed_classes/_index|L14114]]
gives the limiting label law, the progression bound and the
divergence examples.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]]
supplies positive mass at a fixed tilted minimum on an escape
for the singleton criterion.
[[theory/g2_divergence/L14006_first_entry_clocks/_index|L14006]]
provides the strict arrival and retained origin bounds
used for (3).

## How to verify

Check the contribution of deleted multiples of three before
choosing the delay. At bounded source height compare first
times from the two small inputs. In the marked estimate
translate both counts and check the change of scale in the
Gaussian. No finite enumeration is needed.

## Roadmap

The uniform estimates hold on the stated inputs. Dropping
the delay uniformly even for singletons would exclude escape.
The argument provides no such estimate.
