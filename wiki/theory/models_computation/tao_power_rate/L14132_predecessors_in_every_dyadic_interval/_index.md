---
name: theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval
desc: |
  Every interval (X/2,X] with X at least the target y contains
  at least cX/y predecessors when y is prime to three.
  A multiple of three has only its successive doubles and itself.
tags: []
sources: []
id: L14132
statement: |
  On positive integers let T(x)=x/2 for even x and (3x+1)/2
  for odd x. Put P(y)={x>=1 : T^n x=y for some integer n>=0}.
  For every positive integer y the natural density
  d(y)=lim_(X->infinity) #(P(y) intersect [1,X])/X exists.
  There is an absolute c>0 such that for every positive integer
  y prime to 3 and every real X>=y, at least cX/y elements of
  P(y) lie in (X/2,X], and d(y)>=c/y. For every positive y
  divisible by 3, P(y)={2^j y : j an integer >=0} and d(y)=0.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14134]
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

# theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_proof|_proof]]: Use the first visits with no class restriction at large X/y
and a power of two times the target at bounded X/y. The
predecessor indicator has at most one defect.

***

**For targets $y$ prime to three, one lower bound of order
$X/y$ holds on every interval $(X/2,X]$ with $X\ge y$.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on the positive integers. For every
positive integer $y$ put
$$
 P(y)=\{x\ge1:T^n x=y\text{ for some integer }n\ge0\}.
$$
The natural density $d(y)=\lim_{X\to\infty}\#(P(y)\cap[1,X])/X$
exists. There is an absolute $c>0$ such that for every $3\nmid y$
and every real $X\ge y$,
$$
 \#\bigl(P(y)\cap(X/2,X]\bigr)\ge cX/y,\qquad d(y)\ge c/y .
$$
If $3\mid y$, then $P(y)=\{2^jy:j\ge0\}$ with $j$ integral,
and $d(y)=0$.

## What it says

Even and periodic targets are included. Each start counts once,
including the target itself at time zero. The interval bound
allows $y$ to vary with $X$.

## What it does not give

The density limit holds for each fixed target. The lower bound
gives neither a uniform rate of convergence to that limit nor
the density of starts reaching one.

## What was on file and what is new

L13782 and L13795 give first visits for odd starts and odd
targets prime to three on the Syracuse and ordinary clocks.
[[../library/mazur_2026_positive_lower_density_predecessors/theorem_1_1|Mazur's Theorem 1.1]]
gives positive lower density for each fixed target prime to
three under the ordinary map. The
[[../library/rstation_2026_uniform_linear_lower_bound_predecessor_counts/_index|preprint of fourier_wren, Theorem 1]]
states the uniform cumulative bound. As explained in
`paper/parts/front_matter/related_work.tex`, `sec:related_work`,
its argument also gives the dyadic count. Distinct odd predecessors
through $X$ lift to distinct starts in $(X/2,X]$ by repeated
doubling, since they have distinct odd parts. Valbuena and
Leen give density results for fixed targets.

## Standing

Proved, tier 0. This is `theorem_b_densities` (1) in
`paper/parts/front_matter/introduction.tex`. The [proof](_proof.md)
derives the uniform count at all ratios and the density conclusions.

**Dependency roles.** Only the modulus-one case of
[[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134]]
is used for large $X/y$. It needs no Subspace Theorem. The
accompanying paper proves `landing_law` (d) for bounded functions
unchanged by a step outside a fixed finite set. This gives the
density limit independently of the lower count.

## How to verify

Check the hypotheses of the modulus-one estimate, then the open
left endpoint for the single start used at bounded ratios.
For the limit check invariance of the indicator away from $y$.

## Roadmap

The interval and density bounds are proved.
