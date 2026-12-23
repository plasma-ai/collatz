---
name: theory/models_computation/tao_power_rate/L14309_first_common_deadline_at_the_last_tilted_minimum
desc: |
  For n, 5n and further fixed powers of five times n, subtract
  the latest tilted minimum date from the first deadline for a
  common visit. The integer offset has a limiting law with an
  exponentially small negative tail and possible mass at infinity.
  The visit dates can differ.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), (1.1)"
id: L14309
statement: |
  Assume the finite-place rational Subspace Theorem at infinity,
  2 and 3. On positive integers use T(2u)=u, T(2u+1)=3u+2.
  Put H(x)=the earliest integer j>=0 minimizing 2^(j/16) T^j x,
  Y_t(x)=T^(H(x)+t)x for integer t, missing at negative dates.
  For uniform n among positive integers through real X>=2,
  Y_t(n) has a limiting probability law rho_t on positive
  integers for each fixed t. Write C(x) for the component under
  intersection of forward orbits, p_C for its natural density
  and d(y) for the density of starts ever visiting y.
  For fixed k>=2 take x_i=5^i n, 0<=i<k, H_i=H(x_i). Let M be
  the least deadline by which all have visited one common site,
  allowing unequal nonnegative integer dates, or infinity on
  failure. Then (Delta,C(n)), Delta=M-max_i H_i, converges in
  total variation as X tends to infinity. The limit has
  Pr(Delta<=t,C(n)=C)=sum_(y in C) rho_t(y) d(y)^(k-1)
  and Pr(Delta=infinity,C(n)=C)=p_C-p_C^k. Its mass on
  Delta<=-r is O(2^(-r/16)) uniformly in integers k>=2,r>=1.
  For H(y)=r>=1 and z=T^r y, rho_(-r)(y)<=B 2^(-r/16)/z
  and if 3 does not divide y then rho_(-r)(y)>=b/y for
  absolute B,b>0. The upper bound holds also at finite X.
  Put N=log_2 X, theta=log_2 3, gamma=1-theta/2 and
  b_N=theta sqrt(N/gamma)/(2 gamma). The vector of
  (H_i-N/gamma)/b_N converges to independent standard normals,
  jointly with and independent in the limit of (Delta,C(n)).
  Separately the same normal limit holds independently of the
  limiting records Y_(-r)(x_i) and first sites in any fixed finite
  sets, with a component label on misses, at fixed r>=0. These
  records converge in total variation to independent copies of
  the one-start limiting record. For arbitrary real s_i and sets
  A of components, the probability of C(n) in A and a common
  visit by separate deadlines N/gamma+b_N s_i is
  (product_i Phi(s_i)) sum_(C in A) p_C^k + o(1) uniformly in
  those choices, with Phi the standard normal distribution function.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13814, L14130, L14131, L14134, L14135, L14138]
created: 2026-12-23T00:46:04Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14309_first_common_deadline_at_the_last_tilted_minimum

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14309_first_common_deadline_at_the_last_tilted_minimum/_proof|_proof]]: Carry absolute dates to a fixed residual height fraction,
then average the labels over independent normal shifts.
The latest orbit fixes the site that the others must visit.
A second tilt bounds each atom before the minimum.

***

**The orbit whose tilted minimum occurs last determines the
limiting law of the first common deadline, down to individual
integer offsets.**

## Statement

Assume the finite-place rational Subspace Theorem at
$\infty,2,3$. On the positive integers use $T(2u)=u$,
$T(2u+1)=3u+2$. All dates are nonnegative integers. Set
$$
 H(x)=\min\arg\min_{j\ge0}2^{j/16}T^jx,\qquad
 \Lambda(x)=T^{H(x)}x,\qquad Y_t(x)=T^{H(x)+t}x .
$$
The minimum exists since $2^{j/16}T^jx\ge2^{j/16}$.
Give $Y_t$ a missing symbol when $H(x)+t<0$. Write $C(x)$
for the component of $x$ under intersection of forward orbits,
$p_C$ for the natural density of $C$, and $d(y)$ for the
natural density of starts visiting $y$ at any date.

Take $n$ uniform on the integers in $[1,X]$, $X\ge2$ real.
For each fixed integer $t$, the law of $Y_t(n)$ tends in total
variation to a probability $\rho_t$ on the positive integers.
Fix $k\ge2$, and put $x_i=5^i n$, $H_i=H(x_i)$ for $0\le i<k$.
Let $M$ be the least $m$ such that for some $0\le j_i\le m$
all $T^{j_i}x_i$ agree. Put $M=\infty$ if this never happens.

