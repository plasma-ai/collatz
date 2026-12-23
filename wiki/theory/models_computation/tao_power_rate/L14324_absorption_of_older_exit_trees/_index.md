---
name: theory/models_computation/tao_power_rate/L14324_absorption_of_older_exit_trees
desc: |
  Count even insertions that join an old exit tree to a component
  containing its final minimum. For selected components the share
  of such insertions is proportional to reciprocal mass. The law
  allows a component missing one to absorb a positive share.
tags: []
sources: []
id: L14324
statement: |
  On positive integers use T(2a)=a and T(2a+1)=3a+2. For b<=n
  let G_b(n) be the weak component of b with both ends of each
  edge in [1,n]. For integer X>=3 let M_X be the set of minima
  of the components at X. For b in M_X set V_b=sum 1/x over
  x>=3 in G_b(X). For real 2<=R<=X^0.045 let N_b count even u
  in (X/2,X] such that b<u, u/2 lies in G_b(u-1) and G_b(u)
  contains a member <=u/R outside G_b(u-1). Let A count even u
  in (X/2,X] reached from some positive x<=u/R in at most
  I=floor(0.91 log_2 X) steps with at most floor(I/log_2 3)
  odd departures and all earlier sites <u. For independent fair
  bits with partial sums J_i put kappa=Pr(3^J_i/2^i<2 for every
  i>=1). Then A is comparable to X/R^2 uniformly as X tends to
  infinity. Assuming the finite-place rational Subspace Theorem,
  sum over b in B of abs(N_b/A-kappa V_b/ln X) tends to zero
  uniformly in R and all subsets B of M_X of size at most X^0.001,
  allowing selection after observing the paths. [map: shortcut T]
status: proved
tier: 0
depends_on: [L3903, L13778, L13794, L13841, L14059, L14150, L14192]
created: 2026-12-23T00:37:47Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14324_absorption_of_older_exit_trees

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14324_absorption_of_older_exit_trees/_proof|_proof]]: Count incoming paths by ternary classes. After a fixed binary
prefix, compare the continuation from half the insertion height
with an unrestricted interval. Bound early exits separately on
the forward orbits of the selected minima.

***

**A component carrying a positive share of the reciprocal mass
must repeatedly absorb trees that started far below their exits.**

## Statement

Use the shortcut map $T(2a)=a$, $T(2a+1)=3a+2$ on positive
integers. Keep the edges with both ends in $[1,n]$ and write
$G_b(n)$ for the weak component of $b\le n$. At a final integer
cutoff $X\ge3$ let $\mathcal M_X$ be the set of component minima.
Include the component of one. For $b\in\mathcal M_X$ put
$$
 V_b=\sum_{\substack{x\in G_b(X)\\x\ge3}}\frac1x .
$$

Fix real $2\le R\le X^{0.045}$. Let $N_b=N_b(X,R)$ count even
integers $X/2<u\le X$ for which
$$
 b<u,\qquad u/2\in G_b(u-1),\qquad
 \min\big(G_b(u)\setminus G_b(u-1)\big)\le u/R .
$$
The test uses the component of the same $b$ immediately before
and after the insertion of $u$.

Define $A=A(X,R)$ by a separate test on the incoming path alone.
Write $J_s(x)$ for the number of odd departures in $s$ steps,
$I=\lfloor0.91\log_2 X\rfloor$ and $K=\lfloor I/\log_2 3\rfloor$.
Count each even $u\in(X/2,X]$ once if some positive integer
$x\le u/R$ and some $1\le s\le I$ satisfy
$$
 T^s x=u,\qquad J_s(x)\le K,\qquad T^i x<u\quad(0\le i<s).
$$
There is no time or odd count cap in $N_b$.

Let $J_i$ without an argument be the sum of the first $i$
independent fair bits. Put
$$
 \kappa=\Pr\big(3^{J_i}2^{-i}<2\text{ for all }i\ge1\big).
