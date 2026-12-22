---
name: theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge
desc: |
  At gap slope two the real inverse section at every ternary unit
  has zero Hausdorff measure for length times one logarithm.
  A further iterated logarithm suffices for an interval bound.
tags: []
sources: []
id: L14031
statement: |
  For positive gaps g_i with running sums H_i put
  Y_k=sum_(i=1)^k 3^(i-1)2^(-H_i). At any ternary unit v take
  the real closure E of Y_k for finite lists with H_i>=2i at
  every prefix and Y_k=v mod 3^k. Write m=1+log_2(1/r).
  The Hausdorff measure of E for the gauge r m is zero.
  No probability on E gives all intervals of length 0<r<=1
  mass O(r m). There is one giving them all mass at most
  C r m log_2 log_2(16m), with C absolute.
  [map: positive shortcut and its odd returns]
status: proved
tier: 0
depends_on: [L13814, L14003, L14006, L14030]
created: 2026-12-17T03:34:07Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_proof|_proof]]: Bound the cost of all continuations at a cut, then cover
at a variable excess. A different law on the same tree
gives the interval estimate.

***

**One logarithm does not suffice for a single probability at
all scales.**

Use the critical section of
[[theory/models_computation/tao_power_rate/L14030_one_measure_for_critical_inverse_sections/_index|L14030]].
For $v\in\mathbb Z_3^\times$ admit positive integer gaps with
$H_i=g_1+\cdots+g_i\ge2i$ for every prefix and
$$
                Y_k=\sum_{i=1}^k 3^{i-1}2^{-H_i}
                       \equiv v\pmod{3^k}.
$$
Let $E(v)$ be the real closure of these offsets, including zero.
For ordinary positive odd $v$ the gaps are read backwards from
$v$ along odd returns of the positive shortcut.

Write $m=1+\log_2(1/r)$ and $g(r)=r m$ for small $r>0$. Then
$$
                     \mathcal H^g(E(v))=0.                     \tag{1}
$$
Thus there are interval covers of arbitrarily small maximum
diameter with arbitrarily small sum of $g$ of the diameters.
Summing over such covers rules out an interval bound $C_v r m$
for any probability on $E(v)$, even with a constant depending
on $v$. The covers may mix scales.

There is a probability $\mu_v$ on $E(v)$ such that for every
interval $I$ of length $0<r\le1$,
$$
                 \mu_v(I)\le C r m\log_2\log_2(16m)             \tag{2}
$$
with an absolute constant. This improves the positive estimate
of L14030.

## Roadmap

[[theory/models_computation/tao_power_rate/L14095_finite_measure_at_the_critical_gauge/_index|L14095]] gives finite positive
Hausdorff measure at the gauge $h(r)=r m\log_2\log_2(16m)$ in (2). Every gauge $o(h)$
gives zero measure, so summing over covers rules out an
interval bound of that smaller order.
These bounds on inverse words do not show that any given
positive start reaches one.
