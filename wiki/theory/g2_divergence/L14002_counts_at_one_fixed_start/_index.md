---
name: theory/g2_divergence/L14002_counts_at_one_fixed_start
desc: |
  Count starts matching one fixed odd input after k initial
  halvings. One deadline separates the possible fates. At a
  later deadline a minimum controls the exponent on escape.
  The large groups need not supply a smaller start.
tags: []
sources: []
id: L14002
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers. Units are
  prime to three. Fix an odd unit x. For integers k>=2 compare
  with 2^k x, requiring equal endpoints and equal numbers of
  odd departures at the same time. Let N count matching units
  through k 2^k at time 2k. On escape ln N=Theta(k). For an
  eventual lap of H steps with p odd put ell=ln(2^H/3^p)/p.
  Then ln N=((ln k)^2-ln k ln ln k)/ell+O_x(ln k).
  Convergence for all starts is equivalent to liminf of
  ln N/(ln k)^2 below 10 for every such x.
  On escape set t=ceil(2k/(2-log_2 3)), b=T^(t-k)x. Let M
  count all matching odd units at t+r, r>=0. Let V be the
  least unit with T^r V=T^r b, L=log_2 V. Allow r=infinity
  for eventual matches and eventual equal-time mergers.
  Uniformly M <<_x 2^k exp(-c L^2/k). For L<=eta k at least
  >>_x 2^k exp(-C L^2/k)/(V sqrt k) matches y satisfy
  y/2^k <= A-A/(3V+1), A=x times the product of 1+1/(3u)
  over all odd departures. At infinity one first common odd
  depth with x suffices with 12V+1 in place of 3V+1.
  Here c,C,eta>0 are absolute. Along any sequence k growing,
  log_2(1+M)/k tends to one iff L=o(k), also iff it does after
  restricting to y/2^k<=A-2^(-epsilon k) for every fixed
  epsilon>0. On escape every eventual matching unit below
  2^k x has matched by k+O_x(1). [map: shortcut T]
status: proved
tier: 0
depends_on: [L13805, L13822]
created: 2026-12-16T13:46:19Z
updated: 2026-12-16T13:46:19Z
---

# theory/g2_divergence/L14002_counts_at_one_fixed_start

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14002_counts_at_one_fixed_start/_proof|_proof]]: Count inverse lists at first contact.
At a later date cut each list at one intermediate value.

[[theory/g2_divergence/L14002_counts_at_one_fixed_start/evidence/_index|evidence/]]: Compare forward counts with inverse lists, ternary classes
and intermediate values on finite samples.

***

**The number of starts matching a fixed input after a prescribed
delay distinguishes escape from every periodic tail.**

## Statement

Use the positive shortcut $T(2u)=u$, $T(2u+1)=3u+2$ without
stopping at one. Let $J_a(y)$ count the odd departures in the
first $a$ steps. A unit is a positive integer prime to three.
Fix an odd unit $x$. For each integer $k\ge2$ say that $y$
matches at date $a$ when
$$
     (T^a y,J_a(y))=(T^a(2^k x),J_a(2^k x)).
$$
A match persists. Use $\log$ for binary logs and $\ln$ for
natural logs.

**At twice the delay.** Let $N_k$ count all units $y\le k2^k$
matching at $2k$, including even units. If $x$ escapes then
$\ln N_k=\Theta(k)$ as $k\to\infty$. If $x$ reaches a cycle
of $H$ steps with $p$ odd departures per lap, set
$\ell=\ln(2^H/3^p)/p$. Then
$$
 \ln N_k=\frac{(\ln k)^2-\ln k\ln\ln k}{\ell}+O_x(\ln k).        \tag{1}
$$
Every positive start reaches one if and only if
$\liminf_{k\to\infty}\ln N_k/(\ln k)^2<10$ for each odd unit $x$.

**At and after a second date.** Suppose $x$ escapes. Set
$$
 \theta=\log 3,\quad t=\lceil 2k/(2-\theta)\rceil,\quad
 s=t-k,\quad b=T^s x,\quad
 A=x\prod_{i\ge0,\ T^i x\ {\rm odd}}(1+1/(3T^i x)).
