---
name: theory/models_computation/tao_power_rate/L14427_many_first_visit_dates_in_short_intervals
desc: |
  Many different dates of first arrival at five and then one
  occur in each of many disjoint short intervals. The same
  visitors give separated ternary histograms at both targets.
  A sharp bound for prescribed durations includes repeated
  visits and does not certify a first arrival.
tags: []
sources: []
id: L14427
statement: |
  On positive integers use T(2n)=n, T(2n+1)=3n+2. Write
  t_z(x) for the first nonnegative time at z, infinity on a
  miss, and J_h(x) for the number of odd departures before h.
  Put theta=log_2 3 and nu=2-theta. There are absolute
  delta,lambda,sigma,kappa,c,C,c_0>0 and an integer k_0>=1
  with the following properties. For all sufficiently large
  integers d and all integers k_0<=k<=kappa d set
  X=2^(nu delta d), l=floor(sigma d) and
  h_b=floor(theta b+nu delta d+1/2). There are at least
  c 2^(nu k)/sqrt(k) pairwise disjoint intervals in (3X,8X)
  of length at most C X 2^(-nu k). For each interval there
  are at least c d/sqrt(k) distinct integers b in
  [delta d,(1+lambda)delta d] such that for every odd class
  modulo 2^l and every class divisible by three modulo 3^l
  at least exp(c d) starts x in the interval satisfy both
  classes and (J_(h_b)(x),t_5(x))=(b,h_b),
  (J_(h_b+4)(x),t_1(x))=(b+1,h_b+4).
  Write S for odd return, G_b for the shortcut duration of b
  returns and f for the density in L13786. From a positive
  odd integer z sample inverse steps from w to u=(2^g w-1)/3>0
  with probability f(u)/(3f(w)) for each integer g>=1. Put
  D_(z,n)=z-sum_(i=1..n) 3^(i-1)2^(-H_i) mod 3^n where H_i
  sums the first i gaps. For positive odd integers x,y with
  3 dividing y set F_n^(x,y)(t)=3^n Pr(D_(x,n)=t D_(y,n)
  mod 3^n) for independent samples. For every interval and
  pair of classes above select at least c sqrt(d/k) of its
  starts y_i, one per distinct selected b. For each target
  x=5,1 let b_j,h_j be the odd count and time of first visit
  from y_j to x. Then b_j<=d, h_j<=4d. In both matrices
  with entries F_(d+b_j)^(x,y_i)(3^(b_j) 2^(-h_j)), diagonal
  entries are at least c_0 sqrt(d) and each off-diagonal
  row and column sum is at most c_0 sqrt(d)/8.
  For either x and 1<=p<=infinity the p-norm under uniform
  residues of sum_i a_i F_(2d)^(x,y_i) is at least
  3^(-2d/p) (7c_0/8) sqrt(d) times the counting p-norm
  of any real coefficient vector a.
  Fix a positive odd x, real K>=1 and integer d>=1. For
  any subset B of integers in [0,Kd], prescribe integers h_b
  in a common interval of length Kd. Define
  M=max_(z,a) #{b in B: S^b z=x, G_b(z)-h_b=a}
  over positive odd z and integers a. Uniformly over y, B,
  the durations and units v mod 3^d, the sum over b in B
  of F_(d+b)^(x,y)(3^b v 2^(-h_b)) is O_(x,K)(M d).
  At x=1,y=3,v=1 take b=floor(d/2)+r, h_b=2b+1-r,
  gamma d<r<=floor(d/4) integral. For some absolute gamma>0
  this sum has order d with M=1, using repeated visits.
  [map: positive shortcut T and odd return S]
status: proved
tier: 0
depends_on: [L13744, L13786, L13805]
created: 2026-12-23T03:04:53Z
updated: 2026-12-23T03:18:23Z
---

# theory/models_computation/tao_power_rate/L14427_many_first_visit_dates_in_short_intervals

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14427_many_first_visit_dates_in_short_intervals/_proof|_proof]]: Place different first arrivals in one short interval.
Bound the sum on a list of prescribed durations, and use
merging affine words to bound the contribution at each
actual visit from below.

***

**Even with the starting interval and the low binary and
ternary digits given, the first visit to five can occur at
many different dates.**

## Statement

On the positive integers use $T(2n)=n$, $T(2n+1)=3n+2$.
Let $t_z(x)$ be the least $h\ge0$ with $T^h x=z$, infinite
on a miss. Put $J_h(x)=\sum_{0\le i<h}(T^i x\bmod 2)$.
Write $\theta=\log_2 3$ and $\nu=2-\theta$.

