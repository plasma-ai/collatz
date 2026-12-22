---
name: theory/g2_divergence/L14098_fewer_images_by_changing_pair_order
desc: |
  A change of pair order at a contact and two entropy
  penalties bound the image exponent for a common schedule
  strictly below 0.906311.
tags: []
sources: []
id: L14098
statement: |
  Let T(2v)=v, T(2v+1)=3v+2, with binary logs. For K,m
  positive integers and delta>0, let I(K,delta,m) be the
  largest number of distinct endpoints of positive paths
  y_(i+1)=T(y_i)+c_i of length Km from 1<=y_0<=2^m with one
  common integer schedule of cost sum log(1+|c_i|)<=delta m.
  Then alpha=inf_(K,delta) limsup_m log I(K,delta,m)/m
  is strictly below 0.906311. Thus L13886 (D) holds with
  a=0.906311 even without the additive exponent loss at each
  fixed 0<u<1. Uniformly on finite simple uncorrected paths
  the number of sites at most X is O(X^xi) for some xi<a.
  In L14035 the sum over equal odd return classes of the
  reciprocal square mass to power 0.4531555 converges.
  Use the finite-place rational Subspace Theorem and the
  three integer vector checks.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13886, L14035]
created: 2026-12-18T04:50:07Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14098_fewer_images_by_changing_pair_order

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_proof|_proof]]: Use different moments before and after a contact.
Two matchings charge the gain in different parts of the path.

[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/evidence/_index|evidence/]]: Check the three integer vector bounds
and the exponent comparisons.

***

The full common-schedule exponent in
[[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_proof|L13886 (E)]]
is **strictly below $0.906311$**. This improves $0.90679804$.
The estimate is uniform over the height profiles of the paths.

## Statement

Use binary logarithms. Put $T(2v)=v$, $T(2v+1)=3v+2$.
Write $I(K,\delta,m)$ for the largest number of distinct endpoints
of positive integer paths
$$
  1\le y_0\le2^m,\qquad y_{i+1}=T(y_i)+c_i,\qquad
  \sum_{i<Km}\log(1+|c_i|)\le\delta m
$$
at date $Km$, maximizing over **one common** integer schedule
$(c_i)$. For positive integers $K,m$ and real $\delta>0$ put
$$
 \alpha=\inf_{K,\delta}\limsup_{m\to\infty}
              m^{-1}\log I(K,\delta,m),\qquad a_0=0.906311 .
$$
Then $\alpha<a_0$. This uses the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
and the three computer-assisted integer bounds in the proof.
The constants for the following consequences are ineffective.

* **Adaptive corrections.** For every fixed $0<u<1$ there
  are $A,\delta>0$ such that at most $O_u(X^{1-(1-a_0)u})$
  starts $x\le X$ admit a positive path from $x$ staying at
  least $x^u$ through $\lceil A\log x\rceil$ steps with cost
  at most $\delta\log x$. Here each start may have its own
  schedule. For $u=1/2$ the exponent is $0.9531555$.
* **Sparse visits.** On any finite segment of distinct positive
  states under $T$, at most $O(X^\xi)$ sites are at most $X$,
  for some fixed $\xi<a_0$. In particular every infinite
  nonrepeating positive path has $\sum_i y_i^{-a_0}<\infty$.
* **Equal odd return classes.** Write $S$ for odd return.
  Group positive odds by $b\sim b'$ if $S^j b=S^j b'$ for
  some common $j\ge0$. For $p_*=0.4531555$,
  $$
          \sum_{\mathcal D}
          \left(\sum_{b\in\mathcal D} b^{-2}\right)^{p_*}<\infty .
  $$
  The outer sum ranges over all classes, including those
  entering cycles.

## Inputs and limits

[[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_index|L13886]]
supplies the norm induction, limiting profile, separation and
graph inequalities, and the passage from images to adaptive
descent. The new estimates change the orders within the pair
count and retain curvature on both matched alphabets.
[[theory/models_computation/tao_power_rate/L14035_meetings_at_positive_odd_count_differences/_proof|L14035]]
supplies the summation by the first tilted minimum.
A visit bound on one segment alone would not count these minima
across all components.

## Roadmap

The estimate still allows a fixed exceptional start. It gives no
lower bound on actual meetings and rules out neither escape nor
extra cycles.
