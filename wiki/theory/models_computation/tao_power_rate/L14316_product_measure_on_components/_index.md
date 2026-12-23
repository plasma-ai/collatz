---
name: theory/models_computation/tao_power_rate/L14316_product_measure_on_components
desc: |
  On each component the limiting law of the correction
  product is comparable to Hausdorff measure on its closed
  range, with absolute constants. On unions they have the
  same null sets. Escape forces mass in every sufficiently
  small annulus of the stated widths at one.
tags: []
sources: []
id: L14316
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on positive integers.
  Two starts belong to the same component when their
  forward orbits meet, allowing different dates. Multiply
  3u/(3u+1) over odd departures u before first visiting
  the least odd site of the eventual cycle, or forever
  when there is no cycle, to get q(x) from start x.
  Use binary logs. Let H be Hausdorff measure using
  diameters and h(r)=r sqrt(m log log(16m)) near zero,
  m=1+log(1/r). For every union A of components write
  K_A for the closure of q(A). The sum of unit atoms
  at q(x) over x<=X in A divided by X converges weakly
  to a measure mu_A of mass the natural density of A.
  On every Borel set E, H(E intersect K_A)<=B mu_A(E)
  and H(E intersect K_A)=0 iff mu_A(E)=0. For a single
  component C, mu_C(E)<=B H(E intersect K_C), with B
  absolute throughout. On every component C without a
  cycle, for each 0<alpha<2/3 and all sufficiently small
  r>0 depending on C and alpha, mu_C([1-r,1-alpha r])
  is at least c(alpha) r for some c(alpha)>0 independent
  of C. [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13814, L14006, L14313]
created: 2026-12-23T00:47:25Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14316_product_measure_on_components

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14316_product_measure_on_components/_proof|_proof]]: Exhaust an escaping component by visits to successive
odd sites. The tilted minimum controls the unused mass,
and the reciprocal tail controls the unused range.
Disjoint branches give the annulus bound.

***

**On each component the law of the correction product is
comparable to Hausdorff measure on the entire closed range.**
On escape the law gives mass at least proportional to $r$ on
$[1-r,1-\alpha r]$ for fixed $0<\alpha<2/3$ and small $r$.

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. A component
consists of starts whose forward paths meet, allowing different
dates. If the component contains a cycle, stop each path on its
first visit to the least odd site of that cycle, including time
zero. Otherwise call the component escaping and continue forever.
Put
$$
              q(x)=\prod_u\frac{3u}{3u+1},
$$
over the odd departure sites on the path from $x$,
excluding the stopping site. The empty product is one.

Use binary logs and Hausdorff measure $H$ with ordinary diameters,
$h(0)=0$ and gauge
$$
         h(r)=r\sqrt{m\log\log(16m)},\qquad m=1+\log(1/r)
$$
near zero. For a union $A$ of components let $K_A=\overline{q(A)}$.
There is weak convergence
$$
       \frac1X\sum_{\substack{x\le X\\x\in A}}\delta_{q(x)}
                  \ \Longrightarrow\ \mu_A .
$$
Each $\delta_u$ is a unit atom. All starts count, including even
ones. The total mass of $\mu_A$ is the natural density of $A$.

For an absolute $B$ and every Borel $E\subseteq\mathbb R$,
$$
 \begin{aligned}
 H(E\cap K_A)&\le B\mu_A(E),\\
 H(E\cap K_A)=0&\ \Longleftrightarrow\ \mu_A(E)=0 .
 \end{aligned}                                                   \tag{1}
$$
For every single component $C$ the reverse bound also holds
with an absolute constant,
$$
                      \mu_C(E)\le B H(E\cap K_C).                 \tag{2}
$$
For each $0<\alpha<2/3$ there is a $c_\alpha>0$ such that on
every escaping component $C$,
$$
              \mu_C([1-r,1-\alpha r])\ge c_\alpha r               \tag{3}
$$
for all sufficiently small $r>0$. The threshold can depend on
$C$ and $\alpha$.

## What it says

The $H$-measure of $K_C$ is comparable to the component density.
By (2) the annuli in (3) also contain at least $c_\alpha r/B$
of this Hausdorff measure. The [proof](_proof.md) uses separate
predecessors joining the same escaping orbit at successive odd
sites. Their visitor sets are disjoint.

## What it does not give

The comparison gives no exact proportionality. The reverse
estimate (2) is per component. In (1) the argument allows
overlap between closed ranges. There is no upper estimate
contradicting (3) and no exclusion of escape or extra cycles.

## Comparison

L13826 gives Lebesgue nullity for the closed product range.
L13863 treats the law in the basin of one. The propositions
“The law on a component” and “Support and dimension on escape”
in the backward tree part of the paper give weak convergence
on escape and a null set test for the larger gauge
$r(1+\ln(1/r))$. L14313 compares both measures for first
visits to a fixed target. Here the target can advance along
an escaping orbit. The comparison survives this limit with
absolute constants, and (3) gives a local mass requirement.

## Standing

Proved, tier 0, recorded by Plasma AI. The statement and
argument come from working notes on product distributions
and strict inverse paths. Two Astra readers independent of
the writers and the card's author reconstructed and challenged
the comparison and the annulus argument. The card's author
derived (1) to (3) using nested visitor sets and strict
arrivals, taking the following tier 0 inputs as stated.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14313_hausdorff_measure_of_first_visits/_index|L14313 (1)]]
supplies the uniform comparison at a fixed target. Its
conditional intersection test is unused.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a),(b)]]
controls the omitted mass and adds component densities.
[[theory/g2_divergence/L14006_first_entry_clocks/_index|L14006, proof Section 3]]
bounds the reciprocal tail on distinct paths, controlling
the products added by closure.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]]
gives the density of odd strict arrivals in (3).

## How to verify

Check the dilation of the first-visit law and the separate
cost of taking closures. In (3) check strictness of the
one-step comparison somewhere on each tail, the two choices
of predecessor and the direction of the weak limit inequality
on the closed interval. No computation is needed.

## Roadmap

For any union containing an escaping component, (3) gives
the same lower bound for the union's law. An upper bound
of smaller order along a sequence of radii would rule out
such a component in that union.
