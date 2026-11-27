---
name: theory/models_computation/burst_compression/L4461_positive_burst_group_budget/anchors
title: "Complete bursts at arbitrary shallow pd anchors"
desc: "Even anchors pull back to odd anchors, and terminal odd-run scaling preserves the exact form product."
tags: []
sources: []
created: 2026-10-27T16:43:58Z
updated: 2026-10-27T16:43:58Z
---

# Complete bursts at arbitrary shallow pd anchors

***

Write d_t=v2(T^t(n)+1), so pd at t means that 3d_t-2t dominates all later
scores. Discard a finite initial even run if needed, keeping the same
orbit. If a shallow pd time t is even, let u be the preceding last odd
step of its even run. Then d_u=1. All intervening depths are zero, and all
scores after t are at most -2t<3-2u. Hence u is pd. The pulled-back times
remain cofinal because each actual positive even run is finite.

We may therefore select cofinal odd pd times of depth at most max(V,1).
Such a time can be j steps inside the odd run beginning at endpoint r;
it need not be a shallow burst start. Its depth is k_r-j, its z-coordinate
is 3^j z_r/2^j, and its odd cofactor is 3^j v_r. Multiply the complete-burst
identity through endpoint r by 3^j. The product P is unchanged, while the
height is exactly 3^j H. No even tail is truncated, and the original integer
has not changed. Equivalently D equals elapsed time plus terminal depth minus
initial depth, so the added odd steps and lost terminal depth cancel.

This proves coverage of all H2 anchors, but does not make k_r bounded in
(CI): only k_r-j is bounded. In particular "shallow anchors themselves
pay at most V bits" cannot silently be applied to the preceding complete
burst endpoint. For a fixed original, cofinal anchors pass arbitrarily many
bursts, so X>=3^r v_0 tends to infinity. For moving start windows containing
a complete burst, X>=3^(k_0)v_0>=z_0, and divergent starting values again
force unbounded height. The source core remains in every window.

The finite evidence checks 1005 noninitial shallow pd positions on the
actual Z_6,Z_16,Z_46 trajectories. Among the mapped positions, 223 came from
even pd times and 520 lie inside odd runs. The proof, not these counts,
supplies infinite coverage.
