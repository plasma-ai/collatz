---
name: theory/g2_divergence/L4571_binary_finite_edit_limits/_proof
title: "Proof: Last changed digits and two-position affine toggles"
desc: "The final changed digit is a 3-adic unit; toggling two input positions forces a uniform affine letter code to have length one."
tags: []
sources: []
created: 2026-10-27T20:58:30Z
updated: 2026-10-27T20:58:30Z
---

# Proof: Last changed digits and two-position affine toggles

***

Put delta_i=s_i-t_i. For the last changed position h,

```text
Y(s)-Y(t) = D/P^(h+1) sum_(i=0)^h delta_i Q^i P^(h-i).
```

The numerator is congruent to D delta_h Q^h modulo 3. Here
delta_h is+1 or-1 and D,Q are units modulo 3, so the numerator is
prime to3. Since P is a power of 3, the displayed denominator is
already reduced. It is greater than one. The difference of two
ordinary integer seeds would be an integer, which is impossible.
No assertion about a sequence of separately chosen finite lifts follows.

For the morphism assertion let its two distinct output blocks be U,V
of common length k, and let Delta be the seed change obtained by
replacing the first U block by V and leaving the rest unchanged.
The preceding last-digit calculation gives Delta!=0.
Toggle input positions0 and 1 separately in the proposed affine
identity. The two input seed changes have ratio rho, while the
two output seed changes have ratio rho^k. The affine identity
forces Delta rho^k=Delta rho, hence rho^k=rho in Q_2.
Equality of these rational numbers implies k=1. The only distinct
binary one-letter images give identity or complement.

The quantifier over all binary tapes is essential. An input restricted
to two longer blocks need not allow either single-letter toggle.
[[theory/g2_divergence/L4570_guarded_binary_block_descent/_index|The guarded proper-block construction exploits precisely this missing hypothesis]].
Neither result forbids all transformations of a hypothetical infinite
ordinary integer orbit. They identify the failed inputs of the two
specific descent proposals.
