---
name: research/g2_divergence/c2/negation_transfer_isomorphism_l16/doors/positive_density_for_cousin_trees
desc: |
  Open door: upgrade the co-completeness barrier to a density
  barrier by proving a positive-density lower bound for tree_{-1}(5)
  (or tree_{-1}(17)). The census says ~1/3 empirically; the corpus's
  best certified exponent is 6887/10000 (the windowed k = 9 rung, L58).
  The synthetic-model route to density barriers graduated to the
  realization claims L88, L89, L113.
tags: []
sources: []
status: open
created: 2026-07-23T20:40:00Z
updated: 2026-10-07T22:31:59Z
---

# research/g2_divergence/c2/negation_transfer_isomorphism_l16/doors/positive_density_for_cousin_trees

[[research/g2_divergence/c2/negation_transfer_isomorphism_l16/doors/_index|..]]

***

**Status: open.**

**The gap.** Theorem F bars co-x^delta completeness derivations but
not density derivations "lower density of the tree of 1 >= rho" for
rho < 1: in the pullback witness M' the complement is only proven to
have size >= 2 C' x^{gamma-hat} with gamma-hat < 1, which is
compatible with density 0. The basin census (shares near
32.8/32.3/34.9% at 10^6) strongly suggests the complement of
tree_{-1}(1) has density near 2/3, but that is empirical color.

**The approach.** Prove #(tree_{-1}(5) cap [1, x]) >= rho_0 x for
some explicit rho_0 > 0 (any of the three basins works; 5 and 17 are
the useful ones). Then the pullback argument of Theorem F verbatim
bars every level-k derivation of "density of the tree of 1
>= 1 - rho_0 + epsilon" -- the density version of the barrier, at no
new model-theoretic cost. No density lower bound of this strength
is proved for the tree of 1 on the 3n+1 side either: the proved
counts there are x^gamma with gamma < 1, and the positive-proportion
forward-orbit results concern stopping times, not which tree an
integer joins. So the route is to find such a method and run it for
T_{-1} based at 5; nothing sign-seeing obstructs it, since the goal
is a true statement about T_{-1}, not a derivation inside the class.

**Alternative route, already graduated.** Synthetic separation models
-- explicitly constructed level-k models whose total count is provably
small -- deliver per-level density barriers without any true-orbit
input; that program produced the realization claims L88 (shunt-ray
level-1 model), L89 (level-2 density barrier), and L113 (level-3),
filed separately in this area. This door is the complementary,
non-synthetic route: one true positive-density fact about a cousin
tree would make the barrier uniform in k.