As $X\to\infty$, the pair $(\Delta,C(n))$ with
$\Delta=M-\max_i H_i$ converges in total variation. Its
limiting probabilities are
$$
 \begin{aligned}
 D_{k,t}(C)&=\lim_{X\to\infty}\Pr(\Delta\le t,\ C(n)=C)
        =\sum_{y\in C}\rho_t(y)d(y)^{k-1},\\
 \lim_{X\to\infty}\Pr(\Delta=\infty,\ C(n)=C)&=p_C-p_C^k .
 \end{aligned}                                                    \tag{1}
$$
In particular $D_{k,t}(C)\uparrow p_C^k$ as $t\to\infty$.
For $r\ge1$ integral,
$$
                  \sum_C D_{k,-r}(C)\ll 2^{-r/16}
$$
with an absolute constant for all $k\ge2$.

Set $N=\log_2 X$, $\theta=\log_2 3$, $\gamma=1-\theta/2$,
$b_N=\theta\sqrt{N/\gamma}/(2\gamma)$, $u_N(s)=N/\gamma+b_Ns$.
The vector $((H_i-N/\gamma)/b_N)_i$ converges to independent
standard normals. This convergence holds jointly with (1),
with independent limits. Separately, for fixed $r\ge0$, take the
record of $Y_{-r}$ and the first sites in any fixed finite list
of finite sets, recording the component on each miss. The
records converge in total variation to independent copies of
the one-start limiting record, jointly with the normal limit
and independent of it.

For any set $\mathcal A$ of components and real $s_i$, let $E$
mean a common visit at dates $j_i\le u_N(s_i)$. Uniformly over
these choices at fixed $k$, with $\Phi$ the standard normal
distribution function,
$$
 \Pr(E,\ C(n)\in\mathcal A)
  =\biggl(\prod_i\Phi(s_i)\biggr)\sum_{C\in\mathcal A}p_C^k+o(1).
                                                                    \tag{2}
$$

For $r\ge1$ and $H(y)=r$ put $z=\Lambda(y)$. With absolute
constants $b,B>0$,
$$
 \rho_{-r}(y)\le B\,2^{-r/16}/z,\qquad
 \rho_{-r}(y)\ge b/y\quad\text{if }3\nmid y .                       \tag{3}
$$
The upper bound holds also for $\Pr(Y_{-r}(n)=y)$ at finite $X$.

## What it says

At a common deadline $cN$ the limiting probability is zero
below $c=1/\gamma$, $2^{-k}\sum_C p_C^k$ at equality and
$\sum_C p_C^k$ above it. Formula (1) measures the additional
delay relative to the last minimum. Both cyclic and escaping
components contribute.

## What it does not give

The two independence statements are separate. The index with
largest clock can matter when retaining both the site records
and the offset. The tail estimate concerns a limiting law with
$k$ fixed before sampling. There is no convergence rate for
growing lists. The law does not establish that all starts
lie in one component.

## What was on file and what is new

L14131 gives one clock, and L14138 separates fixed marks at
the distinct slopes. L14158 treats exact first visits to a
fixed site at one input. Here the common site is free, and
the date is measured relative to the last of several minima.
The proof keeps the absolute dates through the comparison for
marks. It uses two different tilts to bound very early meetings.

## Standing

Author-recorded at tier 0. The statement and argument come from
working notes on common visits and tilted minima. Two separate
Astra readers, independent of the writers and the author of
this card, checked the clock comparison and the early tail.
The [proof](_proof.md) derives the joint limit, the two bounds
on atoms and the common visit laws. It imports the underlying
sampling estimates and one-start laws without rederiving them.
No independent verification record is filed.

**Dependency roles.** The following inputs are tier 0.
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
gives first-site laws, head masses at tilt $1/16$ and invariant
densities.
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
controls first dates on the remaining part of each trajectory.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
compares sites after equal further times in the sampling
[[theory/models_computation/tao_power_rate/L14138_marks_at_polynomial_arguments/_proof|proof]]
of [[theory/models_computation/tao_power_rate/L14138_marks_at_polynomial_arguments/_index|L14138]],
which supplies the finite grids, count limits and normal averages.
Its sparse observations use the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem (1.1)]]
over $\mathbb Q$ at $\infty,2,3$ with fixed forms on each
support. The library checked the statement against the print
and imports it without verifying its proof.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]]
bounds strict arrivals at tilt $1/128$.
[[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134]]
at modulus one supplies strict arrivals at tilt $1/16$ for
the lower bound in (3).

## How to verify

Check that the two anchors agree at the same absolute date.
Apply the time estimate to one marginal before restricting
other hits. For the negative tail, check the all-even prefix,
the sum over odd counts and the count of sites on a cycle.

## Roadmap

The distribution is determined by the stated one-start laws.
It remains open whether the mass at infinity vanishes.
