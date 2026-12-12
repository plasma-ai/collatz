---
name: theory/models_computation/tao_power_rate/L13791_critical_gap_intervals
desc: |
  Count positive odd representatives of finite gap sums on
  two translated intervals. One limiting profile is constant
  exactly when there are no extra positive cycles. Boundedness
  at zero detects finiteness. The other profile tests full
  convergence at a single point.
tags: []
sources: []
id: L13791
statement: |
  Set ell=ln(4/3), c=sqrt(2) ln 2. Fix v real and take even
  Q with ln Q=ell m+v sqrt(m)+o(sqrt(m)). For positive gap
  lists of length m with partial sums H_i and H_m<=8m put
  U=sum 3^(i-1)/2^H_i, beta=3^m/2^H_m. At t>0 let A_m^+ and
  A_m^- be 2/Q times the counts of pairs of a list and a
  positive odd y congruent to U mod 3^m with
  0<y-U-(+/- exp(-t sqrt(m)))<Q beta. For each positive odd
  cycle C put h_C=ell/(mean over C of ln(1+1/(3x))),
  B_C=Phi((-v-h_C t)/c), delta_C its natural basin density.
  Then A_m^- tends pointwise to 1-sum_C delta_C B_C.
  Integrals of A_m^+ on compact intervals in t>0 tend to
  those of 1+sum_C delta_C (h_C-1) B_C. This last function is
  constant iff 1 is the only odd cycle, bounded near zero iff
  there are finitely many. At v=-t the first limit is 1/2
  iff every positive start reaches 1.
  [map: odd Syracuse]
status: proved
tier: 0
depends_on: [L13782, L13790]
created: 2026-12-12T09:35:41Z
updated: 2026-12-12T09:43:44Z
---

# theory/models_computation/tao_power_rate/L13791_critical_gap_intervals

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13791_critical_gap_intervals/_proof|_proof]]: Invert the gap lists and apply the stopped count comparison.
A Gaussian upper tail allows integration over the larger
starting values. Off-cycle predecessors give the lower
bound for the contribution of each cycle near zero.

***

**The two counts have different limiting behavior. An extra
cycle forces a strict excess above one on the positive side.
Escape alone leaves that side unchanged.**

## Statement

Use the odd Syracuse map $S$ taking $x$ to the odd part of
$3x+1$. Let $\ell=\ln(4/3)$ and $c=\sqrt2\ln2$. Fix real $v$.
As positive integers $m$ increase, take positive even integers
$Q$ with
$$
                \ln Q=\ell m+v\sqrt m+o(\sqrt m).
$$
Use all lists of $m$ positive integer gaps with partial sums
$H_i$ satisfying $H_m\le8m$. For each list set
$$
       U=\sum_{i=1}^m3^{i-1}2^{-H_i},\qquad
       \beta=3^m 2^{-H_m}.
$$
At $t>0$ put $u=\exp(-t\sqrt m)$. For each sign let
$A_m^\pm(t)$ be $2/Q$ times the number of pairs of a list
and a positive odd integer $y$ with
$$
       y\equiv U\bmod 3^m,\qquad U\pm u<y<U\pm u+Q\beta .
$$
Use inverses of 2 for the congruence and ordinary real values
for the inequalities.

Sum over all positive cycles $C$ of $S$. Write $\delta_C$ for
the natural density of positive integers whose odd part enters
$C$, and $\Phi$ for the standard normal distribution function.
Set
$$
 d_C=\frac1{|C|}\sum_{x\in C}\ln(1+1/(3x)),\qquad
 h_C=\ell/d_C,\qquad B_C(t)=\Phi((-v-h_C t)/c).
$$
Then at each $t>0$,
$$
       \lim_m A_m^-(t)=1-\sum_C\delta_C B_C(t).                  \tag{1}
$$
For every compact interval $I\subset(0,\infty)$,
$$
 \lim_m\int_I A_m^+(t)\,dt=\int_I F_v(t)\,dt,\qquad
 F_v(t)=1+\sum_C\delta_C(h_C-1)B_C(t).                           \tag{2}
$$
These limits allow infinitely many cycles.

## What it says

- At $v=-t$ the limit in (1) is at least $1/2$. Equality at
  one such pair is equivalent to full convergence.
- $F_v$ is constant if and only if 1 is the only positive odd
  cycle. Then it equals one. Otherwise it strictly decreases
  and is greater than one everywhere. Thus an upper bound by
  the interval length for the lower limit in (2) on any one
  interval of positive length would exclude every extra cycle.
- $F_v$ is bounded near zero if and only if there are finitely
  many positive cycles. This is also equivalent to bounded
  averages of $F_v$ over $[a,2a]$ along some $a\downarrow0$.

## What it does not give

The matching upper estimates remain open. The positive
count has an integral limit on intervals away from zero.
No pointwise limit for that count is asserted.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]]
determines the limiting odd count on a window around the
typical descent time. Here the two counts use finite gap
lists with equal weights. On one side the original interval
and the larger starts combine to cancel the entire contribution
above one from the cycle through 1. The remaining excess
detects additional cycles separately from escape.

**The search behind the comparison.** Searches of the ledger,
theory, research and library covered critical real intervals,
cycle profiles, Gaussian windows and real offsets. The
comparison is confined to this corpus.

## Standing

Proved, tier 0, recorded by Plasma AI. L13790 supplies the
count process, the stopped comparison and the basin densities.
The case of zero prescribed digits in
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
gives the lower density estimates for individual basins.

## How to verify

Check the two signs in the interval after inversion. Check
the factor $h_C$ from the moving time in the count process,
the summable bound for larger starts, and the use of distinct
first entries into a cycle.

## Roadmap

- [x] Find both limits for all possible cycle counts.
- [x] Separate the criteria for finiteness and uniqueness.
- [ ] Independent adversarial verification for tier 1.
- [ ] Prove the upper bound on one positive interval.
