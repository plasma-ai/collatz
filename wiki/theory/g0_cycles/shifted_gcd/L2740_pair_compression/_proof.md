---
name: theory/g0_cycles/shifted_gcd/L2740_pair_compression/_proof
title: "Compressing phase comparisons without losing the minimum"
desc: "Author-recorded argument for L2740, with its hypotheses and limitations."
tags: []
sources: []
created: 2026-10-27T10:24:13Z
updated: 2026-10-27T10:24:13Z
---

# Compressing phase comparisons without losing the minimum

***

Inside block i, write T_i(l)=(3/2)^l T_i(0), for 0<=l<a_i. Removing all
factors of two and three from a nonzero integer is invariant under multiplying
by a rational number whose numerator and denominator have no other prime
factors, provided the resulting number is an integer. Hence

    strip(T_i(l)-T_j(t))

is unchanged when both phase indices are decreased by min(l,t). Every
cross-block pair therefore has a representative with l=0 or t=0. There are
a_i+a_j-1 representatives for each pair of blocks, and their total is
(m-1)K-m(m-1)/2.

The individually stripped T_i(l) are constant within each block. A within-block
raw difference of phase distance d>0 is this stripped core times 3^d-2^d.
The latter is positive and prime to six, so the difference cannot be smaller
than the already included core. Normalized within-block differences are zero
and are ignored. Comparing all block cores and their differences thus covers
the normalized part as well. The resulting minimum equals the full all-pair
minimum, including when m=1. Early stopping is sound only after a sufficient
certificate has been found; it does not certify the absence of one.

The retained evidence compares the compression with exhaustive pairs on 156
fixed short block inputs, then checks explicit longer profiles. This tests the
implementation; the algebra above proves exactness for every block word.
