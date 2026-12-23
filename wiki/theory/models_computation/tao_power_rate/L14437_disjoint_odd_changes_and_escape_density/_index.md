---
name: theory/models_computation/tao_power_rate/L14437_disjoint_odd_changes_and_escape_density
desc: |
  One odd change per octave across disjoint sets suffices to
  stop every escape. Extra cycles can persist. For more general
  odd changes, three sites per octave suffice to prevent uniform
  convergence of the endpoint power statistic to escape density.
tags: []
sources:
  - "J.-H. Evertse and R. G. Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), (1.1)"
id: L14437
statement: |
  On positive integers let T(2u)=u, T(2u+1)=3u+2 and D(x)=ceil(x/2).
  There are uniformly decidable pairwise disjoint sets R_j of odd
  integers above 1, j>=1, with decidable union containing at most
  one point of each [2^a,2^(a+1)), a>=0 integral. Each T_j equal to
  D on R_j and T elsewhere has only eventually periodic orbits.
  Every path using a changed step reaches 1 and every T_j cycle is
  a T cycle. Any finite change of T preserves existence or
  absence of escape. Every nonrepeating T orbit meets each
  R_j infinitely often, so any escape forces every R_j to be
  infinite. Every eventually periodic T orbit meets only finitely
  many R_j. There is no extra T cycle iff such a family exists
  with every T_j orbit reaching 1. For the constructed family
  there is no T escape iff
  sup over X>=1 of the fraction of positive x<=X ever visiting
  union_(j>=J) R_j under T tends to zero as J tends to infinity.
  For the x,5x comparison alone assume the rational Subspace
  Theorem at infinity, 2 and 3. Write p_C for the natural density
  of each T component under intersection of forward paths, p_1
  for the density reaching 1 and e for escape density.
  Take x uniform on the positive integers through X.
  Follow x and 5x under T_j through floor(5 log_2 X)
  inclusive from date zero. Write A_j(X) for the probability both
  visit 1 and B_j(X) for the probability they share any site at
  possibly different dates. For (A_j(X),B_j(X)) the iterated limit
  taking X to infinity first and then j to infinity is
  ((p_1+e)^2,(p_1+e)^2+sum_(extra cyclic C) p_C^2). In the reverse
  order it is (p_1^2,sum_(all C) p_C^2), counting escaping components
  separately. Each coordinate commutes iff there is no escape. The
  first coordinate with X first is 1 iff there is no extra cycle.
  Separately, there are computable maps F and F_j, j>=1,
  agreeing with T off a common decidable set of odd sites with
  at most three per dyadic interval as above. F_j equals F
  except for replacements by D on pairwise disjoint sets.
  F_j tends pointwise to F. All F_j paths are eventually
  periodic, while F has positive natural escape density xi.
  For integer b>=1 draw X with weights 1/x on 2^b<x<=3*2^b.
  Put theta=log_2 3, g=1-theta/2, N=floor(b/g), R=theta sqrt(N)/(2g),
  d=1/sqrt(R ln R), a=d ln R. For a map G put
  S(u)=sum_y Pr(G^N X=y)^u and
  P_b(G)=(4S(1+2d)-S(1+d)-3S(1+3d))/a.
  For P_b(F_j) taking b to infinity first and then j gives
  zero. The opposite order gives xi. Thus convergence to
  escape density fails to be uniform even among the F_j.
  [map: shortcut T and modified positive maps]
status: proved
tier: 0
depends_on: [L13806, L14084, L14086, L14130, L14131, L14132, L14133, L14138]
created: 2026-12-23T03:05:34Z
updated: 2026-12-23T03:18:23Z
---

# theory/models_computation/tao_power_rate/L14437_disjoint_odd_changes_and_escape_density

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14437_disjoint_odd_changes_and_escape_density/_proof|_proof]]: Reserve disjoint dyadic intervals by sending a path just below
a power of two onto the powers of two. Control the resulting
cycle labels first as one countable vector and then at a finite
entrance for each fixed map. Apply the construction to a
rule with a growing odd orbit to test uniformity.

***

