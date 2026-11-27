---
name: theory/g1_tower/L10448_dyadic_matrix_curvature
title: Additive curvature obstructs uniform dyadic matrix scaling
desc: Four exact entries of a complete-word kernel retain linear binary-order width under arbitrary row and column powers of two.
id: L10448
statement: |
  There is a formal complete shortcut word with selected depths d_i=i+4
  tending to infinity, whose exit stretches consist solely of r_i>=1
  even letters and satisfy 2r_i<3d_{i+1}, such that the coefficient
  profile W_beta of L10446 fails for every fixed beta. At infinitely
  many degrees n, the kernel matrix (c_{k-j})_{n<k<=n+floor(4n/5),0<=j<=n}
  has the following property: after any row and column scaling by
  integer powers of two, and division of each integral row by its
  complete gcd, some entry has binary order at least
  (15/82)n-O(sqrt(n)). Thus these operations cannot give uniformly
  subexponential matrix entries for all such formal words.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T18:12:00Z
updated: 2026-10-28T18:17:03Z
---

# Additive curvature obstructs uniform dyadic matrix scaling

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10448_dyadic_matrix_curvature/_proof|_proof]]: Exact quadratic support identities produce row widths that no dyadic diagonal change can remove.

***

For the word in the statement, $S_i=\sum_{j=1}^id_j$,
$E_i=\sum_{j<i}r_j$, and $c_{S_i}=2^{E_i}(2^{r_i}-1)$,
with all other coefficients zero. The
[[theory/g1_tower/L10448_dyadic_matrix_curvature/_proof|proof]] specifies
one fixed infinite tape and infinitely many exact four-entry rectangles.
The term “formal” is essential: no one ordinary integer realizing this
infinite tape is asserted. An explicit finite positive source realizes
the first displayed rectangle.

This limits a proposed extension of the
[[theory/g1_tower/L10446_weighted_source_kernel_price/_index|profile price theorem]].
It is not a lower bound for all kernel vectors, for general row combinations,
or for evaluated primitive pairs. Nor does it rule out sufficiently many
other good orders. Standing is author-recorded, tier 0; the
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/_index|evidence]]
replays the exact rectangles and the finite integer source.

## Roadmap

The uniform row-and-column scaling repair fails at this scope. A cofinal
price supplier using additional arithmetic of one actual source, or able
to tolerate linearly large matrix entries, remains open.
