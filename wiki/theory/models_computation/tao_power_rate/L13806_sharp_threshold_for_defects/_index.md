---
name: theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects
desc: |
  An exact threshold for convergence of label frequencies
  when each dyadic interval has its own bound on the number
  of changes along one step.
tags: []
sources: []
id: L13806
statement: |
  For the shortcut T(2x)=x, T(2x+1)=3x+2 on positive
  integers take arbitrary integers 0<=m_a<=2^a for a>=0.
  Consider all labels f with at most m_a starts x in
  [2^a,2^(a+1)) satisfying f(x)!=f(Tx), for every a.
  All these labels have limiting distributions in total
  variation on uniform inputs through N as N tends to
  infinity if and only if sum_a sqrt(m_a/2^a) converges.
  If it diverges there is such a binary label whose
  averages have lower limit zero and upper limit one.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13734, L13756, L13779, L13790]
created: 2026-12-12T20:03:11Z
updated: 2026-12-12T20:14:50Z
---

# theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/_proof|_proof]]: Sum the square roots of the
  allowed fractions. A comparison starting partway along
  each segment controls the accumulated error.

[[theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/oscillation|oscillation]]: Choose sites at
  the ends of short rises. Arrange the trials by starting
  height and alternate the labels of successive groups.

***

**The sum of the square roots of the allowed fractions
decides whether every label has a limiting distribution.**
Even the locations of the dyadic intervals with a nonzero
allowance may be prescribed.

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. Call
$x$ a defect of $f$ if $f(x)\ne f(Tx)$. For $a=0,1,\ldots$
let $I_a=[2^a,2^{a+1})$. Prescribe arbitrary integers
$0\le m_a\le2^a$. Consider labels $f$ with at most $m_a$
defects in each $I_a$. The range can be any countable set.

If
$$
                       \sum_{a\ge0}\sqrt{m_a/2^a}<\infty ,
$$
the law of every such $f$ under uniform sampling through $N$
converges in total variation as $N\to\infty$. If the series
diverges, there is such an $f$ taking only the values zero
and one with
$$
 \liminf_{N\to\infty}\frac1N\sum_{x=1}^N f(x)=0,\qquad
 \limsup_{N\to\infty}\frac1N\sum_{x=1}^N f(x)=1 .
$$

For example, a bound $O(X/(\log X)^p)$ on the number of
defects through $X$ forces convergence for $p>2$. For $p=2$
there is full oscillation even with the smaller bound
$O(X/(\log X\log\log X)^2)$. Indeed take
$m_a=\lfloor 2^a/(a\log a)^2\rfloor$ for $a\ge2$. The
series diverges and the sum of these bounds through the
last dyadic interval is of the order of the last bound.

## Standing

Proved, tier 0, recorded by Plasma AI.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756]]
gives the joint comparison of the reverse digits and their
total length. We also use the linear range of excess digits
from [[theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/_proof|L13734, Step 0]].
The weak square tail in
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]]
bounds occupation of sparse sets. The local substitution
and the coupling down to a prescribed height are from
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790, Sections 1 and 2]].

**Scope.** The labels with oscillating frequencies can
change at a defect. The result does not decide whether a
label with no defects must be constant.

## How to verify

In the convergence proof, check the sum over times for
a single dyadic interval. The error of each comparison
must be summable over geometrically decreasing heights.
In the construction, count possible endpoints with
multiplicity, check that the trials do not overlap, and
check the conditioning on a parity word before comparing
visits in different groups.

## Roadmap

- [x] Prove convergence under the square-root sum.
- [x] Construct full oscillation for every divergent sum.
- [ ] Independent adversarial verification for tier 1.
- [ ] Determine which individual sets of defects force convergence.