$$
Uniformly in $R$ as $X\to\infty$, $A\asymp X/R^2$. Assuming
the finite-place rational Subspace Theorem, we have
$$
 \sum_{b\in\mathcal B}
 \left|\frac{N_b}{A}-\kappa\frac{V_b}{\ln X}\right|=o(1)
                                                               \tag{1}
$$
uniformly in $R$ and all $\mathcal B\subseteq\mathcal M_X$ with
$|\mathcal B|\le X^{0.001}$. The selection can use all the paths.

## What it says

At each counted insertion an old component that exited at $u$
joins the component of $b$ by the edge from $u$ to $u/2$.
Its least member alone adds at least $R/X$ in reciprocal weight
for large $X$. In the fair multiplier walk starting at $u/2$,
the probability of staying below $u$ is $\kappa\ge1/2$.

If a positive start misses one, take the least member $b$ of
its component in the full graph. Then $b>1$ and for this fixed
$b$ the estimate forces $N_b\gg_b X/R^2$ throughout the range
at every large cutoff. At $R=X^{0.045}$ this gives at least
a constant times $X^{0.91}$ distinct mergers.

## What it does not give

The error in (1) is absolute. It need not be small relative
to the mass of a particular small component. The estimate
allows both an escape and an additional cycle.

## Comparison

[[theory/models_computation/tao_power_rate/L14187_mass_of_stopped_components/_index|L14187 (1)]]
counts components above a mass threshold at a single cutoff.
[[theory/models_computation/tao_power_rate/L14192_transport_of_filtered_reciprocal_masses/_index|L14192 (1)]]
compares filtered masses after continuing exits between two
cutoffs. Here each merger is counted at the insertion where it
occurs, subject to a bound on the minimum of the incoming tree.

## Standing

Proved, tier 0, recorded by Plasma AI. The statement and argument
come from a working text on mergers at successive cutoffs. Two
Astra readers, separate from the writer and the card's author,
independently derived and challenged the estimate, including
the conditioning after the incoming test and the range of
selection. The card's author derived the count, the allocation
and the fixed component consequence in the [proof](_proof.md).
The cited estimates are taken at tier 0 without rederiving
their proofs. No independent verification record is filed.

**Dependency roles.**
[[theory/g1_tower/L3903_word_conditioned_conductor_measure/_index|L3903]]
bounds the fraction of ternary classes admitting an inverse
path of large multiplier. The first crossing and second moment
estimates in the proof of
[[theory/g2_divergence/L14059_moving_heights_before_first_contact/_index|L14059]]
give the lower bound using only its elementary argument.
[[theory/models_computation/tao_power_rate/L13841_entropy_of_future_parities/_index|L13841 (2)]]
controls all intermediate heights on the progressions.
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794 (1)]]
transfers the endpoint law after fixing a short prefix.
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]]
supplies the binary entropy margin and bounds the number of
possible early exits for each selected minimum. The height,
endpoint and early exit estimates use the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
in fixed dimensions. The library checked its statement against
the page image.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a) and (b)]]
give the law of the first tilted minimum and full component
densities.
[[theory/models_computation/tao_power_rate/L14192_transport_of_filtered_reciprocal_masses/_index|L14192 (3)]]
identifies the leading reciprocal masses for all labels together.

## How to verify

In the [proof](_proof.md) check the uniqueness of the incoming
tree and the different uses of the two caps. Check that the
union of admissible intervals is taken before any sampling.
For the endpoint comparison condition only on a fixed prefix.
The early exit estimate is the only error multiplied by the
number of selected components. The numerical margins follow
from the displayed inequalities without a search.

## Roadmap

The count and allocation are proved on the stated inputs.
An upper bound $o(X^{0.91})$ for every fixed $b>1$ that remains
a component minimum, at $R=X^{0.045}$ along unbounded cutoffs,
would rule out a positive start missing one.
