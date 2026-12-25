---
name: theory/models_computation/tao_power_rate/L15053_the_first_correction_to_the_odd_count
desc: |
  The derivative of the density determines the leading
  departure from the binomial law or its analogue in
  ordinary time.
tags: []
sources: []
id: L15053
statement: |
  Use L15052 at p in (0,p_*), q=1-p, rho=1+ap. Sample a
  path with weights t^j, t=3p/q^(1+a). For the odd count J
  let Pi_K be the comparison law proportional to binomial
  masses b_(H,j)(p) at H=K-aj. At almost every unit root,
  sqrt K times total variation from Pi_K tends to
  sqrt(p q rho/(2 pi)) times abs(f'_p/f_p). The limit is
  positive on a set of positive measure. The mean is
  Kp/rho-apq/rho^2+(pq/rho) f'_p/f_p up to every inverse
  power of K. [map: shortcut and ordinary]
status: proved
tier: 0
depends_on: [L14506, L15052]
created: 2026-12-24T21:52:55Z
updated: 2026-12-24T21:52:55Z
---

# theory/models_computation/tao_power_rate/L15053_the_first_correction_to_the_odd_count

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15053_the_first_correction_to_the_odd_count/_proof|_proof]]: Stop the centered product martingales at the target cost.
Orthogonality bounds the total remainder and the first
term supplies the absolute error.

***

**The first derivative survives in the count distribution.**

## Statement

Use [[theory/models_computation/tao_power_rate/L15052_level_counts_for_two_clocks/_index|L15052]]
in either clock and either tree. For fixed $0<p<p_*$ put
$q=1-p$, $\rho=1+ap$. The reference $\Pi_K$ counts the ones
in independent bits of bias $p$ and costs $1+aB$, conditional
on hitting $K$ exactly. It is binomial when $a=0$. Sample
paths at the root with weight $(3p/q^{1+a})^j$. For almost
every ternary unit $y$ and every $A>0$ the mean odd count is

$$
    \mathbb E_y J=Kp/\rho-apq/\rho^2+
            \frac{pq}{\rho}\frac{f'_p(y)}{f_p(y)}
                          +O_{y,p,A}(K^{-A}).
$$

The total variation distance times $\sqrt K$ tends to
$\sqrt{pq\rho/(2\pi)}|f'_p(y)|/f_p(y)$, with error
$O_{y,p}(K^{-1/2})$ after scaling for shortcut time.
The limit is strictly positive on a set of positive measure.

## Standing

**Dependency roles.** L14506 gives the geometric gap law and
positivity almost everywhere on the units, needed when
normalizing the count. L15052 gives the expansion by summable
increments, the normalized count and its derivatives.
For $a=0$ in the pruned tree with $p=1/4$ compare Bobčík's
[[../library/bobcik_2026_exact_depth_asymptotics/theorems_1_1_and_1_2|binomial approximation]].
His error bound has every exponent below $1/25$. We use
his result for comparison only.

## How to verify

Read `ph_count_shift` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.
In ordinary time both the length and the count vary in
the comparison law.

## Roadmap

Positivity on a set of positive measure suffices to show
that the order of the error is needed. It does not identify
the coefficient at a prescribed integer.
