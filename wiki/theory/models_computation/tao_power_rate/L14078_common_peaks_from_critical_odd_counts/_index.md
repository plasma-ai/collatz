---
name: theory/models_computation/tao_power_rate/L14078_common_peaks_from_critical_odd_counts
desc: |
  The lower excess above a normal tail measures running peaks
  at common deadlines. The upper excess measures the greatest
  individual upper growth rate. Neither rate is determined here.
tags: []
sources: []
id: L14078
statement: |
  For positive shortcut T put theta=log_2 3, g=1-theta/2,
  N=floor(b/g), X uniform on 1,...,2^b, D_N twice the count
  of odd departures minus N. At a>0 take the excess over the
  standard normal upper tail at a of Pr(D_N(X)>a sqrt N).
  Write E_-(a), E_+(a) for its lower and upper limits in b.
  They are unchanged using log_2(T^N X)>(theta/2)a sqrt N.
  Set W_-=sup_F liminf_n max_{1<=x<=F,0<=k<=n}
  log_2(T^k x)/(gn), W_+=sup_x limsup_n log_2(T^n x)/(gn).
  For either sign E is nonnegative, vanishes at any one a>0
  iff W=0, and satisfies lim_{a to infinity} -2 ln E(a)/a^2
  =1/W^2 with infinity conventions. W_-=0 iff there is a
  common sequence n_i to infinity with log_2 of every fixed
  start's peak through n_i equal to o(n_i). The same zero
  tests and rates hold for the lower and upper limits of
  R^(1-1/p) times the p-norm of the endpoint probabilities
  restricted to y>2^(agR), R=theta sqrt(N)/(2g), 1<p<=infinity.
  This also holds for that norm on uniform starts in
  (2^b,2^(b+1)]. Count all visits at date N.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13782, L13790, L13817]
created: 2026-12-17T20:47:27Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14078_common_peaks_from_critical_odd_counts

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14078_common_peaks_from_critical_odd_counts/_proof|_proof]]: Dilate the count profiles to handle atoms. Extract common
peak deadlines before taking the component average.

***

**At the critical date, the lower and upper limits of one
count statistic measure two different growth rates.**

## Statement

Let $T(2x)=x$ and $T(2x+1)=3x+2$ on the positive integers.
Write $J_n$ for the number of odd departures before date $n$,
$D_n=2J_n-n$, $\theta=\log_2 3$, $g=1-\theta/2$. For each
positive integer $b$ draw $X$ uniformly from $1,\ldots,2^b$
and put $N=\lfloor b/g\rfloor$. For $a>0$ take the lower
and upper limits $E_-(a),E_+(a)$ as $b\to\infty$ of
$$
      \Pr(D_N(X)>a\sqrt N)-\bar\Phi(a),
$$
where $\bar\Phi$ is the standard normal upper tail. These limits
are unchanged on replacing the event by
$\log_2(T^N X)>(\theta/2)a\sqrt N$. Put
$$
 W_-=\sup_{F\ge1}\liminf_{n\to\infty}
       \frac{\max_{1\le x\le F,\ 0\le k\le n}\log_2(T^k x)}{gn},
 \qquad
 W_+=\sup_{x\ge1}\limsup_{n\to\infty}
       \frac{\log_2(T^n x)}{gn}.
$$
Use integer indices. For either corresponding pair $(E,W)$,
$$
 E(a)\ge0,\qquad E(a)=0\iff W=0,\qquad
 \lim_{a\to\infty}\frac{-2\ln E(a)}{a^2}=\frac1{W^2}.
$$
Use $-\ln0=1/0=+\infty$. The sampling limit comes first.

## A second test using only endpoint masses

Put $R=\theta\sqrt N/(2g)$ and $P_b(y)=\Pr(T^N X=y)$.
Take $X$ uniform either through $2^b$ as above or in
$(2^b,2^{b+1}]$. For fixed $1<p\le\infty$ take the lower
and upper limits $A_-(a),A_+(a)$ of
$$
     R^{1-1/p}\big\|(P_b(y))_{y>2^{agR}}\big\|_p.
$$
There is no subtraction in this test. For either matching
pair $(A,W)$ the limits are finite and
$$
 A(a)=0\iff W=0,\qquad
 \lim_{a\to\infty}\frac{-2\ln A(a)}{a^2}=\frac1{W^2}.
$$
At $p=2$ the squared statistic is $R$ times the probability
that two independent starts have the same endpoint above the
cutoff. At infinity use $R$ times the largest such endpoint mass.
Neither test asks whether the endpoint has been visited before.

## Roadmap

The lower excess vanishes at a single positive level exactly
when some sequence $n_i\to\infty$ satisfies
$$
        \max_{0\le k\le n_i}\log_2(T^k x)=o(n_i)
$$
for every fixed $x$, with the same deadlines for all $x$.
The upper excess vanishes exactly when the log height of every
fixed orbit is sublinear at all late dates. Neither conclusion
would exclude additional cycles or subexponential escape.
No vanishing estimate is supplied here.

## Comparison and verification

[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]]
gives the count process on subsequences and tests nonpositive
levels for cycles. The upper growth comparison uses the
positive tail argument of Plasma AI. The lower limit requires
control of running peaks for each fixed finite list of starts
before passing to all components. Check the order of the
limits, the dilation at a possible atom and the positive
minimum weight on the finite list. The proof uses
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
for that positivity.
[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|L13817]]
supplies the first-visit approximation. In the endpoint test
the period bound must hold even for a cycle varying with the
sample size.
