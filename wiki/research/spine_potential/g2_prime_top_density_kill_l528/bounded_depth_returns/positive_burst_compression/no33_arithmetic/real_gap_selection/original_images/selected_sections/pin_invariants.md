---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/selected_sections/pin_invariants
title: "Joint pin invariants lose the pin"
desc: "A unimodular shear preserves the joint kernel, image index and exterior area."
tags: []
sources: []
created: 2026-10-30T06:30:00Z
updated: 2026-10-30T06:30:00Z
---

# Joint pin invariants lose the pin

***

Let V be the full original image matrix, with columns A and B, and fix an
integer pin p. The proposed joint map (A-pB,B) is V S_p, where

    S_p = [[1,0],[-p,1]], det S_p=1.

Consequently the joint kernel, the complete image index, and

    det((V S_p)^T(V S_p)) = det(V^T V)

are exactly independent of p. Scaling A-pB by 2^-W and B by c^-1 scales both
the index and the exterior area by the same factor 2^-W c^-1. Therefore a
coarea argument retaining only these joint quantities and then dividing
common-zero rows has discarded precisely the single pin hyperplane it needs
to escape. This is a scoped failure of those invariants, not a claim that
all source-dependent descent is impossible. A useful repair has to retain
individual pin fibres, their congruences, or their inhomogeneous lift costs.

The identity holds for every integer p; it is a statement about the invariants, not ordinary-source eligibility. A useful source-conditioned replacement must retain the individual pin fibre or an inhomogeneous lift norm. Neither common-zero division nor the joint original-image index by itself supplies this data.
