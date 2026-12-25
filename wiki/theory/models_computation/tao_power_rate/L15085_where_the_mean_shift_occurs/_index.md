---
name: theory/models_computation/tao_power_rate/L15085_where_the_mean_shift_occurs
desc: |
  At a fixed total the mean bias through a fraction r
  of the word tends to 1-r times the shift in the mean
  when the number of observed bits tends to infinity.
tags: []
sources: []
id: L15085
statement: |
  Assume L15083. In shortcut time put b_t(y) equal to
  the infinite depth limit of the excess over p of
  the probability of a one at inverse position t.
  It exists uniformly on unit roots, is O(E(t)) and sums to h(y).
  With the central total fixed, (1) and (2) below hold
  uniformly on the units in both trees. The signed average
  of b_t on one trit is given by (3).
  [map: shortcut and ordinary]
status: proved
tier: 0
depends_on: [L15076, L15077, L15083]
created: 2026-12-25T03:00:54Z
updated: 2026-12-25T03:00:54Z
---

# theory/models_computation/tao_power_rate/L15085_where_the_mean_shift_occurs

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15085_where_the_mean_shift_occurs/_proof|_proof]]: Differentiate the comparison for a marked position
at twice its depth. Then use the central expansion
near the root and the projected law farther away.

***

**The unconditioned bias is concentrated near the root.
At fixed total the correction is $-h(y)/H+o(1/H)$ where
$E(t)=o(1/H)$. The summed error is controlled by (2).**

## Statement

Use [[theory/models_computation/tao_power_rate/L15083_counts_and_scattered_bits/_index|L15083]]
with $p=1/4$, $v=pq$, $q=3/4$, $h=vF_1/F_0$.
Take $B_t$ to be the $t$th bit from the root, starting
at one. Write $M_t$ for the count through $t$. In
shortcut time let
$$
 b_t(y)=\lim_{H\to\infty}(\Pr_y(B_t=1)-p)
$$
using equal weights at depth $H$ without conditioning.
For each $t$ the limit exists uniformly on the unit
roots in the full and pruned trees, with the same value.
Then $b_t=O(E(t))$ and $\sum_{t\ge1} b_t=h$.

For the central total $M_H=j$ of L15083 take $x=j/H$ and
$R_t=\Pr_y(B_t=1\mid M_H=j)$. Uniformly in the unit root
and either tree,
$$
 R_t-x=-h(y)/H+O(E(t)+H^{-3/2}\ln H),\tag{1}
$$
$$
 \sum_{t=1}^H|R_t-x-b_t(y)+h(y)/H|\ll H^{-1/2}\ln H .\tag{2}
$$
At any $t\to\infty$ up to $H$ this gives
$\mathbb E_y(M_t\mid M_H=j)-tx=(1-t/H)h(y)+o(1)$.
With $\lambda$ additive Haar probability,
$$
 \int_{y\equiv(-1)^t\bmod3} b_t(y)F_0(y)\,d\lambda(y)
                 =3q^{t-1}/28.\tag{3}
$$

## Standing

Use the signed input of L15075 through L15083. The mean
comparison of L15076 alone controls only the sum of the
marginal biases.

## How to verify

See `ph_bit_bias` and `ph_signed_trit` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.
Retain the total when differentiating the unnormalized
measures, before forming any quotients.

## Roadmap

There is no uniform error $O(1/H)$ for an individual
bit just after an arbitrarily slowly growing cut. At
$t=m+1$, (3) gives a unit with $b_t\ge 3q^m/28$.
Take $H$ arbitrarily large at each fixed $m$ and
$j=H/4$. The conditional probability at this unit
then tends to $p+b_t$. The same example rules out (3)
of L15083 for the projection onto
$\lfloor(\eta/2)\ln^2 m\rfloor$ consecutive bits from
that position, using $H\ge q^{-2m}$ large enough.
