---
name: henk_thiel_2014_restricted_successive_minima/corollary_1_3
title: A first minimum outside one full-rank sublattice
desc: |
  Corollary 1.3 bounds escape from a proper full-rank sublattice
  using the ambient covolume, body volume and the forbidden
  lattice's first minimum. Statement checked; Theorem 1.2's
  proof is not verified here.
tags: []
sources: []
created: 2026-10-20T14:32:00Z
updated: 2026-10-20T14:32:00Z
---

# A first minimum outside one full-rank sublattice

**Source.** Corollary 1.3, page 3 of the arXiv v2 edition named on
the [[henk_thiel_2014_restricted_successive_minima/_index|source card]].

Let K be a compact convex body with nonempty interior in R^n,
n≥2, symmetric about the origin: K=-K. Let Lambda be a full-rank
lattice and Gamma a proper full-rank sublattice. Write lambda_1(K,L) for the smallest
positive scale of K containing a nonzero vector of L, and h for
the smallest scale containing a vector of Lambda outside Gamma.
Then

```text
h <= 2^n det(Lambda) /
       [lambda_1(K,Gamma)^(n-1) vol_n(K)]
     + lambda_1(K,Lambda).
```

The determinant is the Euclidean covolume. An application in a
proper linear subspace uses its intrinsic dimension and volume.

**Proof pointer and standing.** The source derives the bound from
Theorem 1.2. If a shortest ambient vector escapes, h is the ambient
first minimum. Otherwise the two first minima agree, and the
one-sublattice specialization of Theorem 1.2 applies. This deduction
and the displayed statement were checked; the theorem's proof is
not reconstructed here.

The
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/restricted_minima/_index|integral
quotient application]] retains both quantitative factors. Neither a
small ambient first minimum nor low quotient dimension removes them.