**One change per dyadic interval across a whole family suffices
to make every orbit of every modified map eventually periodic.**

## Statement

### Disjoint replacements by rounded halving

Use $T(2u)=u$, $T(2u+1)=3u+2$ and $D(x)=\lceil x/2\rceil$
on positive integers. There are pairwise disjoint sets $R_j$ of
odd integers above one, $j\ge1$. Membership is decidable uniformly
in $j$ and also for the union, which contains at most one point in
each $[2^a,2^{a+1})$ for integers $a\ge0$. Put $T_j=D$ on $R_j$
and $T_j=T$ elsewhere.

Every $T_j$ orbit is eventually periodic. Any path using a changed
step reaches one. Each cycle of $T_j$ is a cycle of $T$.
An escape is an orbit tending to infinity, equivalently a
nonrepeating orbit. Any finite change of the map preserves
existence or absence of escape. Every $T$ escape meets every
$R_j$ infinitely often. In particular, if there is an escape,
all the $R_j$ are infinite. Each eventually periodic $T$ orbit
meets only finitely many of the sets.
A family with these properties in which every $T_j$ orbit reaches
one exists exactly when $T$ has no cycle other than $1,2$.

Write $\Pr_X$ for uniform sampling of a positive integer $x\le X$.
For this construction $T$ has no escape exactly when
$$
 \lim_{J\to\infty}\sup_{X\ge1}
 \Pr_X\left\{T^t x\in\bigcup_{j\ge J}R_j
               \text{ for some integer }t\ge0\right\}=0.
 \tag{1}
$$

### Two starts under rounded halving replacements

For this comparison assume the rational Subspace Theorem at
$\infty,2,3$. Two starts belong to the same $T$ component
if their forward paths intersect at possibly different dates.
Let $p_C$ be the natural density of component $C$, $p_1$ the
density reaching one and $e$ the density of escapes. Let
$\mathcal C_*$ be the components with an extra cycle.

Follow $x,5x$ under $T_j$ from date zero through
$\lfloor5\log_2 X\rfloor$ inclusive. Let $A_j(X)$ be the probability
both lists contain one and $B_j(X)$ the probability they intersect,
allowing different dates. Then
$$
\begin{aligned}
 \lim_{j\to\infty}\lim_{X\to\infty} A_j(X)&=(p_1+e)^2, &
 \lim_{X\to\infty}\lim_{j\to\infty} A_j(X)&=p_1^2,\\
 \lim_{j\to\infty}\lim_{X\to\infty} B_j(X)&=(p_1+e)^2+
                 \sum_{C\in\mathcal C_*}p_C^2, &
 \lim_{X\to\infty}\lim_{j\to\infty} B_j(X)&=\sum_C p_C^2 .
\end{aligned}
\tag{2}
$$
The last sum includes escaping components separately. In each
row the limits commute exactly when there is no escape. The first
limit in the first row equals one exactly when there is no extra cycle.

### A failure of uniformity for more general odd changes

There are computable maps $F,F_j$ on positive integers, $j\ge1$,
all agreeing with $T$ outside one decidable set containing at most
three odd sites and no even sites per dyadic interval. Each $F_j$
replaces $F$ by $D$ on its own set of odd sites, with these sets
pairwise disjoint. Thus $F_j\to F$ pointwise. Each $F_j$ has only
eventually periodic paths, but $F$ has positive natural escape
density $\xi_F$.

Use the sample of L14084 (1). For a positive integer $b$, draw
$X$ proportionally to $1/x$ on $2^b<x\le3\cdot2^b$. Put
$$
 \theta=\log_2 3,\quad g=1-\theta/2,\quad N=\lfloor b/g\rfloor,
 \quad R=\theta\sqrt N/(2g),\quad
 d=(R\ln R)^{-1/2},\quad a=d\ln R .
$$
For a map $G$ write $S(u)=\sum_y\Pr(G^N X=y)^u$ and set
$$
 P_b(G)=\frac{4S(1+2d)-S(1+d)-3S(1+3d)}{a}.
 \tag{3}
