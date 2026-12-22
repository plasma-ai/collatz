---
name: theory/models_computation/tao_power_rate/L14095_finite_measure_at_the_critical_gauge
desc: |
  The critical inverse sections have finite positive Hausdorff
  measure at the gauge given by the interval bound in L14031.
tags: []
sources: []
id: L14095
statement: |
  At a ternary unit v take the real closure E(v) of finite
  offsets Y=sum_(i=1)^k 3^(i-1)2^(-H_i), where H_i are strictly
  increasing positive integers with H_i>=2i and Y=v mod 3^k.
  For m=1+log_2(1/r) and h(r)=r m log_2 log_2(16m), the
  Hausdorff h-measure of E(v) is bounded above and below by
  positive absolute constants. Every gauge o(h) gives zero.
  [map: positive shortcut and its odd returns]
status: proved
tier: 0
depends_on: [L13804, L13814, L14031]
created: 2026-12-18T01:51:17Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14095_finite_measure_at_the_critical_gauge

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14095_finite_measure_at_the_critical_gauge/_proof|_proof]]: Use two fluctuations of the inverse walk. The first
protects the path above the barrier. The second supplies
many nearby histories to pay for one interval.

***

Use the section of
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_index|L14031]].
For a ternary unit $v$ take the real closure $E(v)$ of
$$
 Y_k=\sum_{i=1}^k 3^{i-1}2^{-H_i},\qquad Y_k\equiv v\bmod 3^k,
 \qquad H_i\ge 2i
$$
over all finite strictly increasing lists of positive integers.
Put $m=1+\log_2(1/r)$, $L(s)=\log_2\log_2(16s)$ and
$h(r)=r m L(m)$ near zero. Uniformly in $v$,
$$
               0<c\le\mathcal H^h(E(v))\le C<\infty .
$$
The lower bound follows by summing the interval estimate of
L14031 (2) over covers. The proof gives the upper bound.
Consequently the gauge $r m L(m)^a$ gives zero measure for
every $a<1$ and infinite measure for every $a>1$. Indeed the
ratios to $h$ tend to zero and infinity respectively, uniformly
below a vanishing mesh. The same argument gives zero for every
gauge $o(h)$.

## Roadmap

These bounds do not compute the measure or decide membership
of an individual prescribed path.
