---
name: theory/models_computation/moving_height_blocks/L9748_boundary_clock_bound/_proof
desc: |
  A fixed number of moving-height block boundaries has a uniform logarithmic shortcut-time cost.
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:20:00Z
---

# theory/models_computation/moving_height_blocks/L9748_boundary_clock_bound/_proof

***

**Verification record.** Complete author-recorded argument at the stated scope; no external theorem premise or independent review.

Let K_i be the bit length at boundary i and a_i the next nonempty
block's valuation cost. Its count t_i<=K_i, endpoint cap, and relative carry
factor at most 32/27 give

\[
 K_{i+1}<\frac85 K_i+1,\qquad
 a_i<\frac{13}{5}K_i+\frac14.
\]

Indeed log2(3)<8/5 follows from 3^5<2^8; log2(32/27)<1/4 follows from
2^19<3^12. Moreover
2^a_i n_(i+1)<=(32/27)3^t_i n_i, n_i<2^K_i and n_(i+1)>=1.
Put G_i=K_i+5/3, so G_(i+1)<(8/5)G_i. Sum the valuation inequalities,
use the geometric sum, and drop the negative contribution from subtracting
5/3 in K_i=G_i-5/3. This yields

\[
 A_j<\frac{13}{3}(K+5/3)((8/5)^j-1)+j/4.
\]

If absorption occurs earlier, the accumulated cost is unchanged and the
displayed increasing bound remains valid. For the shortcut map with odd
branch (3n+1)/2, exactly A_j shortcut steps reach the boundary n_j. Thus a
boundary below the original gives stopping time at most A_j. D_J already
implies Collatz by strong induction, but its necessity for Collatz is unknown.
The estimate applies to this clock, not to an arbitrary alternative rank.
