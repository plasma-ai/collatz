---
name: theory/models_computation/tao_power_rate/L13805_intervals_of_exact_first_visits
desc: |
  On many intervals of length at least X^(1-epsilon),
  almost every start first visits a prescribed target
  at two prescribed times. The error saves a power of X.
tags: []
sources: []
id: L13805
statement: |
  Write T(2x)=x, T(2x+1)=3x+2, J_h for the odd count in
  h steps. For every 0<epsilon<1/4 there is c>0 such that
  for all sufficiently large integers j, integers h with
  |h-2j|<=cj and arbitrary positive integers z prime to 3,
  put X=2^h/3^j. There are at least X^(epsilon/2) disjoint
  intervals in ((z-1/2)X,zX) of length at least X^(1-epsilon).
  In each interval I all but at most |I| X^(-c) integers x
  satisfy the following simultaneously for all integers
  0<=a<=c log_2 X, 0<=b<=X^c. The start y=3^a x+b
  first hits z at time h and J_h(y)=j-a. The first ordinary
  visit is at time h+j-a.
  [map: shortcut T and ordinary Collatz]
status: proved
tier: 0
depends_on: [L13795, L13804]
created: 2026-12-12T18:40:15Z
updated: 2026-12-12T19:01:18Z
---

# theory/models_computation/tao_power_rate/L13805_intervals_of_exact_first_visits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13805_intervals_of_exact_first_visits/_proof|_proof]]: Track each image by a rounded dilation
  of the original start. Count errors relative to a single
  prescribed residue at the last change of scale.

[[theory/models_computation/tao_power_rate/L13805_intervals_of_exact_first_visits/counts|counts]]: Count
  starts with one fixed pair of times. Keep the lower bound
  before summing over binary residues.

***

**For any fixed positive target prime to three there are
arbitrarily large intervals of length at least $X^{1-\epsilon}$
inside $((z-1/2)X,zX)$ on which almost every integer first reaches
the target at exactly the same shortcut and ordinary times.**

## Statement

Use binary logarithms and the shortcut map $T(2x)=x$,
$T(2x+1)=3x+2$. Write $J_h(x)$ for the number of odd
departures in $h$ steps. An ordinary step halves an even
integer or sends an odd $x$ to $3x+1$.

Take $0<\epsilon<1/4$. There is a constant $c>0$ depending
only on $\epsilon$ with the following property. Let $j$ be
any sufficiently large integer, $h$ an integer with
$|h-2j|\le cj$ and $z$ any positive integer prime to three.
Put $X=2^h/3^j$. There are at least $X^{\epsilon/2}$
pairwise disjoint intervals $I\subset((z-1/2)X,zX)$ of length at
least $X^{1-\epsilon}$. In each, all but at most $|I|X^{-c}$
integers $x$ satisfy
$$
     \min\{t\ge0:T^t y=z\}=h,\qquad J_h(y)=j-a
$$
simultaneously for $y=3^a x+b$ with integers
$0\le a\le c\log X$, $0\le b\le X^c$.

The first ordinary visit is at $h+j-a$ for the same starts.
In particular the starts $x+b$ use exactly $h+j$ ordinary
steps. Taking $h=2j$ gives the opening assertion. The
statement also holds for any fixed target missing one,
should such a target prime to three exist. In that case
the corresponding starts all miss one.

## Standing

Proved, tier 0, recorded by Plasma AI.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
supplies a bounded inverse path and the single-length estimate
in Sections 9 and 10 of its counting proof, before adding
lengths in a prescribed ternary class.
[[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|L13804]]
gives the merger probability in (2) there. These two estimates
are applied to a much smaller image of the interval.

**Scope.** The locations are selected. The result gives
no upper bound on gaps between intervals of this kind
and allows exceptional starts within each interval.

## How to verify

Check the offset bound uniformly over odd targets and the
extra inverse step for even targets. At each scale use the fair
bits of a rounded dilation before imposing any conditions
from earlier steps. In the final part count failures over
the containing residue, including its unsuccessful members.

## Roadmap

- [x] Impose the shortcut time and the number of odd steps.
- [x] Obtain a power saving for failures on long intervals.
- [ ] Independent adversarial verification for tier 1.
- [ ] Bound the distance to an interval for target one.
