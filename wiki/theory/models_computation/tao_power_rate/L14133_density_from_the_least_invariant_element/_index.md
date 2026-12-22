---
name: theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element
desc: |
  The least member of any nonempty invariant set gives a
  reciprocal lower bound for its natural density, using the
  predecessor constant. This includes every component.
tags: []
sources: []
id: L14133
statement: |
  Use T(x)=x/2 for even positive x and (3x+1)/2 for odd x.
  Take the same absolute c>0 as in L14132. For every nonempty
  set B of positive integers with x in B iff T(x) in B for
  all x>=1, d(B)=lim_(X->infinity) #(B intersect [1,X])/X
  exists and d(B)>=c/(2 min B). In particular, for every
  component C, d(C)>=c/(2 min C). Two starts are in the same
  component if their orbits meet at possibly different
  nonnegative integer times. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14132]
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

# theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_proof|_proof]]: The minimum is odd. Its successor is prime to three, is at
most twice the minimum and has all its predecessors in the set.

***

**The least member of a nonempty invariant set bounds its
natural density from below.**

## Statement

Let $T(2x)=x$ and $T(2x+1)=3x+2$ on the positive integers.
Use the absolute constant $c>0$ of
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]].
For every nonempty set $B$ of positive integers satisfying
$x\in B\iff Tx\in B$ for every $x\ge1$, the natural density
exists and satisfies
$$
 d(B)=\lim_{X\to\infty}\frac{\#(B\cap[1,X])}{X}
       \ge\frac{c}{2\min B}.
$$
Two starts belong to the same component if their orbits meet,
possibly at different nonnegative integer times. For each
component $C$ with $m_C=\min C$ we have $d(C)\ge c/(2m_C)$.

## What it says

Every component has positive density. Since one returns to
itself after two steps, every member of its component reaches
one. A start missing one would therefore give a whole component
of positive density missing one.

## What it does not give

The bound does not decide whether another component exists.
Closure under forward steps alone would allow the set
$\{1,2\}$, of density zero.

## What was on file and what is new

L13778 gives natural density for invariant sets via tilted
minima. L13861 also records positivity for nonempty invariant
sets. For the case of starts missing one, see
[[../library/mazur_2026_positive_lower_density_predecessors/corollary_1_2|Mazur's lower-density dichotomy]].
The formula here retains the same constant as the uniform
predecessor count.

## Standing

Proved, tier 0. This is `theorem_b_densities` (2) in
`paper/parts/front_matter/introduction.tex`. The [proof](_proof.md)
derives the bound from one step at the minimum.

**Dependency roles.** The paper's `landing_law` (d) gives
existence of the mean for the invariant indicator.
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
gives the density bound at the successor of the minimum.

## How to verify

Allow the minimum itself to be divisible by three. Check
coprimality at the next site, then apply invariance backwards
from that site to every predecessor.

## Roadmap

The bound is proved for all nonempty invariant sets.
