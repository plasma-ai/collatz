---
name: theory/models_computation/tao_power_rate/L15076_uniform_derivatives_at_one_quarter
desc: |
  Every fixed derivative of the normalized level size
  has a uniform limit at bias one quarter, in either tree
  and with either clock.
tags: []
sources: []
id: L15076
statement: |
  Under the signed input of L15075, use L15052 at p=1/4.
  Every d-th derivative of f_p has a continuous version F_d
  there. In either tree and clock the d-th derivative at p
  of Z_K(u) differs from that of
  sum_(i<=d) F_i (u-p)^i/i! divided by 1+au by
  O_d(exp(-c ln^2(K+2))) uniformly in the ternary root.
  On the units F_0 is bounded below by a positive constant.
  The mean and variation estimates of L15053 hold uniformly
  with F_0,F_1. [map: shortcut and ordinary]
status: proved
tier: 0
depends_on: [L15052, L15053, L15075]
created: 2026-12-25T01:52:17Z
updated: 2026-12-25T01:52:17Z
---

# theory/models_computation/tao_power_rate/L15076_uniform_derivatives_at_one_quarter

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15076_uniform_derivatives_at_one_quarter/_proof|_proof]]: Bound each increment by using the last trit jointly
with the total. Fixed derivatives cost only a polynomial
in the depth.

***

**The quarter bias gives equal weights in shortcut time
and weight $(4/3)^j$ in ordinary time.**

## Statement

Use [[theory/models_computation/tao_power_rate/L15052_level_counts_for_two_clocks/_index|L15052]]
for $n_{H,j},D_{H,j},b_{H,j}(u),Z_K(u)$ with $H+aj=K$.
Here $a=0$ in shortcut time and $a=1$ in ordinary time.
Write $p=1/4,q=1-p,\rho=1+ap$. Under the signed input in
[[theory/models_computation/tao_power_rate/L15075_leaf_residues_given_the_history_of_counts/_index|L15075]]
there are continuous versions $F_d$ of the derivatives
$\partial_p^d f_p$ at this value of $p$. Uniformly over
all ternary roots, in the full and pruned trees,
$$
 Z_K^{(d)}(p)=
 \left.\frac{d^d}{du^d}\left(
    \frac{\sum_{i=0}^d F_i(u-p)^i/i!}{1+au}\right)\right|_{u=p}
       +O_d(E(K)),
 \quad E(K)=\exp(-c\ln^2(K+2))
$$
for each fixed $d\ge0$. On the units $\inf F_0>0$.
For the odd count $J$ at a unit and the comparison law
$\Pi_K$ in [[theory/models_computation/tao_power_rate/L15053_the_first_correction_to_the_odd_count/_index|L15053]],
put $h=pqF_1/F_0$. Then uniformly on the units,
$$
 \begin{aligned}
 \mathbb E J&=Kp/\rho-apq/\rho^2+h/\rho+O(E(K)),\\
 \sqrt K\,d_{\rm TV}(\mathcal L(J),\Pi_K)
     &=\sqrt{pq\rho/(2\pi)}\,|F_1/F_0|+o(1).
 \end{aligned}
$$
In the shortcut tree the last remainder is $O(K^{-1/2})$.

## Standing

[[../library/bobcik_2026_uniform_exact_depth_limits/limits|Bobčík]]
gives the limit, sharp correction and higher expansion
at all integer units in the pruned shortcut tree. The
density here uses additive Haar probability, so the
limit of $(3/4)^H$ times the pruned count is $2F_0/3$.
The estimates include earlier visits. No differentiability
on a common neighborhood at every root is asserted.

## How to verify

See `ph_all_units` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.
Use $u$ in the binomial probabilities and keep the
finite word counts fixed when differentiating.

## Roadmap

The same functions give a local polynomial for the
density at a fixed central count.