$$
The product is finite. Let $M$ count all **odd** units $y$
matching at $t+r$, without a size cutoff, and put
$$
 V=\min\{v\text{ a unit}:T^r v=T^r b\},\qquad L=\log V.
$$
Allow even $v$ and impose no odd count on $v$. The integer
$r\ge0$ may depend on $k$. Also allow $r=\infty$, meaning a
match at some finite date for each $y$ and equality at some
finite common time for each admissible $v$.

For absolute $c,C,\eta>0$, uniformly in $r$ for all sufficiently
large $k$ depending on $x$,
$$
                  M\ll_x 2^k\exp(-cL^2/k).                     \tag{2}
$$
If $L\le\eta k$, the number of these matches satisfying
$A-2^{-k}y\ge A/(3V+1)$ is
$$
               \gg_x \frac{2^k}{V\sqrt k}\exp(-CL^2/k).         \tag{3}
$$
For $r=\infty$ one can also obtain (3) at a single first
common odd depth with $x$, with separation at least $A/(12V+1)$.
Here the depth is the least $n\ge0$ with $S^n y=S^n x$, where
$Su$ is the odd part of $3u+1$ for odd $u$.

Along any sequence with $k\to\infty$, $\log(1+M)/k\to1$
if and only if $L=o(k)$. These are also equivalent to the
same limit after keeping only $2^{-k}y\le A-2^{-\epsilon k}$
for every fixed $\epsilon>0$.

**Smaller starts.** On escape there is a constant $D_x$ such
that every unit $y<2^k x$ matching at any date has matched by
$k+D_x$. The group constructed at a single first depth in (3)
has $2^{-k}y>(x+A)/2$ for all sufficiently large $k$.

## What it says

The ordinary cycle gives a leading coefficient $1/\ln(4/3)$
in (1). Another cycle would give at least $1/\ln(22/21)$.
At the second date $V=b$ for $r=0$. Extra time allows an
earlier source of smaller size to take the place of $b$.
Only the size of the least such source matters for the
exponent to reach one.

## What it does not give

There is no bound here forcing the ordinary coefficient in (1).
On escape, if $L=o(k)$ along a sequence with unlimited time,
the single-depth group has exponent one and lies entirely
above the reference input eventually. We do not know that
such a sequence exists. The early deadline for a smaller
start gives no existence assertion or effective value of $D_x$.

## What was on file and what is new

The comparisons with [[theory/g0_cycles/L13885_synchronized_meetings_at_cycle_sites/_index|L13885]]
and [[theory/models_computation/tao_power_rate/L13888_paired_unit_criterion/_index|L13888]]
concern ratios at a meeting and improvements of a scaled unit.
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
bounds the product on distinct departures more precisely than
needed here. The counts in
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]],
[[theory/models_computation/tao_power_rate/L13904_matching_two_intervals/_index|L13904]]
and [[theory/models_computation/tao_power_rate/L13905_first_entries_and_competing_parents/_index|L13905]]
concern residue laws, interval matches and competing parents.
Here both counts keep the same original input as $k$ grows.
The first keeps a size bound and a single deadline. The second
relates the count at a varying deadline to a minimum without
the odd count constraint.

## Standing

Author-recorded at tier 0.

**Dependency roles.** The single duration estimate in
[[theory/models_computation/tao_power_rate/L13805_intervals_of_exact_first_visits/_index|L13805]]
supplies the starts for (3).
[[theory/models_computation/tao_power_rate/L13822_parities_at_first_entrance/_index|L13822]]
bounds the exceptional set in (2). The count at twice the delay
and the early deadline for smaller starts are elementary.

## How to verify

Check how cancelling a common suffix fixes the leading halvings.
In (1) use first contact for the upper bound and one depth for
the lower bound. In (2) check the sign of the odd count shift.
In (3) check the last partial return for even $V$. Run the
[[theory/g2_divergence/L14002_counts_at_one_fixed_start/evidence/_index|finite comparisons]]
for the two ways of counting the same starts.

## Roadmap

- [ ] Bound the count at twice the delay from above for an
  arbitrary fixed odd unit without assuming a periodic tail.