There are absolute positive constants
$\delta,\lambda,\sigma,\kappa,c,C,c_0$ and an integer $k_0\ge1$
with the following properties.
For every sufficiently large integer $d$ and every integer
$k_0\le k\le\kappa d$, set
$$
 X=2^{\nu\delta d},\qquad \ell=\lfloor\sigma d\rfloor,\qquad
 h_b=\lfloor\theta b+\nu\delta d+1/2\rfloor .
$$
There are at least $c\,2^{\nu k}/\sqrt k$ pairwise disjoint
intervals $I\subset(3X,8X)$ of length at most $CX2^{-\nu k}$.
For each $I$ there is a set
$$
 B_I\subset[\delta d,(1+\lambda)\delta d]\cap\mathbb Z,\qquad
 |B_I|\ge c\,d/\sqrt k .
$$
For every $b\in B_I$, every odd $u\bmod 2^\ell$ and every
$v\bmod 3^\ell$ divisible by three, at least $\exp(cd)$
integers $x\in I$ satisfy
$$
 \begin{aligned}
 x&\equiv u\pmod{2^\ell},\qquad x\equiv v\pmod{3^\ell},\\
 (J_{h_b}(x),t_5(x))&=(b,h_b),\\
 (J_{h_b+4}(x),t_1(x))&=(b+1,h_b+4).
 \end{aligned}
$$

### Separation at two targets

Let $S$ be the next odd site from a positive odd integer,
and let $G_b$ count shortcut steps through $b$ such returns,
including $G_0=0$. Use the left-continuous density $f$ of
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]].
From a positive odd integer $z$ take random inverse steps,
at each real state $w>0$ moving to
$$
      u=(2^g w-1)/3>0\quad\text{with probability }
                      f(u)/(3f(w))
$$
for each admissible integer $g\ge1$. Let $H_i$ be the sum
of the first $i$ gaps. Define
$$
 D_{z,n}=z-\sum_{i=1}^n3^{i-1}2^{-H_i}\pmod{3^n},
 \qquad
 F^{x,y}_n(t)=3^n\Pr(D_{x,n}\equiv tD_{y,n}\pmod{3^n}).
$$
Use independent samples for positive odd $x,y$ with $3\mid y$.
Negative powers of two denote modular inverses in congruences.
Since $D_{y,n}$ is a unit, $F_n$ is the histogram of the
quotient relative to uniform probability on the residue ring.

For each interval and pair of classes above one can select
at least $c\sqrt{d/k}$ of the indicated starts $y_i$, with
distinct first odd counts at five. The selection may depend
on the classes. For each target $x=5,1$ use that same list.
Let $h_j=t_x(y_j)$ and $b_j=J_{h_j}(y_j)$ for that target.
Thus $b_j\le d$, $h_j\le4d$. In each matrix
$$
            M^x_{ij}=F^{x,y_i}_{d+b_j}(3^{b_j}2^{-h_j})
$$
the diagonal entries are at least $c_0\sqrt d$ and the
off-diagonal sum of each row and each column is at most
$c_0\sqrt d/8$. For either target, any real coefficients
$a_i$ and $1\le p\le\infty$,
$$
       \left\|\sum_i a_i F^{x,y_i}_{2d}\right\|_p
       \ge 3^{-2d/p}\frac{7c_0}{8}\sqrt d\,\|a\|_{\ell^p}.
$$
The left norm uses uniform probability and the right norm
uses counting measure.

### A sharp sum over prescribed durations

Fix a positive odd $x$ and real $K\ge1$. For any integer
$d\ge1$ choose any subset $B$ of the integers in $[0,Kd]$.
Give each $b\in B$ an integer $h_b$ in a common interval of
length $Kd$, at any location. Define
$$
 M=\max_{z,a}\#\{b\in B:S^b z=x,\ G_b(z)-h_b=a\}
$$
over positive odd $z$ and integers $a$. Uniformly over
the schedule, positive odd multiples $y$ of three and units
$v\bmod3^d$,
$$
        \sum_{b\in B}F^{x,y}_{d+b}(3^b v2^{-h_b})\ll_{x,K} Md.
$$
At five $M\le1$. At one $M$ is at most the largest
multiplicity of $2b-h_b$.

