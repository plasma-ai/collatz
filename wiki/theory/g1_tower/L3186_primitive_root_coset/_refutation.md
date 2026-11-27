---
name: theory/g1_tower/L3186_primitive_root_coset/_refutation
desc: An exact original-seed prefix separates a short multiple of the root class from every primitive integral lift.
tags: []
sources: []
created: 2026-10-26T15:05:28Z
updated: 2026-10-26T15:05:28Z
---

# theory/g1_tower/L3186_primitive_root_coset/_refutation

***

Take $M=63728127$, $Y=63728128$, $n=70$ and $N=133$.
Generate the shortcut orbit directly and form the complete kernel from
its coefficients $c_j=2^{E_j}-2^{E_{j-1}}$. Its image has rank two,
its root-image group is exactly $\mathbb Z(1,-Y)$, and the distinctness
hypothesis holds. The minimum exact nonzero evaluation valuation is
197. Put $C=Y(t_{70}+1)$ and $T=2^{197}/C$.

The retained integer polynomial `short_root_poly` in the mathematical
asset `cosets.json` has nonzero image proportional to $(1,-Y)$ and
weighted norm strictly below $T$. Meanwhile exact closest-vector
enumeration gives

$$
\min_{P\in S+\mathcal D}\sum_i(p_i2^i3^{70-i})^2>T^2.
$$

Since $D(P)^2\ge\sum_i(p_i2^i3^{70-i})^2$, no row in that coset
satisfies $D(P)<T$. For orientation only, the binary logarithms of the
short norm, threshold and minimum Euclidean norm are about 149.418,
164.360 and 171.457. The checker uses strict rational comparisons,
not these decimal summaries.

The [evidence owner](../../../research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/quotient_selection/evidence/_index.md)
retains the complete coefficient witness. Its checker reconstructs the
integer kernel by a unimodular HNF transformation, splits it first by
exact evaluation and then by slope, and obtains the full double-zero
lattice and a primitive root lift. It uses rational Gram--Schmidt
coordinates and exact sphere inequalities to enumerate all candidates
no farther away than an initial feasible lift. It has an explicit node
limit and fails if enumeration is incomplete. The minimizing returned
vector is checked for integrality and its exact image. The two further
counterexamples in that asset are checked by the same procedure.

The logical failure is that a vanishing row can belong to
$kS+\mathcal D$ for any nonzero integer $k$. Restricting it to
$S+\mathcal D$ loses permissible content. This finite positive-integer
prefix does not satisfy or refute the infinite H1 hypothesis.
