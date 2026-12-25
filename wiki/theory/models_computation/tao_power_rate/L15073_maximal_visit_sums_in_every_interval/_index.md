---
name: theory/models_computation/tao_power_rate/L15073_maximal_visit_sums_in_every_interval
desc: |
  The number of starts staying high and the sum of
  maximal first visit masses over a translated interval
  have a common saving of 0.093689.
tags: []
sources: []
id: L15073
statement: |
  For T(2u)=u,T(2u+1)=3u+2 on positive integers let t_y(x)
  be the first visit date including zero, P(y) the visitors
  and M(x) the least site visited. Take g=0.093689,
  W(y)=sup_X #(P(y) intersect [1,X])/X
  +sup_n sum_(x:t_y(x)=n) 1/x. Then for m,X>=1
  #{x<=X:M(x)>=m}<<X m^(-g), W(y)<<(min P(y))^(-g),
  sum_(y in I) W(y)<<Y^(1-g) for every interval I of
  Y consecutive positive integers and
  sum_(y>=Y) W(y)/y<<Y^(-g). Use L15072 and T1.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15072]
created: 2026-12-25T01:26:07Z
updated: 2026-12-25T01:26:07Z
---

# theory/models_computation/tao_power_rate/L15073_maximal_visit_sums_in_every_interval

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15073_maximal_visit_sums_in_every_interval/_proof|_proof]]: The image count bounds starts with little contraction.
Cut a path where its inverse multiplier, penalized
by time, first reaches its maximum.

***

**Each target may choose a separate date and cutoff.**
The estimate also holds at periodic targets because the
sum concerns first visits.

## Statement

Use $T(2u)=u,T(2u+1)=3u+2$ on positive integers. Write
$M(x)=\min_{i\ge0}T^ix$ and $t_y(x)$ for the first visit
to $y$, including date zero. Let $P(y)$ consist of all
visitors and put
$$
 m_y=\min P(y),\qquad
 W(y)=\sup_{X\ge1}\frac{\#(P(y)\cap[1,X])}{X}
          +\sup_{n\ge0}\sum_{x:t_y(x)=n}1/x .
$$
For $g=0.093689$, $X,m\ge1$ and every interval $I$ of $Y$
consecutive positive integers,
$$
 \begin{aligned}
 \#\{x\le X:M(x)\ge m\}&\ll X m^{-g},&
 W(y)&\ll m_y^{-g},\\
 \sum_{y\in I} W(y)&\ll Y^{1-g},&
 \sum_{y\ge Y} W(y)/y&\ll Y^{-g}.
 \end{aligned}
$$
The constants are ineffective.

## Standing

[[../library/freund_2026_delayed_parity/minima|Freund]]
uses a record of the penalized inverse multiplier. His
maximal weight allows repeated visits with a correction
factor and caps the corresponding supremum on cycles for
the last two sums. Here we take first visits and use
[[theory/g2_divergence/L15072_translated_images_with_two_orders/_index|L15072]]
and the residue estimate T1 at modulus three.
For first visit variation at one target see
[[theory/g2_divergence/L14423_first_visit_variation_by_minimum/_index|L14423]].

## How to verify

Read `floor_theorem` in
`paper/parts/p05_non_reaching_orbits/sparse_values.tex`.
That proof uses one pair order and reaches $g=0.0917$.
The proof here keeps more precision by using the three
vector bounds of L14098 through L15072.

## Roadmap

The same records label escaping starts by sites with
a summable reciprocal tail. They do not exclude one
exceptional site.
