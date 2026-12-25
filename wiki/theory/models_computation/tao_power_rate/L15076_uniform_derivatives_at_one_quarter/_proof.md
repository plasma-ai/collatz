---
name: theory/models_computation/tao_power_rate/L15076_uniform_derivatives_at_one_quarter/_proof
desc: |
  Bound each increment by using the last trit jointly
  with the total. Fixed derivatives cost only a polynomial
  in the depth.
tags: []
sources: []
created: 2026-12-25T01:52:17Z
updated: 2026-12-25T01:52:17Z
---

# theory/models_computation/tao_power_rate/L15076_uniform_derivatives_at_one_quarter/_proof

***

For [[theory/models_computation/tao_power_rate/L15076_uniform_derivatives_at_one_quarter/_index|L15076]]
## Changes at a single date

Use the full density $D^0_{m,i}$ and write
$$
 \Delta_{m,i}=D^0_{m,i}
  -(1-i/m)D^0_{m-1,i}-(i/m)D^0_{m-1,i-1}
$$
for $m\ge1$, with $\Delta_{0,0}=1$ and impossible entries
zero. Put $R_{m,i}=D^{\rm pruned}_{m,i}-D^0_{m,i}$.
The unpruned mass at count $i$ in L15075 is precisely
$b_{m,i}(p)D^0_{m,i}$. Pruning removes the zero trit
and multiplies by $3/2$. Appending a doubling multiplies
each mass by $q$. Appending an odd step multiplies by
$q$ on trit two, and otherwise gives zero. Thus L15075
at one trit and $p=q/3$ imply
$$
        \sum_i b_{m,i}(p)(|\Delta_{m,i}|+|R_{m,i}|)
           \ll E(m)
$$
uniformly. In applying L15075 to the increments we use
depth $m-1$. A fixed number of derivatives on the weights
costs a polynomial factor, absorbed in a smaller positive
constant $c$ in $E$.

## Continuous limits

The series $F_d=\sum_{m,i} b_{m,i}^{(d)}(p)\Delta_{m,i}$
converges uniformly and each summand is locally constant.
The proof of L15052 identifies the series almost everywhere.
In $Z_K(u)$ the full series truncated at $m+ai\le K$
has the factor $U_{K-m-ai}(u)$ on each summand, where
$U_l=1$ in shortcut time and
$U_l=(1-(-u)^{l+1})/(1+u)$ in ordinary time by conditioning
on one bit. For $m\le K/4$ this differs from $(1+au)^{-1}$
by exponentially little up to all fixed derivatives at
$p$. Larger indices and all pruning errors cost $O_d(E(K))$
by summation. This proves the assertion on derivatives.

The first doubling gives $F_0(y)\ge qF_0(2y)\ge0$ in
shortcut time. A zero at a unit would force vanishing
on all units by continuity since two generates each group
of units modulo $3^n$. This contradicts the unit mass
of $f_p$. The minimum on the compact unit group is positive.

## Mean and variation

At $H+aj=K$, the logarithmic derivative of the binomial
weight is $(\rho j-Kp)/(pq)$. Apply the first two
derivative estimates to get the mean. For variation
use the proof of L15053. Its stopped martingale bound
at the single chosen bias uses summability of the above
increments and pruning differences with any polynomial
factor in $m$, now uniform over all roots. Hence
$$
  \sum_{H+aj=K}b_{H,j}
   |D_{H,j}-F_0-(j/H-p)F_1|\ll K^{-1}.
$$
The normalizer is bounded below on the units. The variation
therefore equals
$|F_1/F_0|\mathbb E_{\Pi_K}|j/H-p|/2+O(K^{-1})$.
The expectation in L15053 depends only on $a,p,K$.
Its leading term is $\sqrt{2pq\rho/(\pi K)}$, with
error $O(K^{-3/2})$ for $a=0$.