At $x=1,y=3,v=1$, for some fixed $\gamma>0$, take
$$
     b=\lfloor d/2\rfloor+r,\qquad h_b=2b+1-r,\qquad
              \gamma d<r\le\lfloor d/4\rfloor
$$
with $r$ integral. The sum is of order $d$ as $d\to\infty$
with $M=1$, even though $G_b(3)-h_b>\gamma d$ throughout.

## What it says

Choose $k=\lfloor\kappa d\rfloor$. Then the relative width
decays exponentially in $d$ and the two digit lengths grow
linearly. Each interval still admits at least a constant times
$\sqrt d$ different first dates in every allowed pair of classes.
Indeed $h_b$ strictly increases with $b$ since $\theta>1$.
The entire list for an interval is chosen before the classes.
For $k=\lfloor d^\alpha\rfloor$, $0<\alpha<1$, one can
then separate $\gg d^{(1-\alpha)/2}$ visitors in each class
at both targets. Taking $p=d$ gives pairwise distances at
least a constant times $\sqrt d$ at precision $2d$.

## What it does not give

The list may vary between intervals. The sets of starts for
different dates need not be adjacent. There is no estimate for
an arbitrary prescribed interval or a guarantee of a visit
from a fixed starting integer. Separation concerns the
histograms, with no comparison of their individual norms.
The lower example for the sum uses repeated laps at one.
It gives no such example after restricting the contributing
paths to first arrivals.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13805_intervals_of_exact_first_visits/_index|L13805]]
finds long intervals on which nearly all starts have one pair
of prescribed times.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]]
counts strict arrivals in growing classes after summing over
times and odd counts.
[[theory/models_computation/tao_power_rate/L14179_many_slow_visits_at_one_date/_index|L14179]]
allows general moduli of subexponential size at a prescribed
time and count.
[[theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/_index|L14213 (9)]]
supplies many pairs of times and counts common to all classes
with linear digit lengths in a starting band of fixed relative
width. Here many pairs occur together in each of many intervals
of exponentially small relative width when $k$ is linear in $d$.

The grid calculation of
[[theory/models_computation/tao_power_rate/L13810_entry_times_from_one_parity_bit/_proof|L13810, Sections 1 and 2]]
retains time and endpoint in a forward law. Here we group
contributions to a quotient by the difference from a
prescribed duration. This gives an upper bound independent
of the denominator start, while a collision estimate at
growing starts provides the diagonal lower bound.

**The search behind "new".** The comparison on 2026-12-23
covered the ledger, theory and research pages and library cards
for L13805, nearby visitors, common clocks, distinct arrival
dates, first visits in growing classes and arrivals in prescribed
residues, prescribed durations, quotient histograms and
repeated laps. No outside literature search or priority
claim is made.

## Standing

Proved, tier 0, recorded by Plasma AI. The construction comes
from a working argument on distinguishing arrival times for
nearby visitors. Two separate Astra readers checked the two
counts and the selection of intervals independently of the
source writer and the author of this card. A separate reading
of the schedule and matrix selection took a uniform covering
estimate as an input. The author derived the counts, schedule,
sharpness and simultaneous separation in the [proof](_proof.md).
Sections 7 and 8 adapt a merging argument for inverse words
to prove the required collision bound directly. The following
tier 0 inputs are used without rederiving their proofs.
No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13805_intervals_of_exact_first_visits/_index|L13805]]
at tier 0 supplies the interval estimate uniformly over growing
targets. Its
[[theory/models_computation/tao_power_rate/L13805_intervals_of_exact_first_visits/counts|count (1)]]
supplies many intermediate targets in one ternary class with a
common remaining duration and odd count.
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
gives the pointwise density equation, quadratic bounds and
grid laws. Its proof supplies the smoothing and mesh estimates
used to track variation in Section 8.
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744 (b1)]]
bounds the probability of failure to merge with matching odd
counts in the real trial in Section 7.

## How to verify

Check the last odd predecessor of five and the offset bound.
For each intermediate target subtract the whole exceptional
count from the population of a single residue class. Check that
each count contributes at most two intermediate targets to one
bin, then that the enlarged intervals for every third bin are
disjoint. In (5) of the proof, condition on a denominator
prefix before testing any future totals. Check the cost of
the discarded durations in (6). For (8) check the initial
integer difference of the two real paths, the variation
bound in (10) and the direction of the stopped probability
comparison. Count both row and column losses in the selection.

## Roadmap

The finite histograms separate the selected visitors at both
targets. The sum alone does not locate an individual visit.
