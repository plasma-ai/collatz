---
name: theory/models_computation/annular_gluing/L9312_fixed_affine_exchange_payment/_refutation
title: "Refutation of fixed affine coupled payment on binary blocks"
desc: "Complete author-recorded argument at the exact scope of the owning statement."
tags: []
sources: []
created: 2026-10-28T14:00:00Z
updated: 2026-10-28T14:00:00Z
---

# Refutation of fixed affine coupled payment on binary blocks

***

Let alpha=128/243. On a block of intercept b in {287,251}, L9307 gives

\[
 R_{5h}-R_{5h+5}
 =\frac{\alpha^h}{243}\{-ub-v(b+115)+115w\}.
\]

For any fixed real u,v,w, this tends to zero as h grows on repeated
M0 blocks. Meanwhile the endpoint grows, so the required right side is
at least 5. Choose h sufficiently large, then take one positive integral
source realizing h+1 M0 blocks, as supplied by L9307. The h-th block of
that actual path violates the inequality. Changing m changes a(m), but
the offset cancels and cannot repair this drift failure.

For an explicit joint candidate, take u=v=-1,w=24. Two M0 blocks from
m=21083 have endpoints 40027 and 75991. On the second block the drop is
265088/59049<5, while the actual cost is 5+8*(16-15)=13. This single
candidate check illustrates the parameterized argument; it is not the
sole reason that every fixed coefficient triple fails.
