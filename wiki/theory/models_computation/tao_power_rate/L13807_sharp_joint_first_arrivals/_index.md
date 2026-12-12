---
name: theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals
desc: |
  An exact sparsity threshold for a joint local limit at
  first arrival. Each target can use its own pair of times.
tags: []
sources: []
id: L13807
statement: |
  For shortcut T prescribe integers 0<=m_a<=2^a. Take any
  set A with at most m_a positive targets in [2^a,2^(a+1)).
  Write F_z(h,j) for the sum of 1/x over starts first hitting
  A at z after h steps with j odd departures. Put t=log2(3),
  g=1-t/2, b=log2(z)+h-tj, c=g ln(2), phi the standard
  normal density. All such A have a limiting first-target
  law in total variation with masses d_z and
  sum_z sup_{h,j:b>=B} |sqrt(b/g) F_z(h,j)
  -2c d_z phi(2g(h-b/g)/(t sqrt(b/g)))| -> 0 as B -> infinity
  if and only if sum_a sqrt((1+a)m_a/2^a) converges. On
  divergence the error sum can be infinite at every positive
  cutoff even with a limiting first-target law.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13756, L13779, L13790, L13806]
created: 2026-12-12T20:33:42Z
updated: 2026-12-12T20:39:16Z
---

# theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_proof|_proof]]: Sum the absolute
  errors of the one-step comparison with a square-root
  weight. Convolve the resulting array with the binomial law.

[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/divergence|divergence]]: A family of rises supplies
  distinct first targets with large contributions away
  from the center.

[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/variation|variation]]: Retain
  all lengths and total times. A record selected before
  the last digits gives a sharp tail bound.

***

**For a sparse set of targets the first arrival has a joint
local limit in the target, the time and the number of odd
steps. The sharp sparsity condition depends on the sum of
the largest errors, one for each target.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers.
All logarithms without a base are binary. For each integer
$a\ge0$ prescribe an arbitrary integer $0\le m_a\le2^a$.
Take a set $A$ with at most $m_a$ members in $[2^a,2^{a+1})$.
For starts that visit $A$ record the first site $z$ in $A$,
the time $h$ to reach it and the number $j$ of odd departures
before that time. This includes time zero. The corresponding
time in ordinary steps is $h+j$, counting the visit seen by
the shortcut map, which may skip even sites.

Let $F_z(h,j)$ be the sum of $1/x$ over starts $x$ giving
that triple, zero for impossible indices. Put
$$
 \theta=\log 3,\qquad \gamma=1-\theta/2,\qquad
 c=\gamma\ln2,\qquad b=\log z+h-\theta j.
$$
Write $\phi$ for the standard normal density.

If
$$
                   \sum_{a\ge0}\sqrt{(1+a)m_a/2^a}<\infty ,       \tag{1}
$$
then for uniform starts through $N$ the law of the first
target converges in total variation as $N\to\infty$.
Give nonvisitors a separate label. Write $d_z$ for the
limiting mass of target $z$. Then
$$
 \lim_{B\to\infty}\sum_{z\in A}
 \sup_{\substack{h,j\in\mathbb Z\\ b\ge B}}
 \left|\sqrt{b/\gamma}\,F_z(h,j)-
 2c d_z\phi\left(\frac{2\gamma(h-b/\gamma)}
                       {\theta\sqrt{b/\gamma}}\right)\right|=0.   \tag{2}
$$
If (1) diverges, a single such $A$ has a limiting first-target
law but infinite error sum in (2) for every $B>0$.

For example, among counting bounds $O(X/(\log X)^p)$ through
$X$ the threshold for this conclusion is $p>3$. At $p=3$
even $m_a=\lfloor2^a/(a^3(\log a)^2)\rfloor$ for $a\ge2$
gives divergence. The cumulative bound including the extra
factor $(\log\log X)^2$ in the denominator follows by
geometric summation.

Under (1), at $h=2m$, $j=m$, one gets
$$
          \sqrt{\pi m}\sum_{z\in A} F_z(2m,m)
                          \longrightarrow c\sum_{z\in A}d_z .
$$
Indeed $b\ge 2\gamma m$ and at each fixed $z$ the argument
of $\phi$ tends to zero. Apply (2) and dominate the main
terms after rescaling by a constant times $d_z$.

## Standing

Proved, tier 0, recorded by Plasma AI.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (E2)]]
controls the next trit jointly with the total gap.
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_proof|L13779 (2)–(5)]]
supplies the counting estimate for prefixes and the tail
bound for their records.
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790, Section 1]]
gives the one-step comparison at a short delay.
[[theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/_index|L13806]]
gives convergence of the first-target distribution.

**Scope.** The time pair can vary with the target in a
fixed set $A$. The estimate is not asserted uniformly over
varying sets. In particular this leaves open what happens
on moving a target along a potential escaping trajectory.

## How to verify

Check that the record choice leaves the last gaps free
before summing over total times. In the comparison of labels
check which tests are retained before using cancellation.
In the construction count distinct targets and exclude
earlier visits, including visits to other dyadic intervals.

## Roadmap

- [x] Sum the errors of the local limit over all targets.
- [x] Obtain the converse for arbitrary dyadic bounds.
- [ ] Independent adversarial verification for tier 1.
- [ ] Control moving targets on a trajectory of distinct states.
