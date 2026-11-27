---
name: theory/g1_tower/L8889_short_kernel_hyperplane_obstruction/_proof
title: "Proof: Short kernel vectors can miss an expensive constant direction"
desc: "A nonnegative unit-pivot matrix has arbitrarily many unit kernel vectors while every vector outside one coordinate hyperplane costs exponentially more."
tags: []
sources: []
created: 2026-10-28T02:39:35Z
updated: 2026-10-28T02:39:35Z
---

# Proof: Short kernel vectors can miss an expensive constant direction

***

The columns $a_1,\ldots,a_r$ form a triangular integer submatrix with
unit diagonal, so the image is all $\mathbb Z^r$ and its Hermite image
pivots are units. The kernel equations force
$a_i=(-2)^ia_0$ for $0\le i\le r$. Taking $a_0=1$ and the free
coordinates zero supplies an integral section. Any nonzero integral
$a_0$ gives $|a_r|\ge2^r$. Independently, each of the $k$ free coordinates
supplies a unit kernel vector. Their number can be made arbitrarily
large without reducing the cost of the distinguished direction.

## Verification record

Author-recorded proof. Finite author checks supplement the derivation;
no independent verification or external value theorem is asserted.
