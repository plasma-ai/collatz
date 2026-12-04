---
name: theory/models_computation/moving_height_blocks/L9756_native_small_carry_large_support/_proof
desc: |
  Proof of L9756, with its precise native scope and remaining limitations.
tags: []
sources: []
created: 2026-10-28T09:45:00Z
updated: 2026-10-28T09:45:00Z
---

# theory/models_computation/moving_height_blocks/L9756_native_small_carry_large_support/_proof

***

Every positive valuation word has one odd source residue modulo
2^(a+1) for which the final numerator is 2^a modulo 2^(a+1).
The affine word recurrence, read modulo successive powers of 2, forces
every valuation exactly on that residue. Thus the stated lifted x has
precisely the prescribed native prefix, with no choice of a new source
between edges. Since 0<r<2^(a+1), its bit length is a+2 and height a+1.
After valuation cost a the block clock a+2 has exactly two bits left.

During the first m edges the power ratio is (3/2)^i>=1. During any
suffix prefix it is bounded below by the corresponding all-twos suffix;
at the end that lower bound is (9/8)^m>1. Thus every prefix power
ratio is at least 1. Positive carry implies every actual iterate is at
least x.

In q_t=(1/3) sum_(i=0)^(t-1) 2^A_i/3^i, making a suffix valuation
larger can only increase later summands. The all-twos suffix therefore
maximizes q. Summing its two geometric pieces yields

\[
0<q_t\le1-2(2/3)^m+(8/9)^m<2.
\]

By L9755 the words have distinct carries at fixed t,a. They also have
distinct source residues, because a residue determines its actual word.
There are binom(m,floor(m/2))>=2^m/(m+1) words. Meanwhile
h=2m+floor(m/2)+1 and b=floor(m/2), so b grows proportionally to h.
A constant or logarithmic bound on b from these two guards alone is false.

The simpler all-twos suffix has, for every s>=1,

\[
u=3^{-s}\bmod2^{2s},\qquad
x=2^{s+1}u-1+2^{3s+1},\qquad
C=3^{2s}-2\,2^s3^s+2^{3s}.
\]

Substitution gives the same residue condition with t=2s,a=3s and
source height 3s+1. The evidence checks these formulas for s=1..256.

The binomial families at m=2,4,...,16 are fully reconstructed and
replayed, including native completion of the first block. At m=16 the
12870 distinct height-41 originals give 12866 unpaid first blocks whose
internal floor remains x, and four first-block descents. These finite
completion counts are separate from the universal prefix theorem. They
supply neither a sixteen-boundary survivor nor an assertion that every
family member completes even its first block unpaid.

The missing uniform exit estimate remains over full native support with
unbounded b and changing endpoints. This theorem refutes a sparsity
premise, not every symbolic way of treating that support. All standing is
author-recorded, tier 0.
