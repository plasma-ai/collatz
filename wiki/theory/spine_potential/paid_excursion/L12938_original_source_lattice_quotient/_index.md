---
name: theory/spine_potential/paid_excursion/L12938_original_source_lattice_quotient
title: "L12938: Original-source image and widening identities"
desc: "Original-source image and widening identities."
tags: []
sources: []
id: L12938
statement: |
  For the full original carry matrices A_0=A(h,h) and A=A(h,h+r), suppose
  the augmented square matrix [X_0,...,X_h; A_0] is nonsingular. Let
  Lambda=ker_Z A, Lambda0=Lambda intersect ker(X dot .), and N>0 generate
  the original image. With d_k the gcd of k-minors and pi X the projection
  onto span_R Lambda, N=d_(h+1)([X;A])/d_h(A), det Lambda=det Lambda0*N/||pi X||,
  and the least Euclidean norm mu of a nonzero-source vector satisfies
  N/||pi X||<=mu<=sqrt((N/||pi X||)^2+rho_cov(Lambda0)^2).
  The embedded square kernel is its primitive rank-one kernel, N divides
  its source generator N0, and the index of the last-r-coordinate projection
  is d_h(A[first h+1 columns])/d_h(A).
status: proved
tier: 0
depends_on: [L11425]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T23:49:59Z
---

# L12938: Original-source image and widening identities

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12938_original_source_lattice_quotient/_proof|_proof]]: Original-source image and widening identities.

***

The [complete author argument](_proof.md) is recorded at tier 0. It has no independent review or formal verification.

[[theory/spine_potential/paid_excursion/L11425_normal_width_original_kernel/_index|L11425]] supplies the complete original transport and nonzero square source at normal indices.

## Verification

The [[research/spine_potential/paid_excursion/overlapping_relations/evidence/_index|complete finite checks and retained witnesses]] reconstruct the arithmetic examples. They neither prove an asymptotic supplier nor confer an independent tier.

## Roadmap

The stated result is closed at author scope. The source-dependent asymptotic supplier remains open in the linked research argument. The [[research/spine_potential/paid_excursion/overlapping_relations/_index|full proof sketch, controls and exact remaining gap]] explain the role of this claim.