$$
Then
$$
 \lim_{j\to\infty}\lim_{b\to\infty}P_b(F_j)=0,\qquad
 \lim_{b\to\infty}\lim_{j\to\infty}P_b(F_j)=\xi_F>0.
 \tag{4}
$$
In particular $P_b(F_j)$ does not converge uniformly in $j$ to
the individual escape densities, all zero. This assertion needs
no assumption about the fate of any original orbit.

## What it says

Every original escape reaches one under every $T_j$. Any fixed
original cycle survives under all but finitely many $T_j$. The
left column of (2) groups the escaping mass with the basin of
one. The right column keeps the original components separate.

The maps in (4) exhibit a positive gap even if all original
orbits reach one. A bound on the number of changed sites per
dyadic interval cannot by itself control the error uniformly.

## What it does not give

The construction permits extra cycles. It does not prove (1),
justify exchanging the limits in (2), or produce an escape by
rounded halving alone. The map $F$ in (4) increases some odd
outputs above their ordinary values. No distinctness of the
$T_j$ is required.

## What was on file and what is new

L14086 gives a limit for each fixed sparse change and an
example preserving many early meetings. Here disjoint sets of
odd changes suffice to stop every escape. Applying the same
construction to a rule with positive escape density gives the
failure of uniformity in (4).
[[theory/models_computation/tao_power_rate/L14309_first_common_deadline_at_the_last_tilted_minimum/_index|L14309]]
gives common deadlines at $x,5x$ and further powers of five for
the original map. Formula (2) compares those two starts across
a sequence of modified maps.
[[theory/models_computation/tao_power_rate/L14371_five_and_six_equal_date_tests/_index|L14371]]
tests equal-date meetings under changes at even inputs and
[[theory/models_computation/tao_power_rate/L14373_flat_phase_residual_at_every_root_of_unity/_index|L14373]]
controls analytic residuals under output exchanges at odd inputs.

**The search behind "new".** The claim ledger and pending
statements were searched on 2026-12-23 for sparse changes, disjoint
odd replacements and endpoint powers. This comparison is internal.

## Standing

Proved at tier 0, recorded by Plasma AI. The construction and
two-start limits come from working notes on changes to odd steps.
Independent Astra readers examined the source argument separately
from its writer and this card's author. One Astra reader proposed
the application to endpoint powers and a second checked it.
The card's author derived the construction, truncations and
power comparison here, taking the stated inputs below as read
without rederiving them. These readings carry no verification tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14084_endpoint_information_and_moving_powers/_index|L14084]]
defines the endpoint statistic and
[[theory/models_computation/tao_power_rate/L14086_exact_windows_for_preserving_mergers/_index|L14086]]
gives its underlying profile and existence of escape density
for each fixed sparse modification.
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
gives a positive density of ordinary visitors to five for (4).
[[theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/_index|L13806]]
gives convergence in total variation for the countable labels
with at most one defect per dyadic interval.
[[theory/models_computation/tao_power_rate/L14130_first_hits_and_masses_of_tilted_minima/_index|L14130]]
gives tightness of the tilted minimum and component masses,
[[theory/models_computation/tao_power_rate/L14131_joint_landing_time_and_label/_index|L14131]]
controls the finite entrance times, and
[[theory/models_computation/tao_power_rate/L14133_density_from_the_least_invariant_element/_index|L14133]]
gives positivity for nonempty invariant sets.
[[theory/models_computation/tao_power_rate/L14138_marks_at_polynomial_arguments/_index|L14138]]
gives independence in the limit for fixed marks at $x,5x$.
All eight inputs are at tier 0. The last uses the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem (1.1)]]
over $\mathbb Q$ at $\infty,2,3$ to separate frequencies.
The library checked its statement only.

## How to verify

In the [proof](_proof.md), check intersections of the new
chain with its stem. For (2), check the countable vector law
and truncate the first changed site at fixed index. For (4),
check the two contributions of order $a$ for each power and
the common bound on changed sites.

## Roadmap

The estimates for each fixed map leave (1) open. Proving that
uniform visitor bound for $T$ would exclude escape.
